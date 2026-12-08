import time
import httpx

from .errors import APIError, APIRateLimitError, UnexpectedResponseError

USER_AGENT = "sonrai/0.0.1 (+https://github.com/RaifCos/sonrai)"

class Client:
    base_url = ""

    def __init__(self, *, base_url=None, timeout=20.0, retries=3, cache=None):
        self.retries = retries
        self.cache = cache
        self._http = httpx.Client(
            base_url=base_url or self.base_url,
            timeout=timeout,
            headers={"User-Agent": USER_AGENT},
            follow_redirects=True,
        )

    def api_request(self, path, params=None) -> httpx.Response:
        for attempt in range(self.retries + 1):
            last_attempt = attempt == self.retries

            try:
                r = self._http.get(path, params=params)
            except httpx.TransportError as e: # Timeouts, DNS, Resets
                if last_attempt:
                    raise APIError(f"Request failed: {e}", url=path) from e
                time.sleep(5)
                continue

            if r.status_code == 429:
                if last_attempt:
                    raise APIRateLimitError("Rate Limit hit", status_code=429, url=str(r.url))
                time.sleep(5)
                continue

            if r.status_code >= 500 and not last_attempt:
                time.sleep(5)
                continue

            if r.is_error:
                raise APIError(f"HTTP Error", status_code=r.status_code, url=str(r.url))
            
            return r
        raise APIError("Max Retries hit", url=path)

    def get_data(self, path, params=None):
        r = self.api_request(path, params)
        try:
            return r.json()
        except ValueError as e:
            raise UnexpectedResponseError("Failed to fetch JSON") from e

    def close(self):
        self._http.close()

    def __enter__(self): return self
    def __exit__(self, *exc): self.close()
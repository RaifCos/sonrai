class SonraiError(Exception):
    """Base package error."""

class APIError(SonraiError):
    """The chosen API returned an error or was unreachable"""
    def __init__(self, message, status_code=None, url=None):
        self.status_code = status_code
        self.url = url

        response = (f"API request failed - {message}" if url is None
                    else f"API request to {url} failed - {message}")
        
        if status_code is not None:
            response += f" - Status Code: {status_code}"
            
        super().__init__(response)

class APIRateLimitError(APIError):
    """Rate limit reached on chosen API."""
    def __init__(self, message, status_code=429, url=None):
        super().__init__(message, status_code, url)

class UnexpectedResponseError(APIError):
    """API returned an unexpected response."""
    def __init__(self, message, status_code=None, url=None):
        super().__init__(message, status_code, url)
class sonraiError(Exception):
    """Base package error."""

class APIError(sonraiError):
    """The chosen API returned an error or was unreachable."""
    def __init__(self, message, status_code=None, url=None):
        self.status_code = status_code
        self.url = url

        response = (f"API request failed - {message}" if url is None
                    else f"API request to {url} failed - {message}")
        
        if status_code is not None:
            response += f" - Status Code: {status_code}"
            
        super().__init__(response)
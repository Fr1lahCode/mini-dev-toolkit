import requests

def test_api(url: str) -> tuple:
    """
    Send a GET request to an API endpoint.
    Returns (status_code, response_text).
    """
    response = requests.get(url)
    return response.status_code, response.text[:300]
"""Web automation module""".
import requests
from typing import Dict, Optional


def fetch_page(url: str, headers: Optional[Dict] = None, timeout: int = 10) -> Optional[str]:
    """Fetch web page HTML content."""
    default_headers = {
        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36")
    }
    if headers:
        default_headers.update(headers)
    try:
        resp = requests.get(url, headers=default_headers, timeout=timeout)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        print(f"Request failed: {e}")
        return None


def download_file(url: str, dest: str, headers: Optional[Dict] = None) -> bool:
    """Download file to local path."""
    try:
        resp = requests.get(url, headers=headers, stream=True, timeout=30)
        resp.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                f.write(chunk)
        return True
    except requests.RequestException as e:
        print(f"Download failed: {e}")
        return False

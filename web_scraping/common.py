"""HTTP fetcher."""
import hashlib
import json
import time
from pathlib import Path

import requests

# Defines current location of the files and gets folder paths for the cache and output
PROJECT_DIR = Path(__file__).resolve().parent
CACHE_DIR = PROJECT_DIR / "cache"
OUTPUT_DIR = PROJECT_DIR / "output"
CACHE_DIR.mkdir(exist_ok=True) # Creates new directory, but doesn't raise error if already exists
OUTPUT_DIR.mkdir(exist_ok=True)

# Specifies the website and what search parameters for the system to go through, which defines the URL to access
BASE = "https://www.strongmotioncenter.org"
SEARCH_URL = BASE + "/cgi-bin/CESMD/Multiplesearch1_DM2.pl"
SEARCH_PARAMS = {
    "event_name": "", "magmin": "", "magmax": "", "byear": "", "eyear": "",
    "country": "Any", "state": "Any", "stn_ident": "", "network": "Any",
    "sta_number": "", "type": "BLD", "Material": "Any", "Height": "",
    "siteclass": "Any", "vs30min": "", "vs30max": "", "accmin": "",
    "accmax": "", "hdistmin": "", "hdistmax": "",
}

# When downloading data, the center asks for an e-mail address
HEADERS = {"User-Agent": "Academic research scraper (valhope@stanford.edu)"}
DELAY_SECONDS = 2.0

_session = requests.Session()
_session.headers.update(HEADERS)

# Creates hashed versions of urls and outputs an html file path, stores information locally to speed up processing between runs
def _cache_path(url: str, params: dict | None) -> Path:
    key = hashlib.md5((url + json.dumps(params or {}, sort_keys=True)).encode()).hexdigest()
    return CACHE_DIR / f"{key}.html"

# Accesses website or goes into cache if already previously accessed
def fetch(url: str, params: dict | None = None, use_cache: bool = True) -> str:
    """Return page HTML, using the on-disk cache when available."""
    path = _cache_path(url, params)
    if use_cache and path.exists():
        return path.read_text(encoding="utf-8", errors="replace")

    resp = _session.get(url, params=params, timeout=120)
    resp.raise_for_status()
    resp.encoding = resp.apparent_encoding  # avoids garbled characters
    path.write_text(resp.text, encoding="utf-8")
    time.sleep(DELAY_SECONDS)
    return resp.text
"""Shared configuration and a polite, cached HTTP fetcher."""
import hashlib
import json
import time
from pathlib import Path

import requests

# Paths are relative to THIS file, so they work no matter how VS Code launches the script
PROJECT_DIR = Path(__file__).resolve().parent
CACHE_DIR = PROJECT_DIR / "cache"
OUTPUT_DIR = PROJECT_DIR / "output"
CACHE_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

BASE = "https://www.strongmotioncenter.org"
SEARCH_URL = BASE + "/cgi-bin/CESMD/Multiplesearch1_DM2.pl"
SEARCH_PARAMS = {
    "event_name": "", "magmin": "", "magmax": "", "byear": "", "eyear": "",
    "country": "Any", "state": "Any", "stn_ident": "", "network": "Any",
    "sta_number": "", "type": "BLD", "Material": "Any", "Height": "",
    "siteclass": "Any", "vs30min": "", "vs30max": "", "accmin": "",
    "accmax": "", "hdistmin": "", "hdistmax": "",
}

# Put your real email here so the site operators can contact you if needed
HEADERS = {"User-Agent": "Academic research scraper (valhope@stanford.edu)"}
DELAY_SECONDS = 2.0

_session = requests.Session()
_session.headers.update(HEADERS)


def _cache_path(url: str, params: dict | None) -> Path:
    key = hashlib.md5((url + json.dumps(params or {}, sort_keys=True)).encode()).hexdigest()
    return CACHE_DIR / f"{key}.html"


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
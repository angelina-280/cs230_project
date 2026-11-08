"""Build stations.txt automatically instead of copy-pasting URLs."""
import re
import sys

from common import BASE, OUTPUT_DIR, PROJECT_DIR, SEARCH_PARAMS, SEARCH_URL, fetch

# Paste the query URL from the web service builder page here (Option 1), or leave blank
WEBSERVICE_URL = "https://www.strongmotioncenter.org/wserv/stations/query?sttype=B&format=json&nodata=404"

# Station page URL pattern. CHECK this against a station page URL in your browser.
STATION_URL = BASE + "/cgi-bin/CESMD/stationhtml.pl?stationID={sid}&network={net}"

# Map station-ID prefixes to network codes (CE = CGS/CSMIP, NP = USGS/NSMP).
# Adjust if your browser URLs show something different.
PREFIX_TO_NETWORK = {"CE": "CGS", "NP": "NSMP"}


def ids_to_urls(ids):
    urls = []
    for sid in ids:
        net = PREFIX_TO_NETWORK.get(sid[:2], "CGS")
        urls.append(STATION_URL.format(sid=sid, net=net))
    return urls


def from_webservice():
    if not WEBSERVICE_URL:
        return []
    text = fetch(WEBSERVICE_URL)
    (OUTPUT_DIR / "webservice_response.txt").write_text(text, encoding="utf-8")
    print("Web service response (first 800 chars):\n", text[:800], "\n")
    # Look for network+code pairs like CE24514 or NP5233
    ids = re.findall(r"\b((?:CE|NP)\d{3,6})\b", text)
    return list(dict.fromkeys(ids))


def main():
    methods = [("web service", from_webservice)]
    for name, func in methods:
        print(f"Trying {name}...")
        try:
            urls = func()
        except Exception as e:
            print(f"   {name} failed: {e}")
            continue
        if func is from_webservice and urls:
            urls = ids_to_urls(urls)
        if urls:
            out = PROJECT_DIR / "stations.txt"
            out.write_text("\n".join(urls), encoding="utf-8")
            print(f"   Found {len(urls)} stations via {name}. Saved to {out}")
            print("   First few:", *urls[:3], sep="\n   ")
            return
        print(f"   No stations found via {name}.")
    sys.exit("No method found stations. Send me the output and I'll adjust the patterns.")


if __name__ == "__main__":
    main()
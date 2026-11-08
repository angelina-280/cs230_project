"""Scrape building parameters for CESMD stations with structural PGA."""
import argparse
import json
import re
from urllib.parse import urljoin

import pandas as pd
from bs4 import BeautifulSoup

from common import BASE, OUTPUT_DIR, SEARCH_PARAMS, SEARCH_URL, fetch

# ---------------- CONFIG (adjust after running diagnose.py) ----------------
TABLE_INDEX = None                  # None = auto-pick the largest table
STATION_ID_COL = "Station No."      # exact header text for the station number
STRUCT_PGA_COL = "Str"              # substring of the structural PGA header
STATION_LINK_PATTERN = r"station"   # regex matching station-page hrefs

# Your template: output column -> possible labels on the station page
TEMPLATE_FIELDS = {
    "station_number":  ["Station No", "Station Number"],
    "station_name":    ["Station Name", "Name"],
    "latitude":        ["Latitude", "Lat"],
    "longitude":       ["Longitude", "Lon"],
    "structure_type":  ["Structure Type", "Type"],
    "material":        ["Material", "Construction"],
    "lateral_system":  ["Lateral Force", "Lateral System"],
    "stories_above":   ["Stories Above", "No. of Stories", "Number of Stories"],
    "stories_below":   ["Stories Below", "Basement"],
    "height":          ["Height"],
    "plan_dimensions": ["Plan", "Dimensions"],
    "foundation":      ["Foundation"],
    "year_built":      ["Year Built", "Design Date", "Built"],
    "num_sensors":     ["Sensors", "Channels"],
    "site_class":      ["Site Class"],
    "vs30":            ["Vs30"],
}
# ---------------------------------------------------------------------------


def parse_results(html: str):
    soup = BeautifulSoup(html, "lxml")
    tables = soup.find_all("table")
    if not tables:
        raise RuntimeError("No tables found. Run diagnose.py and check output/search_page.html")
    table = tables[TABLE_INDEX] if TABLE_INDEX is not None else \
        max(tables, key=lambda t: len(t.find_all("tr")))

    rows = table.find_all("tr")
    header = [c.get_text(" ", strip=True) for c in rows[0].find_all(["th", "td"])]
    records = []
    for row in rows[1:]:
        cells = row.find_all(["td", "th"])
        if len(cells) != len(header):
            continue
        rec = {h: c.get_text(" ", strip=True) for h, c in zip(header, cells)}
        for c in cells:
            a = c.find("a", href=re.compile(STATION_LINK_PATTERN, re.I))
            if a:
                rec["_station_url"] = urljoin(BASE + "/cgi-bin/CESMD/", a["href"])
                break
        records.append(rec)
    return pd.DataFrame(records), header


def has_struct_pga(val) -> bool:
    m = re.search(r"\d*\.?\d+", str(val))
    return bool(m) and float(m.group()) > 0


def parse_station_page(html: str):
    """Collect every 'label: value' pair from 2-cell table rows and text lines."""
    soup = BeautifulSoup(html, "lxml")
    kv = {}
    for tr in soup.find_all("tr"):
        cells = tr.find_all(["td", "th"])
        if len(cells) == 2:
            k = cells[0].get_text(" ", strip=True).rstrip(":")
            v = cells[1].get_text(" ", strip=True)
            if k and v:
                kv[k] = v
    for line in soup.get_text("\n").split("\n"):
        if ":" in line:
            k, _, v = line.partition(":")
            k, v = k.strip(), v.strip()
            if k and v and len(k) < 50:
                kv.setdefault(k, v)
    pdfs = [urljoin(BASE, a["href"]) for a in soup.find_all("a", href=True)
            if a["href"].lower().endswith(".pdf")]
    return kv, pdfs


def map_to_template(kv: dict) -> dict:
    out = {}
    for field, labels in TEMPLATE_FIELDS.items():
        out[field] = None
        for k, v in kv.items():
            if any(lbl.lower() in k.lower() for lbl in labels):
                out[field] = v
                break
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-stations", type=int, default=None,
                        help="Limit the number of stations (for test runs)")
    parser.add_argument("--refresh", action="store_true",
                        help="Ignore the cache and re-download pages")
    args = parser.parse_args()
    use_cache = not args.refresh

    df, header = parse_results(fetch(SEARCH_URL, SEARCH_PARAMS, use_cache))
    print(f"{len(df)} records; columns: {header}")

    pga_cols = [h for h in header if STRUCT_PGA_COL.lower() in h.lower()]
    if not pga_cols:
        raise RuntimeError(f"No column contains '{STRUCT_PGA_COL}'. Columns: {header}")
    pga_col = pga_cols[0]

    df = df[df[pga_col].apply(has_struct_pga)].copy()
    print(f"{len(df)} records with structural PGA (column: '{pga_col}')")

    df["_spga"] = df[pga_col].str.extract(r"(\d*\.?\d+)", expand=False).astype(float)
    stations = (df.sort_values("_spga", ascending=False)
                  .drop_duplicates(subset=STATION_ID_COL))
    if args.max_stations:
        stations = stations.head(args.max_stations)
    print(f"{len(stations)} unique stations to process")

    out_rows, raw = [], {}
    for i, (_, s) in enumerate(stations.iterrows(), 1):
        sid = s[STATION_ID_COL]
        url = s.get("_station_url")
        print(f"[{i}/{len(stations)}] {sid}")
        if not isinstance(url, str):
            print("   no station link found, skipping")
            continue
        try:
            kv, pdfs = parse_station_page(fetch(url, use_cache=use_cache))
        except Exception as e:
            print(f"   failed: {e}")
            continue
        raw[sid] = {"url": url, "fields": kv, "pdfs": pdfs}
        row = map_to_template(kv)
        row.update({"station_number": sid, "max_struct_pga": s["_spga"],
                    "station_url": url, "pdf_links": "; ".join(pdfs)})
        out_rows.append(row)

    csv_path = OUTPUT_DIR / "cesmd_buildings.csv"
    json_path = OUTPUT_DIR / "cesmd_raw_fields.json"
    pd.DataFrame(out_rows).to_csv(csv_path, index=False)
    json_path.write_text(json.dumps(raw, indent=2), encoding="utf-8")
    print(f"\nSaved {csv_path}\nSaved {json_path}")


if __name__ == "__main__":
    main()
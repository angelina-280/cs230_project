"""Scrape CESMD station pages into the building-parameter Excel template."""
import json
import re

import pandas as pd
from bs4 import BeautifulSoup

from common import OUTPUT_DIR, PROJECT_DIR, fetch

# ---------- Labels on the station page (substring match, case-insensitive) ----------
# Adjust these after checking output/station_labels.txt
LABELS = {
    "stories":  ["no. of stories"],
    "lfrs":     ["lateral force"],
    "vertical": ["vertical load"],
    "height":   ["height"],
    "bay":      ["bay"],
    "plan":     ["plan shape"],
    "dims":     ["dimension"],
}
# ------------------------------------------------------------------------------------


def load_station_urls():
    urls = []
    txt = PROJECT_DIR / "stations.txt"
    if txt.exists():
        for line in txt.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                urls.append(line)
    # Optional: try to discover station links in the saved search page
    search_html = OUTPUT_DIR / "search_page.html"
    if search_html.exists():
        found = re.findall(r'(https?://[^"\'\s]*stationhtml[^"\'\s]*|stationhtml\.pl\?[^"\'\s]*)',
                           search_html.read_text(encoding="utf-8", errors="replace"))
        for f in found:
            if not f.startswith("http"):
                f = "https://www.strongmotioncenter.org/cgi-bin/CESMD/" + f
            urls.append(f.replace("&amp;", "&"))
    return list(dict.fromkeys(urls))  # de-duplicate, keep order


def parse_station_page(html):
    soup = BeautifulSoup(html, "lxml")
    kv = {}
    for tr in soup.find_all("tr"):
        cells = tr.find_all("td")
        if len(cells) == 2:
            k = cells[0].get_text(" ", strip=True)
            v = cells[1].get_text(" ", strip=True)
            if k:
                kv[k] = v

    # Title block: "Information for Strong-Motion Station" / name / "CGS - CSMIP Station 24514"
    lines = [l.strip() for l in soup.get_text("\n").split("\n") if l.strip()]
    name, number = None, None
    for i, l in enumerate(lines):
        if "Information for Strong-Motion Station" in l and i + 2 < len(lines):
            name = lines[i + 1]
            m = re.search(r"Station\s+(\S+)", lines[i + 2])
            number = m.group(1) if m else lines[i + 2]
            break

    pdfs = [a["href"] for a in soup.find_all("a", href=True) if a["href"].lower().endswith(".pdf")]
    return name, number, kv, pdfs


def get(kv, key):
    for k, v in kv.items():
        if any(s in k.lower() for s in LABELS[key]):
            return v
    return ""


def classify_material(text):
    t = text.lower()
    mats = []
    if "steel" in t: mats.append("Steel")
    if "concrete" in t or re.search(r"\brc\b", t): mats.append("Concrete")
    if "wood" in t or "timber" in t: mats.append("Timber")
    if "masonry" in t: mats.append("Masonry")
    return " / ".join(mats)


def classify_lfrs(text):
    t = text.lower()
    types = []
    if "moment" in t: types.append("MRF")
    if "wall" in t: types.append("Shear Wall")
    if "brac" in t: types.append("Braced Frames")
    return " / ".join(types) if types else text  # fall back to raw text


def story_height_ft(height_text, stories_text):
    """Estimate story height in ft as total height / stories above ground."""
    h = re.search(r"([\d.]+)\s*(ft|feet|m\b|meters?)?", height_text or "", re.I)
    s = re.match(r"\s*(\d+)", stories_text or "")
    if not h:
        return ""
    val = float(h.group(1))
    if h.group(2) and h.group(2).lower().startswith("m"):
        val *= 3.281
    if s and int(s.group(1)) > 0:
        return round(val / int(s.group(1)), 1)
    return ""


def main():
    urls = load_station_urls()
    if not urls:
        raise SystemExit("No station URLs. Add them to web_scraping/stations.txt")
    print(f"{len(urls)} stations to process")

    template_rows, detail_rows, raw, all_labels = [], [], {}, set()
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] {url}")
        try:
            name, number, kv, pdfs = parse_station_page(fetch(url))
        except Exception as e:
            print(f"   failed: {e}")
            continue
        all_labels.update(kv)
        raw[url] = kv

        lfrs, vert = get(kv, "lfrs"), get(kv, "vertical")
        stories, height = get(kv, "stories"), get(kv, "height")

        template_rows.append({
            "Identifier": f"{name} ({number})" if name else number,
            "Material": classify_material(lfrs + " " + vert),
            "Story Heights - ft": story_height_ft(height, stories),
            "Bay Size (x) - ft": get(kv, "bay"),   # usually blank; fill from PDF
            "Bay Size (y) - ft": "",
            "Type of LFRS": classify_lfrs(lfrs),
        })
        detail_rows.append({
            "Identifier": f"{name} ({number})" if name else number,
            "Stories above/below": stories,
            "Height (raw)": height,
            "LFRS (raw)": lfrs,
            "Vertical system (raw)": vert,
            "Plan shape": get(kv, "plan"),
            "Dimensions (raw)": get(kv, "dims"),
            "Sensor layout PDF": "; ".join(pdfs),
            "Station URL": url,
        })

    xlsx = OUTPUT_DIR / "building_parameters.xlsx"
    with pd.ExcelWriter(xlsx) as w:
        pd.DataFrame(template_rows).to_excel(w, sheet_name="Template", index=False)
        pd.DataFrame(detail_rows).to_excel(w, sheet_name="Details", index=False)
    (OUTPUT_DIR / "station_raw_fields.json").write_text(json.dumps(raw, indent=2), encoding="utf-8")
    (OUTPUT_DIR / "station_labels.txt").write_text("\n".join(sorted(all_labels)), encoding="utf-8")
    print(f"\nSaved {xlsx}")
    print("Check output/station_labels.txt to confirm the LABELS settings match the page.")


if __name__ == "__main__":
    main()
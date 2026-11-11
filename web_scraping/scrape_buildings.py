"""Scrape CESMD station pages + sensor-layout PDFs into the building template."""
import hashlib
import json
import re
import time
from collections import Counter
from urllib.parse import urljoin

import pandas as pd
import pdfplumber
from bs4 import BeautifulSoup

from common import CACHE_DIR, DELAY_SECONDS, OUTPUT_DIR, PROJECT_DIR, _session, fetch

# ---------- Station-page labels (substring match). Check output/station_labels.txt ----------
LABELS = {
    "stories":  ["no. of stories"],
    "lfrs":     ["lateral force"],
    "vertical": ["vertical load"],
    "height":   ["height"],
}

# ---------- Single-value classification ----------
MATERIALS = {
    "Steel":    r"\bsteel\b",
    "Concrete": r"\bconcrete\b|\brc\b|precast",
    "Timber":   r"\bwood\b|\btimber\b|plywood",
    "Masonry":  r"masonry|\bcmu\b|\bbrick\b",
}
SYSTEMS = {
    "MRF":           r"moment",
    "Braced Frames": r"brac",
    "Shear Wall":    r"\bwalls?\b",
}

PDF_DIR = CACHE_DIR / "pdfs"
PDF_DIR.mkdir(exist_ok=True)
OVERRIDES_FILE = PROJECT_DIR / "manual_overrides.csv"
TEMPLATE_COLS = ["Identifier", "Material", "Story Heights - ft",
                 "Bay Size (x) - ft", "Bay Size (y) - ft", "Type of LFRS"]


# ============================ Station page ============================
def load_station_urls():
    txt = PROJECT_DIR / "stations.txt"
    if not txt.exists():
        raise SystemExit("stations.txt not found. Run find_stations.py first.")
    lines = [l.strip() for l in txt.read_text(encoding="utf-8").splitlines()]
    return list(dict.fromkeys(l for l in lines if l and not l.startswith("#")))


def parse_station_page(html, page_url):
    soup = BeautifulSoup(html, "lxml")
    kv = {}
    for tr in soup.find_all("tr"):
        cells = tr.find_all("td")
        if len(cells) == 2:
            k = cells[0].get_text(" ", strip=True)
            if k:
                kv[k] = cells[1].get_text(" ", strip=True)

    lines = [l.strip() for l in soup.get_text("\n").split("\n") if l.strip()]
    name, number = None, None
    for i, l in enumerate(lines):
        if "Information for Strong-Motion Station" in l and i + 2 < len(lines):
            name = lines[i + 1]
            m = re.search(r"Station\s+(\S+)", lines[i + 2])
            number = m.group(1) if m else lines[i + 2]
            break

    pdfs = [urljoin(page_url, a["href"]) for a in soup.find_all("a", href=True)
            if a["href"].lower().endswith(".pdf")]
    return name, number, kv, pdfs


def get(kv, key):
    for k, v in kv.items():
        if any(s in k.lower() for s in LABELS[key]):
            return v
    return ""


# ============================ Classification ============================
def find_all(text, patterns):
    """All (position, name) matches, sorted by position in the text."""
    hits = []
    for name, pat in patterns.items():
        hits += [(m.start(), name) for m in re.finditer(pat, text or "", re.I)]
    return sorted(hits)


def primary_lfrs(lfrs_text):
    hits = find_all(lfrs_text, SYSTEMS)
    return (hits[0][1], hits[0][0]) if hits else ("Unknown", None)


def lfrs_material(lfrs_text, sys_pos, vert_text):
    mats = find_all(lfrs_text, MATERIALS)
    if sys_pos is not None:
        before = [m for m in mats if m[0] <= sys_pos]
        if before:
            return before[-1][1]        # material word right before the system
    if mats:
        return mats[0][1]
    vmats = find_all(vert_text, MATERIALS)
    return vmats[0][1] if vmats else "Unknown"


# ============================ PDFs ============================
def fetch_pdf(url):
    path = PDF_DIR / (hashlib.md5(url.encode()).hexdigest() + ".pdf")
    if not path.exists():
        r = _session.get(url, timeout=120)
        r.raise_for_status()
        path.write_bytes(r.content)
        time.sleep(DELAY_SECONDS)
    return path


def pdf_text(path):
    try:
        with pdfplumber.open(path) as pdf:
            return "\n".join(p.extract_text() or "" for p in pdf.pages)
    except Exception:
        return ""


FT_IN = re.compile(r"(\d{1,3})\s*['’]\s*-?\s*(\d{1,2}(?:\.\d+)?)?")
LEVEL_WORDS = re.compile(
    r"roof|floor|level|\bflr\b|\b\d+(?:st|nd|rd|th)\b|ground|grade|mezz", re.I)
BAY = re.compile(r"(\d+)\s*@\s*(\d{1,3})\s*['’]\s*-?\s*(\d{1,2})?")


def to_ft(m):
    return int(m.group(1)) + (float(m.group(2)) / 12 if m.group(2) else 0)


def story_heights_from_pdf(text, n_stories):
    """Floor elevations on level-labelled lines -> vector of story heights."""
    if not text or not n_stories:
        return None
    elevs = sorted({round(to_ft(m), 2)
                    for line in text.splitlines() if LEVEL_WORDS.search(line)
                    for m in FT_IN.finditer(line)})
    for candidate in (elevs, [0.0] + elevs):
        heights = [round(b - a, 2) for a, b in zip(candidate, candidate[1:])]
        if len(heights) == n_stories and all(7 <= h <= 30 for h in heights):
            return heights
    return None


def bays_from_pdf(text):
    counts = Counter()
    for m in BAY.finditer(text or ""):
        val = int(m.group(2)) + (int(m.group(3)) / 12 if m.group(3) else 0)
        if 5 <= val <= 60:
            counts[round(val, 2)] += 1
    common = [v for v, _ in counts.most_common(2)]
    if not common:
        return "", ""
    return common[0], (common[1] if len(common) > 1 else common[0])


def uniform_heights(height_text, n):
    m = re.search(r"([\d.]+)\s*(ft|feet|'|m\b|meters?)?", height_text or "", re.I)
    if not m or not n:
        return None
    total = float(m.group(1))
    if m.group(2) and m.group(2).lower().startswith("m"):
        total *= 3.281
    return [round(total / n, 1)] * n


def n_stories_of(name, stories_text):
    m = re.search(r"(\d+)-story", name or "", re.I) or re.match(r"\s*(\d+)", stories_text or "")
    return int(m.group(1)) if m else None


# ============================ Manual overrides ============================
def load_overrides():
    if not OVERRIDES_FILE.exists():
        pd.DataFrame(columns=["Station"] + TEMPLATE_COLS[1:]).to_csv(OVERRIDES_FILE, index=False)
        return {}
    df = pd.read_csv(OVERRIDES_FILE, dtype=str).fillna("")
    return {r["Station"].strip(): r for _, r in df.iterrows() if r["Station"].strip()}


# ============================ Main ============================
def main():
    urls = load_station_urls()
    overrides = load_overrides()
    print(f"{len(urls)} stations to process; {len(overrides)} manual overrides")

    rows, details, raw, all_labels = [], [], {}, set()
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] {url}")
        try:
            name, number, kv, pdfs = parse_station_page(fetch(url), url)
        except Exception as e:
            print(f"   failed: {e}")
            continue
        all_labels.update(kv)
        raw[url] = kv

        lfrs_text, vert_text = get(kv, "lfrs"), get(kv, "vertical")
        lfrs, pos = primary_lfrs(lfrs_text)
        material = lfrs_material(lfrs_text, pos, vert_text)
        n = n_stories_of(name, get(kv, "stories"))

        # PDF extraction
        text = ""
        for p in pdfs:
            try:
                text += pdf_text(fetch_pdf(p)) + "\n"
            except Exception as e:
                print(f"   PDF failed: {e}")
        pdf_status = "no PDF" if not pdfs else ("scanned - manual" if not text.strip() else "text")

        heights = story_heights_from_pdf(text, n)
        h_src = "PDF"
        if heights is None:
            heights = uniform_heights(get(kv, "height"), n)
            h_src = "estimated (uniform)" if heights else "missing"
        bx, by = bays_from_pdf(text)
        b_src = "PDF candidate - verify" if bx != "" else "missing"

        row = {
            "Identifier": f"{name} ({number})" if name else number,
            "Material": material,
            "Story Heights - ft": json.dumps(heights) if heights else "",
            "Bay Size (x) - ft": bx,
            "Bay Size (y) - ft": by,
            "Type of LFRS": lfrs,
            "Story Height Source": h_src,
            "Bay Size Source": b_src,
        }

        # Manual overrides win
        ov = overrides.get(str(number).strip())
        if ov is not None:
            for col in TEMPLATE_COLS[1:]:
                if col in ov and ov[col].strip():
                    row[col] = ov[col].strip()
                    if col == "Story Heights - ft":
                        row["Story Height Source"] = "manual"
                    if col.startswith("Bay Size"):
                        row["Bay Size Source"] = "manual"

        row["Needs Review"] = "Yes" if (row["Story Height Source"] != "PDF" and
                                        row["Story Height Source"] != "manual") or \
                                       row["Bay Size Source"] != "manual" else ""
        rows.append(row)
        details.append({
            "Identifier": row["Identifier"], "Station": number, "Stories": n,
            "LFRS (raw)": lfrs_text, "Vertical system (raw)": vert_text,
            "Height (raw)": get(kv, "height"), "PDF status": pdf_status,
            "Sensor layout PDF": "; ".join(pdfs), "Station URL": url,
        })

    xlsx = OUTPUT_DIR / "building_parameters.xlsx"
    with pd.ExcelWriter(xlsx) as w:
        pd.DataFrame(rows).to_excel(w, sheet_name="Template", index=False)
        pd.DataFrame(details).to_excel(w, sheet_name="Details", index=False)
    (OUTPUT_DIR / "station_raw_fields.json").write_text(json.dumps(raw, indent=2), encoding="utf-8")
    (OUTPUT_DIR / "station_labels.txt").write_text("\n".join(sorted(all_labels)), encoding="utf-8")
    print(f"\nSaved {xlsx}")


if __name__ == "__main__":
    main()
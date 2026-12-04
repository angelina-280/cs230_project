"""
Collect CESMD building information and export it to Excel.

Unavailable parameters, including floor and roof dead loads, are "Unknown".
Most of the unknown information is stored within PDFs that are embedded further into the website and difficult to read. 
Therefore, human judgement is required and applied after this spreadsheet is created to gather this information.
(This is done for the story heights and bay number and length)
The columns for loading and fundamental periods are to equalize the data across multiple sources in which the additional
columns were necessary to distinguish different training examples from one another. 

Input:
    stations.txt

Output:
    buildings_parameters.xlsx

Requires common.py:
    CACHE_DIR, DELAY_SECONDS, OUTPUT_DIR, PROJECT_DIR, _session, fetch

Install:
    pip install pandas openpyxl beautifulsoup4 lxml pdfplumber requests
"""

import hashlib
import re
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse

import pandas as pd
import pdfplumber
from bs4 import BeautifulSoup

from common import (
    CACHE_DIR,
    DELAY_SECONDS,
    OUTPUT_DIR,
    PROJECT_DIR,
    _session,
    fetch,
)


PDF_DIR = Path(CACHE_DIR) / "pdfs"
OUTPUT_FILE = Path(OUTPUT_DIR) / "buildings_parameters.xlsx"

COLUMNS = [
    "Identifier",
    "Material",
    "Story Heights - ft",
    "Bay Size (x) - ft",
    "Bay Size (y) - ft",
    "Number of Bays (x)",
    "Number of Bays (y)",
    "Roof Dead Load - psf",
    "Floor Dead Load - psf",
    "Type of LFRS",
    "Fundamental Period - s",
]

BAY_PATTERN = re.compile(
    r"(?P<count>\d+)\s*@\s*"
    r"(?P<feet>\d+(?:\.\d+)?)\s*['’′]"
    r'(?:\s*-?\s*(?P<inches>\d+(?:\.\d+)?)\s*["”″])?'
)


def load_station_urls():
    path = Path(PROJECT_DIR) / "stations.txt"
    if not path.exists():
        raise FileNotFoundError(
            "stations.txt not found; run find_stations.py first."
        )

    return list(dict.fromkeys(
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ))


def parse_station(url):
    response = fetch(url)
    if hasattr(response, "text"):
        html = response.text
    elif isinstance(response, bytes):
        html = response.decode("utf-8", errors="replace")
    else:
        html = str(response)

    soup = BeautifulSoup(html, "lxml")
    fields = {}

    for tr in soup.find_all("tr"):
        cells = tr.find_all(["td", "th"], recursive=False)
        if len(cells) == 2:
            label = cells[0].get_text(" ", strip=True)
            if label:
                fields[label] = cells[1].get_text(" ", strip=True)

    lines = list(soup.stripped_strings)
    identifier = ""
    name = ""

    for i, line in enumerate(lines):
        if "Information for Strong-Motion Station" in line:
            if i + 1 < len(lines):
                name = lines[i + 1]

            match = re.search(
                r"\bStation\s+([A-Za-z0-9_-]+)",
                "\n".join(lines[i + 1:i + 5]),
                re.I,
            )
            if match:
                identifier = match.group(1)
            break

    if not identifier:
        identifier = "URL_" + hashlib.sha256(url.encode()).hexdigest()[:12]

    pdf_urls = []
    for link in soup.find_all("a", href=True):
        pdf_url = urljoin(url, link["href"])
        if urlparse(pdf_url).path.lower().endswith(".pdf"):
            pdf_urls.append(pdf_url)

    return identifier, name, fields, list(dict.fromkeys(pdf_urls))


def get_field(fields, label):
    return next(
        (
            value
            for key, value in fields.items()
            if label in key.lower()
        ),
        "",
    )


def classify(text, patterns):
    return " / ".join(
        name
        for name, pattern in patterns.items()
        if re.search(pattern, text, re.I)
    ) or "Unknown"


def extract_bay_candidates(url, identifier):
    path = PDF_DIR / (hashlib.sha256(url.encode()).hexdigest() + ".pdf")

    if not path.exists():
        response = _session.get(url, timeout=120)
        response.raise_for_status()
        path.write_bytes(response.content)
        time.sleep(DELAY_SECONDS)

    candidates = []

    with pdfplumber.open(path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            for line in (page.extract_text() or "").splitlines():
                for match in BAY_PATTERN.finditer(line):
                    count = int(match["count"])
                    inches = float(match["inches"] or 0)
                    spacing = float(match["feet"]) + inches / 12

                    if (
                        1 <= count <= 100
                        and 0 <= inches < 12
                        and 3 <= spacing <= 100
                    ):
                        candidates.append({
                            "Identifier": identifier,
                            "PDF URL": url,
                            "Page": page_number,
                            "Callout": match.group(0),
                            "Candidate bay count": count,
                            "Candidate spacing - ft": spacing,
                            "Context": line,
                            "Status": "Unconfirmed: verify axis and extent",
                        })

    return candidates


def write_workbook(sheets):
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
        for name, frame in sheets.items():
            frame.to_excel(writer, sheet_name=name, index=False)
            sheet = writer.sheets[name]
            sheet.freeze_panes = "A2"
            sheet.auto_filter.ref = sheet.dimensions

            for cells in sheet.columns:
                width = max(
                    len(str(cell.value)) if cell.value is not None else 0
                    for cell in cells[:250]
                )
                sheet.column_dimensions[cells[0].column_letter].width = (
                    min(max(width + 2, 12), 70)
                )


def main():
    PDF_DIR.mkdir(parents=True, exist_ok=True)

    buildings, raw_data, candidates, errors = [], [], [], []
    seen = set()

    for url in load_station_urls():
        identifier = ""

        try:
            identifier, name, fields, pdf_urls = parse_station(url)

            if identifier in seen:
                raise ValueError(
                    f"Duplicate station identifier: {identifier}"
                )

            lateral = get_field(fields, "lateral force")
            vertical = get_field(fields, "vertical load")

            # All unpopulated parameters stay "Unknown".
            # Floor and roof dead loads are never calculated.
            row = dict.fromkeys(COLUMNS, "Unknown")
            row.update({
                "Identifier": identifier,
                "Material": classify(
                    lateral + " " + vertical,
                    {
                        "Concrete": r"\bconcrete\b|\brc\b|precast",
                        "Steel": r"\bsteel\b",
                        "Timber": r"\bwood\b|\btimber\b|plywood",
                        "Masonry": r"masonry|\bcmu\b|\bbrick\b",
                    },
                ),
                "Type of LFRS": classify(
                    lateral,
                    {
                        "MRF": r"moment",
                        "Shear Wall": r"\bwalls?\b",
                        "Braced Frames": r"brac",
                    },
                ),
            })

            buildings.append(row)
            seen.add(identifier)

            for label, value in fields.items():
                raw_data.append({
                    "Identifier": identifier,
                    "Station Name": name,
                    "Station URL": url,
                    "Label": label,
                    "Value": value,
                })

            for pdf_url in pdf_urls:
                try:
                    candidates.extend(
                        extract_bay_candidates(pdf_url, identifier)
                    )
                except Exception as exc:
                    errors.append({
                        "Identifier": identifier,
                        "URL": pdf_url,
                        "Error": str(exc),
                    })

        except Exception as exc:
            errors.append({
                "Identifier": identifier,
                "URL": url,
                "Error": str(exc),
            })

    write_workbook({
        "Buildings": pd.DataFrame(buildings, columns=COLUMNS),
        "Bay Candidates": pd.DataFrame(candidates),
        "Raw Station Data": pd.DataFrame(raw_data),
        "Errors": pd.DataFrame(
            errors, columns=["Identifier", "URL", "Error"]
        ),
    })

    print(f"Saved: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
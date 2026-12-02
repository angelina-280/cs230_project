"""
Collect CESMD building information and create a Excel workbook following a provided template.

Outputs worksheet with:
    Identifier (SMC-x)
    Material (Concrete, Steel, Timber)
    Story Heights - ft
    Bay Size (x) - ft
    Bay Size (y) - ft
    Number of Bays (x)
    Number of Bays (y)
    Type of LRFS (MRF, Shear Wall, Braced Frames)
    Floor Dead Load - psf
    Roof Dead Load - psf
    Fundamental Period - s

References existing common.py:
    CACHE_DIR, DELAY_SECONDS, OUTPUT_DIR, PROJECT_DIR, _session, fetch

Install:
    pip install pandas openpyxl beautifulsoup4 lxml pdfplumber requests
"""

import hashlib
import math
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

# Create a place to store the PDFs with sensor information within the cache
PDF_DIR = Path(CACHE_DIR) / "pdfs"
PDF_DIR.mkdir(parents=True, exist_ok=True)

REFERENCES_FILE = PROJECT_DIR / "dead_load_references.csv"
COMPONENTS_FILE = PROJECT_DIR / "station_components.csv"
REVIEWS_FILE = PROJECT_DIR / "assembly_reviews.csv"
GEOMETRY_FILE = PROJECT_DIR / "station_geometry.csv"

OUTPUT_FILE = OUTPUT_DIR / "buildings_parameters.xlsx"

LABELS = {
    "stories": ["no. of stories", "number of stories"],
    "lfrs": ["lateral force"],
    "vertical": ["vertical load"],
    "height": ["height"],
    "base_dims": ["base dimensions"],
    "typ_dims": ["typical floor"],
}

TEMPLATE_COLS = [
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

REFERENCE_COLS = [
    "reference_key",
    "description",
    "value",
    "unit",
    "source",
    "source_url",
    "verified",
]

COMPONENT_COLS = [
    "identifier",
    "surface",              # floor or roof
    "component",
    "reference_key",
    "quantity",             # interpretation depends on reference unit
    "quantity_unit",        # multiplier, in, ft/ft2, or 1/ft2
    "quantity_source",      # drawing/report/page establishing actual quantity
    "quantity_verified",
    "notes",
]

REVIEW_COLS = [
    "identifier",
    "surface",
    "complete",
    "reviewer",
    "review_basis",
]

GEOMETRY_COLS = [
    "identifier",
    "bay_x_ft",
    "bay_y_ft",
    "bays_x",
    "bays_y",
    "source",
    "verified",
]

TRUE_VALUES = {"true", "yes", "1", "y"}

SOURCES = [
    {
        "Reference": "ASCE/SEI 7-16",
        "Location": (
            "Chapter 3; Commentary Tables C3.1-1a and C3.1-1b. "
            "Confirm table numbering, item descriptions, and values "
            "in the licensed edition being used."
        ),
        "Use": (
            "Dead-load basis, assembly weights, and material densities. "
            "Commentary values do not establish an existing building's assembly."
        ),
        "URL": "https://doi.org/10.1061/9780784414248",
    },
    {
        "Reference": "2021 International Building Code",
        "Location": "Section 1606, Dead Loads",
        "Use": (
            "Actual weights of construction materials and fixed equipment; "
            "check the edition adopted by the jurisdiction."
        ),
        "URL": (
            "https://codes.iccsafe.org/content/IBC2021P2/"
            "chapter-16-structural-design"
        ),
    },
    {
        "Reference": "ACI 318-19",
        "Location": "Chapter 8 and Chapter 9",
        "Use": (
            "Slab/beam design and applicable minimum-depth provisions. "
            "Not used to infer as-built dimensions."
        ),
        "URL": "https://www.concrete.org/topicsinconcrete/topicdetail/ACI%20318",
    },
    {
        "Reference": "CESMD / Strong Motion Center",
        "Location": "Individual station pages and linked sensor-layout PDFs",
        "Use": "Building descriptions and documented geometry.",
        "URL": "https://www.strongmotioncenter.org/",
    },
]


# --------------------------- Input files ---------------------------

def ensure_input_files():
    """
    Start with blank editable input files.

    A single example density is included for convenience, but deliberately
    marked unverified. It cannot be used until checked.
    """
    if not REFERENCES_FILE.exists():
        pd.DataFrame(
            [{
                "reference_key": "reinforced_concrete_normalweight",
                "description": "Normal-weight reinforced concrete",
                "value": 150,
                "unit": "pcf",
                "source": (
                    "ASCE/SEI 7-16 Commentary Table C3.1-1b; "
                    "confirm the applicable reinforced-concrete row"
                ),
                "source_url": "https://doi.org/10.1061/9780784414248",
                "verified": False,
            }],
            columns=REFERENCE_COLS,
        ).to_csv(REFERENCES_FILE, index=False)

    for path, columns in [
        (COMPONENTS_FILE, COMPONENT_COLS),
        (REVIEWS_FILE, REVIEW_COLS),
        (GEOMETRY_FILE, GEOMETRY_COLS),
    ]:
        if not path.exists():
            pd.DataFrame(columns=columns).to_csv(path, index=False)


def read_records(path, required_columns):
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = set(required_columns) - set(df.columns)
    if missing:
        raise ValueError(f"{path.name}: missing columns {sorted(missing)}")
    return df.to_dict("records")


def is_true(value):
    return str(value).strip().lower() in TRUE_VALUES


def finite_number(value, label):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{label} must be finite")
    return number


def unique_lookup(records, field, file_name):
    result = {}
    for row in records:
        key = row[field].strip()
        if not key:
            raise ValueError(f"{file_name}: blank {field}")
        if key in result:
            raise ValueError(f"{file_name}: duplicate {field} {key!r}")
        result[key] = row
    return result


# --------------------------- Website/PDFs ---------------------------

def load_station_urls():
    path = PROJECT_DIR / "stations.txt"
    if not path.exists():
        raise FileNotFoundError("stations.txt not found; run find_stations.py first.")
    return list(dict.fromkeys(
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ))


def fetch_html(url):
    result = fetch(url)
    if hasattr(result, "text"):
        return result.text
    if isinstance(result, bytes):
        return result.decode("utf-8", errors="replace")
    return str(result)


def parse_station_page(html, page_url):
    soup = BeautifulSoup(html, "lxml")
    kv = {}

    for tr in soup.find_all("tr"):
        cells = tr.find_all(["td", "th"], recursive=False)
        if len(cells) == 2:
            key = cells[0].get_text(" ", strip=True)
            if key:
                kv[key] = cells[1].get_text(" ", strip=True)

    lines = [
        line.strip()
        for line in soup.get_text("\n").splitlines()
        if line.strip()
    ]

    name = ""
    number = ""
    for i, line in enumerate(lines):
        if "Information for Strong-Motion Station" in line:
            if i + 1 < len(lines):
                name = lines[i + 1]
            nearby = "\n".join(lines[i + 1:i + 5])
            match = re.search(r"\bStation\s+([A-Za-z0-9_-]+)", nearby, re.I)
            if match:
                number = match.group(1)
            break

    # Stable fallback; visible in the workbook and usable in input CSV files.
    identifier = number or (
        "URL_" + hashlib.sha256(page_url.encode()).hexdigest()[:12]
    )

    pdfs = []
    for a in soup.find_all("a", href=True):
        url = urljoin(page_url, a["href"])
        if urlparse(url).path.lower().endswith(".pdf"):
            pdfs.append(url)

    return identifier, name, kv, list(dict.fromkeys(pdfs))


def field(kv, key):
    for label, value in kv.items():
        # .lower() makes the text all be in lowercase
        if any(text in label.lower() for text in LABELS[key]):
            return value
    return ""


def fetch_pdf(url):
    path = PDF_DIR / (hashlib.sha256(url.encode()).hexdigest() + ".pdf")
    if not path.exists():
        response = _session.get(url, timeout=120)
        response.raise_for_status()
        path.write_bytes(response.content)
        time.sleep(DELAY_SECONDS)
    return path


# These candidates require visual review: extracted PDF text has no reliable axis.
BAY_PATTERN = re.compile(
    r"(?P<n>\d+)\s*@\s*"
    r"(?P<feet>\d+(?:\.\d+)?)\s*['’′]"
    r"(?:\s*-?\s*(?P<inches>\d+(?:\.\d+)?)\s*[\"”″])?"
)


def extract_pdf_candidates(path, identifier, pdf_url):
    rows = []
    with pdfplumber.open(path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            text = page.extract_text() or ""
            for line in text.splitlines():
                for match in BAY_PATTERN.finditer(line):
                    n = int(match.group("n"))
                    inches = float(match.group("inches") or 0)
                    spacing = float(match.group("feet")) + inches / 12
                    if 1 <= n <= 100 and 0 <= inches < 12 and 3 <= spacing <= 100:
                        rows.append({
                            "Identifier": identifier,
                            "PDF URL": pdf_url,
                            "Page": page_number,
                            "Callout": match.group(0),
                            "Candidate bay count": n,
                            "Candidate spacing - ft": spacing,
                            "Candidate total length - ft": n * spacing,
                            "Context": line,
                            "Status": (
                                "UNCONFIRMED: verify axis, structural grid, "
                                "and whether callout spans the whole building"
                            ),
                        })
    return rows


# --------------------------- Geometry ---------------------------

def classify_material(text):
    hits = []
    for name, pattern in {
        "Steel": r"\bsteel\b",
        "Concrete": r"\bconcrete\b|\breinforced concrete\b|\brc\b|precast",
        "Timber": r"\bwood\b|\btimber\b|plywood",
        "Masonry": r"masonry|\bcmu\b|\bbrick\b",
    }.items():
        match = re.search(pattern, text, re.I)
        if match:
            hits.append((match.start(), name))
    # Do not hide mixed construction behind a single first-match classification.
    return " / ".join(name for _, name in sorted(hits)) or "Unknown"


def classify_lfrs(text):
    names = []
    for name, pattern in {
        "MRF": r"moment",
        "Braced Frames": r"brac",
        "Shear Wall": r"\bwalls?\b",
    }.items():
        if re.search(pattern, text, re.I):
            names.append(name)
    return " / ".join(names) or "Unknown"


def reviewed_geometry(record):
    if not record or not is_true(record["verified"]):
        return {}, "Missing or unverified geometry"

    if not record["source"].strip():
        raise ValueError("Verified geometry requires a source and axis definition")

    result = {}
    for source_key, target_key, integer in [
        ("bay_x_ft", "Bay Size (x) - ft", False),
        ("bay_y_ft", "Bay Size (y) - ft", False),
        ("bays_x", "Number of Bays (x)", True),
        ("bays_y", "Number of Bays (y)", True),
    ]:
        if not record[source_key].strip():
            continue
        value = finite_number(record[source_key], source_key)
        if value <= 0 or (integer and not value.is_integer()):
            raise ValueError(f"Invalid geometry value: {source_key}={value}")
        result[target_key] = int(value) if integer else value

    return result, record["source"]


# --------------------------- Dead-load calculations ---------------------------

# Reference unit -> required quantity unit.
QUANTITY_UNITS = {
    "psf": "multiplier",
    "pcf": "in",
    "psf/in": "in",
    "psf/(1/8in)": "in",
    "plf": "ft/ft2",
    "lb": "1/ft2",
}


def calculate_component(component, references):
    key = component["reference_key"].strip()
    if key not in references:
        raise ValueError(f"Unknown reference_key: {key}")

    ref = references[key]

    if not is_true(ref["verified"]):
        raise ValueError(f"Reference not verified: {key}")
    if not ref["source"].strip():
        raise ValueError(f"Reference source missing: {key}")
    if not is_true(component["quantity_verified"]):
        raise ValueError("Component quantity is not verified")
    if not component["quantity_source"].strip():
        raise ValueError("Quantity source is missing")

    value = finite_number(ref["value"], "reference value")
    quantity = finite_number(component["quantity"], "quantity")
    unit = ref["unit"].strip()

    if value < 0 or quantity <= 0:
        raise ValueError("Reference value must be >= 0; quantity must be > 0")
    if unit not in QUANTITY_UNITS:
        raise ValueError(f"Unsupported reference unit: {unit}")
    if component["quantity_unit"].strip() != QUANTITY_UNITS[unit]:
        raise ValueError(
            f"{unit} requires quantity_unit={QUANTITY_UNITS[unit]!r}"
        )

    if unit == "pcf":
        psf = value * quantity / 12
        work = f"{value:g} lb/ft³ × {quantity:g} in ÷ 12 = {psf:.4f} psf"
    elif unit == "psf/(1/8in)":
        psf = value * quantity * 8
        work = (
            f"{value:g} psf per 1/8 in × "
            f"({quantity:g} in × 8) = {psf:.4f} psf"
        )
    else:
        psf = value * quantity
        work = (
            f"{value:g} {unit} × {quantity:g} "
            f"{QUANTITY_UNITS[unit]} = {psf:.4f} psf"
        )

    return psf, work, ref


def evaluate_surface(identifier, surface, components, references, reviews):
    selected = [
        row for row in components
        if row["identifier"] == identifier and row["surface"] == surface
    ]
    audit = []
    subtotal = 0.0
    valid = True

    for component in selected:
        record = {
            "Identifier": identifier,
            "Surface": surface,
            "Component": component["component"],
            "Reference Key": component["reference_key"],
            "Quantity": component["quantity"],
            "Quantity Unit": component["quantity_unit"],
            "Quantity Source": component["quantity_source"],
            "Notes": component["notes"],
        }
        try:
            psf, work, ref = calculate_component(component, references)
            subtotal += psf
            record.update({
                "psf": psf,
                "Calculation": work,
                "Reference Value": ref["value"],
                "Reference Unit": ref["unit"],
                "Weight Source": ref["source"],
                "Source URL": ref["source_url"],
                "Status": "VALID",
            })
        except Exception as exc:
            valid = False
            record["Status"] = f"INVALID: {exc}"
        audit.append(record)

    review = reviews.get((identifier, surface))
    complete = (
        bool(selected)
        and valid
        and review is not None
        and is_true(review["complete"])
        and bool(review["reviewer"].strip())
        and bool(review["review_basis"].strip())
    )

    if complete:
        status = "COMPLETE — reviewed assembly"
    elif not selected:
        status = "MISSING — no documented components"
    elif not valid:
        status = "INCOMPLETE — invalid/unverified components"
    else:
        status = "INCOMPLETE — assembly review required"

    summary = {
        "Identifier": identifier,
        "Surface": surface,
        "Documented Subtotal - psf": subtotal if selected else None,
        "Complete Dead Load - psf": subtotal if complete else None,
        "Status": status,
        "Reviewer": review["reviewer"] if review else "",
        "Review Basis": review["review_basis"] if review else "",
    }
    return subtotal if complete else None, summary, audit


# --------------------------- Workbook ---------------------------

def write_workbook(sheets):
    with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
        for name, frame in sheets.items():
            frame.to_excel(writer, sheet_name=name, index=False)
            ws = writer.sheets[name]
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions

            for cells in ws.columns:
                max_length = max(
                    len(str(cell.value)) if cell.value is not None else 0
                    for cell in list(cells)[:250]
                )
                ws.column_dimensions[cells[0].column_letter].width = min(
                    max(max_length + 2, 12), 70
                )

            for row in ws.iter_rows(min_row=2):
                for cell in row:
                    if isinstance(cell.value, float):
                        cell.number_format = "0.00"


def main():
    ensure_input_files()

    reference_records = read_records(REFERENCES_FILE, REFERENCE_COLS)
    references = unique_lookup(
        reference_records, "reference_key", REFERENCES_FILE.name
    )
    components = read_records(COMPONENTS_FILE, COMPONENT_COLS)
    review_records = read_records(REVIEWS_FILE, REVIEW_COLS)
    geometry_records = read_records(GEOMETRY_FILE, GEOMETRY_COLS)
    geometry = unique_lookup(
        geometry_records, "identifier", GEOMETRY_FILE.name
    )

    reviews = {}
    for row in review_records:
        row["surface"] = row["surface"].strip().lower()
        key = (row["identifier"], row["surface"])
        if row["surface"] not in {"floor", "roof"} or key in reviews:
            raise ValueError(f"Invalid or duplicate assembly review: {key}")
        reviews[key] = row

    for row in components:
        row["surface"] = row["surface"].strip().lower()
        if row["surface"] not in {"floor", "roof"}:
            raise ValueError(f"Invalid component surface: {row['surface']}")

    buildings, raw, candidates, calcs, summaries, errors = [], [], [], [], [], []
    seen = set()

    for url in load_station_urls():
        try:
            identifier, name, kv, pdf_urls = parse_station_page(
                fetch_html(url), url
            )
            if identifier in seen:
                raise ValueError(
                    f"Duplicate station identifier {identifier}; "
                    "resolve IDs before combining records"
                )
            seen.add(identifier)

            lateral = field(kv, "lfrs")
            vertical = field(kv, "vertical")

            row = dict.fromkeys(TEMPLATE_COLS, None)
            row.update({
                "Identifier": identifier,
                "Material": classify_material(lateral + " " + vertical),
                "Type of LFRS": classify_lfrs(lateral),
                "Station Name": name,
                "Station URL": url,
            })

            try:
                values, basis = reviewed_geometry(geometry.get(identifier))
                row.update(values)
                row["Geometry Source / Status"] = basis
            except Exception as exc:
                row["Geometry Source / Status"] = f"INVALID: {exc}"

            for pdf_url in pdf_urls:
                try:
                    candidates.extend(extract_pdf_candidates(
                        fetch_pdf(pdf_url), identifier, pdf_url
                    ))
                except Exception as exc:
                    errors.append({
                        "URL": pdf_url,
                        "Identifier": identifier,
                        "Error": str(exc),
                    })

            for surface, column in [
                ("floor", "Floor Dead Load - psf"),
                ("roof", "Roof Dead Load - psf"),
            ]:
                total, summary, audit = evaluate_surface(
                    identifier, surface, components, references, reviews
                )
                row[column] = total
                row[f"{surface.title()} Load Status"] = summary["Status"]
                summaries.append(summary)
                calcs.extend(audit)

            buildings.append(row)

            for label, value in kv.items():
                raw.append({
                    "Identifier": identifier,
                    "Station URL": url,
                    "Label": label,
                    "Value": value,
                })

        except Exception as exc:
            errors.append({"URL": url, "Identifier": "", "Error": str(exc)})

    # Flag CSV entries that did not match a successfully collected station.
    for file_name, records in [
        (COMPONENTS_FILE.name, components),
        (REVIEWS_FILE.name, review_records),
        (GEOMETRY_FILE.name, geometry_records),
    ]:
        for identifier in sorted({r["identifier"] for r in records} - seen):
            errors.append({
                "URL": "",
                "Identifier": identifier,
                "Error": f"Unmatched identifier in {file_name}",
            })

    notes = pd.DataFrame({"Important Notes": [
        "Blank dead loads mean unknown/incomplete, not zero.",
        "Documented subtotals are not necessarily complete assembly loads.",
        "PDF bay callouts require visual confirmation of axes and extent.",
        "Typical-floor and roof loads are plan-area averages for the stated assembly.",
        "Different floor types require separate assessment; do not average silently.",
        "Review framing, finishes, ceilings, services, fixed equipment, and permanent partitions.",
        "Include permanent walls/facades if within the selected load scope; document allocation.",
        "Prevent double counting assemblies that already include framing or finishes.",
        "Movable-partition live-load allowances are not permanent dead loads.",
        "These area loads are not automatically the building's effective seismic weight.",
        "Table entries must be verified against the selected ASCE edition.",
        "No OCR is performed; image-only PDFs require manual review or an OCR workflow.",
        "Story heights are left blank rather than inferred from ambiguous PDF elevations.",
    ]})

    building_df = pd.DataFrame(buildings)
    if building_df.empty:
        building_df = pd.DataFrame(columns=TEMPLATE_COLS)
    else:
        extras = [c for c in building_df.columns if c not in TEMPLATE_COLS]
        building_df = building_df.reindex(columns=TEMPLATE_COLS + extras)

    write_workbook({
        "Buildings": building_df,
        "Load Summary": pd.DataFrame(summaries),
        "Dead Load Calcs": pd.DataFrame(calcs),
        "Bay Candidates": pd.DataFrame(candidates),
        "Raw Station Data": pd.DataFrame(raw),
        "Weight References": pd.DataFrame(reference_records),
        "Geometry Inputs": pd.DataFrame(geometry_records),
        "Assembly Reviews": pd.DataFrame(review_records),
        "Sources": pd.DataFrame(SOURCES),
        "Read Me": notes,
        "Errors": pd.DataFrame(errors),
    })

    print(f"Saved: {OUTPUT_FILE}")
    print("Review Bay Candidates, complete the input CSV files, and run again.")


if __name__ == "__main__":
    main()
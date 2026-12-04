"""
Update fundamental periods directly in a CSV file.

Usage:
    python update_periods_csv.py buildings_parameters.csv

A backup is created before overwriting:
    buildings_parameters.csv.bak

Uses only Python's standard library.
"""

import argparse
import ast
import csv
import math
import os
import shutil
import tempfile
from pathlib import Path


FT_TO_M = 0.3048

REQUIRED_COLUMNS = [
    "Material",
    "Type of LFRS",
    "Story Heights - ft",
    "Bay Size (x) - ft",
    "Bay Size (y) - ft",
]

PERIOD_COLUMN = "Fundamental Period - s"


def parse_values(value):
    """Read a positive number or a bracketed list of positive numbers."""
    if value is None or isinstance(value, bool):
        return []

    if isinstance(value, str):
        value = value.strip()

        if not value or value.lower() == "unknown":
            return []

        try:
            value = ast.literal_eval(value)
        except (ValueError, SyntaxError):
            return []

    values = value if isinstance(value, (list, tuple)) else [value]
    numbers = []

    for item in values:
        if isinstance(item, bool):
            return []

        try:
            number = float(item)
        except (TypeError, ValueError, OverflowError):
            return []

        if not math.isfinite(number) or number <= 0:
            return []

        numbers.append(number)

    return numbers


def calculate_period(material, lfrs, heights, bays_x, bays_y):
    """Return (period in seconds, explanation)."""
    heights = parse_values(heights)
    if not heights:
        return "Unknown", "Missing or invalid story heights"

    h = sum(heights) * FT_TO_M

    material = str(material or "").strip().lower()
    lfrs = str(lfrs or "").strip().lower()

    is_mrf = lfrs in {
        "mrf",
        "moment frame",
        "moment frames",
        "moment resisting frame",
        "moment-resisting frame",
    }

    if material == "concrete" and is_mrf:
        return round(0.075 * h ** 0.75, 4), "Concrete MRF"

    if material == "steel" and is_mrf:
        return round(0.085 * h ** 0.75, 4), "Steel MRF"

    # Use either bay direction, or both when available.
    bay_values = parse_values(bays_x) + parse_values(bays_y)

    if not bay_values:
        return "Unknown", "No valid bay sizes available"

    d = min(bay_values) * FT_TO_M
    period = 0.09 * h / math.sqrt(d)

    known_materials = {"concrete", "steel", "timber", "masonry"}
    materials = {part.strip() for part in material.split("/")}

    if not materials <= known_materials:
        reason = "Assumed other/infilled equation for unknown material"
    else:
        reason = "Other/infilled equation"

    return round(period, 4), reason


def update_csv(path):
    # utf-8-sig also handles CSV files exported by Excel with a UTF-8 BOM.
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("The CSV has no header row.")

        original_headers = reader.fieldnames
        headers = [header.strip() for header in original_headers]

        if len(headers) != len(set(headers)):
            raise ValueError("The CSV contains duplicate column names.")

        missing = [
            column for column in REQUIRED_COLUMNS
            if column not in headers
        ]
        if missing:
            raise ValueError(f"Missing columns: {', '.join(missing)}")

        rows = []

        for line_number, record in enumerate(reader, start=2):
            if None in record:
                raise ValueError(
                    f"CSV record {line_number} has extra values. "
                    "Lists containing commas must be enclosed in double quotes."
                )

            rows.append({
                header.strip(): value
                for header, value in record.items()
            })

    if PERIOD_COLUMN not in headers:
        headers.append(PERIOD_COLUMN)

    updated = 0
    unknown = 0
    assumed = 0

    for row_number, row in enumerate(rows, start=2):
        if not any(
            str(value or "").strip()
            for value in row.values()
        ):
            continue

        period, reason = calculate_period(
            row["Material"],
            row["Type of LFRS"],
            row["Story Heights - ft"],
            row["Bay Size (x) - ft"],
            row["Bay Size (y) - ft"],
        )

        if period == "Unknown":
            row[PERIOD_COLUMN] = "Unknown"
            unknown += 1
            print(f"Row {row_number}: Unknown — {reason}")
        else:
            row[PERIOD_COLUMN] = f"{period:.4f}"
            updated += 1

            if reason.startswith("Assumed"):
                assumed += 1
                print(f"Row {row_number}: {reason}")

    # Preserve the original file before replacing it.
    backup = path.with_name(path.name + ".bak")
    if backup.exists():
        raise FileExistsError(
            f"Backup already exists: {backup}\n"
            "Move or rename it before running again."
        )

    shutil.copy2(path, backup)

    # Write to a temporary file first to avoid partially overwriting the CSV.
    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8-sig",
            newline="",
            dir=path.parent,
            suffix=".tmp",
            delete=False,
        ) as file:
            temporary_path = Path(file.name)
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)

        os.replace(temporary_path, path)

    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)

    print(f"\nUpdated: {path}")
    print(f"Backup: {backup}")
    print(f"Periods calculated: {updated}")
    print(f"Unknown-material fallbacks: {assumed}")
    print(f"Unknown periods: {unknown}")


def main():
    parser = argparse.ArgumentParser(
        description="Update fundamental periods in the same CSV file."
    )
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()

    update_csv(args.csv_file)


if __name__ == "__main__":
    main()
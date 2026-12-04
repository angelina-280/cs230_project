"""
Update fundamental periods in an existing Excel workbook.

Usage:
    python update_periods.py buildings_parameters.xlsx

Optional output filename:
    python update_periods.py input.xlsx output.xlsx

Install:
    pip install openpyxl

Assumptions:
    - Input dimensions are in feet; equations use meters.
    - Story-height lists are summed.
    - A single story-height number represents total building height.
    - d is the smallest positive bay size across x and y.
    - Only unambiguous Concrete MRF and Steel MRF systems use
      the frame-specific equations.
    - Other recognized materials use 0.09*h/sqrt(d).

Note:
    In the usual IS equation, d is the building base dimension
    in the direction considered, not an individual bay size.
"""

import argparse
import ast
import math
from pathlib import Path

from openpyxl import load_workbook


FT_TO_M = 0.3048


def parse_values(value):
    """Read a number or a bracketed list of positive numbers."""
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

    # Frame equations do not require bay dimensions.
    if material == "concrete" and is_mrf:
        return round(0.075 * h ** 0.75, 4), "Concrete MRF"

    if material == "steel" and is_mrf:
        return round(0.085 * h ** 0.75, 4), "Steel MRF"

    # All other systems, including unknown materials, use
    # the other/infilled equation.
    bay_values = parse_values(bays_x) + parse_values(bays_y)

    if not bay_values:
        return "Unknown", "No valid bay sizes available"

    d = min(bay_values) * FT_TO_M
    period = 0.09 * h / math.sqrt(d)

    known_materials = {"concrete", "steel", "timber", "masonry"}
    materials = {part.strip() for part in material.split("/")}

    if not materials <= known_materials:
        reason = (
            "Assumed other/infilled equation for unknown material; "
            "minimum available bay size used"
        )
    else:
        reason = "Other system; minimum available bay size used"

    return round(period, 4), reason


def update_workbook(input_file, output_file):
    if input_file.resolve() == output_file.resolve():
        raise ValueError("Use a different output filename to preserve the input.")

    workbook = load_workbook(input_file)

    # Prefer the original script's Buildings sheet.
    sheet = (
        workbook["Buildings"]
        if "Buildings" in workbook.sheetnames
        else workbook.active
    )

    headers = {
        str(cell.value).strip(): cell.column
        for cell in sheet[1]
        if cell.value is not None
    }

    required = [
        "Material",
        "Type of LFRS",
        "Story Heights - ft",
        "Bay Size (x) - ft",
        "Bay Size (y) - ft",
    ]

    missing = [name for name in required if name not in headers]
    if missing:
        raise ValueError(f"Missing columns: {', '.join(missing)}")

    period_header = "Fundamental Period - s"
    if period_header not in headers:
        column = sheet.max_column + 1
        sheet.cell(1, column, period_header)
        headers[period_header] = column

    updated = 0
    unknown = 0

    for row_number in range(2, sheet.max_row + 1):
        # Ignore entirely empty rows.
        if all(
            cell.value is None
            for cell in sheet[row_number]
        ):
            continue

        values = [
            sheet.cell(row_number, headers[name]).value
            for name in required
        ]

        period, reason = calculate_period(*values)
        cell = sheet.cell(row_number, headers[period_header])
        cell.value = period

        if isinstance(period, (int, float)):
            cell.number_format = "0.0000"
            updated += 1
        else:
            unknown += 1
            print(f"Row {row_number}: Unknown — {reason}")

    output_file.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(output_file)

    print(f"\nSaved: {output_file}")
    print(f"Periods calculated: {updated}")
    print(f"Unknown: {unknown}")


def main():
    parser = argparse.ArgumentParser(
        description="Update building fundamental periods in Excel."
    )
    parser.add_argument("input", type=Path, help="Input .xlsx workbook")
    parser.add_argument(
        "output",
        type=Path,
        nargs="?",
        help="Output .xlsx workbook",
    )
    args = parser.parse_args()

    output = args.output or args.input.with_name(
        f"{args.input.stem}_updated.xlsx"
    )

    update_workbook(args.input, output)


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Populate sensor_map.csv from sensors.csv and the building-parameters workbook.

Fills: elevation_ft, axis, sign, stack, use_for_drift, ground_input, verified
- Rows from different ground motions (start_utc) are NOT treated as duplicates.
- Basement / below-Level-1 rows are ignored.
- elevation_ft comes from the story heights in the building workbook.
Nothing is marked verified; uncertain rows get a note in review_notes.
"""

import re
from collections import defaultdict

import numpy as np
import pandas as pd

# ---------------------------------------------------------------- CONFIG
SENSOR_MAP     = "sensor_map.csv"
SENSORS        = "sensors.csv"
BUILDING_XLSX  = "SMC_building_parameters_combined.xlsx"   # <- your exact filename
BUILDING_SHEET = "Combined"
OUTPUT         = "sensor_map_populated.csv"

OVERWRITE_EXISTING    = False  # False = only fill blank cells
ADD_NOTES_COLUMN      = True   # adds a 'review_notes' column
ADD_EVENTS_COLUMN     = True   # adds an 'events_start_utc' column
DROP_BELOW_GRADE_ROWS = False  # True = remove basement rows from the output
EVENT_TOLERANCE_S     = 300    # start times within 5 min = same earthquake

# Orientation convention (degrees relative to building reference north)
ANGLE_TO_AXIS = {0: ("NS", 1), 90: ("EW", 1), 180: ("NS", -1), 270: ("EW", -1)}

# Anything matching this is treated as below Level 1 and ignored
BELOW_LEVEL_1 = re.compile(
    r"basement|sub-?basement|cellar|below\s+grade|underground|lower\s+level"
    r"|foundation|\bpit\b|\bb\d+\b|(?:level|floor|lvl)\s*-\s*\d",
    re.I,
)
LEVEL_WORDS = re.compile(
    r"roof|floor|level|story|storey|ground|grade|basement|cellar|mezzanine"
    r"|penthouse|lobby|\bb\d+\b|\bl\d+\b",
    re.I,
)
# Spelled-out numbers -> digits ("Fifth Floor" -> "5 floor")
UNIT_ORDINALS = {
    "first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5,
    "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9, "tenth": 10,
    "eleventh": 11, "twelfth": 12, "thirteenth": 13, "fourteenth": 14,
    "fifteenth": 15, "sixteenth": 16, "seventeenth": 17,
    "eighteenth": 18, "nineteenth": 19,
}
UNIT_CARDINALS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
    "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
}
TENS_CARDINALS = {
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
}
TENS_ORDINALS = {
    "twentieth": 20, "thirtieth": 30, "fortieth": 40, "fiftieth": 50,
    "sixtieth": 60, "seventieth": 70, "eightieth": 80, "ninetieth": 90,
}
UNITS = {**UNIT_ORDINALS, **UNIT_CARDINALS}
NUMBER_WORDS = {**UNITS, **TENS_CARDINALS, **TENS_ORDINALS, "zero": 0}


def _alt(words):
    return "|".join(sorted(words, key=len, reverse=True))


_COMPOUND_NUM = re.compile(rf"\b({_alt(TENS_CARDINALS)})[\s-]+({_alt(UNITS)})\b", re.I)
_SINGLE_NUM = re.compile(rf"\b({_alt(NUMBER_WORDS)})\b", re.I)


# ---------------------------------------------------------------- HELPERS
def words_to_digits(text):
    """'Twenty-First Floor' -> '21 Floor', 'Fifth Floor' -> '5 Floor'."""
    text = _COMPOUND_NUM.sub(
        lambda m: str(TENS_CARDINALS[m.group(1).lower()] + UNITS[m.group(2).lower()]),
        text,
    )
    return _SINGLE_NUM.sub(lambda m: str(NUMBER_WORDS[m.group(1).lower()]), text)

def is_blank(v):
    return v is None or (isinstance(v, float) and np.isnan(v)) or str(v).strip() == ""


def norm_id(s):
    return str(s).strip().upper()


def norm_ch(s):
    try:
        return str(int(float(s)))
    except (ValueError, TypeError):
        return str(s).strip()


def norm_loc(s):
    s = str(s).replace("\u2019", "'").replace("\u2032", "'")
    return re.sub(r"\s+", " ", s).strip().lower()


def find_col(df, prefix):
    """Find a column by prefix (handles truncated headers like 'use_for_dr...')."""
    for c in df.columns:
        if str(c).strip().lower().startswith(prefix.lower()):
            return c
    raise KeyError(f"No column starting with '{prefix}' in {list(df.columns)}")


def parse_orientation(text):
    t = str(text).strip()
    if re.search(r"\bup\b", t, re.I):
        return "V", 1
    if re.search(r"\bdown\b", t, re.I):
        return "V", -1
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*deg", t, re.I)
    if not m:
        return None, None
    deg = float(m.group(1)) % 360
    for ang, (axis, sign) in ANGLE_TO_AXIS.items():
        if abs(deg - ang) < 1e-6:
            return axis, sign
    return f"H{deg:g}", 1


def parse_story_heights(val):
    """Handles 12.4167, '[18.75, 18.75]', and '[13, 13, 11.5, ]'."""
    if is_blank(val):
        return []
    if isinstance(val, (int, float)):
        return [float(val)]
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", str(val))]


def split_location(loc):
    """'SW Wing, Roof: West Wall' -> ('SW Wing', 'Roof', 'West Wall')"""
    head, _, pos = str(loc).partition(":")
    parts = [p.strip() for p in head.split(",") if p.strip()]
    if not parts:
        return "", "", pos.strip()
    k = next((j for j in range(len(parts) - 1, -1, -1) if LEVEL_WORDS.search(parts[j])),
             len(parts) - 1)
    wing = ", ".join(p for j, p in enumerate(parts) if j != k)
    return wing, parts[k], pos.strip()


def floor_number(level):
    l = words_to_digits(level.lower())
    for pat in (r"(\d+)\s*(?:st|nd|rd|th)?\s*(?:floor|level|story|storey|fl)\b",
                r"(?:floor|level|story|storey|lvl|fl\.?)\s*(\d+)\b",
                r"^l(\d+)$"):
        m = re.search(pat, l)
        if m:
            return int(m.group(1))
    return None


def is_below_level_1(level):
    if BELOW_LEVEL_1.search(level):
        return True
    n = floor_number(level)
    return n is not None and n < 1


def is_ground(level):
    return bool(re.search(r"ground|grade|lobby|street", level, re.I))


def level_elevation(level, heights, ground_separate):
    """Elevation (ft) above Level 1 / ground, from the story heights."""
    if not heights:
        return None, "no story heights for this building in workbook"
    l = level.lower()
    if "roof" in l:
        return round(sum(heights), 3), ""
    if is_ground(l):
        return 0.0, ""
    n = floor_number(l)
    if n is None:
        return None, f"unrecognized level '{level}'"
    idx = n if ground_separate else n - 1
    if idx > len(heights):
        return None, f"level {n} is above the {len(heights)} story heights listed"
    return round(sum(heights[:idx]), 3), ""


def build_event_keys(sens, id_col, start_col):
    """Group start_utc values into earthquake events (per building)."""
    keys = {}
    tmp = sens[[id_col, start_col]].drop_duplicates().copy()
    tmp["_sid"] = tmp[id_col].map(norm_id)
    tmp["_t"] = pd.to_datetime(tmp[start_col], utc=True, errors="coerce")
    for sid, g in tmp.groupby("_sid"):
        prev, label = None, None
        for raw, t in g.dropna(subset=["_t"]).sort_values("_t")[[start_col, "_t"]].values:
            if prev is None or (t - prev).total_seconds() > EVENT_TOLERANCE_S:
                label = t.strftime("%Y-%m-%d %H:%M:%S")
            keys[(sid, raw)] = label
            prev = t
        for raw in g.loc[g["_t"].isna(), start_col]:
            if str(raw).strip():
                keys[(sid, raw)] = str(raw).strip()
    return keys


# ---------------------------------------------------------------- MAIN
def main():
    smap = pd.read_csv(SENSOR_MAP, dtype=str, keep_default_na=False)
    sens = pd.read_csv(SENSORS, dtype=str, keep_default_na=False)
    bldg = pd.read_excel(BUILDING_XLSX, sheet_name=BUILDING_SHEET, dtype=object)

    C = {k: find_col(smap, k) for k in
         ["identifier", "channel", "location", "elevation", "axis", "sign",
          "stack", "use_for", "ground", "verified"]}
    S = {k: find_col(sens, k) for k in
         ["identifier", "channel", "location", "orientation", "start_utc"]}
    if ADD_NOTES_COLUMN and "review_notes" not in smap.columns:
        smap["review_notes"] = ""
    if ADD_EVENTS_COLUMN and "events_start_utc" not in smap.columns:
        smap["events_start_utc"] = ""

    # ---- Story heights per building
    b_id, b_sh = find_col(bldg, "identifier"), find_col(bldg, "story height")
    heights = {norm_id(r[b_id]): parse_story_heights(r[b_sh])
               for _, r in bldg.iterrows() if not is_blank(r[b_id])}

    # ---- Lookups from sensors.csv
    event_key = build_event_keys(sens, S["identifier"], S["start_utc"])
    exact_or, exact_ev, loc_or = defaultdict(set), defaultdict(set), defaultdict(set)
    for _, r in sens.iterrows():
        sid, loc, ch = norm_id(r[S["identifier"]]), norm_loc(r[S["location"]]), norm_ch(r[S["channel"]])
        ev = event_key.get((sid, r[S["start_utc"]]))
        if ev:
            exact_ev[(sid, loc, ch)].add(ev)
        axis, sign = parse_orientation(r[S["orientation"]])
        if axis is not None:
            exact_or[(sid, loc, ch)].add((axis, sign))
            loc_or[(sid, loc)].add((axis, sign))

    # ---- Per-building level conventions (ignoring basement rows)
    lv_by_b = defaultdict(set)
    for _, r in smap.iterrows():
        lvl = split_location(r[C["location"]])[1]
        if not is_below_level_1(lvl):
            lv_by_b[norm_id(r[C["identifier"]])].add(lvl)
    ground_separate = {b: any(is_ground(l) for l in lv) and any(floor_number(l) == 1 for l in lv)
                       for b, lv in lv_by_b.items()}

    # ---- Pass 1: per-row values
    info, notes, ignored = {}, defaultdict(list), []
    for i, r in smap.iterrows():
        sid, ch, raw_loc = norm_id(r[C["identifier"]]), norm_ch(r[C["channel"]]), r[C["location"]]
        loc = norm_loc(raw_loc)
        wing, level, pos = split_location(raw_loc)

        if is_below_level_1(level):
            ignored.append(i)
            notes[i].append("IGNORED: basement / below Level 1")
            info[i] = dict(ignored=True)
            continue

        if sid not in heights:
            notes[i].append("building not found in workbook")
        elev, n = level_elevation(level, heights.get(sid, []), ground_separate.get(sid, False))
        if n:
            notes[i].append(n)

        axis = sign = None
        events = set(exact_ev.get((sid, loc, ch), set()))
        cands = exact_or.get((sid, loc, ch), set())
        if len(cands) == 1:
            axis, sign = next(iter(cands))
        elif len(cands) > 1:
            notes[i].append("orientation differs between events for this channel")
        else:
            lc = loc_or.get((sid, loc), set())
            if len(lc) == 1:
                axis, sign = next(iter(lc))
                notes[i].append("orientation matched by location only; start_utc unknown")
            elif len(lc) > 1:
                notes[i].append(f"ambiguous: {len(lc)} orientations at this location")
            else:
                notes[i].append("no matching record in sensors.csv")

        info[i] = dict(ignored=False, sid=sid, ch=ch, loc=loc, wing=wing.lower(),
                       pos=norm_loc(pos), elev=elev, axis=axis, sign=sign, events=events)

    active = {i: d for i, d in info.items() if not d["ignored"]}

    # ---- Duplicates: same location + direction AND same event
    dup = defaultdict(list)
    for i, d in active.items():
        if d["axis"]:
            dup[(d["sid"], d["loc"], d["axis"], d["sign"])].append(i)
    for idxs in dup.values():
        for a_k, a in enumerate(idxs):
            for b in idxs[a_k + 1:]:
                shared = active[a]["events"] & active[b]["events"]
                if shared:
                    ev = sorted(shared)[0]
                    notes[a].append(f"possible duplicate of ch {active[b]['ch']} (same event {ev})")
                    notes[b].append(f"possible duplicate of ch {active[a]['ch']} (same event {ev})")

    # ---- Stacks: same building/wing/position/axis, >=2 elevations in the SAME event
    groups = defaultdict(list)
    for i, d in active.items():
        if d["axis"] and d["axis"] != "V" and d["elev"] is not None and d["pos"]:
            groups[(d["sid"], d["wing"], d["pos"], d["axis"])].append(i)

    stack_of = {}
    for (sid, wing, pos, axis), idxs in groups.items():
        label = f"{sid}|{wing or 'main'}|{pos}|{axis}".replace(" ", "_")
        for ev in set().union(*(active[i]["events"] for i in idxs)):
            members = [i for i in idxs if ev in active[i]["events"]]
            if len({active[i]["elev"] for i in members}) >= 2:
                for i in members:
                    stack_of[i] = label

    # ---- Write values
    def put(i, col, val):
        if val is not None and (OVERWRITE_EXISTING or is_blank(smap.at[i, col])):
            smap.at[i, col] = val

    for i, d in info.items():
        put(i, C["verified"], "N")
        if not d["ignored"]:
            put(i, C["elevation"], f"{d['elev']:g}" if d["elev"] is not None else None)
            put(i, C["axis"], d["axis"])
            put(i, C["sign"], str(d["sign"]) if d["sign"] is not None else None)
            if i in stack_of:
                put(i, C["stack"], stack_of[i])
                put(i, C["use_for"], "candidate")
            elif d["axis"] and d["axis"] != "V":
                notes[i].append("no matching sensor at another level in the same event")
            if d["elev"] == 0.0:
                put(i, C["ground"], "candidate")
            if ADD_EVENTS_COLUMN:
                smap.at[i, "events_start_utc"] = "; ".join(sorted(d["events"]))
        if ADD_NOTES_COLUMN:
            smap.at[i, "review_notes"] = "; ".join(notes[i])

    if DROP_BELOW_GRADE_ROWS:
        smap = smap.drop(index=ignored)

    smap.to_csv(OUTPUT, index=False, encoding="utf-8-sig")

    n = len(active)
    print(f"Wrote {OUTPUT}")
    print(f"  ignored (basement/below L1): {len(ignored)}")
    print(f"  elevation filled : {sum(d['elev'] is not None for d in active.values())}/{n}")
    print(f"  axis/sign filled : {sum(d['axis'] is not None for d in active.values())}/{n}")
    print(f"  in a stack       : {len(stack_of)}/{n}")
    print(f"  rows with notes  : {sum(bool(notes[i]) for i in active)}/{n}")


if __name__ == "__main__":
    main()
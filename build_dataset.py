"""
TASK: Converts the raw Guan et al archive into processed data

Raw data location:
    data/raw/Guan/

Required source files:
    AllBuildingID.csv
    BuildingDesigns/Building_<ID>/Geometry.csv
    BuildingDesigns/Building_<ID>/Loads.csv
    BuildingDesigns/Building_<ID>/ModalPeriods.csv
    GroundMotions/MirandaGroundMotions/GroundMotionInfo/
    GroundMotions/MirandaGroundMotions/Histories/
    StructuralResponses/EDPsUnder240GMs/PeakStoryDrift/

Output files:
    data/processed/Guan/{train,dev,test}.pkl
    data/processed/Guan/motions/Guan-GM1.npy ...
    data/processed/Guan/buildings.csv
    data/processed/Guan/records.csv
    data/processed/Guan/{normalization,manifest}.json

The default template feature encoding pads story heights to 30 stories and
one-hot encodes material/LFRS.

Only the 621 x 240 Miranda-motion response dataset is used. The separate
site-specific subset is intentionally excluded until its suite mapping and
incomplete response files can be audited.
"""


import argparse
import csv
import json
import pickle
import random
import re
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly


PROJECT_ROOT = Path(__file__).resolve().parent
SOURCE = "Guan"

# Exclude specific building vs GM combinations from model training (raw data still preserved for future investigation)
EXCLUDED_CASES = {
    ("Guan-885", "Guan-GM71"): "Extreme first-story drift; possible collapse response" # Guan-885 under GM71 reaches 37.70% IDR, exceeding the 10% collapse threshold used in Guan's nonlinear analysis
}

# Eleven exported building columns; keep their order exactly as in the Excel template.
# CSV template fields are separate from the 39 model input features below.
TEMPLATE_COLUMNS = (
    "Identifier",
    "Material",
    "Story Heights - ft",
    "Bay Size (x) - ft",
    "Bay Size (y) - ft",
    "Number of Bays (x)",
    "Number of Bays (y)",
    "Type of LFRS",
    "Floor DL - psf",
    "Roof DL - psf",
    "Fundamental Period - s",
)
MATERIAL_OPTIONS = ("Steel", "Concrete", "Timber")
LFRS_OPTIONS = ("MRF", "Shear Wall", "Braced Frames")


def feature_names(max_stories):
    """
    - Define the structural feature vector used as the model's building params input
    - Features: 
        - Material type
        - Number of stories
        - Individual story heights
        - Bay dimensions in x and y directions
        - Lateral force-resisting system type (LFRS)
    
    - Guan contains buildings ranging from 1 to 19 stories. Say 30 to accommodate taller buildings from future datasets while maintaining a consistent structural input dimension
    - For max_stories = 30, the vector contains 39 features:
    3 material indicators + 1 story count + 30 story heights + 2 bay sizes + 3 LFRS indicators = 39
    
    Material and LFRS are one-hot encoded to support future datasets containing concrete/timber and shear walls/braced frames
    """
    return (
        tuple(f"material_{name.lower()}" for name in MATERIAL_OPTIONS)
        + ("n_stories",)
        + tuple(f"story_height_{i:02d}_ft" for i in range(1, max_stories + 1))
        + ("bay_size_x_ft", "bay_size_y_ft")
        + tuple(f"lfrs_{name.lower().replace(' ', '_')}" for name in LFRS_OPTIONS)
    )


def resolve_path(value):
    path = Path(value).expanduser()
    return path if path.is_absolute() else PROJECT_ROOT / path


def locate_raw_data(raw_folder):
    for candidate in (raw_folder, raw_folder / "data"):
        if (candidate / "AllBuildingID.csv").is_file():
            return candidate
    raise FileNotFoundError(
        f"Could not find AllBuildingID.csv below {raw_folder}. "
        "Expected data/raw/Guan/data/AllBuildingID.csv or "
        "data/raw/Guan/AllBuildingID.csv."
    )


def read_numbers_txt(path, cast=float):
    return [cast(line.strip()) for line in path.read_text(encoding="utf-8-sig").splitlines()
            if line.strip()]


def read_strings_txt(path):
    return [line.strip() for line in path.read_text(encoding="utf-8-sig").splitlines()
            if line.strip()]


def read_single_csv_row(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        result = next(reader, None)
    if result is None:
        raise ValueError(f"Missing header or data row: {path}")
    return result


def read_buildings(data_root, max_buildings=None, max_stories=30):
    """
    - Extract building geometry and structural properties from Guan's design files
    - Each building receives a source-specific ID (e.g., Guan-0 for building 0) to prevent
    identifier conflicts when combining Guan with other datasets such as GMC.
    
    - Story heights are reconstructed from Geometry.csv.
    - Bay counts use Guan's X and Z axes (Z is written as Y in our template).
    - Typical floor and roof dead loads come directly from Loads.csv [psf].
    - The first (longest) modal period from ModalPeriods.csv is T1 [seconds].
    - This change expands buildings.csv only; the existing 39 model features
      and saved-model compatibility are preserved until explicitly updated.
    """
    with (data_root / "AllBuildingID.csv").open(newline="", encoding="utf-8-sig") as f:
        ids = [int(float(row[0])) for row in list(csv.reader(f))[1:] if row]
    if len(ids) != len(set(ids)):
        raise ValueError("Repeated building IDs in AllBuildingID.csv")
    if max_buildings is not None:
        ids = ids[:max_buildings]

    buildings = []
    for numeric_id in ids:
        base = data_root / "BuildingDesigns" / f"Building_{numeric_id}"
        geom = read_single_csv_row(base / "Geometry.csv")

        n_stories = int(float(geom["number of story"]))
        if n_stories < 1:
            raise ValueError(f"Invalid number of stories: {base}")
        h_first = float(geom["first story height"])
        h_typical = float(geom["typical story height"])
        if h_typical <= 0:
            raise ValueError(f"Invalid story height: {base}")
        story_heights = [h_first] + [h_typical] * (n_stories - 1)
        if n_stories > max_stories:
            raise ValueError(
                f"{SOURCE}-{numeric_id} has {n_stories} stories; "
                f"increase --max-stories above {max_stories}"
            )

        bay_x = float(geom["X bay width"])
        bay_y = float(geom["Z bay width"])  # Guan's Z direction = template Y.
        n_bays_x = int(float(geom["number of X bay"]))
        n_bays_y = int(float(geom["number of Z bay"]))
        if min(bay_x, bay_y, n_bays_x, n_bays_y) <= 0:
            raise ValueError(f"Invalid bay geometry in {base / 'Geometry.csv'}")

        # Loads.csv has one row per story, ordered bottom-to-top.
        # The last row is the roof; prior rows describe typical floors.
        with (base / "Loads.csv").open(newline="", encoding="utf-8-sig") as f:
            load_rows = list(csv.DictReader(f))
        if len(load_rows) != n_stories:
            raise ValueError(
                f"Expected {n_stories} rows in {base / 'Loads.csv'}, "
                f"got {len(load_rows)}"
            )
        dead_loads = [float(row["floor dead load"]) for row in load_rows]
        if not np.all(np.isfinite(dead_loads)) or min(dead_loads) < 0:
            raise ValueError(f"Invalid dead load in {base / 'Loads.csv'}")
        if n_stories > 1 and not np.allclose(dead_loads[:-1], dead_loads[0]):
            raise ValueError(
                f"Nonuniform nonroof floor dead loads in {base / 'Loads.csv'}; "
                "a single typical-floor value is insufficient"
            )
        # For a one-story building, the only story is the roof level.
        # We repeat its documented load in Floor DL as a representative
        # value; there is no separate nonroof floor in that case.
        floor_dl = dead_loads[0]
        roof_dl = dead_loads[-1]

        # ModalPeriods.csv contains natural periods in seconds, ordered by mode.
        # The first value is the fundamental (longest) period, T1.
        modal_path = base / "ModalPeriods.csv"
        with modal_path.open(newline="", encoding="utf-8-sig") as f:
            modal_rows = list(csv.DictReader(f))
        if not modal_rows or "period" not in modal_rows[0]:
            raise ValueError(f"Missing period data in {modal_path}")
        modal_periods = [float(row["period"]) for row in modal_rows]
        if not np.all(np.isfinite(modal_periods)) or min(modal_periods) <= 0:
            raise ValueError(f"Invalid modal periods in {modal_path}")
        if not np.isclose(modal_periods[0], max(modal_periods)):
            raise ValueError(f"Expected the fundamental period first in {modal_path}")
        fundamental_period_s = modal_periods[0]

        properties = {
            "source_id": SOURCE,
            "building_id": f"{SOURCE}-{numeric_id}",  # e.g. Guan-0
            "original_building_id": numeric_id,
            "n_stories": n_stories,
        }
        properties["template_row"] = {
            "Identifier": properties["building_id"],
            "Material": "Steel",  # Guan contains steel SMRFs, not concrete.
            "Story Heights - ft": json.dumps(story_heights),
            "Bay Size (x) - ft": bay_x,
            "Bay Size (y) - ft": bay_y,
            "Number of Bays (x)": n_bays_x,
            "Number of Bays (y)": n_bays_y,
            "Type of LFRS": "MRF",
            "Floor DL - psf": floor_dl,
            "Roof DL - psf": roof_dl,
            "Fundamental Period - s": fundamental_period_s,
        }
        padded_heights = story_heights + [0.0] * (max_stories - n_stories)
        """
        - Pad story height vectors with 0s so all buildings have the same number of structural features, regardless of their actual story count
        - The n_stories feature distinguishes actual stories from padded entries
        - All Guan cases are Steel/MRF, but the encoding extends to future sources.
        """
        values = (
            [float(option == "Steel") for option in MATERIAL_OPTIONS]
            + [n_stories]
            + padded_heights
            + [bay_x, bay_y]
            + [float(option == "MRF") for option in LFRS_OPTIONS]
        )
        physical = np.asarray(values, dtype=np.float64)
        if not np.all(np.isfinite(physical)) or np.any(physical < 0):
            raise ValueError(f"Invalid structural features in {base}")
        properties["struct_raw"] = physical
        buildings.append(properties)
    return buildings


def resample_acceleration(accel, original_dt, target_dt):
    """
    - GM records may have different sampling intervals
    - Resample all acceleration histories to a common time step so the LSTM receives sequences with consistent physical time resolution
    - Polyphase resampling includes anti-aliasing filtering to reduce distortion when the sampling frequency is decreased
    """
    ratio = Fraction(str(original_dt)) / Fraction(str(target_dt))
    if max(ratio.numerator, ratio.denominator) > 10000:
        raise ValueError(f"Unreasonable resampling ratio: {original_dt} -> {target_dt}")
    if ratio == 1:
        return accel.astype(np.float32)
    return resample_poly(accel, up=ratio.numerator, down=ratio.denominator).astype(np.float32)


def read_and_cache_motions(data_root, output_root, target_dt, max_records=None):
    """
    - Read the GM metadata and corresponding acceleration histories
    - Verify the number of acceleration points and original time step for each record before resampling
    - Save processed motions as individual .npy files to avoid repeatedly reading and resampling the raw files during model training
    - Assign source-specific identifiers (Guan-GM1, Guan-GM2, etc.) so records remain distinguishable when additional datasets are introduced.
    """
    motion_base = data_root / "GroundMotions" / "MirandaGroundMotions"
    metadata = motion_base / "GroundMotionInfo"
    names = read_strings_txt(metadata / "GMFileNames.txt")
    counts = read_numbers_txt(metadata / "GMNumPoints.txt", int)
    time_steps = read_numbers_txt(metadata / "GMtimeSteps.txt", float)
    if not (len(names) == len(counts) == len(time_steps)):
        raise ValueError("Miranda metadata has mismatched list lengths")
    if max_records is not None:
        names, counts, time_steps = (
            names[:max_records], counts[:max_records], time_steps[:max_records]
        )

    motion_dir = output_root / "motions"
    motion_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for index, (name, count, dt) in enumerate(zip(names, counts, time_steps), start=1):
        raw_path = motion_base / "Histories" / name
        accel = np.loadtxt(raw_path, dtype=np.float64).reshape(-1)
        if len(accel) != count:
            raise ValueError(f"GM{index}: expected {count} points, found {len(accel)}")
        if not np.all(np.isfinite(accel)) or dt <= 0:
            raise ValueError(f"GM{index}: invalid acceleration or time step")
        processed = resample_acceleration(accel, dt, target_dt)
        record_id = f"{SOURCE}-GM{index}"
        cached_file = motion_dir / f"{record_id}.npy"
        np.save(cached_file, processed, allow_pickle=False)
        try:
            motion_path = cached_file.relative_to(PROJECT_ROOT).as_posix()
        except ValueError:
            motion_path = str(cached_file.resolve())
        records.append({
            "source_id": SOURCE,
            "record_index": index,
            "record_id": record_id,
            "source_filename": name,
            "motion_path": motion_path,
            "original_dt_s": float(dt),
            "processed_dt_s": float(target_dt),
            "n_original": int(len(accel)),
            "n_processed": int(len(processed)),
            "pga_original_g": float(np.max(np.abs(accel))),
        })
    return records


def max_idr_by_motion(path, n_stories, expected_indices):
    """
    - Extract the target maximum interstory drift ratio (IDR) for each pair of building and its GM
    - The response CSV contains peak story drift values for each story under each GM
    - Take the max abs value across stories to obtain one governing IDR for each GM
    - Each resulting IDR becomes the ground truth label y used to train and evaluate the model's predicted IDR (yhat)
    """
    with path.open(newline="", encoding="utf-8-sig") as f:
        labels = next(csv.reader(f))
    gm_indices = []
    for label in labels:
        match = re.fullmatch(r"GM(\d+)", label.strip(), flags=re.IGNORECASE)
        if not match:
            raise ValueError(f"Unexpected response column '{label}' in {path}")
        gm_indices.append(int(match.group(1)))
    if len(gm_indices) != len(set(gm_indices)) or not expected_indices.issubset(gm_indices):
        raise ValueError(f"Response headers are incomplete or repeated: {path}")

    matrix = np.loadtxt(path, delimiter=",", skiprows=1, ndmin=2)
    if matrix.shape != (n_stories, len(gm_indices)):
        raise ValueError(
            f"Shape mismatch: {path} has {matrix.shape}, expected "
            f"({n_stories}, {len(gm_indices)})"
        )
    if not np.all(np.isfinite(matrix)):
        raise ValueError(f"Missing or nonfinite drift value in {path}")
    values = np.max(np.abs(matrix), axis=0)
    return dict(zip(gm_indices, values.astype(float)))


def split_records(records, seed):
    """
    - Split the dataset by GM record rather than by individual building vs GM pairs (aka a GM appears in exactly one of train/dev/test)
    - All responses associated with a given GM must belong to the same split to prevent that motion from appearing in both training and evaluation datasets
    - Use a reproducible 60/20/20 train/dev/test split with a fixed seed
    - Buildings may appear in all 3 splits because the objective is to evaluate generalization to previously unseen GMs
    """
    ordered = list(records)
    random.Random(seed).shuffle(ordered)
    n = len(ordered)
    a, b = int(0.6 * n), int(0.8 * n)
    if min(a, b - a, n - b) == 0:
        raise ValueError("Need at least five records to produce nonempty train/dev/test splits")
    return {
        "train": ordered[:a],
        "dev": ordered[a:b],
        "test": ordered[b:],
    }


def write_csv(path, rows, columns):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def build(args):
    raw_root = locate_raw_data(resolve_path(args.raw_dir))
    output_root = resolve_path(args.output_dir)
    output_root.mkdir(parents=True, exist_ok=True)

    names = feature_names(args.max_stories)
    buildings = read_buildings(raw_root, args.max_buildings, args.max_stories)
    records = read_and_cache_motions(
        raw_root, output_root, args.target_dt, args.max_records
    )
    record_splits = split_records(records, args.seed)
    split_by_record_id = {
        rec["record_id"]: split
        for split, split_records_list in record_splits.items()
        for rec in split_records_list
    }


    """
    TRAINING
    - Standardize continuous structural features using the training population's mean and standard deviation.
    - Because the dataset is split by GM record, every building appears in training. Therefore, norm statistics are currently calc'ed using all Guan buildings.
    - If future experiments hold out entire buildings, the norm statistics must be recalc'ed using training buildings only
    """
    train_building_ids = {b["building_id"] for b in buildings}
    train_features = np.stack(
        [b["struct_raw"] for b in buildings if b["building_id"] in train_building_ids]
    )
    mean = train_features.mean(axis=0)
    std = train_features.std(axis=0)

    """
    - Preserve one-hot categorical features as binary indicators (0 or 1)
    - Note: Guan contains only steel MRFs, so material and LFRS do not vary within this dataset and can't independently explain differences in IDR until other struc systems are added
    """
    numeric_start = len(MATERIAL_OPTIONS)
    numeric_end = numeric_start + 1 + args.max_stories + 2
    # Identify constant numerical features
    constant_features = [
        names[i]
        for i in range(numeric_start, numeric_end)
        if std[i] < 1e-12
    ]
    # Prevent division by zero when standardizing constant features
    std[std < 1e-12] = 1.0
    # Preserve categorical indicators as 0/1 instead of standardizing
    mean[:numeric_start] = 0.0
    std[:numeric_start] = 1.0
    mean[numeric_end:] = 0.0
    std[numeric_end:] = 1.0


    """
    - Construct 1 supervised learning sample for each building vs GM combo
    - Each sample contains:
      1. Building identifier
      2. GM record identifier
      3. Path to the processed acceleration history
      4. Normalized structural feature vector
      5. Ground truth maximum IDR
    - Inputs (X): GM acceleration history and structural parameters
    - Ground truth target output (y): Maximum IDR from Guan's structural responses
    - Model prediction output (yhat): Maximum IDR predicted by the trained LSTM
    """
    samples = {key: [] for key in ("train", "dev", "test")}
    excluded_cases = []
    wanted_indices = {r["record_index"] for r in records}
    for num, building in enumerate(buildings, start=1):
        numeric_id = building["original_building_id"]
        drift_path = (
            raw_root / "StructuralResponses" / "EDPsUnder240GMs" /
            "PeakStoryDrift" / f"Building_{numeric_id}_PSDR.csv"
        )
        peak_drift = max_idr_by_motion(
            drift_path, building["n_stories"], wanted_indices
        )
        struct = ((building["struct_raw"] - mean) / std).astype(np.float32) # Apply previously calc'ed norm statistics to the building's structural feature vector before storing it as model input
        for record in records:
            record_id = record["record_id"]
            # Skip explicitly excluded building vs GM combos. All other records for this building remain in the dataset
            case_id = (building["building_id"], record_id)
            if case_id in EXCLUDED_CASES:
                excluded_cases.append({
                    "building_id": building["building_id"],
                    "record_id": record_id,
                    "reason": EXCLUDED_CASES[case_id]
                })
                continue
            drift = float(peak_drift[record["record_index"]])
            if drift < 0:
                raise ValueError(f"Negative max IDR for {building['building_id']}, {record_id}")
            samples[split_by_record_id[record_id]].append({
                "source_id": SOURCE,
                "building_id": building["building_id"],
                "record_id": record_id,
                "motion_path": record["motion_path"],
                "struct": struct.copy(),
                "drift": drift,  # IDR ratio; e.g., 0.02 = 2%
            })
        if num % 100 == 0 or num == len(buildings):
            print(f"Read peak IDR for {num}/{len(buildings)} buildings")

    """
    - Save training, development, and testing samples as separate pickle files
    - Each file contains sample metadata, structural feature vectors, target IDRs, and references to the processed GM histories
    - These files are loaded by model/data_loader.py during training and eval
    """
    for split, cases in samples.items():
        with (output_root / f"{split}.pkl").open("wb") as f:
            pickle.dump(cases, f, protocol=pickle.HIGHEST_PROTOCOL)

    """
    - Export building metadata and GM info as CSV files for inspection, quality control, and comparison across data sources
    - buildings.csv follows the 11-column building template exactly.
    - The model still uses the original 39 structural features until an
      explicit input-feature expansion experiment is requested.
    - records.csv stores GM identifiers, time steps, durations, and PGA values
    """
    write_csv(
        output_root / "buildings.csv", [building["template_row"] for building in buildings],
        TEMPLATE_COLUMNS,
    )
    write_csv(
        output_root / "records.csv", records,
        ["source_id", "record_index", "record_id", "source_filename", "motion_path",
         "original_dt_s", "processed_dt_s", "n_original", "n_processed", "pga_original_g"],
    )

    """
    - Save norma statistics and feature names so future inference uses the same structural feature definitions and scaling as training
    """
    normalizer = {
        "max_stories": args.max_stories,
        "feature_names": list(names), "mean": mean.tolist(),
        "std": std.tolist(), "constant_features": constant_features,
        "one_hot_categories": {
            "Material": list(MATERIAL_OPTIONS), "Type of LFRS": list(LFRS_OPTIONS)
        },
        "normalization_population": "training buildings only",
    }
    (output_root / "normalization.json").write_text(
        json.dumps(normalizer, indent=2), encoding="utf-8"
    )
    """
    - Create a dataset manifest documenting the source, dataset dimensions, preprocessing settings, target definition, and train/dev/test splits
    - This info supports reproducibility and helps identify inconsistencies when incorporating add'l datasets
    """
    manifest = {
        "source_id": SOURCE,
        "raw_folder": str(raw_root),
        "n_excluded_cases": len(excluded_cases),
        "excluded_cases": excluded_cases,
        "n_buildings": len(buildings),
        "n_records": len(records),
        "n_samples": sum(len(cases) for cases in samples.values()),
        "num_struct_features": len(names),
        "building_template_columns": list(TEMPLATE_COLUMNS),
        "target": "max absolute peak interstory drift ratio across stories (unitless)",
        "ground_motion_units": "g (confirm against Guan source documentation)",
        "time_step_s": args.target_dt,
        "split_seed": args.seed,
        "split_unit": "Miranda ground-motion record (held out across all buildings)",
        "splits": {
            key: {"records": len(record_splits[key]), "cases": len(samples[key])}
            for key in samples
        },
        "note": "Site-specific Guan response subset is intentionally not included.",
    }
    (output_root / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    """
    - Default settings process the complete Guan dataset
    - Optional limits allow smaller test runs to verify functionality before processing all buildings and records:
        e.g., (in terminal) python build_dataset.py --max-buildings 10 --max-records 20
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", default="data/raw/Guan")
    parser.add_argument("--output-dir", default="data/processed/Guan")
    parser.add_argument("--target-dt", type=float, default=0.02,
                        help="Common acceleration sampling interval in seconds")
    parser.add_argument("--seed", type=int, default=230)
    parser.add_argument("--max-stories", type=int, default=30,
                        help="Fixed length for the template story-height vector")
    parser.add_argument("--max-buildings", type=int, default=None,
                        help="Optional small test run")
    parser.add_argument("--max-records", type=int, default=None,
                        help="Optional small test run")
    args = parser.parse_args()
    if args.target_dt <= 0:
        parser.error("--target-dt must be positive")
    if args.max_buildings is not None and args.max_buildings < 1:
        parser.error("--max-buildings must be at least 1")
    if args.max_records is not None and args.max_records < 5:
        parser.error("--max-records must be at least 5")
    if args.max_stories < 1:
        parser.error("--max-stories must be at least 1")
    build(args)

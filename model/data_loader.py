"""
TASK: Load processed GM and structural response data and convert them into TensorFlow datasets for LSTM training

Inputs:
    Processed train/dev/test pickle files
    GM acceleration histories (.npy)
    Normalized structural feature vectors
    Ground truth max IDRs

Outputs:
    Batched tf.data.Dataset objects containing:
        1. GM acceleration sequences
        2. Building structural parameters
        3. Ground truth max IDRs
    Per-sample PGA arrays for the PGA baseline (collect_pgas, group_by_building)

Supports:
    - Guan processed dataset
    - Future datasets using the same sample format
    - Dummy data for testing the training pipeline
    - Variable length acceleration histories
"""

import os
import re
import pickle
from functools import lru_cache
from pathlib import Path
import numpy as np
import tensorflow as tf


# Identify the project root independently of the terminal's current directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Use -999 as sentinel value to pad shorter GM histories instead of 0 since it's distinguishable from actual zero acceleration
# The Masking layer in net.py ignores timesteps containing this value
PAD_VALUE = -999.0


def make_dummy_samples(n_buildings, n_records, num_struct, seed):
    """
    - Generate artificial building vs GM samples to test the training pipeline without requiring the actual seismic dataset
    - Dummy data is not physically meaningful and should not be used to evaluate the model's performance
    """
    # Initialize a reproducible random number generator
    rng = np.random.default_rng(seed)
    samples = []
    for b in range(n_buildings):
        # Generate artificial building params
        struct = rng.normal(size=num_struct)
        for r in range(n_records):
            # Generate a variable length acceleration history
            T = rng.integers(300, 600)
            t = np.linspace(0, 10, T)
            # Create a synthetic damped sinusoidal ground motion with noise
            amp = rng.uniform(0.1, 1.0)
            motion = (
                amp * np.sin(2 * np.pi * rng.uniform(0.5, 3) * t)
                * np.exp(-0.3 * t)
                + 0.05 * rng.normal(size=T)
            )
            # Generate an artificial response correlated with motion amplitude as a synthetic target, not an IDR calc
            drift = amp * (1 + 0.2 * struct[0]) * 2.0
            samples.append(
                dict(
                    motion=motion,
                    struct=struct,
                    drift=drift,
                    building_id=b,
                    record_id=r
                )
            )
    return samples


def _resolve_motion_path(motion_path, data_dir):
    """
    Support:
      - Absolute paths
      - Project-root-relative paths used by Guan
      - Dataset-relative paths used by the CESMD exporter

    Return an absolute path so loading is independent of the terminal's
    current directory.
    """
    path = Path(motion_path).expanduser()

    if path.is_absolute():
        candidates = [path]
    else:
        candidates = [
            PROJECT_ROOT / path,
            data_dir / path,
        ]

    existing = list(dict.fromkeys(
        candidate.resolve()
        for candidate in candidates
        if candidate.is_file()
    ))

    if not existing:
        searched = "\n".join(str(candidate) for candidate in candidates)
        raise FileNotFoundError(
            f"Motion file not found: {motion_path}\n"
            f"Searched:\n{searched}"
        )

    if len(existing) > 1:
        raise ValueError(
            f"Ambiguous relative motion path: {motion_path}\n"
            f"Matches: {existing}\n"
            "Store an absolute path or a unique project-relative path."
        )

    return str(existing[0])


def load_samples(split, params, struct_encoder=None):
    """
    Load and combine the same split from all configured sources.

    Examples:
        Guan train + SMC train
        Guan dev   + SMC dev

    Existing split assignments are preserved.
    """
    if split not in {"train", "dev", "test"}:
        raise ValueError(f"Unknown split: {split}")

    # Preserve the existing dummy-data behavior.
    if params.use_dummy_data:
        seed = {"train": 0, "dev": 1, "test": 2}[split]
        n_buildings = 10 if split == "train" else 3

        return make_dummy_samples(
            n_buildings,
            40,
            params.num_struct_features,
            seed,
        )

    # Backward compatibility with the original single-source config.
    sources = getattr(params, "data_sources", None)

    if sources is None:
        sources = [{
            "name": "Guan",
            "data_dir": getattr(
                params, "data_dir", "data/processed/Guan"
            ),
        }]

    if not isinstance(sources, list) or not sources:
        raise ValueError("data_sources must be a nonempty list")

    names = [source["name"] for source in sources]
    if len(set(names)) != len(names):
        raise ValueError("Each configured data source needs a unique name")

    combined = []

    for source in sources:
        source_name = source["name"]
        data_dir = Path(source["data_dir"]).expanduser()

        if not data_dir.is_absolute():
            data_dir = PROJECT_ROOT / data_dir

        data_dir = data_dir.resolve()
        split_path = data_dir / f"{split}.pkl"

        if not split_path.is_file():
            raise FileNotFoundError(
                f"{source_name}: missing {split} split:\n{split_path}"
            )

        # Load pickle files only from trusted local dataset builders.
        with split_path.open("rb") as stream:
            samples = pickle.load(stream)

        if not isinstance(samples, list):
            raise TypeError(
                f"{split_path} must contain a list of sample dictionaries"
            )

        for index, original in enumerate(samples):
            if not isinstance(original, dict):
                raise TypeError(
                    f"{source_name}/{split}, sample {index}: "
                    "expected a dictionary"
                )

            sample = dict(original)

            # A separate label avoids replacing existing source metadata
            # such as source_id='CESMD'.
            sample["dataset_source"] = source_name

            if "motion_path" in sample:
                sample["motion_path"] = _resolve_motion_path(
                    sample["motion_path"], data_dir
                )

            # The earlier CESMD exporter produced this raw dictionary.
            # It cannot be passed to the current numeric-feature model.
            if isinstance(sample.get("struct"), dict):
                if struct_encoder is None:
                    raise ValueError(
                        f"{source_name}/{split}, sample {index}: "
                        "'struct' is a raw dictionary and no encoder "
                        "was provided."
                    )

                sample["struct"] = struct_encoder(
                    sample["struct"],
                    sample,
                )

            combined.append(sample)

        print(
            f"Loaded {len(samples):,} {split} samples "
            f"from {source_name}: {split_path}"
        )

    if not combined:
        raise ValueError(f"No samples loaded for split '{split}'")

    print(f"Combined {split}: {len(combined):,} samples")
    return combined


@lru_cache(maxsize=256)
def load_motion(motion_path):
    """
    - Load a processed GM acceleration history from an .npy file
    - Cache recently accessed records in memory because the same GMs are reused across many buildings in the Guan dataset
    """
    return np.load(motion_path, allow_pickle=False)


def get_motion(s):
    """
    - Return the 1D acceleration history for one sample as float32
    - Shared by the training generator and the PGA baseline so both read GMs identically
    """
    # Support synthetic samples containing acceleration arrays directly
    if "motion" in s:
        return np.asarray(s["motion"], dtype=np.float32)
    # Load actual GM histories from processed .npy files
    if "motion_path" in s:
        motion_path = Path(s["motion_path"])
        # Resolve relative paths from the project root
        if not motion_path.is_absolute():
            motion_path = PROJECT_ROOT / motion_path
        return np.asarray(load_motion(str(motion_path)), dtype=np.float32)
    raise KeyError("Sample must contain either 'motion' or 'motion_path'.")


import csv

# Folder containing Building_<id>_PFA.csv files (relative to the project root)
PFA_DIR = Path("data/raw/Guan/StructuralResponses/EDPsUnder240GMs/PeakFloorAcceleration")

# record_id -> GM column name. With offset 1, record_id 0 -> "GM1".
# Set to 0 if your record_ids already start at 1 (record_id 1 -> "GM1").
GM_INDEX_OFFSET = 1


def _trailing_int(x):
    """
    - Extract the trailing number from an ID: "Guan-0" -> 0, "GM12" -> 12, 7 -> 7
    """
    if isinstance(x, (int, np.integer)):
        return int(x)
    match = re.search(r"(\d+)\s*$", str(x))
    if match is None:
        raise ValueError(f"Could not find a number at the end of ID {x!r}")
    return int(match.group(1))


@lru_cache(maxsize=None)
def load_building_pgas(building_num, pfa_dir=str(PFA_DIR)):
    """
    - Read the PGA of every GM for one building from Building_<num>_PFA.csv
    - Header row: GM1 ... GM240; first data row: ground-floor PFA = PGA
    - Returns {"GM1": pga, "GM2": pga, ...}
    """
    pfa_dir = Path(pfa_dir)
    if not pfa_dir.is_absolute():
        pfa_dir = PROJECT_ROOT / pfa_dir
    path = pfa_dir / f"Building_{building_num}_PFA.csv"
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = [h.strip() for h in next(reader)]
        first_row = next(reader)
    return {name: float(v) for name, v in zip(header, first_row) if name}

def compute_pga(motion):
    """
    - Fallback for dummy data: PGA = peak absolute acceleration of the GM history
    - Ignores PAD_VALUE entries
    """
    motion = np.asarray(motion, dtype=np.float64).ravel()
    motion = motion[motion != PAD_VALUE]
    return float(np.max(np.abs(motion))) if motion.size else np.nan


def get_pga(s, params):
    """
    - PGA for one sample: read from the PFA files for real data, computed for dummy data
    """
    if params.use_dummy_data:
        return compute_pga(get_motion(s))

    pgas = load_building_pgas(_trailing_int(s["building_id"]))

    rec = s["record_id"]
    rec_str = str(rec).strip()
    if "GM" in rec_str.upper():
        # Record ID already contains the GM number, e.g. "GM5" or "Guan-GM5" -> "GM5"
        gm_name = f"GM{_trailing_int(rec_str)}"
    else:
        # Plain index, e.g. 4 or "Guan-4" -> "GM5" (with GM_INDEX_OFFSET = 1)
        gm_name = f"GM{_trailing_int(rec_str) + GM_INDEX_OFFSET}"

    if gm_name not in pgas:
        raise KeyError(f"{gm_name} not found for building {s['building_id']}. "
                       f"Check GM_INDEX_OFFSET.")
    return pgas[gm_name]


def collect_pgas(samples, params):
    """
    - Collect the PGA of every sample, in the same order as `samples`
    - Returns a dict of 1D arrays: pga, drift, building_id, record_id
    """
    return {
        "pga": np.array([get_pga(s, params) for s in samples]),
        "drift": np.array([float(s["drift"]) for s in samples]),
        "building_id": np.array([s["building_id"] for s in samples]),
        "record_id": np.array([s["record_id"] for s in samples]),
    }


def group_by_building(info, values=("pga", "drift")):
    """
    - Reshape per-sample arrays into (n_buildings, n_records) matrices
    - Row i = one building, column j = one GM record (same record in the same column for every building)
    - Missing (building, record) pairs are filled with NaN
    - Returns: dict of matrices for each name in `values`, plus building and record ID lists
    """
    buildings = np.unique(info["building_id"])
    records = np.unique(info["record_id"])
    b_idx = {b: i for i, b in enumerate(buildings)}
    r_idx = {r: j for j, r in enumerate(records)}

    out = {v: np.full((len(buildings), len(records)), np.nan) for v in values}
    for n, (b, r) in enumerate(zip(info["building_id"], info["record_id"])):
        for v in values:
            out[v][b_idx[b], r_idx[r]] = info[v][n]
    out["buildings"] = buildings
    out["records"] = records
    return out


def make_dataset(samples, params, shuffle):
    """
    - Convert samples into a batched TensorFlow dataset
    - Model inputs:
        - motion: (batch_size, time_steps, 1)
        - struct: (batch_size, num_struct_features)
    - Model target:
        - drift: (batch_size, 1)
    - GM histories may have diff durations, so shorter histories are padded to the longest sequence within each batch
    """

    def gen():
        """
        - Generate individual training samples from stored metadata and GM acceleration histories
        """
        for s in samples:
            # Convert the acceleration sequence to shape (time_steps, 1)
            from fractions import Fraction
            from scipy.signal import resample_poly

            motion = np.asarray(get_motion(s), dtype=np.float32)

            if motion.ndim == 2 and motion.shape[1] == 1:
                motion = motion[:, 0]

            if (
                motion.ndim != 1
                or len(motion) < 2
                or not np.isfinite(motion).all()
                or np.any(motion == PAD_VALUE)
            ):
                raise ValueError(
                    f"Invalid motion: {s.get('record_id')}"
                )

            target_dt = float(params.target_dt)
            source = s.get("dataset_source")

            if source == "Guan":
                # Must match Guan's processed manifest.
                original_dt = float(params.guan_dt)
            elif source == "SMC":
                original_dt = float(s["dt"])
            else:
                raise ValueError(
                    f"Unsupported dataset source: {source!r}"
                )

            if (
                not np.isfinite(original_dt)
                or original_dt <= 0
                or not np.isfinite(target_dt)
                or target_dt <= 0
            ):
                raise ValueError("Invalid motion timestep")

            if not np.isclose(
                original_dt, target_dt, rtol=0, atol=1e-9
            ):
                ratio = (
                    Fraction(str(original_dt))
                    / Fraction(str(target_dt))
                )

                if max(
                    ratio.numerator, ratio.denominator
                ) > 10000:
                    raise ValueError(
                        f"Unreasonable resampling ratio: "
                        f"{original_dt} -> {target_dt}"
                    )

                motion = resample_poly(
                    motion,
                    up=ratio.numerator,
                    down=ratio.denominator,
                ).astype(np.float32)

            if not np.isfinite(motion).all():
                raise ValueError("Invalid resampled motion")

            motion = motion[:, None]
            # Convert structural parameters and target IDR to float32
            struct = np.asarray(s["struct"], dtype=np.float32)
            drift = np.array([s["drift"]], dtype=np.float32)
            # Return the two model inputs and corresponding target
            yield (
                {
                    "motion": motion,
                    "struct": struct
                },
                drift
            )

    # Define the expected shape and data type of each sample. None allows GM histories to have variable lengths.
    signature = (
        {
            "motion": tf.TensorSpec((None, 1), tf.float32),
            "struct": tf.TensorSpec(
                (params.num_struct_features,),
                tf.float32
            )
        },
        tf.TensorSpec((1,), tf.float32)
    )

    # Create a TensorFlow dataset from the Python sample generator
    ds = tf.data.Dataset.from_generator(
        gen,
        output_signature=signature
    )

    # Randomize training sample order while keeping evaluation order fixed. Limit the shuffle buffer to avoid excessive memory consumption
    if shuffle:
        ds = ds.shuffle(
            buffer_size=min(len(samples), 2048),
            seed=230,
            reshuffle_each_iteration=True
        )

    # Define padding values for variable-length input sequences. Structural feature vectors and IDR targets already have fixed lengths
    pad = (
        {
            "motion": tf.constant(PAD_VALUE, tf.float32),
            "struct": tf.constant(0.0, tf.float32)
        },
        tf.constant(0.0, tf.float32)
    )

    # Combine samples into batches and pad ground-motion histories
    ds = ds.padded_batch(
        params.batch_size,
        padding_values=pad
    )

    # Prepare upcoming batches while the model processes the current batch
    n_batches = (
        len(samples) + params.batch_size - 1
    ) // params.batch_size

    ds = ds.apply(
        tf.data.experimental.assert_cardinality(n_batches)
    )

    return ds.prefetch(tf.data.AUTOTUNE)
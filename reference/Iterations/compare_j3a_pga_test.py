"""
Compare a frozen J3a multi-source checkpoint with a PGA ranking baseline.

Reads test samples only.
Uses saved normalization; does not fit preprocessing or train weights.
Reports Guan and SMC separately.

Requires the previously supplied train_j3a_multisource.py.
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path

import keras
import numpy as np
import pandas as pd

import reference.Iterations.utils as utils
from model.data_loader import load_samples
from train_j3a_multisource import (
    resolve,
    positive,
    nonnegative,
    encode_smc_struct,
    motion_array,
    normalize,
    infer,
    evaluate_sources,
    oscillator_coefficients,
    fast_spectrum,
)
from evaluate_spectral_debug import rank_scores


def save_json(path, values):
    Path(path).write_text(
        json.dumps(values, indent=2, allow_nan=False),
        encoding="utf-8",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model-dir",
        default="experiments/j3a_from_best_train1",
    )
    parser.add_argument(
        "--checkpoint",
        default="best_rank_guan.keras",
        help="Checkpoint filename within model-dir",
    )
    parser.add_argument(
        "--output-dir",
        default=None,
    )
    args = parser.parse_args()

    model_dir = resolve(args.model_dir)
    checkpoint = model_dir / args.checkpoint

    output = (
        resolve(args.output_dir)
        if args.output_dir
        else model_dir / "test_comparison"
    )

    if output.exists():
        raise FileExistsError(
            f"{output} already exists. Use a new --output-dir."
        )

    params = utils.Params(str(model_dir / "params.json"))
    run = json.loads(
        (model_dir / "run_config.json").read_text()
    )

    mean = np.asarray(
        run["normalization_mean"], dtype=np.float64
    )
    std = np.asarray(
        run["normalization_std"], dtype=np.float64
    )
    chunk = int(run["chunk"])
    gm_batch = int(run["gm_batch"])

    if (
        mean.shape != (51,)
        or std.shape != (51,)
        or not np.isfinite(mean).all()
        or not np.isfinite(std).all()
        or np.any(std <= 0)
        or run["target_scale"] != 100
    ):
        raise ValueError("Unexpected saved preprocessing settings")

    folders = {
        source["name"]: resolve(source["data_dir"])
        for source in params.data_sources
    }

    if set(folders) != {"Guan", "SMC"}:
        raise ValueError("Expected sources named Guan and SMC")

    guan_manifest = json.loads(
        (folders["Guan"] / "manifest.json").read_text()
    )
    if not np.isclose(
        float(guan_manifest["time_step_s"]),
        0.02,
        rtol=0,
        atol=1e-9,
    ):
        raise ValueError("Expected processed Guan dt=0.02 s")

    struct_norm = json.loads(
        (folders["Guan"] / "normalization.json").read_text()
    )

    if (
        struct_norm["max_stories"] != 30
        or len(struct_norm["mean"]) != 39
        or struct_norm["one_hot_categories"]["Material"]
        != ["Steel", "Concrete", "Timber"]
        or struct_norm["one_hot_categories"]["Type of LFRS"]
        != ["MRF", "Shear Wall", "Braced Frames"]
    ):
        raise ValueError("Unexpected structural feature definition")

    metadata = {}

    for source, folder in folders.items():
        path = folder / "buildings.csv"

        if path.is_file():
            table = pd.read_csv(path)

            if "Identifier" not in table.columns:
                raise ValueError(
                    f"Missing Identifier column: {path}"
                )
            if table["Identifier"].duplicated().any():
                raise ValueError(
                    f"Duplicate building metadata: {path}"
                )

            metadata[source] = (
                table.set_index("Identifier")
                .to_dict(orient="index")
            )
        elif source == "Guan":
            raise FileNotFoundError(path)
        else:
            metadata[source] = {}

    # Preserve SMC raw dictionaries until explicitly encoded below.
    samples = load_samples(
        "test",
        params,
        struct_encoder=lambda raw, sample: raw,
    )

    motions = {}
    interpolated = {}
    coefficients = {}
    spectra = {}
    raw_rows = []
    rows = []
    seen = set()

    for number, sample in enumerate(samples, start=1):
        source = sample["dataset_source"]
        building = sample["building_id"]
        record = sample["record_id"]
        key = (source, building, record)

        if key in seen:
            raise ValueError(f"Duplicate pair: {key}")
        seen.add(key)

        y = float(sample["drift"])
        if not np.isfinite(y) or y < 0:
            raise ValueError(f"Invalid target: {key}")

        if source == "SMC" and sample.get("target_type") != (
            "max_peak_instrumented_interval_average_drift"
        ):
            raise ValueError("Unexpected SMC target type")

        a = motion_array(sample, source, motions)
        motion_key = (source, record)
        pga = float(np.max(np.abs(a)))

        if pga <= 0:
            raise ValueError(f"Nonpositive PGA: {key}")

        features = np.full(51, np.nan, dtype=np.float64)
        meta = metadata[source].get(building, {})

        if source == "Guan":
            structural = np.asarray(
                sample["struct"], dtype=np.float64
            )
            if (
                structural.shape != (39,)
                or not np.isfinite(structural).all()
            ):
                raise ValueError("Invalid Guan structural vector")

            features[:39] = structural

            for index, field in enumerate(
                [
                    "Number of Bays (x)",
                    "Number of Bays (y)",
                    "Floor DL - psf",
                    "Roof DL - psf",
                ],
                start=47,
            ):
                features[index] = (
                    positive(meta.get(field))
                    if index < 49
                    else nonnegative(meta.get(field))
                )

            if not np.isfinite(features[47:51]).all():
                raise ValueError("Missing Guan expanded features")

            period = positive(
                meta.get("Fundamental Period - s")
            )
            if not np.isfinite(period):
                raise ValueError("Missing Guan T1")

        elif source == "SMC":
            raw = sample["struct"]
            if not isinstance(raw, dict):
                raise ValueError("Expected raw SMC dictionary")

            features[:39] = encode_smc_struct(
                raw, struct_norm
            )

            features[47] = positive(
                raw.get("Number of Bays (x)")
            )
            features[48] = positive(
                raw.get("Number of Bays (y)")
            )
            features[49] = nonnegative(
                raw.get("Floor Dead Load - psf")
            )
            features[50] = nonnegative(
                raw.get("Roof Dead Load - psf")
            )

            period = positive(
                meta.get("Fundamental Period - s")
            )
            if not np.isfinite(period):
                period = positive(
                    raw.get("Fundamental Period - s")
                )
        else:
            raise ValueError(f"Unknown source: {source}")

        features[40] = np.log(pga)

        if np.isfinite(period):
            spectral_key = (source, record, period)

            if spectral_key not in spectra:
                if motion_key not in interpolated:
                    times = (
                        np.arange((len(a) - 1) * 4 + 1)
                        * 0.005
                    )
                    interpolated[motion_key] = np.interp(
                        times,
                        np.arange(len(a)) * 0.02,
                        a,
                    )

                if period not in coefficients:
                    coefficients[period] = (
                        oscillator_coefficients(
                            period, 0.005, damping=0.05
                        )
                    )

                _, psa = fast_spectrum(
                    interpolated[motion_key],
                    coefficients[period],
                )
                if not np.isfinite(psa) or psa <= 0:
                    raise ValueError("Invalid PSa")
                spectra[spectral_key] = psa

            features[39] = np.log(period)
            features[41] = np.log(spectra[spectral_key])

        # Slots 42–46 are excluded by 44_single normalization.
        raw_rows.append(features)
        rows.append({
            "dataset_source": source,
            "building_id": building,
            "record_id": record,
            "period_s": period,
            "actual_idr": y,
            "pga": pga,
        })

        if number % 10000 == 0:
            print(
                f"Prepared {number:,}/{len(samples):,} pairs",
                flush=True,
            )

    frame = pd.DataFrame(rows)
    x, observed = normalize(
        np.asarray(raw_rows), mean, std
    )

    groups = defaultdict(list)
    for index, row in enumerate(frame.itertuples()):
        groups[
            (row.dataset_source, row.record_id)
        ].append(index)

    data = {
        "frame": frame,
        "x": x,
        "observed": observed,
        "y": frame.actual_idr.to_numpy() * 100,
        "groups": {
            key: np.asarray(indices, dtype=int)
            for key, indices in groups.items()
        },
    }

    model = keras.models.load_model(
        checkpoint, compile=False
    )

    prediction = infer(
        model, data, motions, gm_batch, chunk
    )
    model_metrics = evaluate_sources(frame, prediction)

    frame["predicted_idr"] = prediction
    comparison = {}

    output.mkdir(parents=True)

    for source in ("Guan", "SMC"):
        table = frame.loc[
            frame.dataset_source == source
        ].copy()

        # Match evaluate_sources(): exclude SMC singleton buildings.
        ranked = table
        if source == "SMC":
            counts = table.groupby("building_id")[
                "record_id"
            ].transform("size")
            ranked = table.loc[counts >= 2]

        if ranked.empty:
            raise ValueError(
                f"No eligible ranking buildings: {source}"
            )

        pga_scores, pga_buildings = rank_scores(
            ranked, "pga"
        )
        _, model_buildings = rank_scores(
            ranked, "predicted_idr"
        )

        counts = ranked.groupby("building_id").size().to_numpy()

        random_metrics = {
            "governing_acc": float(np.mean(
                [
                    np.sum(group.actual_idr == group.actual_idr.max())
                    / len(group)
                    for _, group in ranked.groupby("building_id")
                ]
            )),
            "top3_acc": None,
        }

        # Probability a uniformly random top-3 subset contains
        # at least one actual governing record; supports actual ties.
        from math import comb

        probabilities = []
        for _, group in ranked.groupby("building_id"):
            n = len(group)
            winners = int(np.sum(
                group.actual_idr == group.actual_idr.max()
            ))
            k = min(3, n)
            misses = (
                comb(n - winners, k)
                if n - winners >= k else 0
            )
            probabilities.append(
                1.0 - misses / comb(n, k)
            )
        random_metrics["top3_acc"] = float(
            np.mean(probabilities)
        )

        comparison[source] = {
            "model": model_metrics[source],
            "pga_baseline": {
                "governing_acc": pga_scores["top1"],
                "top3_acc": pga_scores["top3"],
                **{
                    key: pga_scores[key]
                    for key in (
                        "spearman",
                        "mean_relative_shortfall_percent",
                        "mean_top3_relative_shortfall_percent",
                        "n_ranked_buildings",
                    )
                },
            },
            "random_selection_expectation": random_metrics,
            "candidate_count_min_median_max": [
                int(counts.min()),
                float(np.median(counts)),
                int(counts.max()),
            ],
            "governing_improvement_percentage_points": (
                100 * (
                    model_metrics[source]["governing_acc"]
                    - pga_scores["top1"]
                )
            ),
        }

        paired = model_buildings.merge(
            pga_buildings,
            on="building_id",
            suffixes=("_model", "_pga"),
            validate="one_to_one",
        )
        paired.to_csv(
            output / f"{source.lower()}_per_building.csv",
            index=False,
        )

        table.to_csv(
            output / f"{source.lower()}_predictions.csv",
            index=False,
        )

        print(f"\n===== {source} TEST =====")
        print(json.dumps(comparison[source], indent=2))

    save_json(output / "comparison.json", {
        "checkpoint": str(checkpoint),
        "split": "test",
        "results": comparison,
    })

    print("\nSaved results to:", output)


if __name__ == "__main__":
    main()
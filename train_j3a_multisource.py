"""
Multi-source continuation of J1 44_single using the J3a architecture.

One shared output:
    Guan maximum individual-story IDR
    SMC maximum instrumented-interval average drift

These labels are treated as comparable by explicit modeling choice.

Requires the existing debug scripts and Guan spectral cache.
Reads train/dev only. Does not modify datasets or previous experiments.
"""

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import keras
import numpy as np
import pandas as pd
from scipy.signal import resample_poly

import reference.Iterations.utils as utils
from model.data_loader import load_samples, get_motion, PROJECT_ROOT
from train_expanded_structural_debug import (
    load_data as load_guan,
    I3,
    ADDED,
    MODES,
)
from reference.Iterations.train_multiperiod_full_debug import (
    oscillator_coefficients,
    fast_spectrum,
)
from evaluate_spectral_debug import rank_scores


PAD = -999.0
DT = 0.02

DEFAULT_CHECKPOINT = (
    PROJECT_ROOT
    / "experiments/Guan_debug_39/J1_expanded_structural"
    / "e50_eval5_b128_seed230_all/44_single"
)


def resolve(value):
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path.resolve()


def save_json(path, value):
    Path(path).write_text(
        json.dumps(value, indent=2, allow_nan=False),
        encoding="utf-8",
    )


def normalize(raw, mean, std):
    raw = np.asarray(raw, dtype=np.float64)
    observed = np.isfinite(raw) & (raw != PAD)

    filled = np.where(observed, raw, mean)
    x = ((filled - mean) / std).astype(np.float32)
    x = np.where(observed, x, 0.0).astype(np.float32)

    # Match J1 44_single: exclude the five extra spectral periods.
    x[:, 42:47] = 0.0
    observed[:, 42:47] = False

    if not np.isfinite(x).all():
        raise ValueError("Invalid normalized features")

    return x, observed.astype(np.float32)


def positive(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return np.nan

    return number if np.isfinite(number) and number > 0 else np.nan


def nonnegative(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return np.nan

    return number if np.isfinite(number) and number >= 0 else np.nan


def encode_smc_struct(raw, norm):
    """Return the original 39-feature vector in Guan's structural scale."""
    physical = np.full(39, np.nan, dtype=np.float64)

    def category(field, categories, start):
        value = str(raw.get(field, "")).strip().casefold()
        matches = [
            i for i, option in enumerate(categories)
            if option.casefold() == value
        ]
        if matches:
            physical[start:start + len(categories)] = 0.0
            physical[start + matches[0]] = 1.0

    category(
        "Material",
        norm["one_hot_categories"]["Material"],
        0,
    )
    category(
        "Type of LFRS",
        norm["one_hot_categories"]["Type of LFRS"],
        36,
    )

    physical[34] = positive(raw.get("Bay Size (x) - ft"))
    physical[35] = positive(raw.get("Bay Size (y) - ft"))

    # Story count and the 30 individual-story heights remain unknown.
    # A scalar SMC height does not establish the full story geometry.
    mean = np.asarray(norm["mean"], dtype=np.float64)
    std = np.asarray(norm["std"], dtype=np.float64)

    return (physical - mean) / std


def motion_array(sample, source, cache):
    key = (source, sample["record_id"])

    if key in cache:
        return cache[key]

    a = np.asarray(get_motion(sample), dtype=np.float32)

    if a.ndim == 2 and 1 in a.shape:
        a = a.reshape(-1)

    if (
        a.ndim != 1
        or len(a) < 2
        or not np.isfinite(a).all()
        or np.any(a == PAD)
    ):
        raise ValueError(f"Invalid motion: {key}")

    original_dt = DT if source == "Guan" else float(sample["dt"])

    if not np.isfinite(original_dt) or original_dt <= 0:
        raise ValueError(f"Invalid timestep: {key}")

    if not np.isclose(original_dt, DT, rtol=0, atol=1e-9):
        ratio = Fraction(str(original_dt)) / Fraction(str(DT))

        if max(ratio.numerator, ratio.denominator) > 10000:
            raise ValueError(f"Unreasonable resampling ratio: {key}")

        a = resample_poly(
            a,
            up=ratio.numerator,
            down=ratio.denominator,
        ).astype(np.float32)

    if not np.isfinite(a).all():
        raise ValueError(f"Invalid resampled motion: {key}")

    cache[key] = a
    return a


def load_all(params, spectral_cache, mean, std):
    """Preserve Guan cache features; construct matching SMC features."""
    guan, _ = load_guan(spectral_cache)

    source_dirs = {
        source["name"]: resolve(source["data_dir"])
        for source in params.data_sources
    }

    if set(source_dirs) != {"Guan", "SMC"}:
        raise ValueError("Configure sources named Guan and SMC")

    # The existing debug loader reads this fixed Guan directory.
    expected_guan = (PROJECT_ROOT / "data/processed/Guan").resolve()
    if source_dirs["Guan"] != expected_guan:
        raise ValueError(
            "This adapter expects the original data/processed/Guan"
        )

    guan_manifest = json.loads(
        (source_dirs["Guan"] / "manifest.json").read_text()
    )
    if not np.isclose(
        float(guan_manifest["time_step_s"]), DT,
        rtol=0, atol=1e-9,
    ):
        raise ValueError("Guan timestep must be 0.02 s")

    struct_norm = json.loads(
        (source_dirs["Guan"] / "normalization.json").read_text()
    )

    if (
        struct_norm["max_stories"] != 30
        or len(struct_norm["mean"]) != 39
        or struct_norm["one_hot_categories"]["Material"]
        != ["Steel", "Concrete", "Timber"]
        or struct_norm["one_hot_categories"]["Type of LFRS"]
        != ["MRF", "Shear Wall", "Braced Frames"]
    ):
        raise ValueError("Unexpected Guan structural encoding")

    # Optional documented SMC periods from exported building metadata.
    smc_metadata = {}
    metadata_path = source_dirs["SMC"] / "buildings.csv"

    if metadata_path.is_file():
        metadata = pd.read_csv(metadata_path)
        if "Identifier" in metadata.columns:
            if metadata["Identifier"].duplicated().any():
                raise ValueError("Duplicate SMC building metadata")
            smc_metadata = (
                metadata.set_index("Identifier")
                .to_dict(orient="index")
            )

    motions = {}
    result = {}
    smc_events = {}

    for split in ("train", "dev"):
        # Retain the raw dictionaries for the feature builder below.
        samples = load_samples(
            split,
            params,
            struct_encoder=lambda raw, sample: raw,
        )

        indexed = {}
        for sample in samples:
            source = sample["dataset_source"]
            key = (
                source,
                sample["building_id"],
                sample["record_id"],
            )
            if key in indexed:
                raise ValueError(f"Duplicate sample: {key}")
            indexed[key] = sample

        frame, guan_raw = guan[split]
        frame = frame.copy()
        frame["dataset_source"] = "Guan"

        frames = [frame]
        raw_rows = [guan_raw]

        for row in frame.itertuples():
            sample = indexed[
                ("Guan", row.building_id, row.record_id)
            ]
            motion_array(sample, "Guan", motions)

        smc_rows = []
        smc_features = []
        events = set()
        known_periods = 0

        for sample in samples:
            if sample["dataset_source"] != "SMC":
                continue

            raw = sample["struct"]
            if not isinstance(raw, dict):
                raise ValueError(
                    "Expected original raw SMC structural dictionaries"
                )

            target = float(sample["drift"])
            if not np.isfinite(target) or target < 0:
                raise ValueError("Invalid SMC target")

            if sample.get("target_type") != (
                "max_peak_instrumented_interval_average_drift"
            ):
                raise ValueError("Unexpected SMC target definition")

            events.add(sample["event_id"])

            a = motion_array(sample, "SMC", motions)
            pga = float(np.max(np.abs(a)))

            if pga <= 0:
                raise ValueError("SMC motion has zero PGA")

            features = np.full(51, np.nan, dtype=np.float64)
            features[:39] = encode_smc_struct(raw, struct_norm)
            features[40] = np.log(pga)

            meta = smc_metadata.get(sample["building_id"], {})
            period = positive(meta.get("Fundamental Period - s"))

            if not np.isfinite(period):
                period = positive(raw.get("Fundamental Period - s"))

            if np.isfinite(period):
                known_periods += 1

                times = np.arange((len(a) - 1) * 4 + 1) * 0.005
                interpolated = np.interp(
                    times,
                    np.arange(len(a)) * DT,
                    a,
                )
                coeff = oscillator_coefficients(
                    period, 0.005, damping=0.05
                )
                _, psa = fast_spectrum(interpolated, coeff)

                if not np.isfinite(psa) or psa <= 0:
                    raise ValueError("Invalid SMC PSa")

                features[39] = np.log(period)
                features[41] = np.log(psa)

            features[47] = positive(raw.get("Number of Bays (x)"))
            features[48] = positive(raw.get("Number of Bays (y)"))
            features[49] = nonnegative(
                raw.get("Floor Dead Load - psf")
            )
            features[50] = nonnegative(
                raw.get("Roof Dead Load - psf")
            )

            smc_features.append(features)
            smc_rows.append({
                "dataset_source": "SMC",
                "building_id": sample["building_id"],
                "record_id": sample["record_id"],
                "period_s": period,
                "actual_idr": target,
            })

        if not smc_rows:
            raise ValueError(f"No SMC samples in {split}")

        smc_events[split] = events
        frames.append(pd.DataFrame(smc_rows))
        raw_rows.append(np.asarray(smc_features))

        combined = pd.concat(frames, ignore_index=True)
        raw = np.vstack(raw_rows)
        x, observed = normalize(raw, mean, std)

        groups = defaultdict(list)
        for i, row in enumerate(combined.itertuples()):
            groups[
                (row.dataset_source, row.record_id)
            ].append(i)

        result[split] = {
            "frame": combined,
            "x": x,
            "observed": observed,
            "y": (
                combined.actual_idr.to_numpy(dtype=np.float32)
                * 100.0
            ),
            "groups": {
                key: np.asarray(indices, dtype=int)
                for key, indices in groups.items()
            },
        }

        print(
            f"{split}: {len(frame):,} Guan + "
            f"{len(smc_rows):,} SMC pairs; "
            f"SMC pairs with documented T1: "
            f"{known_periods}/{len(smc_rows)}",
            flush=True,
        )

    if smc_events["train"] & smc_events["dev"]:
        raise ValueError("SMC train/dev earthquake-event overlap")

    return result, motions


def make_model(old, chunk, seed):
    keras.utils.set_random_seed(seed)
    ops = keras.ops

    pairs = keras.Input((None, 51), name="pair_features")
    observed = keras.Input((None, 51), name="pair_observed")
    motion = keras.Input((None, 1), name="motion")

    known = ops.greater(observed, 0.5)
    clean = ops.where(known, pairs, ops.zeros_like(pairs))
    unknown = ops.cast(ops.logical_not(known), pairs.dtype)

    valid = ops.not_equal(motion, PAD)
    blocks = keras.layers.Reshape((-1, chunk))(
        ops.where(valid, motion, 0.0)
    )
    mask = ops.any(
        keras.layers.Reshape((-1, chunk))(valid),
        axis=-1,
    )

    seq = keras.layers.LSTM(
        64,
        return_sequences=True,
        name="gm_lstm",
    )(blocks, mask=mask)

    embedding = ops.max(
        ops.where(
            ops.expand_dims(mask, -1),
            seq,
            -1e9,
        ),
        axis=1,
    )
    embedding = (
        ops.expand_dims(embedding, 1)
        + ops.zeros_like(clean[:, :, :1])
    )

    h = keras.layers.Concatenate(name="fusion")(
        [clean, embedding, unknown]
    )
    h = keras.layers.Dense(
        64, activation="relu", name="head1"
    )(h)
    h = keras.layers.Dense(
        32, activation="relu", name="head2"
    )(h)
    output = keras.layers.Dense(
        1, activation="softplus", name="drift"
    )(h)

    model = keras.Model(
        inputs={
            "pair_features": pairs,
            "pair_observed": observed,
            "motion": motion,
        },
        outputs=output,
    )

    weights = old.get_weights()
    if len(weights) != 6 or weights[0].shape != (51, 64):
        raise ValueError("Unexpected J1 checkpoint architecture")

    model.get_layer("head1").set_weights([
        np.pad(weights[0], ((0, 115), (0, 0))),
        weights[1],
    ])
    model.get_layer("head2").set_weights(weights[2:4])
    model.get_layer("drift").set_weights(weights[4:6])

    return model


def make_batch(data, motions, keys, chunk):
    indices = [data["groups"][key] for key in keys]
    n_buildings = max(len(index) for index in indices)
    arrays = [motions[key] for key in keys]
    n_time = (
        (max(len(a) for a in arrays) + chunk - 1)
        // chunk * chunk
    )

    shape = (len(keys), n_buildings)
    features = np.zeros((*shape, 51), dtype=np.float32)
    observed = np.zeros_like(features)
    targets = np.zeros((*shape, 1), dtype=np.float32)
    weights = np.zeros(shape, dtype=np.float32)
    motion = np.full(
        (len(keys), n_time, 1), PAD, dtype=np.float32
    )

    for i, (index, a) in enumerate(zip(indices, arrays)):
        n = len(index)
        features[i, :n] = data["x"][index]
        observed[i, :n] = data["observed"][index]
        targets[i, :n, 0] = data["y"][index]
        weights[i, :n] = 1.0
        motion[i, :len(a), 0] = a

    # Normalize away padded building slots in Keras's mean reduction.
    weights *= weights.size / weights.sum()

    inputs = {
        "pair_features": features,
        "pair_observed": observed,
        "motion": motion,
    }

    return inputs, targets, weights, indices


def infer(model, data, motions, gm_batch, chunk):
    prediction = np.empty(len(data["frame"]), dtype=np.float64)
    keys = list(data["groups"])

    for start in range(0, len(keys), gm_batch):
        selected = keys[start:start + gm_batch]
        inputs, _, _, indices = make_batch(
            data, motions, selected, chunk
        )
        required_inputs = {
            tensor.name.split(":")[0]
            for tensor in model.inputs
        }

        model_inputs = {
            name: value
            for name, value in inputs.items()
            if name in required_inputs
        }

        values = np.asarray(
            model.predict_on_batch(model_inputs)
        )

        for i, index in enumerate(indices):
            prediction[index] = values[i, :len(index), 0] / 100.0

    return prediction


def evaluate_sources(frame, prediction):
    result = {}

    for source in ("Guan", "SMC"):
        mask = frame.dataset_source.to_numpy() == source
        table = frame.loc[mask].copy()
        table["predicted_idr"] = prediction[mask]

        error = (
            table.predicted_idr.to_numpy()
            - table.actual_idr.to_numpy()
        )

        # Preserve original Guan ranking behavior.
        # Exclude trivial singleton groups for SMC.
        ranked = table
        if source == "SMC":
            counts = table.groupby("building_id")[
                "record_id"
            ].transform("size")
            ranked = table.loc[counts >= 2]

        if len(ranked):
            ranking, _ = rank_scores(ranked, "predicted_idr")
        else:
            ranking = {
                "top1": None,
                "top3": None,
                "spearman": None,
                "n_ranked_buildings": 0,
                "n_valid_spearman": 0,
            }

        result[source] = {
            "loss": float(np.mean(error ** 2)),
            "mae": float(np.mean(np.abs(error))),
            "governing_acc": ranking["top1"],
            "top3_acc": ranking["top3"],
            "spearman": ranking["spearman"],
            "n_samples": len(table),
            **ranking,
        }

    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model-dir",
        type=Path,
        default=Path("experiments/j3a_multisource"),
    )
    parser.add_argument(
        "--checkpoint", type=Path, default=DEFAULT_CHECKPOINT
    )
    parser.add_argument("--cache", type=Path, default=I3)
    parser.add_argument("--epochs", type=int, default=10)
    parser.add_argument("--gm-batch", type=int, default=4)
    parser.add_argument("--chunk", type=int, default=4)
    parser.add_argument("--seed", type=int, default=230)
    parser.add_argument("--learning-rate", type=float, default=0.0001)
    parser.add_argument("--audit-only", action="store_true")
    parser.add_argument(
        "--initial-model",
        type=Path,
        default=None,
        help="Previously trained J3a hybrid checkpoint",
    )
    args = parser.parse_args()

    if min(args.gm_batch, args.chunk) < 1 or args.epochs < 0:
        parser.error("Invalid batch/chunk/epoch settings")
    if args.learning_rate <= 0:
        parser.error("Learning rate must be positive")

    out = resolve(args.model_dir)
    out.mkdir(parents=True, exist_ok=True)

    if any(out.glob("*.keras")) or (out / "history.csv").exists():
        raise FileExistsError(
            "Existing run found. Use a new model directory."
        )

    params = utils.Params(str(out / "params.json"))
    if params.use_dummy_data:
        raise ValueError("Dummy data is not supported here")

    checkpoint = resolve(args.checkpoint)
    cfg = json.loads(
        (checkpoint / "model_config.json").read_text()
    )

    if (
        cfg["mode"] != "44_single"
        or cfg["zeroed_slots"] != MODES["44_single"]
        or cfg["original_test_used"] is not False
    ):
        raise ValueError("Expected original J1 44_single checkpoint")

    mean = np.asarray(cfg["normalization_mean"], dtype=np.float64)
    std = np.asarray(cfg["normalization_std"], dtype=np.float64)

    if (
        mean.shape != (51,)
        or std.shape != (51,)
        or not np.isfinite(mean).all()
        or not np.isfinite(std).all()
        or np.any(std <= 0)
    ):
        raise ValueError("Invalid checkpoint normalization")

    data, motions = load_all(
        params, resolve(args.cache), mean, std
    )

    old = keras.models.load_model(
        checkpoint / "best_rank.keras", compile=False
    )
    model = make_model(old, args.chunk, args.seed)

    initial_model = None

    if args.initial_model is not None:
        initial_model = keras.models.load_model(
            resolve(args.initial_model),
            compile=False,
        )

        # These layer shapes must match the J3a hybrid architecture.
        for name in ("gm_lstm", "head2", "drift"):
            model.get_layer(name).set_weights(
                initial_model.get_layer(name).get_weights()
            )

        kernel, bias = initial_model.get_layer(
            "head1"
        ).get_weights()

        expected_shape = model.get_layer(
            "head1"
        ).get_weights()[0].shape

        if kernel.shape == expected_shape:
            # Checkpoint already includes unknown indicators.
            expanded_kernel = kernel
        elif (
            kernel.shape == (115, 64)
            and expected_shape == (166, 64)
        ):
            # Original fusion:
            #   51 pair features + 64 GM embedding values.
            #
            # New fusion appends 51 unknown indicators.
            expanded_kernel = np.pad(
                kernel,
                ((0, 51), (0, 0)),
            )
        else:
            raise ValueError(
                f"Incompatible head1 kernel: "
                f"{kernel.shape}; expected {expected_shape}"
            )

        model.get_layer("head1").set_weights([
            expanded_kernel,
            bias,
        ])

        print(
            "Loaded trained hybrid weights from:",
            resolve(args.initial_model),
            flush=True,
        )

    model.compile(
        optimizer=keras.optimizers.Adam(args.learning_rate),
        loss="mse",
    )

    save_json(out / "run_config.json", {
        "checkpoint": str(checkpoint),
        "cache": str(resolve(args.cache)),
        "target_scale": 100,
        "epochs": args.epochs,
        "gm_batch": args.gm_batch,
        "chunk": args.chunk,
        "seed": args.seed,
        "learning_rate": args.learning_rate,
        "normalization_mean": mean.tolist(),
        "normalization_std": std.tolist(),
        "original_test_used": False,
        "pooled_target_assumption": True,
        "initial_model": (
            str(resolve(args.initial_model))
            if args.initial_model is not None
            else None
        ),
    })

    rng = np.random.default_rng(args.seed)
    history = []
    best_mae = float("inf")
    best_rank = {"Guan": None, "SMC": None}

    for epoch in range(args.epochs + 1):
        if epoch:
            keys = list(data["train"]["groups"])
            order = rng.permutation(len(keys))

            for start in range(0, len(keys), args.gm_batch):
                selected = [
                    keys[int(i)]
                    for i in order[start:start + args.gm_batch]
                ]
                inputs, y, weight, _ = make_batch(
                    data["train"], motions,
                    selected, args.chunk,
                )
                model.train_on_batch(
                    inputs, y, sample_weight=weight
                )

        prediction = infer(
            model, data["dev"], motions,
            args.gm_batch, args.chunk,
        )

        if epoch == 0:
            guan_mask = (
                data["dev"]["frame"]
                .dataset_source.to_numpy()
                == "Guan"
            )

            if initial_model is not None:
                reference = infer(
                    initial_model,
                    data["dev"],
                    motions,
                    args.gm_batch,
                    args.chunk,
                )[guan_mask]

                reference_name = "trained J3a hybrid"
            else:
                reference = np.asarray(
                    old.predict(
                        data["dev"]["x"][guan_mask],
                        batch_size=2048,
                        verbose=0,
                    )
                ).reshape(-1) / 100.0

                reference_name = "pretrained J1"

            np.testing.assert_allclose(
                prediction[guan_mask],
                reference,
                rtol=2e-5,
                atol=2e-7,
            )

            print(
                f"PASS: epoch-0 Guan predictions match "
                f"{reference_name}.",
                flush=True,
            )

        metrics = evaluate_sources(
            data["dev"]["frame"], prediction
        )

        print(f"\nEpoch {epoch}/{args.epochs}", flush=True)
        print(json.dumps(metrics, indent=2), flush=True)

        save_json(out / "metrics_val_last.json", {
            "epoch": epoch,
            "dev": metrics,
        })

        row = {"epoch": epoch}
        for source, values in metrics.items():
            for key in (
                "loss", "mae", "governing_acc",
                "top3_acc", "spearman",
            ):
                row[f"{source}_{key}"] = values[key]

        history.append(row)
        pd.DataFrame(history).to_csv(
            out / "history.csv", index=False
        )

        if args.audit_only:
            return

        # Save epoch 0 too, so fine-tuning cannot erase the baseline.
        if epoch == 0:
            model.save(out / "initial.keras")

        error = (
            prediction
            - data["dev"]["frame"].actual_idr.to_numpy()
        )
        pooled_mae = float(np.mean(np.abs(error)))

        if pooled_mae < best_mae:
            best_mae = pooled_mae
            model.save(out / "best_mae.keras")
            save_json(out / "best_mae_metrics.json", {
                "epoch": epoch,
                "dev": metrics,
            })

        for source, values in metrics.items():
            if values["governing_acc"] is None:
                continue

            key = (
                values["top1"],
                -values["mean_relative_shortfall_percent"],
                values["top3"],
                -values["mae"],
            )

            if best_rank[source] is None or key > best_rank[source]:
                best_rank[source] = key
                tag = source.lower()
                model.save(out / f"best_rank_{tag}.keras")
                save_json(
                    out / f"best_rank_{tag}_metrics.json",
                    {"epoch": epoch, "dev": metrics},
                )

        model.save(out / "last.keras")


if __name__ == "__main__":
    main()
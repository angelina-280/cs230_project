"""
Train a shared GM/structural encoder with two target-specific heads.

Guan:
    Maximum individual-story IDR across all stories.

SMC:
    Maximum peak instrumented-interval average drift.

Only the relevant head contributes loss for each sample.

Uses TensorFlow with Keras 3 and scipy.
Does not modify processed pickle files.
Does not load the test split.
"""

import argparse
import csv
import json
import logging
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import numpy as np
import tensorflow as tf
from scipy.signal import resample_poly

import reference.Iterations.utils as utils
from model.data_loader import (
    PROJECT_ROOT,
    PAD_VALUE,
    get_motion,
    load_samples,
)


HEADS = {
    "Guan": "guan_idr",
    "SMC": "smc_interval_drift",
}

SMC_TARGET = "max_peak_instrumented_interval_average_drift"


def project_path(value):
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path.resolve()


def save_json(path, values):
    Path(path).write_text(
        json.dumps(values, indent=2, allow_nan=False),
        encoding="utf-8",
    )


class StructuralEncoder:
    """Encode raw SMC fields in Guan's saved 39-feature space."""

    def __init__(self, normalization_path):
        self.path = project_path(normalization_path)
        cfg = json.loads(self.path.read_text())

        self.names = cfg["feature_names"]
        self.mean = np.asarray(cfg["mean"], dtype=np.float64)
        self.std = np.asarray(cfg["std"], dtype=np.float64)
        self.categories = cfg["one_hot_categories"]
        self.index = {
            name: index for index, name in enumerate(self.names)
        }

        if int(cfg["max_stories"]) != 30:
            raise ValueError("Expected max_stories=30")

        expected = (
            [
                f"material_{name.lower()}"
                for name in self.categories["Material"]
            ]
            + ["n_stories"]
            + [
                f"story_height_{index:02d}_ft"
                for index in range(1, 31)
            ]
            + ["bay_size_x_ft", "bay_size_y_ft"]
            + [
                f"lfrs_{name.lower().replace(' ', '_')}"
                for name in self.categories["Type of LFRS"]
            ]
        )

        if self.names != expected or len(self.names) != 39:
            raise ValueError("Unexpected Guan feature ordering")

        if self.mean.shape != (39,) or self.std.shape != (39,):
            raise ValueError("Expected 39 normalization statistics")

        if (
            not np.isfinite(self.mean).all()
            or not np.isfinite(self.std).all()
            or np.any(self.std <= 0)
        ):
            raise ValueError("Invalid normalization statistics")

    @staticmethod
    def text(value):
        if value is None:
            return ""
        return " ".join(str(value).strip().casefold().split())

    def encode_category(self, raw, output, field, prefix):
        value = self.text(raw.get(field))
        categories = self.categories[field]

        matches = [
            option
            for option in categories
            if self.text(option) == value
        ]

        # Missing or unrecognized category: entire group stays unknown.
        if not matches:
            return

        chosen = matches[0]

        for option in categories:
            suffix = option.lower().replace(" ", "_")
            name = f"{prefix}_{suffix}"
            output[self.index[name]] = float(option == chosen)

    def __call__(self, raw, sample):
        if sample["dataset_source"] != "SMC":
            raise ValueError(
                "Raw-dictionary encoding is only configured for SMC"
            )

        physical = np.full(39, np.nan, dtype=np.float64)

        self.encode_category(
            raw, physical, "Material", "material"
        )
        self.encode_category(
            raw, physical, "Type of LFRS", "lfrs"
        )

        for field, feature in (
            ("Bay Size (x) - ft", "bay_size_x_ft"),
            ("Bay Size (y) - ft", "bay_size_y_ft"),
        ):
            try:
                value = float(raw.get(field))
            except (TypeError, ValueError):
                continue

            if np.isfinite(value) and value > 0:
                physical[self.index[feature]] = value

        # Intentionally unknown:
        #   n_stories and all 30 individual-story height slots.
        #
        # The supplied SMC dictionary does not establish story count
        # or the assignment of its scalar height to individual stories.
        #
        # Dead loads and bay counts are not part of these 39 inputs.

        normalized = (physical - self.mean) / self.std
        return normalized.astype(np.float32)


def source_head(sample):
    source = sample.get("dataset_source")
    if source not in HEADS:
        raise ValueError(f"Unsupported dataset source: {source!r}")
    return HEADS[source]


def validate_samples(samples, split, params):
    if not samples:
        raise ValueError(f"{split}: no samples")

    counts = Counter()
    unknowns = Counter()
    sentinels = params.struct_unknown_values

    for index, sample in enumerate(samples):
        source_head(sample)
        source = sample["dataset_source"]
        counts[source] += 1

        x = np.asarray(sample["struct"], dtype=np.float32)
        if x.shape != (39,):
            raise ValueError(
                f"{split}/{source}/{index}: expected 39 features"
            )

        known = np.isfinite(x)
        for value in sentinels:
            known &= x != float(value)
        unknowns[source] += int((~known).sum())

        y = float(sample["drift"])
        if not np.isfinite(y) or y < 0:
            raise ValueError(
                f"{split}/{source}/{index}: invalid drift"
            )

        if source == "SMC":
            if sample.get("target_type") != SMC_TARGET:
                raise ValueError(
                    f"Unexpected SMC target: "
                    f"{sample.get('target_type')!r}"
                )

            dt = float(sample["dt"])
            if not np.isfinite(dt) or dt <= 0:
                raise ValueError("Invalid SMC sampling interval")

    for source, count in sorted(counts.items()):
        logging.info(
            "%s / %s: %s samples; %s unknown feature entries",
            split,
            source,
            f"{count:,}",
            f"{unknowns[source]:,}",
        )

    if set(counts) != set(HEADS):
        raise ValueError(
            f"{split}: expected both Guan and SMC, got {dict(counts)}"
        )


def resample_motion(motion, original_dt, target_dt):
    motion = np.asarray(motion, dtype=np.float32)

    if motion.ndim == 2 and motion.shape[1] == 1:
        motion = motion[:, 0]

    if (
        motion.ndim != 1
        or len(motion) < 2
        or not np.isfinite(motion).all()
        or np.any(motion == PAD_VALUE)
    ):
        raise ValueError("Invalid unpadded acceleration history")

    if not np.isclose(
        original_dt, target_dt, rtol=0, atol=1e-9
    ):
        ratio = Fraction(
            str(original_dt)
        ) / Fraction(str(target_dt))

        if max(ratio.numerator, ratio.denominator) > 10000:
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
        raise ValueError("Nonfinite resampled motion")

    return motion[:, None]


@lru_cache(maxsize=256)
def cached_motion(path, original_dt, target_dt):
    motion = get_motion({"motion_path": path})
    return resample_motion(motion, original_dt, target_dt)


def make_twohead_dataset(
    samples, params, guan_dt, shuffle, seed
):
    def generator():
        for sample in samples:
            head = source_head(sample)
            source = sample["dataset_source"]

            original_dt = (
                guan_dt
                if source == "Guan"
                else float(sample["dt"])
            )

            if "motion" in sample:
                motion = resample_motion(
                    get_motion(sample),
                    original_dt,
                    params.target_dt,
                )
            else:
                motion = cached_motion(
                    str(sample["motion_path"]),
                    original_dt,
                    params.target_dt,
                )

            inputs = {
                "motion": motion,
                "struct": np.asarray(
                    sample["struct"], dtype=np.float32
                ),
            }

            # Finite placeholders for inactive targets.
            targets = {
                name: np.array([0.0], dtype=np.float32)
                for name in HEADS.values()
            }
            targets[head] = np.array(
                [sample["drift"]], dtype=np.float32
            )

            weights = {
                name: np.float32(name == head)
                for name in HEADS.values()
            }

            yield inputs, targets, weights

    signature = (
        {
            "motion": tf.TensorSpec(
                (None, 1), tf.float32
            ),
            "struct": tf.TensorSpec((39,), tf.float32),
        },
        {
            name: tf.TensorSpec((1,), tf.float32)
            for name in HEADS.values()
        },
        {
            name: tf.TensorSpec((), tf.float32)
            for name in HEADS.values()
        },
    )

    ds = tf.data.Dataset.from_generator(
        generator,
        output_signature=signature,
    )

    if shuffle:
        ds = ds.shuffle(
            min(len(samples), 2048),
            seed=seed,
            reshuffle_each_iteration=True,
        )

    ds = ds.padded_batch(
        params.batch_size,
        padding_values=(
            {
                "motion": tf.constant(
                    PAD_VALUE, tf.float32
                ),
                "struct": tf.constant(0.0, tf.float32),
            },
            {
                name: tf.constant(0.0, tf.float32)
                for name in HEADS.values()
            },
            {
                name: tf.constant(0.0, tf.float32)
                for name in HEADS.values()
            },
        ),
    )
# This must come AFTER padded_batch().
    n_batches = (
        len(samples) + params.batch_size - 1
    ) // params.batch_size

    ds = ds.apply(
        tf.data.experimental.assert_cardinality(n_batches)
    )

    return ds.prefetch(tf.data.AUTOTUNE)


def build_twohead_model(params):
    keras = tf.keras
    ops = keras.ops

    if params.num_layers < 1:
        raise ValueError("num_layers must be positive")

    motion = keras.Input(
        shape=(None, 1), name="motion"
    )
    struct = keras.Input(shape=(39,), name="struct")

    gm = keras.layers.Masking(
        mask_value=PAD_VALUE,
        name="motion_mask",
    )(motion)

    for index in range(params.num_layers):
        gm = keras.layers.LSTM(
            params.hidden_dim,
            return_sequences=(
                index < params.num_layers - 1
            ),
            dropout=params.dropout,
            name=f"gm_lstm_{index + 1}",
        )(gm)

    observed = ops.isfinite(struct)

    for sentinel in params.struct_unknown_values:
        observed = ops.logical_and(
            observed,
            ops.not_equal(struct, float(sentinel)),
        )

    clean_struct = ops.where(
        observed,
        struct,
        ops.zeros_like(struct),
    )
    unknown = ops.cast(
        ops.logical_not(observed),
        struct.dtype,
    )

    shared = keras.layers.Concatenate(name="fusion")([
        gm,
        clean_struct,
        unknown,
    ])

    shared = keras.layers.Dense(
        params.hidden_dim,
        activation="relu",
        name="shared_dense",
    )(shared)

    outputs = {}

    for name in HEADS.values():
        branch = keras.layers.Dense(
            32,
            activation="relu",
            name=f"{name}_hidden",
        )(shared)

        outputs[name] = keras.layers.Dense(
            1,
            name=name,
        )(branch)

    model = keras.Model(
        inputs={"motion": motion, "struct": struct},
        outputs=outputs,
        name="multisource_twohead",
    )

    model.compile(
        optimizer=keras.optimizers.Adam(
            learning_rate=params.learning_rate,
            clipnorm=1.0,
        ),
        loss={
            name: "mse" for name in HEADS.values()
        },
        loss_weights={
            "guan_idr": params.guan_loss_weight,
            "smc_interval_drift": params.smc_loss_weight,
        },
    )

    return model


def evaluate_twohead(model, samples, dataset):
    """
    Evaluate regression and GM-ranking performance separately by source.

    Ranking:
        Groups samples by source and building.
        Compares candidate records within the supplied split only.
        Excludes buildings with fewer than two candidate records.
    """
    from scipy.stats import spearmanr

    predictions = model.predict(dataset, verbose=0)
    # TEMPORARY 
    layer_names = [
        "gm_lstm_1",
        "shared_dense",
        "guan_idr_hidden",
        "smc_interval_drift_hidden",
    ]

    probe = tf.keras.Model(
        inputs=model.inputs,
        outputs=[
            model.get_layer(name).output
            for name in layer_names
        ],
    )

    # Reuse the dataset, but pass only model inputs to the probe.
    inputs_only = dataset.map(
        lambda inputs, targets, weights: inputs
    )

    activations = probe.predict(inputs_only, verbose=0)

    print("\n===== INTERNAL ACTIVATION DIAGNOSTICS =====")

    for name, values in zip(layer_names, activations):
        values = np.asarray(values)

        print(f"\n{name}:")
        print("  Shape:", values.shape)
        print("  All finite:", bool(np.isfinite(values).all()))
        print("  Fraction exactly zero:", float(np.mean(values == 0)))
        print(
            "  Median feature range across samples:",
            float(np.median(np.ptp(values, axis=0))),
        )
        print(
            "  Maximum feature range across samples:",
            float(np.max(np.ptp(values, axis=0))),
        )
        # TEMPORARY
    metrics = {}

    for source, head in HEADS.items():
        indices = [
            index
            for index, sample in enumerate(samples)
            if sample["dataset_source"] == source
        ]

        if not indices:
            raise ValueError(f"No evaluation samples for {source}")

        source_samples = [samples[index] for index in indices]

        truth = np.asarray(
            [sample["drift"] for sample in source_samples],
            dtype=np.float64,
        )
        predicted = np.asarray(
            predictions[head], dtype=np.float64
        ).reshape(-1)[indices]

        if (
            not np.isfinite(truth).all()
            or not np.isfinite(predicted).all()
        ):
            raise ValueError(
                f"Nonfinite targets or predictions for {source}"
            )

        error = predicted - truth
        mse = float(np.mean(error ** 2))
        mae = float(np.mean(np.abs(error)))

        # Source is included explicitly to avoid cross-source ID collisions.
        groups = {}
        seen_pairs = set()

        for index, sample in enumerate(source_samples):
            building_key = (
                source,
                sample["building_id"],
            )
            pair_key = (
                source,
                sample["building_id"],
                sample["record_id"],
            )

            if pair_key in seen_pairs:
                raise ValueError(
                    f"Duplicate building/record pair: {pair_key}"
                )

            seen_pairs.add(pair_key)
            groups.setdefault(building_key, []).append(index)

        hits = []
        top3 = []
        correlations = []
        singleton_count = 0
        # Used to ensure the system is predicting different values
        prediction_ranges = []
        target_ranges = []
        candidate_counts = []

        for group_indices in groups.values():
            if len(group_indices) < 2:
                singleton_count += 1
                continue

            p = predicted[group_indices]
            y = truth[group_indices]
            prediction_ranges.append(float(np.ptp(p)))
            target_ranges.append(float(np.ptp(y)))
            candidate_counts.append(len(group_indices))

            if len(prediction_ranges) <= 3:
                print(
                    f"{source} example building:",
                    source_samples[group_indices[0]]["building_id"],
                    "\n  Predictions:", p[:8],
                    "\n  Actuals:    ", y[:8],
                )

            # Same governing-GM definition as your original evaluator.
            # Exact ties use the first maximum in sample order.
            actual_governing = int(np.argmax(y))
            predicted_governing = int(np.argmax(p))

            predicted_order = np.argsort(
                -p, kind="stable"
            )

            hits.append(
                predicted_governing == actual_governing
            )
            top3.append(
                actual_governing in predicted_order[:3]
            )

            # Spearman is undefined for constant vectors.
            if np.ptp(p) > 0 and np.ptp(y) > 0:
                rho = float(spearmanr(p, y).correlation)
                if np.isfinite(rho):
                    correlations.append(rho)

        if candidate_counts:
            counts = np.asarray(candidate_counts)
            ranges = np.asarray(prediction_ranges)
            actual_ranges = np.asarray(target_ranges)

            print(f"\n===== {source} ranking diagnostics =====")
            print(
                "Candidate count min/median/max:",
                int(counts.min()),
                float(np.median(counts)),
                int(counts.max()),
            )
            print(
                "Buildings with exactly constant predictions:",
                int(np.sum(ranges == 0)),
                "/", len(ranges),
            )
            print(
                "Buildings with exactly constant actual targets:",
                int(np.sum(actual_ranges == 0)),
                "/", len(actual_ranges),
            )
            print(
                "Median within-building prediction range:",
                float(np.median(ranges)),
            )
            print(
                "Median within-building actual range:",
                float(np.median(actual_ranges)),
            )
            print(
                "Random-choice expected governing accuracy:",
                float(np.mean(1.0 / counts)),
            )
            print(
                "Random-choice expected top-3 accuracy:",
                float(np.mean(np.minimum(3, counts) / counts)),
            )

        metrics[source] = {
            # "loss" here is this source's unweighted evaluation MSE,
            # not the combined two-head training loss.
            "loss": mse,
            "mae": mae,
            "governing_acc": (
                float(np.mean(hits)) if hits else None
            ),
            "top3_acc": (
                float(np.mean(top3)) if top3 else None
            ),
            "spearman": (
                float(np.mean(correlations))
                if correlations else None
            ),

            # Retain keys expected by the existing trainer.
            "mse": mse,
            "target": (
                "max_individual_story_idr"
                if source == "Guan"
                else SMC_TARGET
            ),
            "n_samples": len(indices),
            "n_buildings": len(groups),
            "n_ranking_buildings": len(hits),
            "n_spearman_buildings": len(correlations),
            "n_singleton_buildings": singleton_count,
        }

    return metrics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model_dir",
        default="experiments/multisource_twohead",
    )
    parser.add_argument("--seed", type=int, default=230)
    args = parser.parse_args()

    out = project_path(args.model_dir)
    out.mkdir(parents=True, exist_ok=True)

    params = utils.Params(str(out / "params.json"))

    if params.use_dummy_data:
        raise ValueError(
            "This trainer expects real Guan and SMC sources"
        )
    if params.num_struct_features != 39:
        raise ValueError("Expected num_struct_features=39")
    if (
        params.batch_size < 1
        or params.num_epochs < 1
        or params.target_dt <= 0
        or params.guan_loss_weight <= 0
        or params.smc_loss_weight <= 0
    ):
        raise ValueError("Invalid training settings")

    # Avoid accidentally overwriting a completed/partial run.
    if any(out.glob("*.keras")):
        raise FileExistsError(
            "Model checkpoints already exist in this directory. "
            "Use a new experiment directory."
        )

    tf.keras.utils.set_random_seed(args.seed)
    utils.set_logger(str(out / "train.log"))

    logging.info(
        "GPUs: %s",
        tf.config.list_physical_devices("GPU"),
    )

    encoder = StructuralEncoder(
        params.guan_normalization
    )

    # Archive the exact normalization used for this experiment.
    (out / "structural_normalization.json").write_bytes(
        encoder.path.read_bytes()
    )

    guan_sources = [
        source
        for source in params.data_sources
        if source["name"] == "Guan"
    ]
    if len(guan_sources) != 1:
        raise ValueError("Expected one Guan source")

    guan_manifest = json.loads(
        (
            project_path(guan_sources[0]["data_dir"])
            / "manifest.json"
        ).read_text()
    )
    guan_dt = float(guan_manifest["time_step_s"])
    if not np.isfinite(guan_dt) or guan_dt <= 0:
        raise ValueError("Invalid Guan sampling interval")

    train_samples = load_samples(
        "train", params, struct_encoder=encoder
    )
    dev_samples = load_samples(
        "dev", params, struct_encoder=encoder
    )

    validate_samples(train_samples, "train", params)
    validate_samples(dev_samples, "dev", params)

    # Mix source metadata globally before the dataset loads motion arrays.
    # Keep the existing bounded tf.data shuffle for subsequent epochs.
    rng = np.random.default_rng(args.seed)
    order = rng.permutation(len(train_samples))
    train_samples = [train_samples[int(i)] for i in order]

    logging.info(
        "SMC story count and individual-story heights "
        "are conservatively treated as unknown."
    )

    train_ds = make_twohead_dataset(
        train_samples,
        params,
        guan_dt,
        shuffle=True,
        seed=args.seed,
    )
    dev_ds = make_twohead_dataset(
        dev_samples,
        params,
        guan_dt,
        shuffle=False,
        seed=args.seed,
    )

    model = build_twohead_model(params)
    model.summary(print_fn=logging.info)

    best = {
        "Guan": float("inf"),
        "SMC": float("inf"),
    }
    history_rows = []

    for epoch in range(1, params.num_epochs + 1):
        logging.info(
            "Epoch %d/%d", epoch, params.num_epochs
        )

        fit = model.fit(train_ds, epochs=1, verbose=1)
        train_loss = float(fit.history["loss"][0])

        metrics = evaluate_twohead(
            model, dev_samples, dev_ds
        )

        row = {
            "epoch": epoch,
            "train_loss": train_loss,
        }

        for source, values in metrics.items():
            row[f"{source}_dev_mae"] = values["mae"]
            row[f"{source}_dev_mse"] = values["mse"]

            logging.info(
                "%s dev: MAE=%.8f MSE=%.10f n=%d",
                source,
                values["mae"],
                values["mse"],
                values["n_samples"],
            )

        history_rows.append(row)

        with (out / "history.csv").open(
            "w", newline="", encoding="utf-8"
        ) as stream:
            writer = csv.DictWriter(
                stream,
                fieldnames=list(history_rows[0]),
            )
            writer.writeheader()
            writer.writerows(history_rows)

        snapshot = {
            "epoch": epoch,
            "train_loss": train_loss,
            "dev": metrics,
        }

        model.save(str(out / "last.keras"))
        save_json(
            out / "metrics_val_last.json", snapshot
        )

        for source in HEADS:
            mae = metrics[source]["mae"]

            if mae < best[source]:
                best[source] = mae
                tag = source.lower()

                # Each checkpoint contains the whole two-head model.
                model.save(
                    str(out / f"best_{tag}.keras")
                )
                save_json(
                    out / f"metrics_val_best_{tag}.json",
                    snapshot,
                )


if __name__ == "__main__":
    main()
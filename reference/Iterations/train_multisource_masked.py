"""
Train a multi-source GM LSTM + structural-feature model.

Data:
    Loads train/dev samples from every source in params.data_sources.
    Preserves the source datasets' existing split assignments.
    Does not load the test split.

Masking:
    Motion padding is masked using PAD_VALUE.
    Unknown structural features are masked inside model/net.py.

Outputs:
    train.log
    history.csv
    last.keras
    best.keras
    metrics_val_last.json
    metrics_val_best.json
"""

import argparse
import csv
import json
import logging
from collections import Counter
from pathlib import Path

import numpy as np
import tensorflow as tf

import reference.Iterations.utils as utils
from reference.Iterations.evaluate import evaluate
from model.data_loader import load_samples, make_dataset
from model.net import build_model
from model.structural_encoder import StructuralEncoder

def save_json(path, values):
    with Path(path).open("w", encoding="utf-8") as stream:
        json.dump(values, stream, indent=2, allow_nan=False)


def audit_samples(samples, params, split):
    """Validate features and targets without changing source assignments."""
    if not samples:
        raise ValueError(f"{split}: no samples")

    sentinels = getattr(
        params, "struct_unknown_values", [-999.0]
    )

    counts = Counter()
    unknown_count = 0

    for index, sample in enumerate(samples):
        source = sample.get("dataset_source", "dummy")
        counts[source] += 1

        struct = np.asarray(sample["struct"], dtype=np.float32)

        expected = (params.num_struct_features,)
        if struct.shape != expected:
            raise ValueError(
                f"{split}/{source}, sample {index}: "
                f"struct shape {struct.shape}; expected {expected}"
            )

        observed = np.isfinite(struct)
        for sentinel in sentinels:
            observed &= struct != float(sentinel)

        unknown_count += int((~observed).sum())

        drift = np.asarray(sample["drift"], dtype=np.float64)
        if drift.ndim != 0 or not np.isfinite(drift):
            raise ValueError(
                f"{split}/{source}, sample {index}: "
                "drift must be a finite scalar"
            )

        for field in ("building_id", "record_id"):
            if field not in sample:
                raise ValueError(
                    f"{split}/{source}, sample {index}: "
                    f"missing {field}"
                )

    logging.info("%s samples: %s", split, f"{len(samples):,}")

    for source, count in sorted(counts.items()):
        logging.info(
            "%s / %s: %s samples",
            split,
            source,
            f"{count:,}",
        )

    logging.info(
        "%s: %s unknown structural entries will be masked",
        split,
        f"{unknown_count:,}",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model_dir",
        default="experiments/multisource_masked",
    )
    parser.add_argument("--seed", type=int, default=230)
    args = parser.parse_args()

    model_dir = Path(args.model_dir)
    model_dir.mkdir(parents=True, exist_ok=True)

    config_path = model_dir / "params.json"
    if not config_path.is_file():
        raise FileNotFoundError(
            f"Missing configuration: {config_path}"
        )

    params = utils.Params(str(config_path))

    tf.keras.utils.set_random_seed(args.seed)
    utils.set_logger(str(model_dir / "train.log"))

    logging.info(
        "GPUs: %s",
        tf.config.list_physical_devices("GPU"),
    )
    logging.info("Random seed: %d", args.seed)

    # Uses exactly the same multi-source loading as your base trainer.
    encoder = StructuralEncoder(params.guan_normalization)

    # Archive the normalization used by this run.
    (model_dir / "structural_normalization.json").write_bytes(
        encoder.path.read_bytes()
    )

    train_samples = load_samples(
        "train",
        params,
        struct_encoder=encoder,
    )
    dev_samples = load_samples(
        "dev",
        params,
        struct_encoder=encoder,
    )

    audit_samples(train_samples, params, "train")
    audit_samples(dev_samples, params, "dev")

    # Globally mix sample metadata across Guan and SMC before
    # loading acceleration histories into the bounded shuffle buffer.
    rng = np.random.default_rng(args.seed)
    order = rng.permutation(len(train_samples))
    train_samples = [
        train_samples[int(index)] for index in order
    ]

    # Shuffles the combined sample collection across all sources.
    train_ds = make_dataset(
        train_samples,
        params,
        shuffle=True,
    )

    model = build_model(params)
    model.summary(print_fn=logging.info)

    best_mae = float("inf")
    history_rows = []

    for epoch in range(1, params.num_epochs + 1):
        logging.info(
            "Epoch %d/%d",
            epoch,
            params.num_epochs,
        )

        history = model.fit(
            train_ds,
            epochs=1,
            verbose=1,
        )

        train_loss = float(history.history["loss"][0])

        # Includes combined metrics and separate source metrics.
        metrics = evaluate(model, dev_samples, params)

        logging.info(
            "train loss %.6f | dev %s",
            train_loss,
            ", ".join(
                f"{key} {value:.6f}"
                for key, value in metrics.items()
            ),
        )

        row = {
            "epoch": epoch,
            "train_loss": train_loss,
            **{
                f"dev_{key}": value
                for key, value in metrics.items()
            },
        }
        history_rows.append(row)

        with (model_dir / "history.csv").open(
            "w", newline="", encoding="utf-8"
        ) as stream:
            writer = csv.DictWriter(
                stream,
                fieldnames=list(history_rows[0]),
            )
            writer.writeheader()
            writer.writerows(history_rows)

        model.save(str(model_dir / "last.keras"))

        snapshot = {
            "epoch": epoch,
            "train_loss": train_loss,
            **metrics,
        }
        save_json(
            model_dir / "metrics_val_last.json",
            snapshot,
        )

        if metrics["mae"] < best_mae:
            best_mae = metrics["mae"]

            model.save(str(model_dir / "best.keras"))
            save_json(
                model_dir / "metrics_val_best.json",
                snapshot,
            )

            logging.info(
                "Saved new best model: dev MAE %.6f",
                best_mae,
            )


if __name__ == "__main__":
    main()
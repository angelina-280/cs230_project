"""
TASK: Evaluate the trained LSTM model's ability to predict max interstory drift ratios (IDRs) and identify governing ground motions (GMs)

Evaluation metrics:
    1. MSE: Mean squared error between predicted and actual IDRs
    2. MAE: Mean absolute error between predicted and actual IDRs
    3. Governing accuracy: Fraction of buildings for which the model correctly identifies the GM producing the max IDR
    4. Top-3 accuracy: Fraction of buildings for which the actual governing GM appears among the top 3 predicted records
    5. Spearman correlation: Agreement between predicted and actual rankings of ground motions

Inputs:
    Trained LSTM model
    Processed dev or test set
    Model hyperparams

Outputs (when run independently):
    experiments/base_model/evaluate.log
    experiments/base_model/metrics_test_best.json
"""

import argparse
import logging
import os
import numpy as np
import tensorflow as tf
from scipy.stats import spearmanr
import reference.Iterations.utils as utils
from model.data_loader import load_samples, make_dataset


def _metrics_for_samples(preds, samples):
    """Evaluate using source-qualified building identities."""
    preds = np.asarray(preds, dtype=np.float64).reshape(-1)
    trues = np.asarray(
        [sample["drift"] for sample in samples],
        dtype=np.float64,
    )

    if len(preds) != len(samples):
        raise ValueError("Prediction/sample count mismatch")

    if not np.isfinite(preds).all():
        raise ValueError("Model produced nonfinite predictions")

    if not np.isfinite(trues).all():
        raise ValueError("Nonfinite evaluation targets")

    metrics = {
        "loss": float(np.mean((preds - trues) ** 2)),
        "mae": float(np.mean(np.abs(preds - trues))),
    }

    groups = {}

    for index, sample in enumerate(samples):
        key = (
            sample.get("dataset_source", "dummy"),
            sample["building_id"],
        )
        groups.setdefault(key, []).append(index)

    hits = []
    top3 = []
    rhos = []
    singleton_buildings = 0

    for indices in groups.values():
        # A one-record building has no meaningful GM-ranking task.
        if len(indices) < 2:
            singleton_buildings += 1
            continue

        p = preds[indices]
        y = trues[indices]

        true_gov = int(np.argmax(y))

        hits.append(int(np.argmax(p)) == true_gov)
        top3.append(
            true_gov in np.argsort(-p, kind="stable")[:3]
        )

        # Spearman is undefined for a constant vector.
        if np.ptp(p) > 0 and np.ptp(y) > 0:
            rho = float(spearmanr(p, y).correlation)
            if np.isfinite(rho):
                rhos.append(rho)

    # Counts distinguish unavailable ranking metrics from actual zeros.
    metrics.update({
        "governing_acc": float(np.mean(hits)) if hits else 0.0,
        "top3_acc": float(np.mean(top3)) if top3 else 0.0,
        "spearman": float(np.mean(rhos)) if rhos else 0.0,
        "n_samples": len(samples),
        "n_buildings": len(groups),
        "n_ranking_buildings": len(hits),
        "n_spearman_buildings": len(rhos),
        "n_singleton_buildings": singleton_buildings,
    })

    return metrics


def evaluate(model, samples, params):
    """
    Evaluate all sources jointly and each source separately.

    Predictions preserve sample order because shuffling is disabled.
    """
    if not samples:
        raise ValueError("No evaluation samples")

    preds = model.predict(
        make_dataset(samples, params, shuffle=False),
        verbose=0,
    ).reshape(-1)

    metrics = _metrics_for_samples(preds, samples)

    source_indices = {}

    for index, sample in enumerate(samples):
        source = sample.get("dataset_source", "dummy")
        source_indices.setdefault(source, []).append(index)

    for source, indices in sorted(source_indices.items()):
        source_samples = [samples[index] for index in indices]
        source_preds = preds[indices]

        source_metrics = _metrics_for_samples(
            source_preds,
            source_samples,
        )

        for key, value in source_metrics.items():
            metrics[f"{source}/{key}"] = value

    return metrics


if __name__ == "__main__":
    # Define the experiment directory and trained model checkpoint. By default, evaluate the best performing model saved during training
    parser = argparse.ArgumentParser()
    parser.add_argument("--model_dir", default="experiments/base_model")
    parser.add_argument("--restore_file", default="best")
    args = parser.parse_args()

    # Load model hyperparams and initialize evaluation logs
    params = utils.Params(os.path.join(args.model_dir, "params.json"))
    utils.set_logger(os.path.join(args.model_dir, "evaluate.log"))

    # Restore the trained model without retraining its weights
    model = tf.keras.models.load_model(os.path.join(args.model_dir, args.restore_file + ".keras"))

    # Evaluate the model on the held out test set. Test data is used for final performance assessment, not training
    metrics = evaluate(model, load_samples("test", params), params)

    # Record test set performance in the evaluation log
    logging.info("Test: " + ", ".join(f"{k} {v:.4f}" for k, v in metrics.items()))

    # Save evaluation results for comparison between model configurations
    utils.save_dict_to_json(metrics, os.path.join(args.model_dir, "metrics_test_best.json"))
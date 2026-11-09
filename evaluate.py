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
import utils
from model.data_loader import load_samples, make_dataset


def evaluate(model, samples, params):
    """
    - Evaluate IDR prediction accuracy and GM ranking performance
    - Function can be called during training on dev data or independently on held-out test data after training is complete
    """
    # Disable shuffling to preserve the correspondence between predictions, ground truth IDRs, and building identifiers
    preds = model.predict(make_dataset(samples, params, shuffle=False), verbose=0).reshape(-1)
    
    # Extract actual max IDRs from the structural response dataset
    trues = np.array([s["drift"] for s in samples], dtype=np.float32)

    # Extract building identifiers to group predictions by building
    bids = np.array([s["building_id"] for s in samples])

    # Calc regression metrics across all building vs GM samples
    metrics = {"loss": np.mean((preds - trues) ** 2),
               "mae": np.mean(np.abs(preds - trues))}

    # Evaluate governing GM identification for each building. Rankings are calc'ed only among records in the supplied dataset split
    hits, top3, rhos = [], [], []
    for b in np.unique(bids):
        # Select predicted and actual IDRs associated w/ this building
        m = bids == b
        p, y = preds[m], trues[m]
        # Identify the actual governing GM, defined as the record producing the largest ground truth max IDR
        true_gov = np.argmax(y)
        # (GOVERNING ACCURACY) Check whether the model identifies the same governing GM as the actual structural analysis
        hits.append(np.argmax(p) == true_gov)
        # (TOP 3 ACCURACY) Check whether the actual governing GM is included among the 3 records with the highest predicted IDRs
        top3.append(true_gov in np.argsort(-p)[:3])
        # (SPEARMAN CORRELATION) Measure agreement between the rankings of predicted and actual IDRs for this building.
        if m.sum() > 1:
            rhos.append(spearmanr(p, y).correlation)
    # Calc fractions
    metrics["governing_acc"] = np.mean(hits) # exact match, 0 to 1
    metrics["top3_acc"] = np.mean(top3) # governing record in top 3
    # Average value (value near +1 indicates strong agreement in ranking, while -1 indicates an approx reversed ranking)
    metrics["spearman"] = np.nanmean(rhos) # ranking quality, -1 to 1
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
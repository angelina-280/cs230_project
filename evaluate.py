import argparse
import logging
import os

import numpy as np
import tensorflow as tf
from scipy.stats import spearmanr

import utils
from model.data_loader import load_samples, make_dataset


def evaluate(model, samples, params):
    preds = model.predict(make_dataset(samples, params, shuffle=False), verbose=0).reshape(-1)
    trues = np.array([s["drift"] for s in samples], dtype=np.float32)
    bids = np.array([s["building_id"] for s in samples])

    metrics = {"loss": np.mean((preds - trues) ** 2),
               "mae": np.mean(np.abs(preds - trues))}

    # Per building: did we identify the governing (max-drift) record?
    hits, top3, rhos = [], [], []
    for b in np.unique(bids):
        m = bids == b
        p, y = preds[m], trues[m]
        true_gov = np.argmax(y)
        hits.append(np.argmax(p) == true_gov)
        top3.append(true_gov in np.argsort(-p)[:3])
        if m.sum() > 1:
            rhos.append(spearmanr(p, y).correlation)
    metrics["governing_acc"] = np.mean(hits)    # exact match, 0 to 1
    metrics["top3_acc"] = np.mean(top3)         # governing record in top 3
    metrics["spearman"] = np.nanmean(rhos)      # ranking quality, -1 to 1
    return metrics


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model_dir", default="experiments/base_model")
    parser.add_argument("--restore_file", default="best")
    args = parser.parse_args()

    params = utils.Params(os.path.join(args.model_dir, "params.json"))
    utils.set_logger(os.path.join(args.model_dir, "evaluate.log"))

    model = tf.keras.models.load_model(os.path.join(args.model_dir, args.restore_file + ".keras"))
    metrics = evaluate(model, load_samples("test", params), params)

    logging.info("Test: " + ", ".join(f"{k} {v:.4f}" for k, v in metrics.items()))
    utils.save_dict_to_json(metrics, os.path.join(args.model_dir, "metrics_test_best.json"))
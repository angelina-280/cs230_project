# training configuration and model fitting

import argparse
import logging
import os

import tensorflow as tf

import utils
from evaluate import evaluate
from model.data_loader import load_samples, make_dataset
from model.net import build_model

parser = argparse.ArgumentParser()
parser.add_argument("--model_dir", default="experiments/base_model")


if __name__ == "__main__":
    args = parser.parse_args()
    params = utils.Params(os.path.join(args.model_dir, "params.json"))
    tf.keras.utils.set_random_seed(230)
    utils.set_logger(os.path.join(args.model_dir, "train.log"))
    logging.info(f"GPUs: {tf.config.list_physical_devices('GPU')}")

    train_ds = make_dataset(load_samples("train", params), params, shuffle=True)
    dev_samples = load_samples("dev", params)
    model = build_model(params)
    model.summary()

    best_mae = float("inf")
    for epoch in range(params.num_epochs):
        logging.info(f"Epoch {epoch + 1}/{params.num_epochs}")
        history = model.fit(train_ds, epochs=1, verbose=1)
        train_loss = history.history["loss"][0]

        m = evaluate(model, dev_samples, params)
        logging.info(f"train loss {train_loss:.4f} | dev "
                     + ", ".join(f"{k} {v:.4f}" for k, v in m.items()))

        model.save(os.path.join(args.model_dir, "last.keras"))
        if m["mae"] < best_mae:
            best_mae = m["mae"]
            model.save(os.path.join(args.model_dir, "best.keras"))
            utils.save_dict_to_json(m, os.path.join(args.model_dir, "metrics_val_best.json"))
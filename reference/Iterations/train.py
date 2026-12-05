"""
TASK: Train a LSTM model to predict max interstory drift ratios (IDRs) from ground motion (GM) acceleration histories and building params

Workflow:
    1. Load model hyperparams from params.json
    2. Load training and development datasets
    3. Build the LSTM model (type of RNN)
    4. Train the model using mean squared error (MSE)
    5. Evaluate performance after each epoch
    6. Save the latest and best performing models

Inputs:
    GM acceleration history
    Structural parameter vector

Target:
    Max absolute IDR

Outputs:
    experiments/base_model/train.log
    experiments/base_model/last.keras
    experiments/base_model/best.keras
    experiments/base_model/metrics_val_best.json
"""

import argparse
import logging
import os
import tensorflow as tf
import reference.Iterations.utils as utils
from reference.Iterations.evaluate import evaluate
from model.data_loader import load_samples, make_dataset
from model.net import build_model

# Set the experiment directory containing model configuration and outputs
parser = argparse.ArgumentParser()
parser.add_argument("--model_dir", default="experiments/base_model")


if __name__ == "__main__":
    # Load model hyperparams from params.json
    args = parser.parse_args()
    params = utils.Params(os.path.join(args.model_dir, "params.json"))
    
    # Set the random seed for reproducibility and initialize training logs
    tf.keras.utils.set_random_seed(230)
    utils.set_logger(os.path.join(args.model_dir, "train.log"))

    # Check whether TensorFlow detects available GPUs for accelerated training
    logging.info(f"GPUs: {tf.config.list_physical_devices('GPU')}")

    # Load the training dataset and shuffle samples before batching. Each sample contains a GM history, building params, and the corresponding ground truth max IDR
    train_samples = load_samples("train", params)

    # Shuffle the combined sample collection, not each source independently.
    train_ds = make_dataset(
        train_samples,
        params,
        shuffle=True,
    )
    
    # Load the dev dataset for evaluating model generalization. Dev samples are not used to update model weights
    dev_samples = load_samples("dev", params)

    logging.info(f"Training samples: {len(train_samples):,}")
    logging.info(f"Development samples: {len(dev_samples):,}")

    for source in params.data_sources:
        name = source["name"]

        n_train = sum(
            sample["dataset_source"] == name
            for sample in train_samples
        )
        n_dev = sum(
            sample["dataset_source"] == name
            for sample in dev_samples
        )

        logging.info(
            f"{name}: train={n_train:,}, dev={n_dev:,}"
        )

    # Build the many-to-one LSTM model defined in model/net.py. The LSTM processes GMs, while structural params are concatenated
    model = build_model(params)
    model.summary()

    # Initialize the best dev MAE to infinity so the first epoch's model becomes the initial best performing model
    best_mae = float("inf")

    # Train for the specified number of epochs
    for epoch in range(params.num_epochs):
        logging.info(f"Epoch {epoch + 1}/{params.num_epochs}")

        # Train the model for one epoch using MSE as the loss function. Backprop computes gradients and Adam updates model weights.
        history = model.fit(train_ds, epochs=1, verbose=1)
        
        # Extract the training MSE from the completed epoch
        train_loss = history.history["loss"][0]

        # Evaluate predictions on the dev set. Metrics include MSE, MAE, governing GM accuracy, top 3 accuracy, and Spearman correlation for GM ranking
        m = evaluate(model, dev_samples, params)
        
        # Record training loss and dev metrics for each epoch
        logging.info(f"train loss {train_loss:.4f} | dev "
                     + ", ".join(f"{k} {v:.4f}" for k, v in m.items()))
        
        # Save the model after every epoch, overwriting the previous last.keras file to preserve the most recently trained model
        model.save(os.path.join(args.model_dir, "last.keras"))

        # Save a new best model whenever dev MAE improves
        if m["mae"] < best_mae:
            best_mae = m["mae"]
            model.save(os.path.join(args.model_dir, "best.keras"))
            utils.save_dict_to_json(m, os.path.join(args.model_dir, "metrics_val_best.json"))
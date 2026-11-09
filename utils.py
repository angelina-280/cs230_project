"""
TASK: Provide utility functions for managing model hyperparams, logging training progress, and saving evaluation results.

Functions:
    1. Params: Load and save model hyperparameters from JSON files
    2. set_logger: Record training and evaluation information
    3. save_dict_to_json: Save model performance metrics as JSON files
"""

import json
import logging


class Params:
    """
    - Load and save model hyperparams from a JSON configuration file
    - Hyperparams are stored as object attributes, allowing access using dot notation (e.g., params.learning_rate, params.batch_size)
    """
    def __init__(self, json_path):
        # Read the JSON file and convert its key value pairs into attributes of the Params object
        with open(json_path) as f:
            self.__dict__.update(json.load(f))

    def save(self, json_path):
        # Save the current hyperparam attributes to a JSON file
        with open(json_path, "w") as f:
            json.dump(self.__dict__, f, indent=4)


def set_logger(log_path):
    """
    - Configure logging to display messages in the terminal and save them to a log file for later review
    - Uses INFO logging level to record training progress, evaluation metrics, and other relevant info
    """
    # Access the root logger and configure it to record INFO-level messages and above, including warnings and errors
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    # Add logging handlers only if none already exist to avoid duplicate log messages when the function is called repeatedly
    if not logger.handlers:
        # File handler to save timestamped messages to the specified log file
        fh = logging.FileHandler(log_path)
        fh.setFormatter(logging.Formatter("%(asctime)s:%(levelname)s: %(message)s"))
        logger.addHandler(fh)
        # Stream handler to display messages in the terminal
        sh = logging.StreamHandler()
        sh.setFormatter(logging.Formatter("%(message)s"))
        logger.addHandler(sh)


def save_dict_to_json(d, json_path):
    """
    - Save a dictionary of model evaluation metrics to a JSON file
    - Convert metric values to Python floats to ensure compatibility with JSON serialization, including values returned by NumPy
    - Example metrics:
        - MSE
        - MAE
        - Governing accuracy
        - Top-3 accuracy
        - Spearman correlation
    """
    with open(json_path, "w") as f:
        json.dump({k: float(v) for k, v in d.items()}, f, indent=4)
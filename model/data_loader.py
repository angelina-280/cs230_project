"""
TASK: Load processed GM and structural response data and convert them into TensorFlow datasets for LSTM training

Inputs:
    Processed train/dev/test pickle files
    GM acceleration histories (.npy)
    Normalized structural feature vectors
    Ground truth max IDRs

Outputs:
    Batched tf.data.Dataset objects containing:
        1. GM acceleration sequences
        2. Building structural parameters
        3. Ground truth max IDRs

Supports:
    - Guan processed dataset
    - Future datasets using the same sample format
    - Dummy data for testing the training pipeline
    - Variable length acceleration histories
"""

import os
import pickle
from functools import lru_cache
from pathlib import Path
import numpy as np
import tensorflow as tf


# Identify the project root independently of the terminal's current directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Use -999 as sentinel value to pad shorter GM histories instead of 0 since it's distinguishable from actual zero acceleration
# The Masking layer in net.py ignores timesteps containing this value
PAD_VALUE = -999.0


def make_dummy_samples(n_buildings, n_records, num_struct, seed):
    """
    - Generate artificial building vs GM samples to test the training pipeline without requiring the actual seismic dataset
    - Dummy data is not physically meaningful and should not be used to evaluate the model's performance
    """
    # Initialize a reproducible random number generator
    rng = np.random.default_rng(seed)
    samples = []
    for b in range(n_buildings):
        # Generate artificial building params
        struct = rng.normal(size=num_struct)
        for r in range(n_records):
            # Generate a variable length acceleration history
            T = rng.integers(300, 600)
            t = np.linspace(0, 10, T)
            # Create a synthetic damped sinusoidal ground motion with noise
            amp = rng.uniform(0.1, 1.0)
            motion = (
                amp * np.sin(2 * np.pi * rng.uniform(0.5, 3) * t)
                * np.exp(-0.3 * t)
                + 0.05 * rng.normal(size=T)
            )
            # Generate an artificial response correlated with motion amplitude as a synthetic target, not an IDR calc
            drift = amp * (1 + 0.2 * struct[0]) * 2.0
            samples.append(
                dict(
                    motion=motion,
                    struct=struct,
                    drift=drift,
                    building_id=b,
                    record_id=r
                )
            )
    return samples


def load_samples(split, params):
    """
    - Load sample metadata from the specified dataset split
    - The processed Guan dataset contains:
        - train.pkl
        - dev.pkl
        - test.pkl
    - Each sample references a separately stored GM .npy file
    """
    # Use artificial data if dummy mode is enabled in params.json
    if params.use_dummy_data:
        seed = {"train": 0, "dev": 1, "test": 2}[split]
        n_buildings = 10 if split == "train" else 3
        return make_dummy_samples(
            n_buildings,
            40,
            params.num_struct_features,
            seed
        )
    # Read the processed dataset directory specified in params.json
    data_dir = Path(getattr(params, "data_dir", "data/processed/Guan"))
    # Resolve relative paths from the project root
    if not data_dir.is_absolute():
        data_dir = PROJECT_ROOT / data_dir
    # Load the selected dataset split
    with (data_dir / f"{split}.pkl").open("rb") as f:
        samples = pickle.load(f)
    return samples


@lru_cache(maxsize=256)
def load_motion(motion_path):
    """
    - Load a processed GM acceleration history from an .npy file
    - Cache recently accessed records in memory because the same GMs are reused across many buildings in the Guan dataset
    """
    return np.load(motion_path, allow_pickle=False)


def make_dataset(samples, params, shuffle):
    """
    - Convert samples into a batched TensorFlow dataset
    - Model inputs:
        - motion: (batch_size, time_steps, 1)
        - struct: (batch_size, num_struct_features)
    - Model target:
        - drift: (batch_size, 1)
    - GM histories may have diff durations, so shorter histories are padded to the longest sequence within each batch
    """

    def gen():
        """
        - Generate individual training samples from stored metadata and GM acceleration histories
        """
        for s in samples:
            # Support synthetic samples containing acceleration arrays directly
            if "motion" in s:
                motion = np.asarray(s["motion"], dtype=np.float32)
            # Load actual GM histories from processed .npy files
            elif "motion_path" in s:
                motion_path = Path(s["motion_path"])
                # Resolve relative paths from the project root
                if not motion_path.is_absolute():
                    motion_path = PROJECT_ROOT / motion_path
                motion = np.asarray(
                    load_motion(str(motion_path)),
                    dtype=np.float32
                )
            else:
                raise KeyError(
                    "Sample must contain either 'motion' or 'motion_path'."
                )
            # Convert the acceleration sequence to shape (time_steps, 1)
            motion = motion[:, None]
            # Convert structural parameters and target IDR to float32
            struct = np.asarray(s["struct"], dtype=np.float32)
            drift = np.array([s["drift"]], dtype=np.float32)
            # Return the two model inputs and corresponding target
            yield (
                {
                    "motion": motion,
                    "struct": struct
                },
                drift
            )

    # Define the expected shape and data type of each sample. None allows GM histories to have variable lengths.
    signature = (
        {
            "motion": tf.TensorSpec((None, 1), tf.float32),
            "struct": tf.TensorSpec(
                (params.num_struct_features,),
                tf.float32
            )
        },
        tf.TensorSpec((1,), tf.float32)
    )

    # Create a TensorFlow dataset from the Python sample generator
    ds = tf.data.Dataset.from_generator(
        gen,
        output_signature=signature
    )

    # Randomize training sample order while keeping evaluation order fixed. Limit the shuffle buffer to avoid excessive memory consumption
    if shuffle:
        ds = ds.shuffle(
            buffer_size=min(len(samples), 2048),
            seed=230,
            reshuffle_each_iteration=True
        )

    # Define padding values for variable-length input sequences. Structural feature vectors and IDR targets already have fixed lengths
    pad = (
        {
            "motion": tf.constant(PAD_VALUE, tf.float32),
            "struct": tf.constant(0.0, tf.float32)
        },
        tf.constant(0.0, tf.float32)
    )

    # Combine samples into batches and pad ground-motion histories
    ds = ds.padded_batch(
        params.batch_size,
        padding_values=pad
    )

    # Prepare upcoming batches while the model processes the current batch
    return ds.prefetch(tf.data.AUTOTUNE)
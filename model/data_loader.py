# input shapes, batching, and preprocessing

import os
import pickle

import numpy as np
import tensorflow as tf

# Value used to pad shorter ground motions. The Masking layer skips these steps.
# A sentinel is used instead of 0, because real records can contain exact zeros.
PAD_VALUE = -999.0


def make_dummy_samples(n_buildings, n_records, num_struct, seed):
    """Fake data for testing the pipeline. NOT physically meaningful."""
    rng = np.random.default_rng(seed)
    samples = []
    for b in range(n_buildings):
        struct = rng.normal(size=num_struct)
        for r in range(n_records):
            T = rng.integers(300, 600)
            t = np.linspace(0, 10, T)
            amp = rng.uniform(0.1, 1.0)
            motion = (amp * np.sin(2 * np.pi * rng.uniform(0.5, 3) * t) * np.exp(-0.3 * t)
                      + 0.05 * rng.normal(size=T))
            drift = amp * (1 + 0.2 * struct[0]) * 2.0  # fake drift, in %
            samples.append(dict(motion=motion, struct=struct, drift=drift,
                                building_id=b, record_id=r))
    return samples


def load_samples(split, params, data_dir="data/processed"):
    """Returns a list of sample dicts for 'train', 'dev', or 'test'."""
    if params.use_dummy_data:
        seed = {"train": 0, "dev": 1, "test": 2}[split]
        n_buildings = 10 if split == "train" else 3
        return make_dummy_samples(n_buildings, 40, params.num_struct_features, seed)
    with open(os.path.join(data_dir, f"{split}.pkl"), "rb") as f:
        return pickle.load(f)


def make_dataset(samples, params, shuffle):
    """Turns sample dicts into a batched tf.data.Dataset, padding motions to equal length."""
    def gen():
        for s in samples:
            yield ({"motion": np.asarray(s["motion"], np.float32)[:, None],
                    "struct": np.asarray(s["struct"], np.float32)},
                   np.array([s["drift"]], np.float32))

    signature = ({"motion": tf.TensorSpec((None, 1), tf.float32),
                  "struct": tf.TensorSpec((params.num_struct_features,), tf.float32)},
                 tf.TensorSpec((1,), tf.float32))
    ds = tf.data.Dataset.from_generator(gen, output_signature=signature)
    if shuffle:
        ds = ds.shuffle(len(samples), seed=230, reshuffle_each_iteration=True)
    pad = ({"motion": tf.constant(PAD_VALUE, tf.float32),
            "struct": tf.constant(0.0, tf.float32)},
           tf.constant(0.0, tf.float32))
    ds = ds.padded_batch(params.batch_size, padding_values=pad)
    return ds.prefetch(tf.data.AUTOTUNE)
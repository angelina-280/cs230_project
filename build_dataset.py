"""Convert raw data (EPFL / CESMD / OpenSees) into data/processed/{train,dev,test}.pkl"""
import os
import pickle
import random


def load_raw_samples():
    """TODO: parse your raw data into a list of dicts, each with:
        motion      : 1D numpy array of ground acceleration (e.g. in g)
        struct      : 1D numpy array, e.g. [n_stories, T1, height, stiffness, strength]
        drift       : max interstory drift ratio (%)
        building_id : which building
        record_id   : which earthquake record (same ID across scale levels/buildings)
    Also: standardize struct features and scale motions using TRAIN-set statistics.
    """
    raise NotImplementedError


def split_by_record(samples, seed=230):
    """60/20/20 split grouped by record, so all scale levels of a record stay together."""
    records = sorted({s["record_id"] for s in samples})
    random.Random(seed).shuffle(records)
    n = len(records)
    train_r = set(records[: int(0.6 * n)])
    dev_r = set(records[int(0.6 * n): int(0.8 * n)])
    splits = {"train": [], "dev": [], "test": []}
    for s in samples:
        if s["record_id"] in train_r:
            splits["train"].append(s)
        elif s["record_id"] in dev_r:
            splits["dev"].append(s)
        else:
            splits["test"].append(s)
    return splits


if __name__ == "__main__":
    os.makedirs("data/processed", exist_ok=True)
    splits = split_by_record(load_raw_samples())
    for name, samples in splits.items():
        with open(f"data/processed/{name}.pkl", "wb") as f:
            pickle.dump(samples, f)
        print(f"{name}: {len(samples)} samples")
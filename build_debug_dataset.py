"""Create nested Guan same-data overfitting experiments B, C, D.
B: 1 building x 10 GMs
C: 10 buildings x 1 GM
D: 10 buildings x 10 GMs
Run from the CS230 repository root. Only load trusted local pickle files.
No original data, code, or base experiment is modified.
"""
import argparse
import csv
import json
import pickle
import re
from pathlib import Path

import numpy as np


def numeric_key(value):
    return int(re.search(r'\d+$', value).group())


def spread_indices(features, count, anchor):
    """Greedy farthest-point selection in standardized feature space."""
    x = np.asarray(features, dtype=float)
    scale = x.std(axis=0)
    x = (x - x.mean(axis=0)) / np.where(scale > 1e-12, scale, 1.0)
    chosen = [int(anchor)]
    distances = np.linalg.norm(x - x[anchor], axis=1)
    while len(chosen) < count:
        distances[chosen] = -1
        nxt = int(np.argmax(distances))
        if distances[nxt] <= 1e-10:
            raise ValueError('Not enough distinct feature vectors for selection.')
        chosen.append(nxt)
        distances = np.minimum(distances, np.linalg.norm(x - x[nxt], axis=1))
    return chosen


def write_csv(path, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', default='data/processed/Guan')
    p.add_argument('--base-params', default='experiments/base_model/params.json')
    p.add_argument('--tag', default='Guan_debug')
    p.add_argument('--epochs', type=int, default=200)
    p.add_argument('--features', type=int, choices=(39, 44), default=None,
                   help='Optional expected feature count; otherwise detect automatically.')
    args = p.parse_args()
    if args.epochs < 1 or not re.fullmatch(r'[A-Za-z0-9_-]+', args.tag):
        p.error('Positive epochs and a simple alphanumeric tag required.')
    if args.tag.lower() == 'guan':
        p.error('Use a debug tag, not Guan.')
    root = Path.cwd()
    source = Path(args.source).resolve()
    base = json.loads(Path(args.base_params).read_text())
    data_root = root / 'data' / 'processed' / args.tag
    exp_root = root / 'experiments' / args.tag
    if data_root.exists() or exp_root.exists():
        raise FileExistsError('Debug output already exists. Choose a new --tag to avoid overwriting.')
    with (source / 'train.pkl').open('rb') as f:
        samples = pickle.load(f)
    if not isinstance(samples, (list, tuple)) or not samples:
        raise ValueError('Expected a nonempty list of Guan sample dictionaries.')
    # Check original split isolation using only IDs, not held-out targets.
    split_ids = {}
    for split in ('train', 'dev', 'test'):
        if split == 'train':
            rows = samples
        else:
            with (source / f'{split}.pkl').open('rb') as f:
                rows = pickle.load(f)
        split_ids[split] = {r['record_id'] for r in rows}
        del rows
    for a, b in [('train','dev'), ('train','test'), ('dev','test')]:
        if split_ids[a] & split_ids[b]:
            raise ValueError(f'Original GM split leakage: {a} / {b}')

    pairs, structs, paths = {}, {}, {}
    for row in samples:
        if row.get('source_id') != 'Guan':
            raise ValueError('Expected original Guan-only samples.')
        b, g = row['building_id'], row['record_id']
        if (b, g) in pairs:
            raise ValueError(f'Duplicate pair: {b}, {g}')
        x = np.asarray(row['struct'], dtype=np.float32).reshape(-1)
        y = float(row['drift'])
        if not np.isfinite(x).all() or not np.isfinite(y) or y < 0:
            raise ValueError(f'Invalid features or IDR: {b}, {g}')
        if b in structs and not np.array_equal(structs[b], x):
            raise ValueError(f'Inconsistent structural features: {b}')
        structs[b] = x
        motion = Path(row['motion_path'])
        if not motion.is_absolute():
            motion = root / motion
        if not motion.is_file():
            motion = source / 'motions' / f'{g}.npy'
        if not motion.is_file():
            raise FileNotFoundError(motion)
        motion = motion.resolve()
        if g in paths and paths[g] != motion:
            raise ValueError(f'Inconsistent motion path: {g}')
        paths[g] = motion
        pairs[b, g] = row
    feature_count = len(next(iter(structs.values())))
    if any(len(x) != feature_count for x in structs.values()):
        raise ValueError('Inconsistent structural input dimensions.')
    if feature_count not in (39, 44):
        raise ValueError(f'Expected 39 or 44 features; found {feature_count}.')
    if args.features is not None and feature_count != args.features:
        raise ValueError(f'Expected {args.features} features; found {feature_count}. Check the source pickles.')
    print(f'Using {feature_count} structural input features.')
    for split in ('dev', 'test'):
        with (source / f'{split}.pkl').open('rb') as f:
            rows = pickle.load(f)
        if not rows or any(np.asarray(r['struct']).size != feature_count for r in rows):
            raise ValueError(f'Original {split}.pkl has missing or inconsistent feature dimensions.')
        del rows

    # Select real GMs with diverse peak accelerations and sequence durations.
    gm_ids = sorted(paths, key=numeric_key)
    gm_features = []
    gm_info = {}
    for g in gm_ids:
        a = np.load(paths[g], allow_pickle=False).reshape(-1)
        if not len(a) or not np.isfinite(a).all() or np.any(a == -999.0):
            raise ValueError(f'Invalid acceleration values: {g}')
        peak = float(np.max(np.abs(a)))
        gm_info[g] = (peak, len(a))
        gm_features.append([np.log(max(peak, 1e-12)), np.log(len(a))])
    gm_features = np.asarray(gm_features)
    anchor_g = np.argmin(np.abs(gm_features[:, 0] - np.median(gm_features[:, 0])))
    chosen_g = [gm_ids[i] for i in spread_indices(gm_features, 10, anchor_g)]

    # Select complete building rows and distinguishable structural vectors.
    building_ids = sorted((b for b in structs if all((b, g) in pairs for g in chosen_g)), key=numeric_key)
    if len(building_ids) < 10:
        raise ValueError('Fewer than 10 buildings have all selected GMs.')
    # Choose a representative building without assuming a fixed feature ordering.
    # Among the closest 10% to the standardized feature centroid, prefer IDR variation.
    features = np.stack([structs[b] for b in building_ids])
    scale = features.std(axis=0)
    standardized = (features - features.mean(axis=0)) / np.where(scale > 1e-12, scale, 1.0)
    distances = np.linalg.norm(standardized, axis=1)
    candidates = np.argsort(distances, kind='stable')[:max(1, int(np.ceil(len(building_ids) * 0.10)))]
    anchor_b = max(candidates, key=lambda i: np.std([pairs[building_ids[i], g]['drift'] for g in chosen_g]))
    chosen_b = [building_ids[i] for i in spread_indices(features, 10, anchor_b)]

    plan = {'B': (chosen_b[:1], chosen_g), 'C': (chosen_b, chosen_g[:1]), 'D': (chosen_b, chosen_g)}
    print(f'Original train: {len(samples):,} samples, {len(structs)} buildings, {len(paths)} GMs')
    print('Selected buildings:', ', '.join(chosen_b))
    print('Selected GMs:', ', '.join(chosen_g))
    print('B building:', chosen_b[0], '| C GM:', chosen_g[0])

    for name, (bs, gs) in plan.items():
        dst = data_root / name
        exp = exp_root / name
        dst.mkdir(parents=True)
        exp.mkdir(parents=True)
        subset, truth = [], []
        for b in bs:
            for g in gs:
                row = dict(pairs[b, g])
                row['motion_path'] = str(paths[g])
                subset.append(row)
                truth.append({'building_id': b, 'record_id': g,
                              'actual_idr': float(row['drift']),
                              'actual_idr_percent': 100 * float(row['drift']),
                              'processed_peak_abs_accel': gm_info[g][0],
                              'n_timesteps': gm_info[g][1]})
        # Intentional same-data evaluation. Never report these as held-out scores.
        for split in ('train', 'dev', 'test'):
            with (dst / f'{split}.pkl').open('wb') as f:
                pickle.dump(subset, f, protocol=pickle.HIGHEST_PROTOCOL)
        write_csv(dst / 'ground_truth.csv', truth)
        y = np.array([r['actual_idr'] for r in truth])
        winners = {b: max(gs, key=lambda g: pairs[b, g]['drift']) for b in bs} if len(gs) > 1 else {}
        info = {'experiment': name, 'intentional_same_data_evaluation': True,
                'source': str(source), 'buildings': bs, 'records': gs,
                'n_samples': len(subset), 'num_struct_features': feature_count,
                'target': 'maximum IDR ratio, unmodified',
                'target_mean': float(y.mean()), 'target_std': float(y.std()),
                'constant_median_mae': float(np.abs(y - np.median(y)).mean()),
                'constant_mean_rmse': float(np.sqrt(np.mean((y - y.mean())**2))),
                'actual_governing_gm': winners,
                'n_distinct_governing_gms': len(set(winners.values()))}
        (dst / 'manifest.json').write_text(json.dumps(info, indent=2))
        # Preserve original normalization metadata if the loader needs it.
        norm = source / 'normalization.json'
        if norm.is_file():
            (dst / norm.name).write_bytes(norm.read_bytes())
        params = dict(base)
        params.update(data_dir=str(dst.relative_to(root)), use_dummy_data=False,
                      num_struct_features=feature_count, batch_size=5 if name in ('B','C') else 10,
                      num_epochs=args.epochs, dropout=0.0)
        # Override inherited data sources so that only the selected Guan debugging subset is loaded.
        params["data_sources"] = [
            {
                "name": "Guan",
                "data_dir": params["data_dir"]
            }
        ]
        (exp / 'params.json').write_text(json.dumps(params, indent=4) + '\n')
        print(f'\n{name}: {len(bs)} buildings x {len(gs)} GMs = {len(subset)} samples')
        print(f'  IDR range: {y.min():.6g} to {y.max():.6g}; median baseline MAE: {info["constant_median_mae"]:.6g}')
        if winners:
            print('  Distinct true governing GMs:', info['n_distinct_governing_gms'])
        if y.std() < 1e-10:
            print('  WARNING: nearly constant target; weak diagnostic.')
        if name == 'D' and info['n_distinct_governing_gms'] < 2:
            print('  WARNING: same GM governs every building; top-1 alone is weak.')
        print(f'  python train.py --model_dir {exp.relative_to(root)}')
        print(f'  python evaluate.py --model_dir {exp.relative_to(root)}')


if __name__ == '__main__':
    main()

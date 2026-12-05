"""Evaluate intentional same-data Guan overfitting experiments (not held-out scores).
Run from the repository root. Uses the shared model/data_loader.py and utils.py.
"""
import argparse
import csv
import json
import logging
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
EXPECTED = {'B': (1, 10, 10), 'C': (10, 1, 10), 'D': (10, 10, 100)}


def load_debug_experiment(model_dir):
    """Force one debug source in memory; validate manifest before reading pickles."""
    from reference.Iterations.utils import Params
    from model.data_loader import load_samples

    exp = Path(model_dir).expanduser().resolve()
    if exp.parent.parent != ROOT / 'experiments' or exp.name not in EXPECTED:
        raise ValueError('Use experiments/<debug_tag>/B, C or D.')
    data = ROOT / 'data' / 'processed' / exp.parent.name / exp.name
    manifest = json.loads((data / 'manifest.json').read_text())
    nb, ng, n = EXPECTED[exp.name]
    buildings = manifest['buildings']
    records = manifest['records']
    if (manifest.get('intentional_same_data_evaluation') is not True
            or manifest.get('experiment') != exp.name
            or manifest.get('n_samples') != n
            or len(buildings) != nb or len(set(buildings)) != nb
            or len(records) != ng or len(set(records)) != ng):
        raise ValueError('Manifest does not describe the expected debug subset.')
    d = manifest['num_struct_features']
    if d not in (39, 44):
        raise ValueError(f'Unexpected feature count: {d}')
    params = Params(str(exp / 'params.json'))
    if params.num_struct_features != d:
        raise ValueError('params.json feature count disagrees with manifest.')
    if params.use_dummy_data:
        raise ValueError('Debug experiment must use real Guan data.')
    # Do not modify any JSON file or inherit Guan-full/SMC/AutoSDA sources.
    params.data_dir = str(data.relative_to(ROOT))
    params.data_sources = [{'name': 'Guan', 'data_dir': params.data_dir}]
    expected_pairs = {(b, g) for b in buildings for g in records}
    splits, signature = {}, None
    for split in ('train', 'dev', 'test'):
        rows = load_samples(split, params)
        keys = {(s['building_id'], s['record_id']) for s in rows}
        if len(rows) != n or keys != expected_pairs:
            raise ValueError(f'{split}: expected exactly {n} selected pairs.')
        current = {}
        for s in rows:
            x = np.asarray(s['struct'], dtype=np.float32)
            y = float(s['drift'])
            if (s.get('source_id') != 'Guan' or s.get('dataset_source') != 'Guan'
                    or x.shape != (d,) or not np.isfinite(x).all()
                    or not np.isfinite(y) or y < 0):
                raise ValueError(f'Invalid sample in {split}: {s["building_id"]}, {s["record_id"]}')
            motion = Path(s['motion_path']).resolve()
            if not motion.is_file():
                raise FileNotFoundError(motion)
            current[(s['building_id'], s['record_id'])] = (x.tobytes(), y, str(motion))
        if signature is None:
            signature = current
        elif current != signature:
            raise ValueError('Debug train/dev/test samples must be identical.')
        splits[split] = rows
    return exp, params, manifest, splits


def run_directory(exp, run_tag=None):
    if run_tag is None:
        return exp
    if not re.fullmatch(r"[A-Za-z0-9_-]+", run_tag):
        raise ValueError("Run tag must contain only letters, digits, underscores or hyphens.")
    return exp / "runs" / run_tag


def predict_idrs(model, samples, params, target_scale=1.0):
    """Use the shared non-shuffled batching pipeline, check target/order agreement."""
    from model.data_loader import make_dataset
    actual = np.asarray([s['drift'] for s in samples], dtype=np.float64)
    pred, observed = [], []
    for inputs, labels in make_dataset(samples, params, shuffle=False):
        p = np.asarray(model(inputs, training=False), dtype=np.float64).reshape(-1)
        y = np.asarray(labels, dtype=np.float64).reshape(-1)
        if p.shape != y.shape:
            raise ValueError('Model must output one IDR per sample.')
        pred.extend(p)
        observed.extend(y)
    pred, observed = np.asarray(pred), np.asarray(observed)
    if observed.shape != actual.shape or not np.allclose(observed, actual, rtol=1e-6, atol=1e-9):
        raise ValueError('Non-shuffled loader labels do not match stored IDRs/order.')
    if pred.shape != actual.shape or not np.isfinite(pred).all():
        raise ValueError('Invalid model predictions.')
    if not np.isfinite(target_scale) or target_scale <= 0:
        raise ValueError("Target scale must be positive and finite.")
    return actual, pred / target_scale


def ranks(a):
    """Average ranks for ties; no scipy dependency."""
    a = np.asarray(a)
    order = np.argsort(a, kind='stable')
    out = np.empty(len(a), dtype=float)
    i = 0
    while i < len(a):
        j = i + 1
        while j < len(a) and a[order[j]] == a[order[i]]:
            j += 1
        out[order[i:j]] = (i + j + 1) / 2
        i = j
    return out


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    if len(ra) < 2 or np.std(ra) == 0 or np.std(rb) == 0:
        return None
    return float(np.corrcoef(ra, rb)[0, 1])


def compute_metrics(samples, actual, predicted):
    actual, predicted = np.asarray(actual, dtype=float), np.asarray(predicted, dtype=float)
    if actual.shape != (len(samples),) or predicted.shape != actual.shape or not len(samples):
        raise ValueError('Expected one actual and predicted IDR per sample.')
    error = predicted - actual
    mae = float(np.mean(np.abs(error)))
    mse = float(np.mean(error ** 2))
    rmse = float(np.sqrt(mse))
    baseline = float(np.mean(np.abs(actual - np.median(actual))))
    sd = float(np.std(actual))
    by_building = {}
    for i, s in enumerate(samples):
        by_building.setdefault(s['building_id'], []).append(i)
    ranking = []
    for building, ii in sorted(by_building.items()):
        if len(ii) < 2:
            continue  # Experiment C has no per-building ranking problem.
        # Record ID is a deterministic tie-breaker for predicted rankings.
        order = sorted(ii, key=lambda i: (-predicted[i], samples[i]['record_id']))
        best = max(actual[ii])
        true_indices = [i for i in ii if actual[i] == best]
        true_gms = [samples[i]['record_id'] for i in true_indices]
        chosen = order[0]
        ranked3 = order[:3]
        ranking.append({
            'building_id': building,
            'actual_governing_gms': ';'.join(sorted(true_gms)),
            'predicted_governing_gm': samples[chosen]['record_id'],
            'top1_hit': int(chosen in true_indices),
            'top3_hit': int(any(i in true_indices for i in ranked3)),
            'spearman': spearman(actual[ii], predicted[ii]),
            'actual_max_idr': float(best),
            'actual_idr_at_predicted_gm': float(actual[chosen]),
            'governing_idr_shortfall': float(best - actual[chosen]),
        })
    correlations = [r['spearman'] for r in ranking if r['spearman'] is not None]
    metrics = {
        'mse': mse, 'mae': mae, 'rmse': rmse,
        'max_abs_error': float(np.max(np.abs(error))),
        'median_baseline_mae': baseline,
        'mae_improvement_percent': 100 * (1 - mae / baseline) if baseline > 0 else None,
        'normalized_rmse': rmse / sd if sd > 0 else None,
        'r2': 1 - mse / sd**2 if sd > 0 else None,
        'actual_std': sd, 'predicted_std': float(np.std(predicted)),
        'negative_predictions': int(np.sum(predicted < 0)),
        'top1': float(np.mean([r['top1_hit'] for r in ranking])) if ranking else None,
        'top3': float(np.mean([r['top3_hit'] for r in ranking])) if ranking else None,
        'spearman': float(np.mean(correlations)) if correlations else None,
        'n_ranked_buildings': len(ranking), 'n_valid_spearman': len(correlations),
        'mean_governing_idr_shortfall': float(np.mean([r['governing_idr_shortfall'] for r in ranking])) if ranking else None,
    }
    return metrics, ranking


def write_json(path, values):
    path.write_text(json.dumps(values, indent=4, allow_nan=False) + '\n')


def write_csv(path, rows):
    if not rows:
        return
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def make_plots(exp, actual, predicted, samples, experiment=None):
    experiment = experiment or exp.name
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
    except ImportError:
        print('Matplotlib not installed; skipping plots. CSV and JSON are available.')
        return
    fig, ax = plt.subplots(figsize=(6, 5))
    a, p = 100 * actual, 100 * predicted
    lo, hi = min(a.min(), p.min()), max(a.max(), p.max())
    ax.scatter(a, p, s=24, alpha=.8)
    ax.plot([lo, hi], [lo, hi], '--', label='1:1')
    ax.set(xlabel='Actual IDR (%)', ylabel='Predicted IDR (%)', title=f'{experiment}: same-data predictions')
    ax.legend(); fig.tight_layout(); fig.savefig(exp / 'debug_actual_vs_predicted.png', dpi=180); plt.close(fig)
    fig, ax = plt.subplots(figsize=(9, 4))
    order = sorted(range(len(samples)), key=lambda i: (samples[i]['building_id'], samples[i]['record_id']))
    ax.plot(np.arange(len(order)), a[order], 'o-', label='Actual', markersize=3)
    ax.plot(np.arange(len(order)), p[order], 'o-', label='Predicted', markersize=3)
    if len(order) <= 10:
        key = 'building_id' if experiment == 'C' else 'record_id'
        ax.set_xticks(range(len(order)), [samples[i][key] for i in order], rotation=45, ha='right')
    ax.set(xlabel='Building–GM sample', ylabel='IDR (%)', title=f'{experiment}: actual and predicted responses')
    ax.legend(); fig.tight_layout(); fig.savefig(exp / 'debug_idr_by_sample.png', dpi=180); plt.close(fig)
    history = exp / 'debug_history.csv'
    if history.is_file():
        with history.open(newline='') as f:
            rows = list(csv.DictReader(f))
        if rows:
            fig, ax = plt.subplots(figsize=(7, 4))
            for key, label in [('train_loss', 'Training MSE'), ('mse', 'Same-data evaluation MSE')]:
                xx = [int(r['epoch']) for r in rows if r.get(key) and float(r[key]) > 0]
                yy = [float(r[key]) for r in rows if r.get(key) and float(r[key]) > 0]
                if xx:
                    ax.semilogy(xx, yy, label=label)
            ax.set(xlabel='Epoch', ylabel='MSE', title=f'{experiment}: loss history')
            if ax.lines:
                ax.legend()
            fig.tight_layout(); fig.savefig(exp / 'debug_loss.png', dpi=180); plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model_dir', required=True)
    parser.add_argument('--run-tag', default=None, help='Evaluate a separately saved run.')
    parser.add_argument('--checkpoint', choices=('best', 'last'), default='best')
    args = parser.parse_args()
    import tensorflow as tf
    exp, params, manifest, splits = load_debug_experiment(args.model_dir)
    experiment = exp.name
    exp = run_directory(exp, args.run_tag)
    config_path = exp / 'debug_run_config.json'
    if not config_path.is_file():
        raise FileNotFoundError(config_path)
    config = json.loads(config_path.read_text())
    target_scale = float(config.get('target_scale', 1.0))
    checkpoint = exp / f'debug_{args.checkpoint}.keras'
    model = tf.keras.models.load_model(str(checkpoint), compile=False)
    samples = splits['test']  # intentionally identical to train/dev
    actual, predicted = predict_idrs(model, samples, params, target_scale)
    metrics, ranking = compute_metrics(samples, actual, predicted)
    write_json(exp / 'debug_metrics.json', {'experiment': experiment, 'same_data': True, 'checkpoint': checkpoint.name, 'target_scale': target_scale, **metrics})
    rows = []
    for s, a, p in zip(samples, actual, predicted):
        rows.append({'building_id': s['building_id'], 'record_id': s['record_id'], 'actual_idr': a,
                     'predicted_idr': p, 'error_idr': p-a, 'absolute_error_idr': abs(p-a),
                     'actual_idr_percent': 100*a, 'predicted_idr_percent': 100*p})
    write_csv(exp / 'debug_predictions.csv', rows)
    write_csv(exp / 'debug_governing_gms.csv', ranking)
    make_plots(exp, actual, predicted, samples, experiment)
    print(f'\nExperiment {experiment}: {len(samples)} SAME-DATA samples; {checkpoint.name}')
    for k, v in metrics.items():
        print(f'{k}: {"N/A" if v is None else format(v, ".6g")}')
    print('Top-1/top-3 are fractions (1.0 = 100%). These are memorization scores, not generalization.')
    print(f'Training target scale: {target_scale:g}; reported metrics use original IDR ratios.')
    print(f'Outputs: {exp}')


if __name__ == '__main__':
    main()

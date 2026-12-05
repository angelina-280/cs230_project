"""Experiment F-diverse: response-diverse Guan training subset, fixed original dev GMs.
Run from cs230_project. Requires the working debug scripts and model/net_debug.py.
Never modifies source pickles, prior B/C/D/E results, or original model files.
"""
import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
import time
import numpy as np

from reference.Iterations.evaluate_debug import load_debug_experiment, predict_idrs, write_json, write_csv
from reference.Iterations.evaluate_heldout_debug import compare, ranking_summary

ROOT = Path(__file__).resolve().parent


def nested_gms(rows, initial):
    """Extend D's records by greedy max-min distance in log peak/length space."""
    paths = {}
    for s in rows:
        g = s['record_id']
        path = Path(s['motion_path']).resolve()
        if g in paths and paths[g] != path:
            raise ValueError(f'Inconsistent acceleration path: {g}')
        paths[g] = path
    ids = sorted(paths)
    x = []
    for g in ids:
        a = np.load(paths[g], allow_pickle=False).reshape(-1)
        if not a.size or not np.isfinite(a).all() or np.any(a == -999.):
            raise ValueError(f'Invalid acceleration: {g}')
        x.append([np.log(max(float(np.max(np.abs(a))), 1e-12)), np.log(len(a))])
    x = np.array(x)
    sd = x.std(axis=0)
    x = (x - x.mean(axis=0)) / np.where(sd > 1e-12, sd, 1.)
    chosen = [ids.index(g) for g in initial]
    if not chosen or len(set(chosen)) != len(chosen):
        raise ValueError('Initial GMs must be distinct and nonempty.')
    distance = np.min(np.linalg.norm(x[:, None, :] - x[chosen][None, :, :], axis=2), axis=1)
    while len(chosen) < len(ids):
        distance[chosen] = -1
        i = int(np.argmax(distance))
        chosen.append(i)
        distance = np.minimum(distance, np.linalg.norm(x - x[i], axis=1))
    return [ids[i] for i in chosen]



def governing_counts(rows, buildings, records):
    """Count exact governing labels; report ties rather than silently dropping them."""
    b_ids, g_ids = sorted(buildings), list(records)
    lookup = {(s['building_id'], s['record_id']): float(s['drift']) for s in rows}
    y = np.array([[lookup[b, g] for g in g_ids] for b in b_ids])
    if not np.isfinite(y).all() or (y < 0).any():
        raise ValueError('Invalid IDR labels.')
    winners = y == y.max(axis=1, keepdims=True)
    counts = Counter(g_ids[i] for i in y.argmax(axis=1))
    return counts, int(np.sum(winners.sum(axis=1) > 1))


def select_response_diverse(rows, buildings, order, initial, n):
    """Use training labels only; preserve D and greedily diversify governing labels.

    Maximize the number of different winners, then their entropy; break ties
    using F1's original peak/length diversity order. Exact ties are broken by
    record order and reported separately by governing_counts.
    """
    b_ids = sorted(buildings)
    lookup = {(s['building_id'], s['record_id']): float(s['drift']) for s in rows}
    matrix = np.array([[lookup[b, g] for g in order] for b in b_ids])
    if not np.isfinite(matrix).all() or (matrix < 0).any():
        raise ValueError('Invalid IDR labels.')
    chosen = [order.index(g) for g in initial]
    if len(set(chosen)) != len(chosen) or not len(chosen) <= n <= len(order):
        raise ValueError('Invalid initial records or requested subset size.')
    def score(idx):
        winners = matrix[:, idx].argmax(axis=1)
        counts = np.bincount(winners)
        p = counts[counts > 0] / len(b_ids)
        return (len(p), float(-np.sum(p * np.log(p))))
    while len(chosen) < n:
        candidates = [j for j in range(len(order)) if j not in chosen]
        best = max(candidates, key=lambda j: score(chosen + [j]))
        chosen.append(best)
    return [order[j] for j in chosen]


def check_grid(rows, buildings, records, reference):
    expected = {(b, g) for b in buildings for g in records}
    if len(rows) != len(expected) or {(s['building_id'], s['record_id']) for s in rows} != expected:
        raise ValueError('Missing or duplicate building/GM pairs.')
    for s in rows:
        x = np.asarray(s['struct'])
        y = float(s['drift'])
        if s.get('source_id') != 'Guan' or x.shape != (39,) or not np.isfinite(x).all() or not np.array_equal(x, reference[s['building_id']]) or not np.isfinite(y) or y < 0:
            raise ValueError(f'Invalid or changed sample: {s["building_id"]}/{s["record_id"]}')


def save_evaluation(out, name, samples, model, params, scale):
    actual, predicted = predict_idrs(model, samples, params, scale)
    metrics, model_rows, peak_rows, peak = compare(samples, actual, predicted)
    result = {'n_samples': len(samples), 'n_candidate_gms': len(peak),
              'model_regression': metrics, 'model_ranking': ranking_summary(model_rows),
              'processed_peak_ranking': ranking_summary(peak_rows)}
    write_json(out / f'{name}_metrics.json', result)
    write_csv(out / f'{name}_model_governing.csv', model_rows)
    write_csv(out / f'{name}_peak_governing.csv', peak_rows)
    write_csv(out / f'{name}_predictions.csv', [
        {'building_id': s['building_id'], 'record_id': s['record_id'],
         'actual_idr': float(y), 'predicted_idr': float(p), 'processed_peak': peak[s['record_id']]}
        for s, y, p in zip(samples, actual, predicted)])
    print(name, json.dumps(result, indent=2), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--train-gms', type=int, choices=(20,), default=20)
    p.add_argument('--audit-only', action='store_true', help='Print training-label audit; do not train or write outputs.')
    p.add_argument('--epochs', type=int, default=50)
    p.add_argument('--eval-every', type=int, default=5)
    args = p.parse_args()
    if min(args.epochs, args.eval_every) < 1:
        p.error('Positive epochs and eval frequency required.')
    import tensorflow as tf
    from model.data_loader import load_samples, make_dataset
    from model.net_debug import build_model
    from reference.Iterations.evaluate_debug import compute_metrics

    out = ROOT / 'experiments' / 'Guan_debug_39' / 'F_diverse' / f'{args.train_gms}GM_e{args.epochs}_eval{args.eval_every}'
    if out.exists() and not args.audit_only:
        raise FileExistsError(f'Output exists: {out}; preserve or rename before rerun.')
    _, params, manifest, splits = load_debug_experiment(ROOT / 'experiments/Guan_debug_39/D')
    buildings = set(manifest['buildings'])
    original = splits['train']
    reference = {s['building_id']: np.asarray(s['struct']) for s in original}
    # Fixed configuration used in D: fresh weights, not continued training.
    params.num_epochs = args.epochs
    params.batch_size = 10
    params.learning_rate = 0.001
    params.hidden_dim = 64
    params.num_layers = 1
    params.dropout = 0.0
    scale = 100.0
    if params.num_struct_features != 39:
        raise ValueError('Experiment F requires the original 39-feature Guan data.')
    params.data_dir = str(ROOT / 'data/processed/Guan')
    params.data_sources = [{'name': 'Guan', 'data_dir': params.data_dir}]
    train_all = load_samples('train', params)
    train_all = [s for s in train_all if s['building_id'] in buildings]
    dev = load_samples('dev', params)
    dev = [s for s in dev if s['building_id'] in buildings]
    train_ids = {s['record_id'] for s in train_all}
    dev_ids = {s['record_id'] for s in dev}
    if len(train_ids) != 144 or len(dev_ids) != 48 or train_ids & dev_ids:
        raise ValueError('Expected original disjoint 144/48 GM splits.')
    # Verify the original D pairs still match the main Guan training data.
    lookup = {(s['building_id'], s['record_id']): s for s in train_all}
    for s in original:
        current = lookup[(s['building_id'], s['record_id'])]
        if float(current['drift']) != float(s['drift']) or Path(current['motion_path']).resolve() != Path(s['motion_path']).resolve():
            raise ValueError('Original D labels or motion paths changed.')
    order = nested_gms(train_all, manifest['records'])
    check_grid(train_all, buildings, order, reference)
    check_grid(dev, buildings, dev_ids, reference)
    f1_config = ROOT / 'experiments/Guan_debug_39/F/20GM_e50_eval5/config.json'
    f1 = json.loads(f1_config.read_text())
    if set(f1['buildings']) != buildings or set(f1['dev_gms']) != dev_ids or len(set(f1['training_gms'])) != 20 or not set(f1['training_gms']) <= train_ids:
        raise ValueError('F1 configuration does not match the original data.')
    selected = select_response_diverse(train_all, buildings, order, manifest['records'], args.train_gms)
    chosen = set(selected)
    train = [s for s in train_all if s['record_id'] in chosen]
    check_grid(train, buildings, chosen, reference)
    if chosen & dev_ids:
        raise ValueError('Training/development GM overlap.')
    audit = {}
    for name, records in [('D_original', list(manifest['records'])), ('F1_original', f1['training_gms']),
                          ('all_original_train', order), ('F_diverse', selected)]:
        counts, ties = governing_counts(train_all, buildings, records)
        audit[name] = {'governing_counts': dict(counts), 'distinct_winners': len(counts), 'tied_buildings': ties}
    print('TRAINING-LABEL AUDIT (no development labels used for GM selection):', flush=True)
    print(json.dumps(audit, indent=2), flush=True)
    print('Selected training records:', ', '.join(selected), flush=True)
    if args.audit_only:
        print('Audit complete. No training or output files created.', flush=True)
        return
    if audit['F_diverse']['distinct_winners'] < 2:
        raise ValueError('Selected subset lacks governing diversity; inspect audit before training.')
    out.mkdir(parents=True)
    write_json(out / 'selection_audit.json', audit)
    write_json(out / 'config.json', {'training_gms': selected, 'selection_method': 'training-only greedy winner diversity and entropy, starting with D; peak/length order breaks ties', 'nested_order': order,
               'dev_gms': sorted(dev_ids), 'buildings': sorted(buildings), 'n_train': len(train),
               'n_dev': len(dev), 'target_scale': scale, 'gm_encoder': 'maxpool', 'seed': 230,
               'epochs': args.epochs, 'batch_size': 10, 'eval_every': args.eval_every,
               'learning_rate': 0.001, 'checkpoint_selection': 'minimum development MAE',
               'original_test_used': False})
    print(f'Train={len(train)} | dev={len(dev)} | scale=100 | maxpool | seed=230', flush=True)
    print('GPUs:', tf.config.list_physical_devices('GPU'), flush=True)
    tf.keras.utils.set_random_seed(230)
    ds = make_dataset(train, params, shuffle=True)
    ds = ds.map(lambda x, y: (x, y * tf.cast(scale, y.dtype)))
    ds = ds.apply(tf.data.experimental.assert_cardinality(math.ceil(len(train)/params.batch_size)))
    model = build_model(params)
    model.summary()
    # Reuse compiled inference instead of an eager recurrent loop per batch.
    @tf.function(reduce_retracing=True)
    def infer(inputs, training=False):
        return model(inputs, training=False)

    best = float('inf')
    start = time.perf_counter()
    with (out / 'history.csv').open('w', newline='') as stream:
        fields = ['epoch','train_mse','dev_mse','dev_mae','dev_top1','dev_top3','dev_spearman','train_seconds','eval_seconds','save_seconds']
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for epoch in range(1, args.epochs+1):
            t = time.perf_counter()
            history = model.fit(ds, epochs=1, verbose=0, shuffle=False)
            loss = float(history.history['loss'][0]) / scale**2
            if not math.isfinite(loss):
                raise ValueError('Nonfinite training MSE.')
            row = {'epoch': epoch, 'train_mse': loss, 'train_seconds': time.perf_counter()-t}
            if epoch == 1 or epoch % args.eval_every == 0 or epoch == args.epochs:
                t = time.perf_counter()
                a, y = predict_idrs(infer, dev, params, scale)
                m, _ = compute_metrics(dev, a, y)
                row.update({f'dev_{key}': m[key] for key in ('mse','mae','top1','top3','spearman')})
                row['eval_seconds'] = time.perf_counter()-t
                t = time.perf_counter()
                model.save(str(out / 'last.keras'))
                if m['mae'] < best:
                    best = m['mae']
                    model.save(str(out / 'best.keras'))
                    write_json(out / 'best_dev.json', {'epoch':epoch, **m})
                row['save_seconds'] = time.perf_counter()-t
            writer.writerow(row); stream.flush()
            print(' | '.join(f'{k}={v:.6g}' if isinstance(v, float) else f'{k}={v}' for k,v in row.items()), flush=True)
    print(f'Training complete: {time.perf_counter()-start:.1f} s', flush=True)
    # Report the fixed epoch endpoint and the dev-selected checkpoint separately.
    save_evaluation(out, 'last_dev', dev, infer, params, scale)
    best_model = tf.keras.models.load_model(str(out / 'best.keras'), compile=False)
    @tf.function(reduce_retracing=True)
    def best_infer(inputs, training=False):
        return best_model(inputs, training=False)
    save_evaluation(out, 'best_dev', dev, best_infer, params, scale)
    save_evaluation(out, 'best_train', train, best_infer, params, scale)
    print('Outputs:', out, flush=True)


if __name__ == '__main__':
    main()

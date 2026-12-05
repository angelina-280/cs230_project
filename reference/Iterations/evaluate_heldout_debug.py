"""Evaluate D's frozen checkpoint on unseen Guan development GMs.
Place in the CS230 repository root. Never train or write to source data.
Uses the existing scaled evaluate_debug.py and shared data loader.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from reference.Iterations.evaluate_debug import (load_debug_experiment, run_directory, predict_idrs,
                            compute_metrics, write_csv, write_json)

ROOT = Path(__file__).resolve().parent


def ranking_summary(rows):
    relative = [r['governing_idr_shortfall'] / r['actual_max_idr']
                for r in rows if r['actual_max_idr'] > 0]
    rho = [r['spearman'] for r in rows if r['spearman'] is not None]
    return {
        'top1': float(np.mean([r['top1_hit'] for r in rows])),
        'top3': float(np.mean([r['top3_hit'] for r in rows])),
        'spearman': float(np.mean(rho)) if rho else None,
        'mean_governing_idr_shortfall': float(np.mean([r['governing_idr_shortfall'] for r in rows])),
        'mean_relative_shortfall_percent': 100 * float(np.mean(relative)) if relative else None,
    }


def compare(samples, actual, predicted):
    # Rank by the peak of the same processed acceleration arrays the LSTM sees.
    # These scores are not IDR estimates; do not report regression errors for them.
    peak = {}
    for s in samples:
        g = s['record_id']
        if g not in peak:
            a = np.load(s['motion_path'], allow_pickle=False)
            if not a.size or not np.isfinite(a).all() or np.any(a == -999.):
                raise ValueError(f'Invalid processed acceleration: {g}')
            peak[g] = float(np.max(np.abs(a)))
    scores = np.asarray([peak[s['record_id']] for s in samples])
    metrics, model_rows = compute_metrics(samples, actual, predicted)
    _, peak_rows = compute_metrics(samples, actual, scores)
    return metrics, model_rows, peak_rows, peak


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model_dir', default='experiments/Guan_debug_39/D')
    parser.add_argument('--run-tag', default='maxpool_scale100')
    args = parser.parse_args()
    import tensorflow as tf
    from model.data_loader import load_samples

    exp, params, manifest, splits = load_debug_experiment(args.model_dir)
    if exp.name != 'D':
        raise ValueError('This held-out check expects Experiment D.')
    run = run_directory(exp, args.run_tag)
    config = json.loads((run / 'debug_run_config.json').read_text())
    if config.get('same_data') is not True or config.get('num_struct_features') != params.num_struct_features:
        raise ValueError('Checkpoint configuration does not match debug data.')
    scale = float(config['target_scale'])
    checkpoint = run / 'debug_best.keras'
    model = tf.keras.models.load_model(str(checkpoint), compile=False)
    params.batch_size = int(config['batch_size'])

    # Keep the very same buildings, but use all original development records.
    # No original test data is loaded by this section or used for model selection.
    train = splits['train']
    buildings = set(manifest['buildings'])
    train_gms = set(manifest['records'])
    reference = {s['building_id']: np.asarray(s['struct']) for s in train}
    source = ROOT / 'data' / 'processed' / 'Guan'
    params.data_dir = str(source)
    params.data_sources = [{'name': 'Guan', 'data_dir': str(source)}]
    dev_all = load_samples('dev', params)
    dev_gms = {s['record_id'] for s in dev_all}
    if len(dev_gms) != 48 or train_gms & dev_gms:
        raise ValueError('Expected 48 original development GMs, disjoint from debug training GMs.')
    dev = [s for s in dev_all if s['building_id'] in buildings]
    del dev_all
    expected = {(b, g) for b in buildings for g in dev_gms}
    if len(dev) != len(expected) or {(s['building_id'], s['record_id']) for s in dev} != expected:
        raise ValueError('Development subset is missing pairs or contains duplicates.')
    for s in dev:
        if s.get('source_id') != 'Guan' or not np.array_equal(np.asarray(s['struct']), reference[s['building_id']]):
            raise ValueError('Development structural inputs differ from debug training inputs.')
        if not np.isfinite(s['drift']) or s['drift'] < 0:
            raise ValueError('Invalid development IDR.')

    out = run / 'heldout_dev'
    if out.exists():
        raise FileExistsError(f'{out} already exists; preserve or rename it before rerunning.')
    results = {}
    # Compare the same frozen checkpoint on seen vs. unseen GMs.
    for name, samples in [('seen_train', train), ('unseen_dev', dev)]:
        print(f'\n{name}: {len(samples)} samples; {len(set(s["record_id"] for s in samples))} candidate GMs/building', flush=True)
        actual, predicted = predict_idrs(model, samples, params, scale)
        metrics, model_rows, peak_rows, peak = compare(samples, actual, predicted)
        results[name] = {'n_samples': len(samples), 'n_buildings': len(buildings),
                         'n_candidate_gms': len(peak), 'model_regression': metrics,
                         'model_ranking': ranking_summary(model_rows),
                         'processed_peak_ranking': ranking_summary(peak_rows)}
        print(json.dumps(results[name], indent=2), flush=True)
        if not out.exists():
            out.mkdir()
        write_csv(out / f'{name}_model_governing.csv', model_rows)
        write_csv(out / f'{name}_peak_governing.csv', peak_rows)
        write_csv(out / f'{name}_predictions.csv', [
            {'building_id': s['building_id'], 'record_id': s['record_id'],
             'actual_idr': float(a), 'predicted_idr': float(p), 'processed_peak': peak[s['record_id']]}
            for s, a, p in zip(samples, actual, predicted)])
    write_json(out / 'comparison.json', {'checkpoint': str(checkpoint), 'target_scale': scale,
               'development_only': True, 'same_buildings': sorted(buildings), **results})
    print(f'\nOutputs: {out}\nTop-1/top-3 are fractions. All IDR errors use original ratios.')


if __name__ == '__main__':
    main()

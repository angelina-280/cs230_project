"""Read-only diagnostics for Guan Experiment B's trained LSTM.

Place beside train_debug.py and evaluate_debug.py in the repository root.
Run: python inspect_lstm_debug.py
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def describe_vectors(name, vectors):
    x = np.asarray(vectors, dtype=np.float64)
    distances = np.linalg.norm(x[:, None, :] - x[None, :, :], axis=-1)
    mean_norm = np.linalg.norm(x, axis=1).mean()
    print(f'\n{name}')
    print('Shape:', x.shape)
    print(f'Mean vector norm: {mean_norm:.6e}')
    print(f'Mean feature SD: {x.std(axis=0).mean():.6e}')
    print(f'Max feature SD: {x.std(axis=0).max():.6e}')
    print(f'Max pairwise distance: {distances.max():.6e}')
    if mean_norm > 0:
        print(f'Max distance / mean norm: {distances.max()/mean_norm:.6e}')
    return distances


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model_dir', default='experiments/Guan_debug_39/B')
    parser.add_argument('--run-tag', default='scale100')
    args = parser.parse_args()

    import tensorflow as tf
    from reference.Iterations.evaluate_debug import load_debug_experiment, run_directory, predict_idrs
    from model.data_loader import make_dataset

    exp, params, manifest, splits = load_debug_experiment(args.model_dir)
    if exp.name != 'B':
        raise ValueError('This diagnostic is designed for Experiment B.')
    samples = splits['train']
    run = run_directory(exp, args.run_tag)
    config = json.loads((run / 'debug_run_config.json').read_text())
    scale = float(config['target_scale'])
    if not np.isfinite(scale) or scale <= 0:
        raise ValueError('Invalid target scale in saved run configuration.')
    params.batch_size = int(config['batch_size'])
    model = tf.keras.models.load_model(str(run / 'debug_best.keras'), compile=False)
    lstm = model.get_layer('lstm')
    dense = model.get_layer('dense')
    probe = tf.keras.Model(model.inputs, [lstm.output, dense.output, model.output])

    print(f'\nCheckpoint: {run / "debug_best.keras"}')
    print(f'Target scale: {scale:g}; predictions below are original IDR ratios.')
    print(f'Buildings: {manifest["buildings"]}')
    print('\nGROUND MOTION DIAGNOSTICS')
    print('Record          Steps       Peak     Tail RMS  Tail/peak   Peak t/T      Actual     Predicted')
    H, Z, predictions, hashes = [], [], [], []
    for sample in samples:
        a = np.load(sample['motion_path'], allow_pickle=False).reshape(-1).astype(np.float64)
        if not len(a) or not np.isfinite(a).all():
            raise ValueError(f'Invalid acceleration array: {sample["record_id"]}')
        peak = float(np.max(np.abs(a)))
        tail = a[-max(1, len(a)//20):]
        rms = float(np.sqrt(np.mean(tail**2)))
        hashes.append(hashlib.sha256(a.tobytes()).hexdigest())
        inputs, labels = next(iter(make_dataset([sample], params, shuffle=False)))
        h, z, pred = probe(inputs, training=False)
        actual = float(sample['drift'])
        np.testing.assert_allclose(np.asarray(labels).reshape(-1), [actual], rtol=1e-6, atol=1e-9)
        pred = float(np.asarray(pred).reshape(-1)[0]) / scale
        H.append(np.asarray(h).reshape(-1))
        Z.append(np.asarray(z).reshape(-1))
        predictions.append(pred)
        print(f'{sample["record_id"]:14s} {len(a):6d} {peak:10.3e} {rms:12.3e} '
              f'{rms/peak if peak else 0:10.3e} {np.argmax(np.abs(a))/max(1,len(a)-1):10.3f} '
              f'{actual:11.8f} {pred:13.8f}')

    H, Z = np.stack(H), np.stack(Z)
    predictions = np.asarray(predictions)
    actual, batched = predict_idrs(model, samples, params, scale)
    print(f'\nDistinct processed acceleration arrays: {len(set(hashes))}/{len(samples)}')
    print(f'Actual IDR SD: {actual.std():.6e}')
    print(f'Predicted IDR SD: {predictions.std():.6e}')
    print(f'Max single vs batched prediction difference: {np.max(np.abs(predictions-batched)):.6e}')
    print(f'Single-sample vs batched predictions match: {np.allclose(predictions, batched, rtol=1e-5, atol=1e-8)}')
    distances = describe_vectors('FINAL LSTM HIDDEN STATES', H)
    describe_vectors('DENSE LAYER REPRESENTATIONS', Z)
    print('\nLSTM pairwise distances (same record order as above):')
    print(np.array2string(distances, precision=3, suppress_small=False, max_line_width=140))
    print('\nDone. No dataset, configuration or checkpoint files were modified.')


if __name__ == '__main__':
    main()

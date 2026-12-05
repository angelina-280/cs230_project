"""Experiment G-diverse: matched MSE vs ranking loss on the response-diverse F1 subset.
Place in cs230_project beside train_generalization_debug.py. No source data edits.
"""
import argparse
import csv
import json
import math
from pathlib import Path
import time
import numpy as np
from reference.Iterations.evaluate_debug import load_debug_experiment, predict_idrs, compute_metrics, write_json
from reference.Iterations.train_generalization_debug import check_grid, save_evaluation

ROOT = Path(__file__).resolve().parent


def ranking_loss(tf, actual, predicted, margin):
    """One building per batch; compare all unequal pairs, emphasizing true top three.
    Targets and predictions are scaled IDR percentages. Ties are excluded.
    The desired gap is capped by the actual gap so exact regression has zero penalty.
    """
    y = tf.reshape(actual, [-1])
    p = tf.reshape(predicted, [-1])
    gap = y[:, None] - y[None, :]
    valid = gap > 0
    # True rank of the higher-IDR member; ties share the same rank.
    higher_count = tf.reduce_sum(tf.cast(gap < 0, tf.int32), axis=1)
    anchor_weight = tf.where(higher_count < 3, tf.cast(3, y.dtype), tf.cast(1, y.dtype))
    weights = tf.cast(valid, y.dtype) * anchor_weight[:, None]
    desired = tf.minimum(tf.maximum(gap, 0), tf.cast(margin, y.dtype))
    shortfall = tf.nn.relu(desired - (p[:, None] - p[None, :]))
    penalty = tf.where(valid, tf.square(shortfall), tf.zeros_like(shortfall))
    return tf.math.divide_no_nan(tf.reduce_sum(weights * penalty), tf.reduce_sum(weights))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rank-weight', type=float, default=1.0)
    parser.add_argument('--margin', type=float, default=0.05, help='Maximum margin in IDR percentage points')
    parser.add_argument('--epochs', type=int, default=50)
    parser.add_argument('--eval-every', type=int, default=5)
    args = parser.parse_args()
    if not math.isfinite(args.rank_weight) or args.rank_weight < 0 or not math.isfinite(args.margin) or args.margin <= 0 or min(args.epochs, args.eval_every) < 1:
        parser.error('Require finite nonnegative rank weight, positive margin, epochs and evaluation interval.')
    import tensorflow as tf
    from model.data_loader import load_samples, make_dataset
    from model.net_debug import build_model

    f1 = ROOT / 'experiments/Guan_debug_39/F_diverse/20GM_e50_eval5/config.json'
    config = json.loads(f1.read_text())
    records = config['training_gms']
    buildings = config['buildings']
    dev_records = config['dev_gms']
    if len(set(records)) != 20 or len(set(buildings)) != 10 or len(set(dev_records)) != 48 or set(records) & set(dev_records):
        raise ValueError('Unexpected F1 configuration or overlapping GM splits.')
    if config['target_scale'] != 100 or config['gm_encoder'] != 'maxpool' or config['seed'] != 230:
        raise ValueError('Expected response-diverse F1 configuration.')
    out = ROOT / 'experiments/Guan_debug_39/G_diverse' / f'20GM_e{args.epochs}_eval{args.eval_every}_w{args.rank_weight:g}_m{args.margin:g}'
    if out.exists():
        raise FileExistsError(f'Output exists: {out}')
    _, params, manifest, splits = load_debug_experiment(ROOT / 'experiments/Guan_debug_39/D')
    if set(buildings) != set(manifest['buildings']) or params.num_struct_features != 39:
        raise ValueError('F1 buildings/features do not match D.')
    reference = {s['building_id']: np.asarray(s['struct']) for s in splits['train']}
    params.batch_size = 20  # all 20 records of one building per optimizer step
    params.num_epochs = args.epochs
    params.learning_rate = 0.001
    params.hidden_dim = 64
    params.num_layers = 1
    params.dropout = 0.0
    params.data_dir = str(ROOT / 'data/processed/Guan')
    params.data_sources = [{'name': 'Guan', 'data_dir': params.data_dir}]
    train = [s for s in load_samples('train', params) if s['building_id'] in buildings and s['record_id'] in records]
    dev = [s for s in load_samples('dev', params) if s['building_id'] in buildings]
    check_grid(train, buildings, records, reference)
    check_grid(dev, buildings, dev_records, reference)
    scale = 100.0
    print('Response-diverse subset:', records, flush=True)
    print(f'Train={len(train)} | dev={len(dev)} | rank weight={args.rank_weight:g} | one building per batch', flush=True)
    out.mkdir(parents=True)
    write_json(out / 'config.json', {**config, 'epochs': args.epochs, 'eval_every': args.eval_every,
               'batch_size': 20, 'batching': 'all 20 GMs of one building per update',
               'rank_weight': args.rank_weight, 'margin_scaled': args.margin,
               'rank_pairs': 'all unequal same-building pairs; weight 3 for higher member in true top three, otherwise 1',
               'checkpoint_selection': 'best.keras: minimum development MAE; best_rank.keras: maximum development top1, then minimum mean relative shortfall, then maximum top3, then minimum MAE', 'original_test_used': False})
    tf.keras.utils.set_random_seed(230)
    model = build_model(params)
    model.summary()
    batches = []
    for b in sorted(buildings):
        rows = sorted((s for s in train if s['building_id'] == b), key=lambda s:s['record_id'])
        batch = list(make_dataset(rows, params, shuffle=False))
        if len(batch) != 1:
            raise ValueError('Expected one full building batch.')
        x, y = batch[0]
        observed = np.asarray(y).reshape(-1)
        if len(observed) != 20 or not np.allclose(observed, [s['drift'] for s in rows], rtol=1e-6, atol=1e-9):
            raise ValueError('Data loader order/labels mismatch.')
        batches.append((x, y))
    optimizer = model.optimizer
    if hasattr(optimizer, 'build') and not getattr(optimizer, 'built', False):
        optimizer.build(model.trainable_variables)
    @tf.function(reduce_retracing=True)
    def step(x, target):
        with tf.GradientTape() as tape:
            p = tf.reshape(model(x, training=True), [-1])
            y = tf.reshape(tf.cast(target, p.dtype), [-1]) * scale
            mse = tf.reduce_mean(tf.square(p-y))
            rank = ranking_loss(tf, y, p, args.margin)
            loss = mse + args.rank_weight * rank
            if model.losses:
                loss += tf.add_n(model.losses)
        gradients = tape.gradient(loss, model.trainable_variables)
        optimizer.apply_gradients(zip(gradients, model.trainable_variables))
        return mse, rank, loss
    @tf.function(reduce_retracing=True)
    def infer(inputs, training=False):
        return model(inputs, training=False)
    rng = np.random.default_rng(230)
    best = float('inf')
    best_rank_key = None
    start = time.perf_counter()
    fields = ['epoch','train_mse','train_rank_scaled','train_total_scaled','dev_mse','dev_mae','dev_top1','dev_top3','dev_spearman','dev_relative_shortfall_percent','train_top1','train_top3','train_spearman','train_seconds','eval_seconds','save_seconds']
    with (out/'history.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for epoch in range(1, args.epochs+1):
            t = time.perf_counter()
            values = np.asarray([[float(v) for v in step(*batches[i])] for i in rng.permutation(len(batches))])
            if not np.isfinite(values).all():
                raise ValueError('Nonfinite training loss.')
            mse, rank, total = values.mean(axis=0)
            row = {'epoch':epoch, 'train_mse':float(mse/scale**2), 'train_rank_scaled':float(rank),
                   'train_total_scaled':float(total), 'train_seconds':time.perf_counter()-t}
            if epoch == 1 or epoch % args.eval_every == 0 or epoch == args.epochs:
                t = time.perf_counter()
                a, y = predict_idrs(infer, dev, params, scale)
                metrics, ranking = compute_metrics(dev, a, y)
                relative = float(100 * np.mean([r['governing_idr_shortfall'] / r['actual_max_idr'] if r['actual_max_idr'] > 0 else 0.0 for r in ranking]))
                rank_key = (metrics['top1'], -relative, metrics['top3'], -metrics['mae'])
                row['dev_relative_shortfall_percent'] = relative
                a_train, y_train = predict_idrs(infer, train, params, scale)
                train_metrics, _ = compute_metrics(train, a_train, y_train)
                row.update({f'train_{k}': train_metrics[k] for k in ('top1','top3','spearman')})
                row.update({f'dev_{k}':metrics[k] for k in ('mse','mae','top1','top3','spearman')})
                row['eval_seconds'] = time.perf_counter()-t
                t = time.perf_counter()
                model.save(str(out/'last.keras'))
                if metrics['mae'] < best:
                    best = metrics['mae']
                    model.save(str(out/'best.keras'))
                    write_json(out/'best_dev.json', {'epoch':epoch, **metrics})
                if best_rank_key is None or rank_key > best_rank_key:
                    best_rank_key = rank_key
                    model.save(str(out/'best_rank.keras'))
                    write_json(out/'best_rank.json', {'epoch':epoch, 'mean_relative_shortfall_percent':relative, **metrics})
                row['save_seconds'] = time.perf_counter()-t
            writer.writerow(row); stream.flush()
            print(' | '.join(f'{k}={v:.6g}' if isinstance(v,float) else f'{k}={v}' for k,v in row.items()), flush=True)
    print(f'Training complete: {time.perf_counter()-start:.1f} s', flush=True)
    save_evaluation(out, 'last_dev', dev, infer, params, scale)
    best_model = tf.keras.models.load_model(str(out/'best.keras'), compile=False)
    @tf.function(reduce_retracing=True)
    def best_infer(inputs, training=False):
        return best_model(inputs, training=False)
    save_evaluation(out, 'best_dev', dev, best_infer, params, scale)
    save_evaluation(out, 'best_train', train, best_infer, params, scale)
    rank_model = tf.keras.models.load_model(str(out/'best_rank.keras'), compile=False)
    @tf.function(reduce_retracing=True)
    def rank_infer(inputs, training=False):
        return rank_model(inputs, training=False)
    save_evaluation(out, 'best_rank_dev', dev, rank_infer, params, scale)
    save_evaluation(out, 'best_rank_train', train, rank_infer, params, scale)
    print('Outputs:', out, flush=True)


if __name__ == '__main__':
    main()

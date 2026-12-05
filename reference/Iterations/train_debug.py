"""Train the existing LSTM on a guarded Guan B/C/D same-data overfitting subset.
Run from the repository root. No full-data config or original source file is changed.
"""
import argparse
import csv
import logging
import math
from pathlib import Path
import time

from reference.Iterations.evaluate_debug import load_debug_experiment, predict_idrs, compute_metrics, write_json, run_directory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model_dir', required=True)
    parser.add_argument('--epochs', type=int, default=None, help='Override epochs in memory only.')
    parser.add_argument('--target-scale', type=float, default=1.0, help='Multiply training IDR labels by this factor.')
    parser.add_argument('--run-tag', default=None, help='Save outputs in a separate run subdirectory.')
    parser.add_argument('--gm-encoder', choices=('final', 'maxpool'), default='final',
                        help='Use the original final-state LSTM or the mask-aware temporal max-pooling variant.')
    parser.add_argument('--overwrite', action='store_true', help='Replace prior debug training outputs in this experiment.')
    args = parser.parse_args()
    if args.epochs is not None and args.epochs < 1:
        parser.error('--epochs must be positive')

    if not math.isfinite(args.target_scale) or args.target_scale <= 0:
        parser.error('--target-scale must be positive and finite')
    if (args.target_scale != 1 or args.gm_encoder != 'final') and not args.run_tag:
        parser.error('Use --run-tag for scaled or architecture experiments to protect baseline results.')

    import tensorflow as tf
    from model.data_loader import make_dataset
    if args.gm_encoder == 'maxpool':
        from model.net_debug import build_model
    else:
        from model.net import build_model

    exp, params, manifest, splits = load_debug_experiment(args.model_dir)
    experiment = exp.name
    model_dir = exp
    exp = run_directory(exp, args.run_tag)
    exp.mkdir(parents=True, exist_ok=True)
    if args.epochs is not None:
        params.num_epochs = args.epochs
    if params.num_epochs < 1 or params.batch_size < 1:
        raise ValueError('Positive epochs and batch size required.')
    if params.dropout != 0:
        raise ValueError('Expected dropout=0 for the overfitting sanity check.')
    outputs = ['debug_train.log', 'debug_history.csv', 'debug_best.keras', 'debug_last.keras', 'debug_metrics_best.json', 'debug_run_config.json']
    if not args.overwrite and any((exp / name).exists() for name in outputs):
        raise FileExistsError('Debug training outputs already exist. Use --overwrite to rerun from scratch.')
    if args.overwrite:
        # Remove only the dedicated debug outputs; never touch standard checkpoints or source data.
        for name in outputs + ['debug_metrics.json', 'debug_predictions.csv', 'debug_governing_gms.csv', 'debug_actual_vs_predicted.png', 'debug_idr_by_sample.png', 'debug_loss.png']:
            p = exp / name
            if p.is_file():
                p.unlink()
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s',
                        handlers=[logging.FileHandler(exp / 'debug_train.log', mode='w'), logging.StreamHandler()])
    tf.keras.utils.set_random_seed(230)
    logging.info('GPUs: %s', tf.config.list_physical_devices('GPU'))
    logging.info('Experiment %s | features=%s | source=%s', experiment, params.num_struct_features, params.data_dir)
    logging.info('Train=%s | dev=%s | test=%s (intentionally identical)', *(len(splits[s]) for s in ('train', 'dev', 'test')))
    logging.info('Epochs=%s | batch size=%s | learning rate=%s', params.num_epochs, params.batch_size, params.learning_rate)
    logging.info('GM encoder: %s', args.gm_encoder)
    logging.info('Target scale=%g; regression metrics are reported in original IDR ratios.', args.target_scale)
    write_json(exp / 'debug_run_config.json', {'same_data': True, 'seed': 230, 'target_scale': args.target_scale, 'run_tag': args.run_tag, 'gm_encoder': args.gm_encoder, 'data_sources': params.data_sources,
               'num_struct_features': params.num_struct_features, 'num_epochs': params.num_epochs,
               'batch_size': params.batch_size, 'learning_rate': params.learning_rate,
               'hidden_dim': params.hidden_dim, 'num_layers': params.num_layers, 'dropout': params.dropout})
    train_ds = make_dataset(splits['train'], params, shuffle=True)
    # Scale labels after loading; never mutate any pickle or original sample.
    if args.target_scale != 1.0:
        train_ds = train_ds.map(lambda inputs, labels: (inputs, labels * tf.cast(args.target_scale, labels.dtype)))
    model = build_model(params)
    model.summary()
    best_mae = float('inf')
    start = time.perf_counter()
    with (exp / 'debug_history.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = None
        for epoch in range(1, params.num_epochs + 1):
            logging.info('Epoch %d/%d', epoch, params.num_epochs)
            history = model.fit(train_ds, epochs=1, verbose=1)
            # MSE scales quadratically; report original ratio-squared units.
            train_loss_scaled = float(history.history['loss'][0])
            train_loss = train_loss_scaled / args.target_scale**2
            if not math.isfinite(train_loss):
                raise ValueError('Nonfinite training loss; stopping.')
            actual, predicted = predict_idrs(model, splits['dev'], params, args.target_scale)
            metrics, _ = compute_metrics(splits['dev'], actual, predicted)
            row = {'epoch': epoch, 'train_loss': train_loss, 'train_loss_scaled': train_loss_scaled, **metrics, 'elapsed_seconds': time.perf_counter() - start}
            if writer is None:
                writer = csv.DictWriter(stream, fieldnames=list(row))
                writer.writeheader()
            writer.writerow(row); stream.flush()
            logging.info('train loss %.6e | same-data mse %.6e | mae %.6e | top1 %s | spearman %s',
                         train_loss, metrics['mse'], metrics['mae'],
                         'N/A' if metrics['top1'] is None else f'{metrics["top1"]:.4f}',
                         'N/A' if metrics['spearman'] is None else f'{metrics["spearman"]:.4f}')
            # Same save policy as the original training script, with dedicated debug filenames.
            model.save(str(exp / 'debug_last.keras'))
            if metrics['mae'] < best_mae:
                best_mae = metrics['mae']
                model.save(str(exp / 'debug_best.keras'))
                write_json(exp / 'debug_metrics_best.json', {'same_data': True, **row})
    logging.info('Finished. Best same-data MAE %.6e | elapsed %.1f seconds', best_mae, time.perf_counter() - start)
    logging.info('Evaluate: python evaluate_debug.py --model_dir %s%s', model_dir,
                 f' --run-tag {args.run_tag}' if args.run_tag else '')


if __name__ == '__main__':
    main()

"""I2: matched MLP ablation using completed I1 spectral screening outputs.
Run from the project root. Requires Keras/TensorFlow, pandas, numpy, scipy,
and evaluate_spectral_debug.py. No original datasets or models are modified.
"""
import argparse
import json
import time
from pathlib import Path
import numpy as np
import pandas as pd
from evaluate_spectral_debug import ROOT, CONFIG, load_grid, rank_scores

I1 = ROOT / 'experiments/Guan_debug_39/I_spectral/zeta0.05_sub4'


def load_inputs():
    cfg = json.loads(CONFIG.read_text())
    spectral = json.loads((I1 / 'comparison.json').read_text())
    buildings = set(cfg['buildings'])
    train_gms, dev_gms = set(cfg['training_gms']), set(cfg['dev_gms'])
    if (len(buildings), len(train_gms), len(dev_gms)) != (10, 20, 48) or train_gms & dev_gms:
        raise ValueError('Unexpected split or GM overlap')
    for key, expected in [('buildings', buildings), ('training_gms', train_gms), ('dev_gms', dev_gms)]:
        if set(spectral[key]) != expected:
            raise ValueError(f'I1 configuration mismatch: {key}')
    if spectral['damping_ratio'] != 0.05 or spectral['response_substeps'] != 4:
        raise ValueError('Expected the completed I1 settings')
    result = {}
    reference = {}
    for split, records in [('train', train_gms), ('dev', dev_gms)]:
        samples = load_grid(split, buildings, records)
        samples = {(s['building_id'], s['record_id']): s for s in samples}
        frame = pd.read_csv(I1 / f'{split}_pair_scores.csv').sort_values(['building_id', 'record_id']).reset_index(drop=True)
        keys = list(zip(frame.building_id, frame.record_id))
        if len(keys) != len(samples) or set(keys) != set(samples):
            raise ValueError(f'{split}: I1 pairs do not match original data')
        x = []
        for key, row in zip(keys, frame.itertuples()):
            s = samples[key]
            v = np.asarray(s['struct'], dtype=np.float64).reshape(-1)
            if v.size != 39 or not np.isfinite(v).all() or not np.isclose(row.actual_idr, s['drift'], rtol=1e-7, atol=1e-12):
                raise ValueError(f'Invalid feature vector or stale IDR label: {key}')
            if key[0] in reference and not np.array_equal(reference[key[0]], v):
                raise ValueError(f'Inconsistent structure: {key[0]}')
            reference[key[0]] = v
            x.append(v)
        extra = frame[['period_s', 'processed_peak', 'psa_native_accel']].to_numpy(float)
        if not np.isfinite(extra).all() or np.any(extra <= 0):
            raise ValueError('Expected positive finite period and GM intensity values')
        # Log transform positive physical features; use native acceleration units.
        result[split] = (frame, np.column_stack([x, np.log(extra)]))
    return result


def standardize(train, dev):
    mean = train.mean(axis=0)
    std = train.std(axis=0)
    std = np.where(std < 1e-8, 1., std)
    return ((train-mean)/std).astype('float32'), ((dev-mean)/std).astype('float32'), mean, std


def evaluate(frame, pred):
    p = np.asarray(pred, dtype=float).reshape(-1)
    y = frame.actual_idr.to_numpy(float)
    if p.shape != y.shape or not np.isfinite(p).all():
        raise ValueError('Invalid prediction')
    table = frame.assign(predicted_idr=p)
    rank, governing = rank_scores(table, 'predicted_idr')
    mse = float(np.mean((p-y)**2))
    var = float(np.mean((y-y.mean())**2))
    metrics = dict(mse=mse, mae=float(np.mean(np.abs(p-y))), rmse=float(np.sqrt(mse)),
                   r2=1-mse/var if var>0 else None,
                   negative_predictions=int(np.sum(p<0)), **rank)
    return metrics, table, governing


def rank_key(m):
    return (m['top1'], -m['mean_relative_shortfall_percent'], m['top3'], -m['mae'])


def build_model(keras, n_features, target_mean, seed):
    # Softplus output enforces nonnegative IDR. Both runs have 42 input slots;
    # the control zeros the PSA slot after training-only normalization.
    keras.utils.set_random_seed(seed)
    bias = float(np.log(np.expm1(max(target_mean, 1e-5))))
    model = keras.Sequential([keras.Input((n_features,)),
        keras.layers.Dense(64, activation='relu'),
        keras.layers.Dense(32, activation='relu'),
        keras.layers.Dense(1, activation='softplus',
                           kernel_initializer='zeros', bias_initializer=keras.initializers.Constant(bias))])
    model.compile(optimizer=keras.optimizers.Adam(0.001), loss='mse')
    return model


def run(keras, data, mode, epochs, eval_every, seed, out):
    train_frame, train_raw = data['train']
    dev_frame, dev_raw = data['dev']
    xtr, xdv, mean, std = standardize(train_raw, dev_raw)
    if mode == 'peak':
        xtr[:, -1] = 0
        xdv[:, -1] = 0
    scale = 100.
    ytr = (train_frame.actual_idr.to_numpy() * scale).astype('float32').reshape(-1,1)
    model = build_model(keras, xtr.shape[1], float(ytr.mean()), seed)
    rng = np.random.default_rng(seed)
    best, best_rank, history, chosen = float('inf'), None, [], {}
    out.mkdir(parents=True, exist_ok=False)
    (out/'config.json').write_text(json.dumps(dict(mode=mode, seed=seed, epochs=epochs,
        eval_every=eval_every, batch_size=20, learning_rate=.001, target_scale=scale,
        input_features=42 if mode=='spectral' else 41, input_slots=42,
        feature_order=['original_struct_0_to_38','log_T1','log_peak','log_PSa_T1'],
        normalization_mean=mean.tolist(), normalization_std=std.tolist(),
        psa_slot_zeroed=mode=='peak', normalization_fit='training pairs only',
        trainable_params=model.count_params(), original_test_used=False), indent=2)+'\n')
    def infer(x):
        return np.asarray(model.predict(x, batch_size=480, verbose=0)).reshape(-1)/scale
    def save(tag, epoch):
        model.save(out/f'{tag}.keras')
        summary = {'epoch':epoch}
        for split, frame, x in [('train',train_frame,xtr),('dev',dev_frame,xdv)]:
            m, t, g = evaluate(frame,infer(x))
            summary[split] = m
            t.to_csv(out/f'{tag}_{split}_predictions.csv', index=False)
            g.to_csv(out/f'{tag}_{split}_governing.csv', index=False)
        (out/f'{tag}_metrics.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
        chosen[tag] = summary
    start = time.perf_counter()
    print(f'\n{mode}: {model.count_params()} parameters; {len(xtr)} train, {len(xdv)} dev',flush=True)
    for epoch in range(1,epochs+1):
        order = rng.permutation(len(xtr))
        for i in range(0,len(order),20):
            idx = order[i:i+20]
            model.train_on_batch(xtr[idx],ytr[idx])
        if epoch==1 or epoch%eval_every==0 or epoch==epochs:
            tr = evaluate(train_frame,infer(xtr))[0]
            dv = evaluate(dev_frame,infer(xdv))[0]
            history.append({'epoch':epoch, **{f'train_{k}':v for k,v in tr.items()}, **{f'dev_{k}':v for k,v in dv.items()}})
            print(f'epoch={epoch} | train_top1={tr["top1"]:.2f} | dev_top1={dv["top1"]:.2f} | dev_top3={dv["top3"]:.2f} | dev_mae={dv["mae"]:.7f} | dev_shortfall={dv["mean_relative_shortfall_percent"]:.2f}%',flush=True)
            if dv['mae'] < best:
                best = dv['mae']; save('best_mae',epoch)
            key = rank_key(dv)
            if best_rank is None or key>best_rank:
                best_rank = key; save('best_rank',epoch)
    save('last',epochs)
    pd.DataFrame(history).to_csv(out/'history.csv',index=False)
    print(f'{mode}: completed in {time.perf_counter()-start:.1f} s',flush=True)
    return chosen


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--epochs',type=int,default=200)
    p.add_argument('--eval-every',type=int,default=10)
    p.add_argument('--seed',type=int,default=230)
    p.add_argument('--mode',choices=['both','peak','spectral'],default='both')
    a=p.parse_args()
    if min(a.epochs,a.eval_every)<1 or a.seed<0:
        p.error('Positive epochs/evaluation interval and nonnegative seed required')
    import keras
    data=load_inputs()
    out=ROOT/'experiments/Guan_debug_39/I_mlp'/f'e{a.epochs}_eval{a.eval_every}_seed{a.seed}_{a.mode}'
    if out.exists():
        raise FileExistsError(f'Preserving existing output: {out}')
    comparison={}
    for split,(frame,_) in data.items():
        comparison[split] = {'peak':rank_scores(frame,'processed_peak')[0], 'psa_t1':rank_scores(frame,'psa_native_accel')[0]}
    for mode in ['peak','spectral'] if a.mode=='both' else [a.mode]:
        comparison[mode]=run(keras,data,mode,a.epochs,a.eval_every,a.seed,out/mode)
    (out/'comparison.json').write_text(json.dumps(comparison,indent=2,allow_nan=False)+'\n')
    for mode in ['peak','spectral']:
        if mode in comparison:
            print(mode, 'best_rank:',json.dumps(comparison[mode]['best_rank'],indent=2))
    print('Outputs:',out)

if __name__=='__main__':
    main()

"""I3: expand spectral MLP to all original TRAIN GMs, same ten buildings.
Run from project root beside evaluate_spectral_debug.py and train_spectral_mlp_debug.py.
Only original train/dev pickles are read; no original test data is accessed.
"""
import argparse
import json
import pickle
import time
from pathlib import Path

import numpy as np
import pandas as pd
from evaluate_spectral_debug import ROOT, DATA, CONFIG, resolve_motion, spectrum_at_period, rank_scores
from reference.Iterations.train_spectral_mlp_debug import I1, load_inputs, run

BASE = ROOT / 'experiments/Guan_debug_39/I_expanded'


def assemble(samples, frame, expected):
    """Align cached physical scores with trusted original samples, not row order."""
    by_key = {(s['building_id'], s['record_id']): s for s in samples}
    frame = frame.sort_values(['building_id', 'record_id']).reset_index(drop=True)
    keys = list(zip(frame.building_id, frame.record_id))
    if len(keys) != len(expected) or set(keys) != expected or set(by_key) != expected or len(samples) != len(expected):
        raise ValueError('Missing/duplicate or mismatched building-GM pairs')
    x, building_vectors = [], {}
    for k, r in zip(keys, frame.itertuples()):
        s = by_key[k]
        v = np.asarray(s['struct'], dtype=float).reshape(-1)
        if s.get('source_id') != 'Guan' or v.size != 39 or not np.isfinite(v).all() or not np.isfinite(s['drift']) or s['drift'] < 0 or not np.isclose(r.actual_idr, s['drift'], rtol=1e-7, atol=1e-12):
            raise ValueError(f'Invalid structural vector or stale IDR: {k}')
        if k[0] in building_vectors and not np.array_equal(v, building_vectors[k[0]]):
            raise ValueError(f'Inconsistent building features: {k[0]}')
        building_vectors[k[0]] = v
        x.append(v)
    extra = frame[['period_s','processed_peak','psa_native_accel']].to_numpy(float)
    if not np.isfinite(extra).all() or np.any(extra <= 0):
        raise ValueError('Nonpositive or invalid physical input')
    return frame, np.column_stack([x, np.log(extra)])


def expanded_data():
    # Existing I2 loader validates I1 settings, exact subset and labels.
    old = load_inputs()
    cfg = json.loads(CONFIG.read_text())
    buildings = set(cfg['buildings'])
    dev_gms = set(cfg['dev_gms'])
    with (DATA/'train.pkl').open('rb') as f:
        raw = pickle.load(f)  # trusted local dataset builder output
    records = {s['record_id'] for s in raw}
    if len(buildings) != 10 or len(records) != 144 or len(dev_gms) != 48 or records & dev_gms or not set(cfg['training_gms']) <= records:
        raise ValueError('Unexpected partitions or record leakage')
    samples = [s for s in raw if s['building_id'] in buildings]
    del raw
    expected = {(b,g) for b in buildings for g in records}
    if len(samples) != len(expected) or {(s['building_id'],s['record_id']) for s in samples} != expected:
        raise ValueError('Expected complete 10 x 144 original training grid')
    bm = pd.read_csv(DATA/'buildings.csv').set_index('Identifier')
    gm = pd.read_csv(DATA/'records.csv').set_index('record_id')
    if not bm.index.is_unique or not gm.index.is_unique:
        raise ValueError('Duplicate metadata IDs')
    periods = {b: float(bm.at[b,'Fundamental Period - s']) for b in buildings}
    arrays, paths, peaks, dts = {}, {}, {}, {}
    for s in samples:
        g = s['record_id']; path = resolve_motion(s['motion_path'])
        if g in paths:
            if paths[g] != path: raise ValueError(f'Inconsistent motion path: {g}')
            continue
        if resolve_motion(gm.at[g,'motion_path']) != path: raise ValueError(f'Metadata path mismatch: {g}')
        a = np.load(path, allow_pickle=False)
        if a.ndim not in (1,2) or (a.ndim == 2 and 1 not in a.shape): raise ValueError(f'Invalid motion shape: {g}')
        a = np.asarray(a, dtype=float).reshape(-1)
        dt = float(gm.at[g,'processed_dt_s'])
        if len(a) != int(gm.at[g,'n_processed']) or len(a)<2 or not np.isfinite(a).all() or np.any(a == -999) or not np.isclose(dt,.02,rtol=0,atol=1e-9):
            raise ValueError(f'Invalid motion or sampling interval: {g}')
        arrays[g], paths[g], peaks[g], dts[g] = a, path, float(np.max(np.abs(a))), dt
    # Reuse the verified 200 training pair scores; compute other 1,240.
    previous = old['train'][0]
    cache = {(r.building_id,r.record_id): r for r in previous.itertuples()}
    rows = []
    start = time.perf_counter()
    for i,b in enumerate(sorted(buildings),1):
        for s in sorted((s for s in samples if s['building_id']==b), key=lambda s:s['record_id']):
            g = s['record_id']; k=(b,g)
            if k in cache:
                r = cache[k]
                if not np.allclose([r.period_s,r.dt_s,r.processed_peak], [periods[b],dts[g],peaks[g]],rtol=1e-7,atol=1e-12):
                    raise ValueError(f'Stale I1 metadata: {k}')
                sd, psa = float(r.sd_native_accel_s2), float(r.psa_native_accel)
            else:
                sd, psa = spectrum_at_period(arrays[g],dts[g],periods[b],.05,4)
            rows.append(dict(building_id=b,record_id=g,period_s=periods[b],dt_s=dts[g],actual_idr=float(s['drift']),processed_peak=peaks[g],sd_native_accel_s2=sd,psa_native_accel=psa))
        print(f'Spectral features: {i}/10 buildings ({time.perf_counter()-start:.1f} s elapsed)',flush=True)
    train = assemble(samples,pd.DataFrame(rows),expected)
    # Verify structural inputs still match between old dev and expanded train.
    tf, tx = train; df, dx = old['dev']
    first = {b:tx[i,:39] for i,b in enumerate(tf.building_id)}
    if any(not np.array_equal(dx[i,:39],first[b]) for i,b in enumerate(df.building_id)):
        raise ValueError('Train/dev structural vectors differ')
    return {'train':train, 'dev':old['dev']}, sorted(records), sorted(dev_gms), sorted(buildings)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--epochs',type=int,default=200)
    p.add_argument('--eval-every',type=int,default=10)
    p.add_argument('--seed',type=int,default=230)
    p.add_argument('--mode',choices=['spectral','peak','both'],default='spectral')
    a=p.parse_args()
    if min(a.epochs,a.eval_every)<1 or a.seed<0: p.error('Invalid training settings')
    out=BASE/f'144GM_e{a.epochs}_eval{a.eval_every}_seed{a.seed}_{a.mode}'
    if out.exists(): raise FileExistsError(f'Preserving existing output: {out}')
    import keras
    data, train_gms, dev_gms, buildings = expanded_data()
    out.mkdir(parents=True,exist_ok=False)
    comparison={'config':dict(buildings=buildings,training_gms=train_gms,dev_gms=dev_gms,damping_ratio=.05,response_substeps=4,original_test_used=False,epochs=a.epochs,seed=a.seed)}
    for split,(frame,_) in data.items():
        frame.to_csv(out/f'{split}_pair_scores.csv',index=False)
        comparison[split]={}
        for name,col in [('peak','processed_peak'),('psa_t1','psa_native_accel')]:
            metrics, table = rank_scores(frame,col)
            comparison[split][name]=metrics
            table.to_csv(out/f'{split}_{name}_governing.csv',index=False)
        print(f'{split} baselines: {json.dumps(comparison[split],indent=2)}',flush=True)
    (out/'comparison.json').write_text(json.dumps(comparison,indent=2,allow_nan=False)+'\n')
    for mode in ['peak','spectral'] if a.mode=='both' else [a.mode]:
        comparison[mode]=run(keras,data,mode,a.epochs,a.eval_every,a.seed,out/mode)
        (out/'comparison.json').write_text(json.dumps(comparison,indent=2,allow_nan=False)+'\n')
        print(f'{mode} best_rank: {json.dumps(comparison[mode]["best_rank"],indent=2)}',flush=True)
    print('Outputs:',out)

if __name__=='__main__':
    main()

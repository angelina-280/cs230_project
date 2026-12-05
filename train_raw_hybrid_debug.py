"""J3a: matched continuation of J1 44_single with/without raw GM LSTM.
J2 raw-only is optional and starts from scratch. Uses original Guan train/dev only.
Each optimizer batch encodes a few GMs once, then scores all buildings for each.
Run beside train_expanded_structural_debug.py and its dependencies.
"""
import argparse
import json
import time
from pathlib import Path
import numpy as np
import pandas as pd
from train_expanded_structural_debug import ROOT, DATA, I3, MODES, load_data
from reference.Iterations.train_spectral_mlp_debug import build_model, evaluate, rank_key
from evaluate_spectral_debug import resolve_motion

BASE = ROOT / 'experiments/Guan_debug_39/J_raw_hybrid'
J1 = ROOT / 'experiments/Guan_debug_39/J1_expanded_structural/e50_eval5_b128_seed230_all/44_single'

UNKNOWN_SENTINELS = (-999.0,)


def normalize_with_mask(x, mean, std):
    """Return standardized features and a 1=observed, 0=unknown mask."""
    x = np.asarray(x, dtype=np.float64)
    mean = np.asarray(mean, dtype=np.float64)
    std = np.asarray(std, dtype=np.float64)

    if x.ndim != 2 or x.shape[1] != 51:
        raise ValueError(f'Expected (n, 51) features; got {x.shape}')
    if mean.shape != (51,) or std.shape != (51,):
        raise ValueError('Expected 51 checkpoint normalization statistics')
    if not np.isfinite(mean).all() or not np.isfinite(std).all():
        raise ValueError('Nonfinite checkpoint normalization statistics')
    if np.any(std <= 0):
        raise ValueError('Checkpoint normalization std must be positive')

    observed = np.isfinite(x)
    for sentinel in UNKNOWN_SENTINELS:
        observed &= x != sentinel

    # Unknown values become the training mean before normalization,
    # and therefore exactly zero afterward.
    filled = np.where(observed, x, mean)
    normalized = (filled - mean) / std
    normalized = np.where(observed, normalized, 0.0).astype(np.float32)

    if not np.isfinite(normalized).all():
        raise ValueError('Nonfinite standardized features')

    return normalized, observed.astype(np.float32)

def group_data(frame, x, observed, records, chunk):
    buildings = sorted(frame.building_id.unique())
    gms = sorted(frame.record_id.unique())
    bi = {b:i for i,b in enumerate(buildings)}
    gi = {g:i for i,g in enumerate(gms)}
    b = frame.building_id.map(bi).to_numpy(int)
    g = frame.record_id.map(gi).to_numpy(int)
    shape = (len(gms),len(buildings))
    slots = np.zeros((*shape,x.shape[1]),np.float32)
    slots[g,b] = x
    observed_slots = np.zeros_like(slots, dtype=np.float32)
    observed_slots[g,b] = observed
    y = np.zeros((*shape,1),np.float32)
    y[g,b,0] = frame.actual_idr.to_numpy()*100
    valid = np.zeros(shape,np.float32); valid[g,b]=1
    if int(valid.sum()) != len(frame): raise ValueError('Duplicate pairs')
    motions=[]
    for gm in gms:
        r=records.loc[gm]
        a=np.load(resolve_motion(r.motion_path),allow_pickle=False).reshape(-1).astype('float32')
        if len(a)!=int(r.n_processed) or len(a)<2 or not np.isfinite(a).all() or np.any(a==-999) or not np.isclose(r.processed_dt_s,.02):
            raise ValueError(f'Invalid motion {gm}')
        peaks=frame.loc[frame.record_id==gm,'processed_peak'].to_numpy()
        if not np.allclose(np.max(np.abs(a)),peaks,rtol=1e-6,atol=1e-9): raise ValueError(f'Stale peak {gm}')
        motions.append(a)
    return dict(
        frame=frame,
        x=slots,
        observed=observed_slots,
        y=y,
        valid=valid,
        b=b,
        g=g,
        motions=motions,
        chunk=chunk,
        gms=gms,
    )


def pad(motions, chunk):
    n=((max(map(len,motions))+chunk-1)//chunk)*chunk
    arr=np.full((len(motions),n,1),-999.,np.float32)
    for i,a in enumerate(motions): arr[i,:len(a),0]=a
    return arr


def make_model(keras, old_weights, mode, chunk, seed):
    keras.utils.set_random_seed(seed)
    ops = keras.ops

    pairs = keras.Input((None, 51), name='pair_features')
    observed = keras.Input((None, 51), name='pair_observed')

    inputs = {
        'pair_features': pairs,
        'pair_observed': observed,
    }

    # Explicit elementwise masking. A standard Keras Masking layer would
    # mask timesteps, not individual feature values.
    is_observed = ops.greater(observed, 0.5)
    masked_pairs = ops.where(
        is_observed,
        pairs,
        ops.zeros_like(pairs),
    )
    unknown = ops.cast(
        ops.logical_not(is_observed),
        pairs.dtype,
    )

    if mode != 'control':
        motion = keras.Input((None, 1), name='motion')
        inputs['motion'] = motion

        valid = ops.not_equal(motion, -999.)

        # Pack consecutive samples as channels without dropping values.
        blocks = keras.layers.Reshape((-1, chunk))(
            ops.where(valid, motion, 0.)
        )
        mask = ops.any(
            keras.layers.Reshape((-1, chunk))(valid),
            axis=-1,
        )

        seq = keras.layers.LSTM(
            64,
            return_sequences=True,
            name='gm_lstm',
        )(blocks, mask=mask)

        enc = ops.max(
            ops.where(ops.expand_dims(mask, -1), seq, -1e9),
            axis=1,
        )

        # Broadcast each GM embedding to every building in its group.
        enc = (
            ops.expand_dims(enc, 1)
            + ops.zeros_like(masked_pairs[:, :, :1])
        )
    else:
        enc = ops.repeat(
            ops.zeros_like(masked_pairs[:, :, :1]),
            64,
            axis=-1,
        )

    h = keras.layers.Concatenate(name='fusion')(
        [masked_pairs, enc, unknown]
    )
    h = keras.layers.Dense(
        64, activation='relu', name='head1'
    )(h)
    h = keras.layers.Dense(
        32, activation='relu', name='head2'
    )(h)
    y = keras.layers.Dense(
        1, activation='softplus', name='drift'
    )(h)

    model = keras.Model(inputs, y, name=mode + '_gm_grouped')

    # Additional inputs:
    #   64 raw-GM embedding values
    #   51 feature-unknown indicators
    #
    # Start both branches at zero contribution, preserving the original
    # MLP predictions on the sanitized, mode-filtered feature inputs.
    model.get_layer('head1').set_weights([
        np.pad(old_weights[0], ((0, 64 + 51), (0, 0))),
        old_weights[1],
    ])
    model.get_layer('head2').set_weights(old_weights[2:4])
    model.get_layer('drift').set_weights(old_weights[4:6])

    model.compile(
        optimizer=keras.optimizers.Adam(
            .001 if mode == 'raw' else .0003
        ),
        loss='mse',
    )
    return model


def batch(d, ids, mode):
    features = d['x'][ids].copy()
    observed = d['observed'][ids].copy()

    if mode == 'raw':
        # Preserve the original feature-selection behavior.
        excluded = slice(40, 47)
    else:
        # Retain PGA and PSa(T1), exclude five other periods.
        excluded = slice(42, 47)

    features[:, :, excluded] = 0.
    observed[:, :, excluded] = 0.

    # Keep all unavailable values zero in standardized space.
    features = np.where(observed > 0.5, features, 0.).astype(
        np.float32
    )

    x = {
        'pair_features': features,
        'pair_observed': observed,
    }

    if mode != 'control':
        x['motion'] = pad(
            [d['motions'][i] for i in ids],
            d['chunk'],
        )

    return x


def infer(model,d,mode,group):
    result=np.zeros(d['valid'].shape,float)
    for i in range(0,len(d['gms']),group):
        ids=np.arange(i,min(i+group,len(d['gms'])))
        result[ids]=np.asarray(model.predict_on_batch(batch(d,ids,mode)))[:,:,0]/100.
    return result[d['g'],d['b']]


def run(keras,data,mode,out,a,weights,old):
    model=make_model(keras,weights,mode,a.chunk,a.seed)
    if mode!='raw':
        d=data['dev']; ids=np.arange(min(2,len(d['gms'])))
        x=batch(d,ids,mode)
        before=np.asarray(model.predict_on_batch(x))
        expected=np.asarray(old.predict_on_batch(x['pair_features'].reshape(-1,51))).reshape(before.shape)
        np.testing.assert_allclose(before,expected,rtol=2e-5,atol=2e-6)
        if mode=='hybrid':
            # Test nonzero raw branch to actually exercise masking.
            h=model.get_layer('head1'); w,b=h.get_weights(); test=w.copy(); test[51:115] = .01; h.set_weights([test,b])
            p=np.asarray(model.predict_on_batch(x)); xp=dict(x); xp['motion']=np.pad(x['motion'],((0,0),(0,a.chunk*3),(0,0)),constant_values=-999)
            np.testing.assert_allclose(p,model.predict_on_batch(xp),rtol=2e-5,atol=2e-6); h.set_weights([w,b])
        print(f'{mode}: initial predictions match J1 44_single',flush=True)
    out.mkdir(); tr=data['train']; dv=data['dev']; rng=np.random.default_rng(a.seed)
    config=dict(mode=mode,chunk=a.chunk,gm_batch=a.gm_batch,epochs=a.epochs,eval_every=a.eval_every,seed=a.seed,trainable_params=model.count_params(),n_train=len(tr['frame']),n_dev=len(dv['frame']),learning_rate=.001 if mode=='raw' else .0003,target_scale=100,source_checkpoint=None if mode=='raw' else str(a.checkpoint/'best_rank.keras'),original_test_used=False,raw_samples_preserved=True,feature_zeroed=list(range(40 if mode=='raw' else 42,47)))
    (out/'config.json').write_text(json.dumps(config,indent=2))
    history=[]; chosen={}; best_mae=float('inf'); best_rank=None
    start=time.perf_counter()
    for epoch in range(0 if mode!='raw' else 1,a.epochs+1):
        ts=time.perf_counter()
        if epoch:
            order=rng.permutation(len(tr['gms']))
            for i in range(0,len(order),a.gm_batch):
                ids=order[i:i+a.gm_batch]
                model.train_on_batch(batch(tr,ids,mode),tr['y'][ids],sample_weight=tr['valid'][ids])
        sec=time.perf_counter()-ts
        if epoch in (0,1,a.epochs) or epoch%a.eval_every==0:
            m=evaluate(dv['frame'],infer(model,dv,mode,a.gm_batch))[0]
            history.append(dict(epoch=epoch,train_seconds=sec,**{f'dev_{k}':v for k,v in m.items()}))
            pd.DataFrame(history).to_csv(out/'history.csv',index=False)
            print(f'{mode} epoch={epoch} | train_seconds={sec:.1f} | dev_top1={m["top1"]:.4f} | dev_top3={m["top3"]:.4f} | dev_mae={m["mae"]:.7f} | dev_shortfall={m["mean_relative_shortfall_percent"]:.3f}% ',flush=True)
            if m['mae']<best_mae: best_mae=m['mae']; chosen['best_mae']=epoch; model.save(out/'best_mae.keras')
            key=rank_key(m)
            if best_rank is None or key>best_rank: best_rank=key; chosen['best_rank']=epoch; model.save(out/'best_rank.keras')
        else: print(f'{mode} epoch={epoch} | train_seconds={sec:.1f}',flush=True)
    chosen['last']=a.epochs; model.save(out/'last.keras')
    print(f'{mode}: training/eval loop {time.perf_counter()-start:.1f} s',flush=True)
    summary={}
    for tag,epoch in chosen.items():
        model=keras.models.load_model(out/f'{tag}.keras',compile=False); metrics={'epoch':epoch}
        for split,d in data.items():
            m,t,g=evaluate(d['frame'],infer(model,d,mode,a.gm_batch)); metrics[split]=m
            t.to_csv(out/f'{tag}_{split}_predictions.csv',index=False); g.to_csv(out/f'{tag}_{split}_governing.csv',index=False)
        summary[tag]=metrics; (out/f'{tag}_metrics.json').write_text(json.dumps(metrics,indent=2,allow_nan=False))
    return summary


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mode',choices=['both','control','hybrid','raw'],default='both')
    p.add_argument('--epochs',type=int,default=10); p.add_argument('--eval-every',type=int,default=2)
    p.add_argument('--gm-batch',type=int,default=4); p.add_argument('--chunk',type=int,default=4)
    p.add_argument('--seed',type=int,default=230); p.add_argument('--checkpoint',type=Path,default=J1)
    p.add_argument('--cache',type=Path,default=I3); p.add_argument('--audit-only',action='store_true')
    a=p.parse_args()
    if min(a.epochs,a.eval_every,a.gm_batch,a.chunk)<1: p.error('Positive settings required')
    data, _ = load_data(a.cache)

    cfg = json.loads(
        (a.checkpoint / 'model_config.json').read_text()
    )
    if (
        cfg['mode'] != '44_single'
        or cfg['zeroed_slots'] != MODES['44_single']
        or cfg['original_test_used'] is not False
    ):
        raise ValueError('Expected J1 44_single checkpoint')

    # Reuse checkpoint statistics to retain the pretrained input scale.
    mean = np.asarray(
        cfg['normalization_mean'], dtype=np.float64
    )
    std = np.asarray(
        cfg['normalization_std'], dtype=np.float64
    )

    xtr, observed_tr = normalize_with_mask(
        data['train'][1], mean, std
    )
    xdv, observed_dv = normalize_with_mask(
        data['dev'][1], mean, std
    )

    rec = pd.read_csv(
        DATA / 'records.csv'
    ).set_index('record_id')
    if not rec.index.is_unique:
        raise ValueError('Duplicate records')

    grouped = {
        'train': group_data(
            data['train'][0],
            xtr,
            observed_tr,
            rec,
            a.chunk,
        ),
        'dev': group_data(
            data['dev'][0],
            xdv,
            observed_dv,
            rec,
            a.chunk,
        ),
    }

    for split, observed in (
        ('train', observed_tr),
        ('dev', observed_dv),
    ):
        missing = int((observed == 0).sum())
        print(
            f'{split}: {missing:,}/{observed.size:,} '
            'unknown feature values masked '
            '(before mode-specific exclusions)',
            flush=True,
        )
    for s,d in grouped.items(): print(f'{s}: {len(d["gms"])} raw GMs, {len(d["frame"]):,} pairs, lengths {min(map(len,d["motions"]))}..{max(map(len,d["motions"]))}',flush=True)
    print(f'Each epoch: {int(np.ceil(len(grouped["train"]["gms"])/a.gm_batch))} updates; all real pairs included, missing pair masked.',flush=True)
    if a.audit_only: return
    import keras
    old=keras.models.load_model(a.checkpoint/'best_rank.keras',compile=False)
    weights=old.get_weights()
    if a.mode=='raw': weights=build_model(keras,51,float(grouped['train']['y'].sum()/grouped['train']['valid'].sum()),a.seed).get_weights()
    out=BASE/f'{a.mode}_e{a.epochs}_eval{a.eval_every}_g{a.gm_batch}_chunk{a.chunk}_seed{a.seed}'
    out.mkdir(parents=True,exist_ok=False)
    (out/'normalization.json').write_text(json.dumps(dict(mean=mean.tolist(),std=std.tolist(),source_config=cfg),indent=2))
    summary={}
    for mode in ['control','hybrid'] if a.mode=='both' else [a.mode]:
        summary[mode]=run(keras,grouped,mode,out/mode,a,weights,old)
        (out/'comparison.json').write_text(json.dumps(summary,indent=2,allow_nan=False)); print(mode,'best_rank:',json.dumps(summary[mode]['best_rank'],indent=2),flush=True)
    print('Outputs:',out)

if __name__=='__main__': main()

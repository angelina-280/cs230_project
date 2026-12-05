"""Full Guan multi-period spectral MLP (I3). Run beside the previous spectral debug scripts.
Only original train/dev data are read. No original model or dataset is modified.
"""
import argparse
import json
import pickle
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.linalg import expm
from scipy.signal import lfilter
from evaluate_spectral_debug import ROOT, DATA, resolve_motion, spectrum_at_period, rank_scores
from reference.Iterations.train_spectral_mlp_debug import build_model, standardize, evaluate, rank_key

BASE = ROOT / 'experiments/Guan_debug_39/I_multiperiod'
MULTIPLIERS = (0.5, 0.75, 1.25, 1.5, 2.0)
EXTRA_COLUMNS = [f'psa_{m:g}T1' for m in MULTIPLIERS]


def oscillator_coefficients(period, dt, damping=.05):
    """Exact first-order-hold state transition for a linear SDOF oscillator."""
    w = 2 * np.pi / period
    # Augmented state [u, velocity, acceleration input, input slope].
    A = np.array([[0., 1., 0., 0.], [-w*w, -2*damping*w, -1., 0.],
                  [0., 0., 0., 1.], [0., 0., 0., 0.]])
    E = expm(A * dt)
    F = E[:2, :2]
    B1 = E[:2, 3] / dt
    B0 = E[:2, 2] - B1
    tr, det = np.trace(F), np.linalg.det(F)
    J = F - tr*np.eye(2)
    b = np.array([B1[0], (B0 + J @ B1)[0], (J @ B0)[0]])
    den = np.array([1., -tr, det])
    return b, den, B0[0], w*w


def fast_spectrum(a, coeff):
    """Exact FOH response at the interpolated sample times, zero initial state."""
    b, den, b0_state, w2 = coeff
    # Force u[0]=0 and u[1]=B0*a[0]+B1*a[1] (no fictitious prehistory).
    zi = np.array([-b[0]*a[0], (b0_state-b[1])*a[0]])
    u, _ = lfilter(b, den, a, zi=zi)
    sd = float(np.max(np.abs(u)))
    return sd, w2*sd


def load_data():
    bm = pd.read_csv(DATA/'buildings.csv').set_index('Identifier')
    gm = pd.read_csv(DATA/'records.csv').set_index('record_id')
    if not bm.index.is_unique or not gm.index.is_unique:
        raise ValueError('Duplicate metadata IDs')
    samples = {}
    vectors, paths, arrays, interp, peaks = {}, {}, {}, {}, {}
    records = {}
    for split, n, ng in [('train', 89423, 144), ('dev', 29808, 48)]:
        with (DATA/f'{split}.pkl').open('rb') as f:
            raw = pickle.load(f)  # trusted local dataset builder output only
        keys = {(s['building_id'],s['record_id']) for s in raw}
        bs, gs = {s['building_id'] for s in raw}, {s['record_id'] for s in raw}
        missing = {('Guan-885','Guan-GM71')} if split=='train' else set()
        if len(raw)!=n or len(keys)!=n or len(bs)!=621 or len(gs)!=ng or bs!=set(bm.index) or keys != {(b,g) for b in bs for g in gs}-missing:
            raise ValueError(f'{split}: unexpected original Guan split or missing pairs')
        records[split] = gs
        for s in raw:
            b,g = s['building_id'],s['record_id']
            v = np.asarray(s['struct'],dtype=float).reshape(-1)
            if s.get('source_id')!='Guan' or v.size!=39 or not np.isfinite(v).all() or not np.isfinite(s['drift']) or s['drift']<0:
                raise ValueError(f'Invalid sample {b}, {g}')
            if b in vectors and not np.array_equal(vectors[b],v):
                raise ValueError(f'Inconsistent structural features: {b}')
            vectors[b] = v
            # Compare paths cheaply for repeated samples; resolve once per unique string.
            path = str(s['motion_path'])
            if g in paths:
                if paths[g]!=path: raise ValueError(f'Inconsistent motion path: {g}')
                continue
            paths[g]=path
            resolved=resolve_motion(path)
            if resolve_motion(gm.at[g,'motion_path'])!=resolved:
                raise ValueError(f'Metadata path mismatch: {g}')
            a=np.load(resolved,allow_pickle=False)
            if a.ndim not in (1,2) or (a.ndim==2 and 1 not in a.shape):
                raise ValueError(f'Invalid motion shape: {g}')
            a=np.asarray(a,dtype=float).reshape(-1)
            dt=float(gm.at[g,'processed_dt_s'])
            if len(a)!=int(gm.at[g,'n_processed']) or len(a)<2 or not np.isfinite(a).all() or np.any(a==-999) or not np.isclose(dt,.02,rtol=0,atol=1e-9):
                raise ValueError(f'Invalid motion or time step: {g}')
            arrays[g]=a; peaks[g]=float(np.max(np.abs(a)))
            interp[g]=np.interp(np.arange((len(a)-1)*4+1)*.005,np.arange(len(a))*.02,a)
        samples[split]=raw
    if records['train'] & records['dev']:
        raise ValueError('Train/dev GM overlap')
    periods={b:float(bm.at[b,'Fundamental Period - s']) for b in vectors}
    if any(not np.isfinite(t) or t<=0 for t in periods.values()) or any(v<=0 for v in peaks.values()):
        raise ValueError('Nonpositive periods or peaks')
    # Verify the fast implementation against the already-tested I1 reference
    # on actual data, spanning the full range of structural periods.
    ordered=sorted(periods.values())
    check_periods=[ordered[0]*min(MULTIPLIERS), ordered[len(ordered)//2], ordered[-1]*max(MULTIPLIERS)]
    check_gms=[sorted(arrays)[0],max(arrays,key=lambda g:len(arrays[g])),max(peaks,key=peaks.get)]
    for t in check_periods:
        c=oscillator_coefficients(t,.005)
        for g in check_gms:
            ref=spectrum_at_period(arrays[g],.02,t,.05,4)
            val=fast_spectrum(interp[g],c)
            if not np.allclose(val,ref,rtol=1e-7,atol=1e-10):
                raise ValueError(f'Fast spectrum check failed at {g}, T={t}: {val} vs {ref}')
    print('Preflight: fast spectral solver agrees with I1 reference on actual GM/period checks.',flush=True)
    start=time.perf_counter()
    all_periods={t*m for t in periods.values() for m in (1., *MULTIPLIERS)}
    coeffs={t:oscillator_coefficients(t,.005) for t in all_periods}
    # Reuse exact identical periods across buildings if present.
    cache={}
    result={}
    for split, raw in samples.items():
        rows=[]; x=[]
        ordered_samples=sorted(raw,key=lambda s:(s['building_id'],s['record_id']))
        prev=None; count=0
        for s in ordered_samples:
            b,g=s['building_id'],s['record_id']; t=periods[b]
            if b!=prev:
                count+=1; prev=b
                if count==1 or count%100==0:
                    print(f'{split}: spectral features building {count}/621 ({time.perf_counter()-start:.1f} s elapsed)',flush=True)
            key=(t,g)
            if key not in cache: cache[key]=fast_spectrum(interp[g],coeffs[t])
            sd,psa=cache[key]
            additional=[]
            for m in MULTIPLIERS:
                tm=t*m; km=(tm,g)
                if km not in cache: cache[km]=fast_spectrum(interp[g],coeffs[tm])
                additional.append(cache[km][1])
            extra=np.array([t,peaks[g],psa,*additional])
            if not np.isfinite(extra).all() or np.any(extra<=0): raise ValueError(f'Invalid physical features {b}, {g}')
            rows.append(dict(building_id=b,record_id=g,period_s=t,dt_s=.02,actual_idr=float(s['drift']),processed_peak=peaks[g],sd_native_accel_s2=sd,psa_native_accel=psa,**dict(zip(EXTRA_COLUMNS,additional))))
            x.append(np.r_[vectors[b],np.log(extra)])
        result[split]=(pd.DataFrame(rows),np.asarray(x))
        print(f'{split}: {len(rows):,} pairs complete ({time.perf_counter()-start:.1f} s elapsed)',flush=True)
    return result, {k:sorted(v) for k,v in records.items()}


def train(keras,data,out,epochs,eval_every,batch_size,seed,mode):
    trf,trraw=data['train']; dvf,dvraw=data['dev']
    xtr,xdv,mean,std=standardize(trraw,dvraw)
    if mode=='control':
        xtr[:,42:]=0.; xdv[:,42:]=0.
    scale=100.
    ytr=(trf.actual_idr.to_numpy()*scale).astype('float32').reshape(-1,1)
    # Match the original 42-input initialization, with zero weights on the
    # new inputs. Both 47-slot models start with identical predictions.
    original=build_model(keras,42,float(ytr.mean()),seed)
    model=build_model(keras,xtr.shape[1],float(ytr.mean()),seed)
    weights=original.get_weights()
    weights[0]=np.pad(weights[0],((0,xtr.shape[1]-42),(0,0)))
    model.set_weights(weights)
    if not np.allclose(original.predict(xtr[:32,:42],verbose=0),model.predict(xtr[:32],verbose=0),rtol=1e-6,atol=1e-7):
        raise ValueError('Initial prediction equivalence failed')
    rng=np.random.default_rng(seed)
    cfg=dict(epochs=epochs,eval_every=eval_every,batch_size=batch_size,seed=seed,learning_rate=.001,target_scale=scale,mode=mode,feature_order=['original_struct_0_to_38','log_T1','log_peak','log_PSa_T1',*[f'log_{c}' for c in EXTRA_COLUMNS]],spectral_period_multipliers=[1.,*MULTIPLIERS],zeroed_slots=list(range(42,47)) if mode=='control' else [],normalization_mean=mean.tolist(),normalization_std=std.tolist(),normalization_fit='train pairs only',trainable_params=model.count_params(),original_test_used=False)
    (out/'model_config.json').write_text(json.dumps(cfg,indent=2)+'\n')
    def infer(x): return np.asarray(model.predict(x,batch_size=2048,verbose=0)).reshape(-1)/scale
    history=[]; best_mae=float('inf'); best_rank=None; selected={}
    start=time.perf_counter()
    print(f'{mode} MLP: {model.count_params():,} parameters; {len(xtr):,} train, {len(xdv):,} dev',flush=True)
    for epoch in range(1,epochs+1):
        ts=time.perf_counter(); order=rng.permutation(len(xtr))
        for i in range(0,len(order),batch_size):
            idx=order[i:i+batch_size]; model.train_on_batch(xtr[idx],ytr[idx])
        secs=time.perf_counter()-ts
        if epoch==1 or epoch%eval_every==0 or epoch==epochs:
            dv=evaluate(dvf,infer(xdv))[0]
            history.append(dict(epoch=epoch,train_seconds=secs,**{f'dev_{k}':v for k,v in dv.items()}))
            pd.DataFrame(history).to_csv(out/'history.csv',index=False)
            print(f'epoch={epoch} | train_seconds={secs:.1f} | dev_top1={dv["top1"]:.4f} | dev_top3={dv["top3"]:.4f} | dev_mae={dv["mae"]:.7f} | dev_shortfall={dv["mean_relative_shortfall_percent"]:.3f}% | dev_top3_shortfall={dv["mean_top3_relative_shortfall_percent"]:.3f}%',flush=True)
            if dv['mae']<best_mae:
                best_mae=dv['mae']; selected['best_mae']=epoch; model.save(out/'best_mae.keras')
            key=rank_key(dv)
            if best_rank is None or key>best_rank:
                best_rank=key; selected['best_rank']=epoch; model.save(out/'best_rank.keras')
        else:
            print(f'epoch={epoch} | train_seconds={secs:.1f}',flush=True)
    model.save(out/'last.keras'); selected['last']=epochs
    print(f'Training/evaluation loop: {time.perf_counter()-start:.1f} s',flush=True)
    summary={}
    for name,epoch in selected.items():
        model=keras.models.load_model(out/f'{name}.keras',compile=False)
        metrics={'epoch':epoch}
        for split,frame,x in [('train',trf,xtr),('dev',dvf,xdv)]:
            m,t,g=evaluate(frame,infer(x)); metrics[split]=m
            t.to_csv(out/f'{name}_{split}_predictions.csv',index=False)
            g.to_csv(out/f'{name}_{split}_governing.csv',index=False)
        summary[name]=metrics
        (out/f'{name}_metrics.json').write_text(json.dumps(metrics,indent=2,allow_nan=False)+'\n')
    return summary


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--epochs',type=int,default=50)
    p.add_argument('--eval-every',type=int,default=5)
    p.add_argument('--batch-size',type=int,default=128)
    p.add_argument('--seed',type=int,default=230)
    p.add_argument('--mode',choices=['both','control','multi'],default='both')
    a=p.parse_args()
    if min(a.epochs,a.eval_every,a.batch_size)<1 or a.seed<0: p.error('Invalid training settings')
    out=BASE/f'e{a.epochs}_eval{a.eval_every}_b{a.batch_size}_seed{a.seed}_{a.mode}'
    if out.exists(): raise FileExistsError(f'Preserving existing results: {out}')
    import keras
    data,records=load_data()
    prior=ROOT/'experiments/Guan_debug_39/I_full/e50_eval5_b128_seed230'
    for split,(frame,_) in data.items():
        old_path=prior/f'{split}_pair_scores.csv'
        if old_path.exists():
            old=pd.read_csv(old_path).sort_values(['building_id','record_id']).reset_index(drop=True)
            if not old[['building_id','record_id']].equals(frame[['building_id','record_id']]) or not np.allclose(old[['period_s','actual_idr','processed_peak','psa_native_accel']],frame[['period_s','actual_idr','processed_peak','psa_native_accel']],rtol=1e-8,atol=1e-12):
                raise ValueError(f'{split}: base features disagree with I2d')
            print(f'{split}: base features agree with I2d.',flush=True)
    out.mkdir(parents=True,exist_ok=False)
    comparison={'config':dict(train_gms=records['train'],dev_gms=records['dev'],n_buildings=621,damping_ratio=.05,response_substeps=4,spectral_period_multipliers=[1.,*MULTIPLIERS],original_test_used=False)}
    for split,(frame,_) in data.items():
        frame.to_csv(out/f'{split}_pair_scores.csv',index=False)
        comparison[split]={}
        for name,col in [('peak','processed_peak'),('psa_t1','psa_native_accel')]:
            metrics,table=rank_scores(frame,col); comparison[split][name]=metrics
            table.to_csv(out/f'{split}_{name}_governing.csv',index=False)
        print(f'{split} baselines: {json.dumps(comparison[split],indent=2)}',flush=True)
    (out/'comparison.json').write_text(json.dumps(comparison,indent=2,allow_nan=False)+'\n')
    for mode in ('control','multi') if a.mode=='both' else (a.mode,):
        sub=out/mode; sub.mkdir()
        comparison[mode]=train(keras,data,sub,a.epochs,a.eval_every,a.batch_size,a.seed,mode)
        (out/'comparison.json').write_text(json.dumps(comparison,indent=2,allow_nan=False)+'\n')
        print(mode,'best_rank:',json.dumps(comparison[mode]['best_rank'],indent=2),flush=True)
    print('Outputs:',out)


if __name__=='__main__': main()

"""K2: frozen J3/K1 checkpoint evaluation on original Guan test GMs.
No fitting, checkpoint selection, or original data modification. Run after
freezing the architecture and training protocol. Test results must not be
used for further model selection if reported as final test results.
"""
import argparse
import json
import pickle
from pathlib import Path
import numpy as np
import pandas as pd
from train_expanded_structural_debug import ROOT, DATA, I3, ADDED, load_data
from reference.Iterations.train_multiperiod_full_debug import oscillator_coefficients, fast_spectrum
from evaluate_spectral_debug import resolve_motion, spectrum_at_period, rank_scores
from reference.Iterations.train_spectral_mlp_debug import evaluate
from train_raw_hybrid_debug import group_data, infer

BASE=ROOT/'experiments/Guan_debug_39'
J3=BASE/'J_raw_hybrid/both_e300_eval5_g4_chunk4_seed230'
K1=BASE/'K1_unseen_buildings/hold0.2_split230_seed230_mlp50_hybrid300_eval5'
OUT=BASE/'K2_final_test'


def read_json(p): return json.loads(p.read_text())
def dump(p,x): p.write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')


def build_test(known, rec, cache):
    cfg=read_json(cache/'comparison.json')['config']
    bm=pd.read_csv(DATA/'buildings.csv').set_index('Identifier')
    if not bm.index.is_unique or len(bm)!=621: raise ValueError('Invalid building metadata')
    # Retain the exact cached 39 structural inputs and verify test vectors match.
    f,x=known['train']; vectors={}
    for b,ix in f.groupby('building_id').indices.items():
        vectors[b]=x[ix[0],:39]
    with (DATA/'test.pkl').open('rb') as h: raw=pickle.load(h) # trusted local data only
    keys={(s['building_id'],s['record_id']) for s in raw}
    gs={g for b,g in keys}; bs={b for b,g in keys}
    if len(raw)!=29808 or len(keys)!=len(raw) or len(gs)!=48 or bs!=set(vectors) or keys!={(b,g) for b in bs for g in gs}: raise ValueError('Unexpected test grid')
    if gs & (set(cfg['train_gms'])|set(cfg['dev_gms'])): raise ValueError('GM leakage')
    arr={}; interp={}; paths={}; peaks={}
    for s in raw:
        b,g=s['building_id'],s['record_id']; v=np.asarray(s['struct'],float).reshape(-1)
        if s.get('source_id')!='Guan' or not np.array_equal(v,vectors[b]) or not np.isfinite(s['drift']) or s['drift']<0: raise ValueError(f'Invalid sample {b}, {g}')
        path=str(s['motion_path'])
        if g in paths:
            if paths[g]!=path: raise ValueError(f'Inconsistent path {g}')
            continue
        paths[g]=path; r=rec.loc[g]; p=resolve_motion(path)
        if p!=resolve_motion(r.motion_path): raise ValueError(f'Path mismatch {g}')
        a=np.asarray(np.load(p,allow_pickle=False),float).reshape(-1)
        if len(a)<2 or len(a)!=int(r.n_processed) or not np.isfinite(a).all() or np.any(a==-999) or not np.isclose(r.processed_dt_s,.02): raise ValueError(f'Invalid motion {g}')
        arr[g]=a; peaks[g]=float(np.max(np.abs(a)))
        interp[g]=np.interp(np.arange((len(a)-1)*4+1)*.005,np.arange(len(a))*.02,a)
    periods={b:float(bm.at[b,'Fundamental Period - s']) for b in bs}
    if any(not np.isfinite(t) or t<=0 for t in periods.values()) or any(p<=0 for p in peaks.values()): raise ValueError('Invalid period or peak')
    coeff={t:oscillator_coefficients(t,.005) for t in set(periods.values())}
    # Check solver on actual test inputs without using response labels.
    for t in [min(periods.values()),max(periods.values())]:
        for g in [sorted(gs)[0],max(peaks,key=peaks.get)]:
            np.testing.assert_allclose(fast_spectrum(interp[g],coeff[t]),spectrum_at_period(arr[g],.02,t,.05,4),rtol=1e-7,atol=1e-10)
    rows=[]; features=[]; spectra={}
    for s in sorted(raw,key=lambda s:(s['building_id'],s['record_id'])):
        b,g=s['building_id'],s['record_id']; t=periods[b]; key=(t,g)
        if key not in spectra: spectra[key]=fast_spectrum(interp[g],coeff[t])
        sd,psa=spectra[key]
        if not np.isfinite(psa) or psa<=0: raise ValueError(f'Invalid spectrum {b},{g}')
        extra=bm.loc[b,ADDED].to_numpy(float)
        rows.append(dict(building_id=b,record_id=g,period_s=t,dt_s=.02,actual_idr=float(s['drift']),processed_peak=peaks[g],sd_native_accel_s2=sd,psa_native_accel=psa))
        # Slots 42:47 are inactive in all frozen models. They are zeroed
        # AFTER applying saved normalization, exactly as in training.
        features.append(np.r_[vectors[b],np.log([t,peaks[g],psa]),np.zeros(5),extra])
    return pd.DataFrame(rows),np.asarray(features),sorted(gs)


def normalize(x, norm):
    m=np.asarray(norm['mean'],float); s=np.asarray(norm['std'],float)
    if m.shape!=(51,) or s.shape!=(51,) or not np.isfinite(m).all() or not np.isfinite(s).all() or np.any(s<=0): raise ValueError('Invalid saved normalization')
    z=((x-m)/s).astype('float32'); z[:,42:47]=0.
    if not np.isfinite(z).all(): raise ValueError('Nonfinite normalized input')
    return z


def check_config(directory, mode):
    cfg=read_json(directory/'config.json'); metrics=read_json(directory/'best_rank_metrics.json')
    if cfg['mode']!=mode or cfg['chunk']!=4 or cfg['gm_batch']!=4 or cfg['target_scale']!=100 or cfg['original_test_used'] is not False or cfg['feature_zeroed']!=list(range(42,47)): raise ValueError(f'Unexpected model config: {directory}')
    return metrics


def score(keras, pair, rec, directory, norm, mode):
    f,x=pair; z=normalize(x,norm)
    model=keras.models.load_model(directory/'best_rank.keras',compile=False)
    if mode=='mlp': return np.asarray(model.predict(z,batch_size=2048,verbose=0)).reshape(-1)/100.
    d=group_data(f,z,rec,4)
    return infer(model,d,mode,4)


def subset(pair, ids):
    f,x=pair; keep=f.building_id.isin(ids).to_numpy()
    return f.loc[keep].reset_index(drop=True),x[keep]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--confirm-final',action='store_true',help='Confirm model selection is frozen; evaluates test labels')
    p.add_argument('--j3',type=Path,default=J3); p.add_argument('--k1',type=Path,default=K1)
    p.add_argument('--cache',type=Path,default=I3); p.add_argument('--out',type=Path,default=OUT)
    a=p.parse_args()
    if not a.confirm_final: p.error('Freeze model selection before opening the test set; then pass --confirm-final')
    if a.out.exists(): raise FileExistsError(f'Preserving existing output: {a.out}')
    import keras
    known,_=load_data(a.cache)
    rec=pd.read_csv(DATA/'records.csv').set_index('record_id')
    if not rec.index.is_unique: raise ValueError('Duplicate records')
    split=read_json(a.k1/'split.json'); seen=set(split['seen_buildings']); held=set(split['heldout_buildings'])
    if len(seen)!=497 or len(held)!=124 or seen&held or seen|held!=set(known['train'][0].building_id) or split['original_test_used'] is not False: raise ValueError('Unexpected K1 split')
    jnorm=read_json(a.j3/'normalization.json'); knorm=read_json(a.k1/'normalization.json')
    # Preflight: reproduce the frozen development metrics before opening test.
    specs=[('J3_hybrid',a.j3/'hybrid',jnorm,'hybrid',known['dev'],235),('J3_control',a.j3/'control',jnorm,'control',known['dev'],0),('K1_hybrid',a.k1/'hybrid',knorm,'hybrid',subset(known['dev'],seen),275),('K1_control',a.k1/'control',knorm,'control',subset(known['dev'],seen),None)]
    for name,d,norm,mode,pair,epoch in specs:
        saved=check_config(d,mode)
        if epoch is not None and saved['epoch']!=epoch: raise ValueError(f'{name}: unexpected selected epoch')
        m=evaluate(pair[0],score(keras,pair,rec,d,norm,mode))[0]
        for k in ('top1','top3','mae','mean_relative_shortfall_percent'):
            np.testing.assert_allclose(m[k],saved['dev'][k],rtol=1e-5,atol=1e-8,err_msg=f'{name} {k}')
        print(f'Preflight: {name} epoch {saved["epoch"]} reproduces development metrics.',flush=True)
    f,x,gs=build_test(known,rec,a.cache); pair=(f,x)
    print(f'Test: {len(f):,} pairs, {len(gs)} disjoint records.',flush=True)
    a.out.mkdir(parents=True,exist_ok=False)
    results={'config':dict(test_gms=gs,j3=str(a.j3),k1=str(a.k1),no_training=True,checkpoint_selection='frozen best_rank from development',n_test_pairs=len(f))}
    for label,subset_pair,models in [('all_buildings',pair,[('J3_control',a.j3/'control',jnorm,'control'),('J3_hybrid',a.j3/'hybrid',jnorm,'hybrid')]),('unseen_buildings',subset(pair,held),[('K1_mlp',a.k1/'mlp',knorm,'mlp'),('K1_control',a.k1/'control',knorm,'control'),('K1_hybrid',a.k1/'hybrid',knorm,'hybrid')]),('seen_buildings_K1',subset(pair,seen),[('K1_control',a.k1/'control',knorm,'control'),('K1_hybrid',a.k1/'hybrid',knorm,'hybrid')])]:
        dest=a.out/label; dest.mkdir(); frame=subset_pair[0]; metrics={}
        for name,col in [('peak','processed_peak'),('psa_t1','psa_native_accel')]:
            m,g=rank_scores(frame,col); metrics[name]=m; g.to_csv(dest/f'{name}_governing.csv',index=False)
        for name,d,norm,mode in models:
            pred=score(keras,subset_pair,rec,d,norm,mode)
            m,t,g=evaluate(frame,pred); metrics[name]=m
            t.to_csv(dest/f'{name}_predictions.csv',index=False); g.to_csv(dest/f'{name}_governing.csv',index=False)
        results[label]=metrics; dump(dest/'metrics.json',metrics); dump(a.out/'comparison.json',results)
        print(label,json.dumps(metrics,indent=2),flush=True)
    print('Outputs:',a.out)

if __name__=='__main__': main()

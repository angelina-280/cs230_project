"""J1: matched 40/44 structural-feature and single/multi-period MLP ablation.
Uses I3 cached spectral features and original Guan train/dev only.
Run beside train_multiperiod_full_debug.py and its dependencies.
"""
import argparse
import json
import pickle
import time
import numpy as np
import pandas as pd
from reference.Iterations.train_multiperiod_full_debug import ROOT, DATA, EXTRA_COLUMNS, MULTIPLIERS
from reference.Iterations.train_spectral_mlp_debug import build_model, standardize, evaluate, rank_key
from evaluate_spectral_debug import rank_scores

BASE = ROOT / 'experiments/Guan_debug_39/J1_expanded_structural'
I3 = ROOT / 'experiments/Guan_debug_39/I_multiperiod/e50_eval5_b128_seed230_both'
ADDED = ['Number of Bays (x)', 'Number of Bays (y)', 'Floor DL - psf', 'Roof DL - psf']
PHYS = ['period_s', 'processed_peak', 'psa_native_accel', *EXTRA_COLUMNS]
MODES = {'40_single': list(range(42,51)), '40_multi': list(range(47,51)),
         '44_single': list(range(42,47)), '44_multi': []}


def load_data(cache):
    cfg = json.loads((cache/'comparison.json').read_text())['config']
    if cfg['n_buildings'] != 621 or cfg['damping_ratio'] != .05 or cfg['response_substeps'] != 4 or cfg['spectral_period_multipliers'] != [1.,*MULTIPLIERS] or cfg['original_test_used'] is not False:
        raise ValueError('Unexpected I3 spectral settings')
    bm = pd.read_csv(DATA/'buildings.csv').set_index('Identifier')
    if not bm.index.is_unique or len(bm)!=621:
        raise ValueError('Invalid building IDs')
    extra = bm[ADDED].apply(pd.to_numeric, errors='raise')
    if not np.isfinite(extra.to_numpy()).all() or (extra.iloc[:,:2]<=0).any().any() or not np.allclose(extra.iloc[:,:2],np.round(extra.iloc[:,:2])) or (extra.iloc[:,2:]<0).any().any():
        raise ValueError('Invalid bay counts/dead loads')
    audit = {col:dict(min=float(extra[col].min()), max=float(extra[col].max()), unique=int(extra[col].nunique()), std=float(extra[col].std(ddof=0))) for col in ADDED}
    print('Additional structural feature audit (621 buildings):',json.dumps(audit,indent=2),flush=True)
    result={}; vectors={}; records={}
    for split,n,ng in [('train',89423,144),('dev',29808,48)]:
        with (DATA/f'{split}.pkl').open('rb') as f:
            raw=pickle.load(f) # trusted local dataset only
        samples={(s['building_id'],s['record_id']):s for s in raw}
        bs={b for b,g in samples}; gs={g for b,g in samples}; records[split]=gs
        missing={('Guan-885','Guan-GM71')} if split=='train' else set()
        if len(raw)!=n or len(samples)!=n or bs!=set(bm.index) or len(gs)!=ng or gs!=set(cfg[f'{split}_gms']) or set(samples)!={(b,g) for b in bs for g in gs}-missing:
            raise ValueError(f'{split}: unexpected split')
        frame=pd.read_csv(cache/f'{split}_pair_scores.csv').sort_values(['building_id','record_id']).reset_index(drop=True)
        keys=list(zip(frame.building_id,frame.record_id))
        if len(keys)!=n or len(set(keys))!=n or set(keys)!=set(samples):
            raise ValueError(f'{split}: cached pair mismatch')
        x=[]
        for key,y in zip(keys,frame.actual_idr):
            s=samples[key]; b=key[0]; v=np.asarray(s['struct'],dtype=float).reshape(-1)
            if s.get('source_id')!='Guan' or len(v)!=39 or not np.isfinite(v).all() or not np.isfinite(y) or y<0 or not np.isclose(y,s['drift'],rtol=1e-8,atol=1e-12):
                raise ValueError(f'Invalid sample or stale label: {key}')
            if b in vectors and not np.array_equal(vectors[b],v):
                raise ValueError(f'Inconsistent vector: {b}')
            vectors[b]=v; x.append(v)
        physics=frame[PHYS].to_numpy(float)
        if not np.isfinite(physics).all() or np.any(physics<=0) or not np.allclose(frame.dt_s,.02,rtol=0,atol=1e-9) or not np.allclose(frame.period_s,bm.loc[frame.building_id,'Fundamental Period - s'].to_numpy(float),rtol=1e-8,atol=1e-12):
            raise ValueError(f'{split}: invalid cached physical inputs')
        add=extra.loc[frame.building_id].to_numpy(float)
        frame=frame.assign(**{col:add[:,i] for i,col in enumerate(ADDED)})
        result[split]=(frame,np.column_stack([x,np.log(physics),add]))
        print(f'{split}: {n:,} pairs, 51 feature slots, cached spectra aligned',flush=True)
    if records['train'] & records['dev']:
        raise ValueError('Train/dev overlap')
    return result,audit


def train(keras,data,out,epochs,eval_every,batch_size,seed,mode):
    trf,trraw=data['train']; dvf,dvraw=data['dev']
    xtr,xdv,mean,std=standardize(trraw,dvraw)
    zeroed=MODES[mode]
    xtr[:,zeroed]=0.; xdv[:,zeroed]=0.
    scale=100.
    ytr=(trf.actual_idr.to_numpy()*scale).astype('float32').reshape(-1,1)
    # Match the original 42-input initialization, with zero weights on the
    # new inputs. All 51-slot models start with identical predictions.
    original=build_model(keras,42,float(ytr.mean()),seed)
    model=build_model(keras,xtr.shape[1],float(ytr.mean()),seed)
    weights=original.get_weights()
    weights[0]=np.pad(weights[0],((0,xtr.shape[1]-42),(0,0)))
    model.set_weights(weights)
    if not np.allclose(original.predict(xtr[:32,:42],verbose=0),model.predict(xtr[:32],verbose=0),rtol=1e-6,atol=1e-7):
        raise ValueError('Initial prediction equivalence failed')
    rng=np.random.default_rng(seed)
    cfg=dict(epochs=epochs,eval_every=eval_every,batch_size=batch_size,seed=seed,learning_rate=.001,target_scale=scale,mode=mode,feature_order=['original_struct_0_to_38','log_T1','log_peak','log_PSa_T1',*[f'log_{c}' for c in EXTRA_COLUMNS],*ADDED],spectral_period_multipliers=[1.,*MULTIPLIERS],zeroed_slots=zeroed,active_inputs=51-len(zeroed),structural_features=40 if mode.startswith('40') else 44,normalization_mean=mean.tolist(),normalization_std=std.tolist(),normalization_fit='train pairs only',trainable_params=model.count_params(),original_test_used=False)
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
    p.add_argument('--cache',type=str,default=str(I3))
    p.add_argument('--mode',choices=['all',*MODES],default='all')
    p.add_argument('--audit-only',action='store_true')
    a=p.parse_args()
    if min(a.epochs,a.eval_every,a.batch_size)<1 or a.seed<0: p.error('Invalid training settings')
    from pathlib import Path
    cache=Path(a.cache)
    data,audit=load_data(cache)
    if a.audit_only: return
    out=BASE/f'e{a.epochs}_eval{a.eval_every}_b{a.batch_size}_seed{a.seed}_{a.mode}'
    if out.exists(): raise FileExistsError(f'Preserving existing results: {out}')
    import keras
    out.mkdir(parents=True,exist_ok=False)
    comparison={'config':dict(cache=str(cache),feature_audit=audit,original_test_used=False)}
    for split,(frame,_) in data.items():
        comparison[split]={name:rank_scores(frame,col)[0] for name,col in [('peak','processed_peak'),('psa_t1','psa_native_accel')]}
    for mode in MODES if a.mode=='all' else [a.mode]:
        sub=out/mode; sub.mkdir()
        comparison[mode]=train(keras,data,sub,a.epochs,a.eval_every,a.batch_size,a.seed,mode)
        (out/'comparison.json').write_text(json.dumps(comparison,indent=2,allow_nan=False)+'\n')
        print(mode,'best_rank:',json.dumps(comparison[mode]['best_rank'],indent=2),flush=True)
    print('Outputs:',out)


if __name__=='__main__': main()

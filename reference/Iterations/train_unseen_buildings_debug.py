"""K1: building-disjoint validation of the J1 -> J3 single-period recipe.
Run beside train_raw_hybrid_debug.py. No original test.pkl is read.
Hold out groups of identical structural inputs; fit on remaining buildings only.
Select checkpoints on seen-building, unseen-GM development pairs only.
Score held-out buildings only after both models have finished training.
"""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import pandas as pd
from train_expanded_structural_debug import ROOT, DATA, I3, load_data, train as train_mlp
from train_raw_hybrid_debug import group_data, run as train_grouped, infer
from reference.Iterations.train_spectral_mlp_debug import standardize, evaluate
from evaluate_spectral_debug import rank_scores

OUT = ROOT / 'experiments/Guan_debug_39/K1_unseen_buildings'
STRUCT = [*range(40), *range(47,51)]


def building_split(data, fraction, seed):
    groups, vectors = {}, {}
    for frame, x in data.values():
        for b, indices in frame.groupby('building_id', sort=True).indices.items():
            v=x[indices][:,STRUCT]
            if not np.all(v == v[0]):
                raise ValueError(f'Inconsistent structural inputs: {b}')
            key=tuple(v[0].tolist())
            if b in vectors and vectors[b]!=key:
                raise ValueError(f'Inconsistent across splits: {b}')
            vectors[b]=key
    for b in sorted(vectors):
        groups.setdefault(vectors[b], []).append(b)
    ordered=list(groups.values())
    rng=np.random.default_rng(seed)
    # Deterministic, label-independent, approximate 20% by building count.
    held=[]; target=max(1,round(fraction*len(vectors)))
    for i in rng.permutation(len(ordered)):
        if len(held)>=target: break
        held.extend(ordered[i])
    hold=set(held); seen=set(vectors)-hold
    if not seen or not hold: raise ValueError('Empty building partition')
    if {vectors[b] for b in seen}&{vectors[b] for b in hold}:
        raise ValueError('Identical structural vector crosses split')
    return seen,hold,len(groups)


def subset(pair, buildings):
    f,x=pair
    mask=f.building_id.isin(buildings).to_numpy()
    return f.loc[mask].reset_index(drop=True),x[mask].copy()


def pack(pair, mean, std, rec, chunk):
    f,x=pair
    return group_data(f,((x-mean)/std).astype('float32'),rec,chunk)


def dump(path,obj):
    path.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,default=I3)
    p.add_argument('--holdout',type=float,default=.2)
    p.add_argument('--split-seed',type=int,default=230)
    p.add_argument('--seed',type=int,default=230)
    p.add_argument('--mlp-epochs',type=int,default=50)
    p.add_argument('--epochs',type=int,default=300)
    p.add_argument('--eval-every',type=int,default=5)
    p.add_argument('--audit-only',action='store_true')
    a=p.parse_args()
    if not 0<a.holdout<1 or min(a.mlp_epochs,a.epochs,a.eval_every)<1 or min(a.seed,a.split_seed)<0:
        p.error('Invalid settings')
    data,_=load_data(a.cache)
    seen,hold,n_groups=building_split(data,a.holdout,a.split_seed)
    fitting={s:subset(data[s],seen) for s in ('train','dev')}
    held={'unseen_buildings_seen_gms':subset(data['train'],hold),
          'unseen_buildings_unseen_gms':subset(data['dev'],hold)}
    info=dict(split_seed=a.split_seed,seed=a.seed,requested_holdout=a.holdout,
              n_structural_groups=n_groups,n_seen_buildings=len(seen),n_heldout_buildings=len(hold),
              seen_buildings=sorted(seen),heldout_buildings=sorted(hold),
              n_pairs={s:len(f) for s,(f,x) in {**fitting,**held}.items()},
              original_test_used=False,checkpoint_selection='seen buildings, original dev GMs only',
              prior_experiments_used_all_buildings=True,
              feature_normalization='refit standardization on fitting pairs only; original 39 cached structural inputs retained')
    print(f'Building-disjoint split: {len(seen)} fitting / {len(hold)} held out; {n_groups} unique structural vectors')
    print('Pair counts:',json.dumps(info['n_pairs'],indent=2),flush=True)
    if a.audit_only: return
    import keras
    out=OUT/f'hold{a.holdout:g}_split{a.split_seed}_seed{a.seed}_mlp{a.mlp_epochs}_hybrid{a.epochs}_eval{a.eval_every}'
    out.mkdir(parents=True,exist_ok=False)
    dump(out/'split.json',info)
    mlp=out/'mlp'; mlp.mkdir()
    print('Stage 1: fresh MLP; no full-population weights loaded',flush=True)
    results={'split':info,'mlp':train_mlp(keras,fitting,mlp,a.mlp_epochs,a.eval_every,128,a.seed,'44_single')}
    dump(out/'comparison.json',results)
    xtr,xdv,mean,std=standardize(fitting['train'][1],fitting['dev'][1])
    config=json.loads((mlp/'model_config.json').read_text())
    np.testing.assert_allclose(mean,config['normalization_mean'],rtol=1e-8,atol=1e-10)
    np.testing.assert_allclose(std,config['normalization_std'],rtol=1e-8,atol=1e-10)
    rec=pd.read_csv(DATA/'records.csv').set_index('record_id')
    if not rec.index.is_unique: raise ValueError('Duplicate records')
    grouped={s:group_data(fitting[s][0],x,rec,4) for s,x in [('train',xtr),('dev',xdv)]}
    settings=SimpleNamespace(chunk=4,seed=a.seed,gm_batch=4,epochs=a.epochs,eval_every=a.eval_every,checkpoint=mlp)
    old=keras.models.load_model(mlp/'best_rank.keras',compile=False)
    weights=old.get_weights()
    dump(out/'normalization.json',dict(mean=mean.tolist(),std=std.tolist(),source_config=config))
    print('Stage 2: matched control and hybrid; both initialized from fresh MLP',flush=True)
    for mode in ('control','hybrid'):
        results[mode]=train_grouped(keras,grouped,mode,out/mode,settings,weights,old)
        dump(out/'comparison.json',results)
        print(mode,'seen-building dev best_rank:',json.dumps(results[mode]['best_rank']['dev'],indent=2),flush=True)
    # No held-out labels used for any checkpoint or hyperparameter selection.
    results['heldout']={}
    for split,pair in held.items():
        d=pack(pair,mean,std,rec,4)
        f=d['frame']; dest=out/split; dest.mkdir()
        metrics={}
        for name,col in [('peak','processed_peak'),('psa_t1','psa_native_accel')]:
            m,g=rank_scores(f,col); metrics[name]=m; g.to_csv(dest/f'{name}_governing.csv',index=False)
        # Score the initial MLP plus the two matched continuations.
        x=((pair[1]-mean)/std).astype('float32'); x[:,42:47]=0.
        predictions={'mlp':np.asarray(old.predict(x,batch_size=2048,verbose=0)).reshape(-1)/100.}
        for mode in ('control','hybrid'):
            saved=keras.models.load_model(out/mode/'best_rank.keras',compile=False)
            predictions[mode]=infer(saved,d,mode,4)
        for name,pred in predictions.items():
            m,t,g=evaluate(f,pred); metrics[name]=m
            t.to_csv(dest/f'{name}_predictions.csv',index=False); g.to_csv(dest/f'{name}_governing.csv',index=False)
        results['heldout'][split]=metrics
        dump(dest/'metrics.json',metrics)
        dump(out/'comparison.json',results)
        print(split,json.dumps(metrics,indent=2),flush=True)
    print('Outputs:',out)

if __name__=='__main__': main()

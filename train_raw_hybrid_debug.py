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
from train_spectral_mlp_debug import build_model, standardize, evaluate, rank_key
from evaluate_spectral_debug import resolve_motion

BASE = ROOT / 'experiments/Guan_debug_39/J_raw_hybrid'
J1 = ROOT / 'experiments/Guan_debug_39/J1_expanded_structural/e50_eval5_b128_seed230_all/44_single'


def group_data(frame, x, records, chunk):
    buildings = sorted(frame.building_id.unique())
    gms = sorted(frame.record_id.unique())
    bi = {b:i for i,b in enumerate(buildings)}
    gi = {g:i for i,g in enumerate(gms)}
    b = frame.building_id.map(bi).to_numpy(int)
    g = frame.record_id.map(gi).to_numpy(int)
    shape = (len(gms),len(buildings))
    slots = np.zeros((*shape,x.shape[1]),np.float32)
    slots[g,b] = x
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
    return dict(frame=frame,x=slots,y=y,valid=valid,b=b,g=g,motions=motions,chunk=chunk,gms=gms)


def pad(motions, chunk):
    n=((max(map(len,motions))+chunk-1)//chunk)*chunk
    arr=np.full((len(motions),n,1),-999.,np.float32)
    for i,a in enumerate(motions): arr[i,:len(a),0]=a
    return arr


def make_model(keras, old_weights, mode, chunk, seed):
    keras.utils.set_random_seed(seed)
    ops=keras.ops
    pairs=keras.Input((None,51),name='pair_features')
    inputs={'pair_features':pairs}
    if mode!='control':
        motion=keras.Input((None,1),name='motion'); inputs['motion']=motion
        valid=ops.not_equal(motion,-999.)
        # Pack consecutive samples as channels without dropping acceleration values.
        blocks=keras.layers.Reshape((-1,chunk))(ops.where(valid,motion,0.))
        mask=ops.any(keras.layers.Reshape((-1,chunk))(valid),axis=-1)
        seq=keras.layers.LSTM(64,return_sequences=True,name='gm_lstm')(blocks,mask=mask)
        enc=ops.max(ops.where(ops.expand_dims(mask,-1),seq,-1e9),axis=1)
        # Broadcast each GM embedding to every building in its group.
        enc=ops.expand_dims(enc,1)+ops.zeros_like(pairs[:,:,:1])
    else:
        enc=ops.repeat(ops.zeros_like(pairs[:,:,:1]),64,axis=-1)
    h=keras.layers.Concatenate(name='fusion')([pairs,enc])
    h=keras.layers.Dense(64,activation='relu',name='head1')(h)
    h=keras.layers.Dense(32,activation='relu',name='head2')(h)
    y=keras.layers.Dense(1,activation='softplus',name='drift')(h)
    model=keras.Model(inputs,y,name=mode+'_gm_grouped')
    # Control and hybrid start at exactly the same pretrained MLP predictions.
    model.get_layer('head1').set_weights([np.pad(old_weights[0],((0,64),(0,0))),old_weights[1]])
    model.get_layer('head2').set_weights(old_weights[2:4]); model.get_layer('drift').set_weights(old_weights[4:6])
    model.compile(optimizer=keras.optimizers.Adam(.001 if mode=='raw' else .0003),loss='mse')
    return model


def batch(d,ids,mode):
    x={'pair_features':d['x'][ids].copy()}
    if mode=='raw': x['pair_features'][:,:,40:47]=0 # 39 original + T1 + four extra building features
    else: x['pair_features'][:,:,42:47]=0 # retain PGA and PSa(T1), exclude five other periods
    if mode!='control': x['motion']=pad([d['motions'][i] for i in ids],d['chunk'])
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
            h=model.get_layer('head1'); w,b=h.get_weights(); test=w.copy(); test[51:]=.01; h.set_weights([test,b])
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
    data,_=load_data(a.cache); xtr,xdv,mean,std=standardize(data['train'][1],data['dev'][1])
    cfg=json.loads((a.checkpoint/'model_config.json').read_text())
    if cfg['mode']!='44_single' or cfg['zeroed_slots']!=MODES['44_single'] or cfg['original_test_used'] is not False: raise ValueError('Expected J1 44_single checkpoint')
    np.testing.assert_allclose(mean,cfg['normalization_mean'],rtol=1e-8,atol=1e-10); np.testing.assert_allclose(std,cfg['normalization_std'],rtol=1e-8,atol=1e-10)
    rec=pd.read_csv(DATA/'records.csv').set_index('record_id')
    if not rec.index.is_unique: raise ValueError('Duplicate records')
    grouped={s:group_data(data[s][0],x,rec,a.chunk) for s,x in [('train',xtr),('dev',xdv)]}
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

"""J4: matched ranking-aware fine-tuning of the successful J3 hybrid.
Run from project root beside train_raw_hybrid_debug.py. Train/dev only.
Preserves all original datasets and checkpoints. Keras 3 required.
"""
import argparse
import json
import time
from pathlib import Path
import numpy as np
import pandas as pd
from train_raw_hybrid_debug import ROOT, DATA, I3, BASE, group_data, batch, infer
from train_expanded_structural_debug import load_data
from reference.Iterations.train_spectral_mlp_debug import standardize, evaluate, rank_key

SOURCE = BASE / 'both_e300_eval5_g4_chunk4_seed230'
OUT = ROOT / 'experiments/Guan_debug_39/J4_hybrid_ranking'


def rank_targets(d):
    """Pack scaled targets, validity and training-only top-three flags."""
    y, valid = d['y'][..., 0], d['valid']
    ranked = np.where(valid > 0, y, -np.inf)
    cutoff = np.sort(ranked, axis=0)[-min(3, len(ranked))]
    top = (ranked >= cutoff[None, :]) & (valid > 0)
    return np.stack([y, valid, top.astype(np.float32)], axis=-1).astype(np.float32)


def make_loss(keras, lam, margin=.05, top_weight=5.):
    """Compare GMs in the same batch, separately for each building.
    Directed pairs with larger true drift are counted once; ties/missing pairs
    excluded. Both loss components are in squared scaled-IDR units.
    """
    o = keras.ops
    def loss(y_true, y_pred):
        y_true = o.convert_to_tensor(y_true, dtype="float32")
        y_pred = o.convert_to_tensor(y_pred, dtype="float32")
        y, valid, top = y_true[..., 0], y_true[..., 1], y_true[..., 2]
        p = y_pred[..., 0]
        mse = o.sum(valid * o.square(y-p)) / o.maximum(o.sum(valid), 1.)
        if lam == 0:
            return mse
        dy = y[:, None, :] - y[None, :, :]
        dp = p[:, None, :] - p[None, :, :]
        w = o.cast(dy > 0., 'float32') * valid[:, None, :] * valid[None, :, :]
        w = w * (1. + (top_weight-1.) * top[:, None, :])
        penalty = o.square(o.maximum(o.minimum(o.maximum(dy, 0.), margin)-dp, 0.))
        rank = o.sum(w*penalty) / o.maximum(o.sum(w), 1.)
        return mse + lam*rank
    return loss


def run(keras, grouped, source, out, a, lam, reference):
    keras.utils.set_random_seed(a.seed)
    model = keras.models.load_model(source, compile=False)
    model.compile(optimizer=keras.optimizers.Adam(a.lr), loss=make_loss(keras, lam))
    tr, dv = grouped['train'], grouped['dev']
    targets = rank_targets(tr)
    rng = np.random.default_rng(a.seed)
    out.mkdir()
    config = dict(rank_weight=lam, top3_pair_weight=5., max_margin_scaled_idr=.05,
                  seed=a.seed, epochs=a.epochs, eval_every=a.eval_every, learning_rate=a.lr,
                  gm_batch=a.gm_batch, chunk=a.chunk, source_checkpoint=str(source),
                  original_test_used=False, target_scale=100, trainable_params=model.count_params(),
                  comparison_scope='within each shuffled GM batch, same building only')
    (out/'config.json').write_text(json.dumps(config, indent=2))
    best_rank = None; best_mae = float('inf'); chosen = {}; history = []
    start = time.perf_counter()
    for epoch in range(a.epochs+1):
        ts=time.perf_counter(); losses=[]
        if epoch:
            order = rng.permutation(len(tr['gms']))
            for i in range(0, len(order), a.gm_batch):
                ids=order[i:i+a.gm_batch]
                model.reset_metrics()
                value=model.train_on_batch(batch(tr, ids, 'hybrid'), targets[ids])
                value=float(np.asarray(value).reshape(-1)[0])
                if not np.isfinite(value): raise ValueError('Nonfinite training loss')
                losses.append(value)
        elapsed=time.perf_counter()-ts
        if epoch in (0,1,a.epochs) or epoch%a.eval_every==0:
            m=evaluate(dv['frame'],infer(model,dv,'hybrid',a.gm_batch))[0]
            if epoch==0:
                for k in ('top1','top3','mae','mean_relative_shortfall_percent'):
                    np.testing.assert_allclose(m[k],reference[k],rtol=1e-5,atol=1e-8,err_msg=k)
            history.append(dict(epoch=epoch,train_seconds=elapsed,train_loss=float(np.mean(losses)) if losses else None,**{f'dev_{k}':v for k,v in m.items()}))
            pd.DataFrame(history).to_csv(out/'history.csv',index=False)
            print(f'lambda={lam:g} epoch={epoch} | dev_top1={m["top1"]:.4f} | dev_top3={m["top3"]:.4f} | dev_mae={m["mae"]:.7f} | dev_shortfall={m["mean_relative_shortfall_percent"]:.3f}% | train_seconds={elapsed:.1f}',flush=True)
            key=rank_key(m)
            if best_rank is None or key>best_rank:
                best_rank=key; chosen['best_rank']=epoch; model.save(out/'best_rank.keras')
            if m['mae']<best_mae:
                best_mae=m['mae']; chosen['best_mae']=epoch; model.save(out/'best_mae.keras')
        else:
            print(f'lambda={lam:g} epoch={epoch} | train_seconds={elapsed:.1f}',flush=True)
    chosen['last']=a.epochs; model.save(out/'last.keras')
    print(f'lambda={lam:g}: training/eval loop {time.perf_counter()-start:.1f}s',flush=True)
    result={}
    for tag,epoch in chosen.items():
        saved=keras.models.load_model(out/f'{tag}.keras',compile=False)
        metrics=dict(epoch=epoch)
        for split,d in grouped.items():
            m,t,g=evaluate(d['frame'],infer(saved,d,'hybrid',a.gm_batch)); metrics[split]=m
            t.to_csv(out/f'{tag}_{split}_predictions.csv',index=False)
            g.to_csv(out/f'{tag}_{split}_governing.csv',index=False)
        (out/f'{tag}_metrics.json').write_text(json.dumps(metrics,indent=2,allow_nan=False)); result[tag]=metrics
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,default=SOURCE)
    p.add_argument('--cache',type=Path,default=I3)
    p.add_argument('--weights',nargs='+',type=float,default=[0.,1.,5.])
    p.add_argument('--epochs',type=int,default=50)
    p.add_argument('--eval-every',type=int,default=5)
    p.add_argument('--lr',type=float,default=.0001)
    p.add_argument('--seed',type=int,default=230)
    p.add_argument('--gm-batch',type=int,default=4)
    p.add_argument('--chunk',type=int,default=4)
    p.add_argument('--audit-only',action='store_true')
    a=p.parse_args()
    if min(a.epochs,a.eval_every,a.chunk)<1 or a.gm_batch<2 or a.seed<0 or not np.isfinite(a.lr) or a.lr<=0 or any(not np.isfinite(w) or w<0 for w in a.weights) or len(set(a.weights))!=len(a.weights):
        p.error('Invalid training settings')
    cfg=json.loads((a.source/'hybrid/config.json').read_text())
    norm=json.loads((a.source/'normalization.json').read_text())
    ref=json.loads((a.source/'hybrid/best_rank_metrics.json').read_text())
    source=a.source/'hybrid/best_rank.keras'
    if cfg['mode']!='hybrid' or cfg['chunk']!=a.chunk or cfg['original_test_used'] is not False or cfg['feature_zeroed']!=list(range(42,47)) or not source.is_file():
        raise ValueError('Expected compatible single-period J3 hybrid checkpoint')
    data,_=load_data(a.cache)
    xtr,xdv,mean,std=standardize(data['train'][1],data['dev'][1])
    np.testing.assert_allclose(mean,norm['mean'],rtol=1e-8,atol=1e-10)
    np.testing.assert_allclose(std,norm['std'],rtol=1e-8,atol=1e-10)
    rec=pd.read_csv(DATA/'records.csv').set_index('record_id',verify_integrity=True)
    grouped={s:group_data(data[s][0],x,rec,a.chunk) for s,x in [('train',xtr),('dev',xdv)]}
    print(f'Starting J3 checkpoint: epoch {ref["epoch"]}, dev_top1={ref["dev"]["top1"]:.4f}',flush=True)
    print('All train/dev pairs aligned. Ranking labels constructed only from training GMs.',flush=True)
    if a.audit_only: return
    import keras
    tag=f'e{a.epochs}_eval{a.eval_every}_g{a.gm_batch}_chunk{a.chunk}_lr{a.lr:g}_seed{a.seed}_w'+ '-'.join(f'{w:g}' for w in a.weights)
    out=OUT/tag; out.mkdir(parents=True,exist_ok=False)
    (out/'normalization.json').write_text(json.dumps(norm,indent=2))
    result={'initial_checkpoint':ref,'original_test_used':False}
    for lam in a.weights:
        name=f'lambda_{lam:g}'
        result[name]=run(keras,grouped,source,out/name,a,lam,ref['dev'])
        (out/'comparison.json').write_text(json.dumps(result,indent=2,allow_nan=False))
        print(name,'best_rank:',json.dumps(result[name]['best_rank'],indent=2),flush=True)
    print('Outputs:',out)

if __name__=='__main__': main()

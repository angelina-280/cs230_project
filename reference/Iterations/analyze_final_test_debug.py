"""K3: descriptive error analysis of frozen predictions. No training or model selection.
Run from the project root. All scores are native IDR ratios; shortfalls in percent.
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

BASE=Path('experiments/Guan_debug_39')
J3=BASE/'J_raw_hybrid/both_e300_eval5_g4_chunk4_seed230/hybrid'
K1=BASE/'K1_unseen_buildings/hold0.2_split230_seed230_mlp50_hybrid300_eval5'
K2=BASE/'K2_final_test'
COLS=['building_id','record_id','period_s','actual_idr','processed_peak','psa_native_accel','predicted_idr']
SCORES={'peak':'processed_peak','spectral':'psa_native_accel','hybrid':'predicted_idr'}

def analyze(path):
    f=pd.read_csv(path,usecols=COLS)
    if f.duplicated(['building_id','record_id']).any() or not np.isfinite(f[COLS[2:]].to_numpy()).all():
        raise ValueError(f'Invalid pair data: {path}')
    if (f.actual_idr<0).any() or (f.predicted_idr<0).any(): raise ValueError('Negative IDR')
    f['error']=f.predicted_idr-f.actual_idr
    f['abs_error']=f.error.abs()
    rows=[]; kr=[]
    for b,g in f.groupby('building_id',sort=True):
        actual=g.sort_values(['actual_idr','record_id'],ascending=[False,True]); y=float(actual.actual_idr.iloc[0]); winners=set(g.loc[g.actual_idr==y,'record_id']); second=float(actual.actual_idr.iloc[1]); t=float(g.period_s.iloc[0]);
        r={'building_id':b,'period_s':t,'actual_winners':';'.join(sorted(winners)),'actual_max_idr':y,'actual_top2_gap_percent':100*(y-second)/y if y>0 else np.nan}
        for name,col in SCORES.items():
            ranked=g.sort_values([col,'record_id'],ascending=[False,True]); selected=ranked.iloc[0]; pos=np.flatnonzero(ranked.record_id.isin(winners).to_numpy()); rank=int(pos[0]+1)
            r.update({f'{name}_winner':selected.record_id,f'{name}_true_rank':rank,f'{name}_hit':int(rank==1),f'{name}_top3':int(rank<=3),f'{name}_shortfall':100*(y-selected.actual_idr)/y if y>0 else np.nan,f'{name}_top3_shortfall':100*(y-ranked.head(3).actual_idr.max())/y if y>0 else np.nan})
            for k in (1,3,5,10):
                if k<=len(g): kr.append({'building_id':b,'method':name,'k':k,'hit':int(rank<=k),'shortfall':100*(y-ranked.head(k).actual_idr.max())/y if y>0 else np.nan})
        r['hybrid_predicted_idr_at_actual_winner']=float(g.loc[g.record_id.isin(winners),'predicted_idr'].max()); r['hybrid_max_predicted_idr']=float(g.predicted_idr.max()); rows.append(r)
    b=pd.DataFrame(rows); k=pd.DataFrame(kr)
    # Each tied true winner receives fractional credit, so total wins = buildings.
    win=b[['building_id','actual_winners']].assign(record_id=lambda x:x.actual_winners.str.split(';')).explode('record_id'); win['weight']=1/win.groupby('building_id').record_id.transform('size')
    gm=f.groupby('record_id').agg(n_pairs=('actual_idr','size'),peak=('processed_peak','first'),mean_actual_idr=('actual_idr','mean'),max_actual_idr=('actual_idr','max'),mean_predicted_idr=('predicted_idr','mean'),mean_bias=('error','mean'),mae=('abs_error','mean')).join(win.groupby('record_id').weight.sum().rename('actual_governing_count')).fillna({'actual_governing_count':0})
    for name in SCORES: gm=gm.join(b.groupby(f'{name}_winner').size().rename(f'{name}_selected_count')).fillna({f'{name}_selected_count':0})
    gm=gm.sort_values('actual_governing_count',ascending=False)
    period=b.assign(period_bin=pd.cut(b.period_s,[-np.inf,.75,1.25,1.75,2.25,np.inf],right=False))
    metrics=[f'{m}_{suffix}' for m in SCORES for suffix in ('hit','top3','shortfall','top3_shortfall')]
    periods=period.groupby('period_bin',observed=True).agg(n_buildings=('building_id','size'),**{c:(c,'mean') for c in metrics})
    pairs=pd.crosstab(b.peak_hit,b.hybrid_hit).reindex(index=[0,1],columns=[0,1],fill_value=0)
    coverage=k.groupby(['method','k']).agg(n_buildings=('building_id','size'),accuracy=('hit','mean'),mean_shortfall=('shortfall','mean'),p95_shortfall=('shortfall',lambda x:x.quantile(.95)),max_shortfall=('shortfall','max')).reset_index()
    return b,gm,periods,pairs,coverage

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--out',type=Path,default=BASE/'K3_error_analysis'); a=p.parse_args()
    sources={'J3_dev':J3/'best_rank_dev_predictions.csv','J3_test':K2/'all_buildings/J3_hybrid_predictions.csv','K1_heldout_dev':K1/'unseen_buildings_unseen_gms/hybrid_predictions.csv','K1_heldout_test':K2/'unseen_buildings/K1_hybrid_predictions.csv'}
    for path in sources.values():
        if not path.is_file(): raise FileNotFoundError(path)
    a.out.mkdir(parents=True,exist_ok=False)
    for label,path in sources.items():
        b,gm,periods,pairs,coverage=analyze(path)
        dest=a.out/label; dest.mkdir()
        b.to_csv(dest/'building_errors.csv',index=False); gm.to_csv(dest/'gm_errors.csv'); periods.to_csv(dest/'period_bins.csv'); pairs.to_csv(dest/'peak_vs_hybrid_hits.csv'); coverage.to_csv(dest/'top_k_coverage.csv',index=False)
        print('\n'+label+' — most frequent true governing records')
        print(gm[['actual_governing_count','peak_selected_count','spectral_selected_count','hybrid_selected_count','mean_actual_idr','mean_predicted_idr','mean_bias']].head(10).to_string())
        print('\nPeak vs hybrid top-1 hits (rows peak, columns hybrid):\n'+pairs.to_string())
        print('\nTop-k screening (accuracy as fraction; shortfalls in percent):\n'+coverage.to_string(index=False))
        print('\nWorst hybrid top-3 shortfalls:\n'+b.nlargest(5,'hybrid_top3_shortfall')[['building_id','period_s','actual_winners','hybrid_winner','hybrid_true_rank','actual_max_idr','hybrid_top3_shortfall']].to_string(index=False))
    print('\nOutputs:',a.out)

if __name__=='__main__': main()

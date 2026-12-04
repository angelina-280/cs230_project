"""Experiment I1: elastic response-spectrum screening on fixed Guan debug subsets.
Place in cs230_project root. Requires numpy, pandas, scipy. No TensorFlow.
Reads trusted local train/dev pickle files only; writes separate diagnostics.
"""
import argparse
import json
import pickle
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.signal import lsim
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data/processed/Guan'
CONFIG = ROOT / 'experiments/Guan_debug_39/F_diverse/20GM_e50_eval5/config.json'


def spectrum_at_period(accel, dt, period, damping=0.05, substeps=4):
    """Zero initial conditions, linear interpolation of input, record window only.
    Return Sd and pseudo-Sa in input acceleration units times s^2 and input
    acceleration units, respectively. No unverified conversion to physical units.
    """
    a = np.asarray(accel, dtype=float).reshape(-1)
    if len(a) < 2 or not np.isfinite(a).all() or np.any(a == -999):
        raise ValueError('Invalid acceleration history')
    if not np.isfinite([dt, period, damping]).all() or dt <= 0 or period <= 0 or not 0 <= damping < 1 or substeps < 1:
        raise ValueError('Invalid oscillator settings')
    # lsim integrates the linear system exactly for linearly interpolated input
    # between adjacent time points; substeps improve sampling of response peaks.
    t = np.arange((len(a)-1)*substeps + 1, dtype=float) * (dt/substeps)
    if substeps != 1:
        a = np.interp(t, np.arange(len(a))*dt, a)
    w = 2*np.pi/period
    A = np.array([[0., 1.], [-w*w, -2*damping*w]])
    B = np.array([[0.], [-1.]])
    C = np.array([[1., 0.]])
    D = np.zeros((1, 1))
    _, u, _ = lsim((A, B, C, D), U=a, T=t, X0=[0., 0.], interp=True)
    sd = float(np.max(np.abs(u)))
    return sd, float(w*w*sd)


def load_grid(split, buildings, records):
    with (DATA / f'{split}.pkl').open('rb') as f:
        data = pickle.load(f)  # trusted local dataset builder output only
    selected = [s for s in data if s['building_id'] in buildings and s['record_id'] in records]
    expected = {(b, g) for b in buildings for g in records}
    actual = {(s['building_id'], s['record_id']) for s in selected}
    if actual != expected or len(selected) != len(expected):
        raise ValueError(f'{split}: missing or duplicate building-GM pairs')
    if any(s.get('source_id') != 'Guan' or np.asarray(s['struct']).size != 39 or not np.isfinite(s['drift']) or s['drift'] < 0 for s in selected):
        raise ValueError(f'{split}: invalid source, features or target')
    return selected


def resolve_motion(path):
    p = Path(path).expanduser()
    if not p.is_absolute():
        p = ROOT / p
    p = p.resolve(strict=True)
    if not p.is_relative_to((DATA / 'motions').resolve()):
        raise ValueError(f'Motion outside original processed Guan folder: {p}')
    return p


def rank_scores(frame, column):
    rows = []
    for b, group in frame.groupby('building_id', sort=True):
        ranked = group.sort_values([column, 'record_id'], ascending=[False, True])
        true_max = float(group.actual_idr.max())
        winners = set(group.loc[group.actual_idr == true_max, 'record_id'])
        chosen = ranked.iloc[0]
        top3 = ranked.iloc[:3]
        shortfall = true_max - float(chosen.actual_idr)
        shortfall3 = true_max - float(top3.actual_idr.max())
        if group.actual_idr.nunique() > 1 and group[column].nunique() > 1:
            rho = float(spearmanr(group.actual_idr, group[column]).statistic)
        else:
            rho = None
        rows.append(dict(building_id=b, period_s=float(chosen.period_s),
                         actual_governing_gms=';'.join(sorted(winners)),
                         predicted_governing_gm=chosen.record_id,
                         top1_hit=int(chosen.record_id in winners),
                         top3_hit=int(bool(winners & set(top3.record_id))),
                         spearman=rho, actual_max_idr=true_max,
                         actual_idr_at_predicted_gm=float(chosen.actual_idr),
                         governing_idr_shortfall=shortfall,
                         relative_shortfall_percent=100*shortfall/true_max if true_max > 0 else None,
                         top3_relative_shortfall_percent=100*shortfall3/true_max if true_max > 0 else None))
    table = pd.DataFrame(rows)
    def avg(c):
        v = table[c].dropna()
        return float(v.mean()) if len(v) else None
    return dict(top1=avg('top1_hit'), top3=avg('top3_hit'), spearman=avg('spearman'),
                n_ranked_buildings=len(table), n_valid_spearman=int(table.spearman.notna().sum()),
                mean_governing_idr_shortfall=avg('governing_idr_shortfall'),
                mean_relative_shortfall_percent=avg('relative_shortfall_percent'),
                mean_top3_relative_shortfall_percent=avg('top3_relative_shortfall_percent'),
                distinct_predicted_governing_gms=int(table.predicted_governing_gm.nunique())), table


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--damping', type=float, default=0.05)
    p.add_argument('--substeps', type=int, default=4)
    args = p.parse_args()
    if not np.isfinite(args.damping) or not 0 <= args.damping < 1 or not 1 <= args.substeps <= 32:
        p.error('Require 0 <= damping < 1 and 1 <= substeps <= 32')
    out = ROOT / 'experiments/Guan_debug_39/I_spectral' / f'zeta{args.damping:g}_sub{args.substeps}'
    if out.exists():
        raise FileExistsError(f'Preserving existing output: {out}')
    cfg = json.loads(CONFIG.read_text())
    buildings = set(cfg['buildings'])
    train_gms, dev_gms = set(cfg['training_gms']), set(cfg['dev_gms'])
    if (len(buildings), len(train_gms), len(dev_gms)) != (10, 20, 48) or train_gms & dev_gms:
        raise ValueError('Unexpected subset or GM leakage')
    bm = pd.read_csv(DATA / 'buildings.csv').set_index('Identifier', verify_integrity=True)
    gm = pd.read_csv(DATA / 'records.csv').set_index('record_id', verify_integrity=True)
    periods = {b: float(bm.at[b, 'Fundamental Period - s']) for b in buildings}
    if any(not np.isfinite(t) or t <= 0 for t in periods.values()):
        raise ValueError('Invalid period metadata')
    results = {'damping_ratio': args.damping, 'response_substeps': args.substeps,
               'response_window': 'record only; zero initial conditions; linear input interpolation',
               'acceleration_units': 'native processed units; physical g units unverified',
               'original_test_used': False, 'training_performed': False,
               'buildings': sorted(buildings), 'training_gms': sorted(train_gms), 'dev_gms': sorted(dev_gms)}
    outputs = {}
    for split, records in [('train', train_gms), ('dev', dev_gms)]:
        samples = load_grid(split, buildings, records)
        # A record must map to exactly one processed array across all buildings.
        arrays, paths, peak, dt = {}, {}, {}, {}
        for s in samples:
            g = s['record_id']
            path = resolve_motion(s['motion_path'])
            if g in paths:
                if paths[g] != path:
                    raise ValueError(f'{g}: inconsistent motion paths')
                continue
            paths[g] = path
            if resolve_motion(gm.at[g, 'motion_path']) != path:
                raise ValueError(f'{g}: sample/metadata path mismatch')
            raw = np.load(path, allow_pickle=False)
            if raw.ndim not in (1, 2) or (raw.ndim == 2 and 1 not in raw.shape):
                raise ValueError(f'{g}: expected a single acceleration component')
            a = np.asarray(raw, dtype=float).reshape(-1)
            dt[g] = float(gm.at[g, 'processed_dt_s'])
            if len(a) != int(gm.at[g, 'n_processed']) or len(a) < 2 or not np.isfinite(a).all() or np.any(a == -999) or not np.isclose(dt[g], 0.02, rtol=0, atol=1e-9):
                raise ValueError(f'{g}: invalid data or inconsistent processed time step')
            arrays[g], peak[g] = a, float(np.max(np.abs(a)))
        rows = []
        print(f'\n{split}: {len(samples)} pairs, {len(records)} GMs', flush=True)
        for i, b in enumerate(sorted(buildings), start=1):
            for s in sorted((s for s in samples if s['building_id'] == b), key=lambda s:s['record_id']):
                g = s['record_id']
                sd, psa = spectrum_at_period(arrays[g], dt[g], periods[b], args.damping, args.substeps)
                rows.append(dict(building_id=b, record_id=g, period_s=periods[b], dt_s=dt[g],
                                 actual_idr=float(s['drift']), processed_peak=peak[g],
                                 sd_native_accel_s2=sd, psa_native_accel=psa))
            print(f'  {i}/{len(buildings)} {b}: T1={periods[b]:.4f} s', flush=True)
        frame = pd.DataFrame(rows)
        peak_metrics, peak_rows = rank_scores(frame, 'processed_peak')
        psa_metrics, psa_rows = rank_scores(frame, 'psa_native_accel')
        results[split] = {'n_samples': len(frame), 'n_candidate_gms': len(records),
                          'processed_peak_ranking': peak_metrics, 'psa_t1_ranking': psa_metrics}
        print(json.dumps(results[split], indent=2, allow_nan=False), flush=True)
        print(psa_rows[['building_id','period_s','actual_governing_gms','predicted_governing_gm','top1_hit','relative_shortfall_percent']].to_string(index=False), flush=True)
        outputs.update({f'{split}_pair_scores.csv': frame, f'{split}_peak_governing.csv': peak_rows,
                        f'{split}_psa_governing.csv': psa_rows})
    out.mkdir(parents=True, exist_ok=False)
    for name, table in outputs.items():
        table.to_csv(out / name, index=False)
    (out / 'comparison.json').write_text(json.dumps(results, indent=2, allow_nan=False) + '\n')
    print(f'\nOutputs: {out}\nTop1/top3 are fractions; shortfalls use true IDR labels. No IDR regression errors are calculated for screening scores.')


if __name__ == '__main__':
    main()

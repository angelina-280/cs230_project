"""Read-only audit before physics-informed Guan screening. Run in cs230_project.
No TensorFlow, training, test split access, or writes to project files.
Only load your trusted local Guan pickle files.
"""
import json
import pickle
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data/processed/Guan'
CONFIG = ROOT / 'experiments/Guan_debug_39/F_diverse/20GM_e50_eval5/config.json'


def inspect_csv(path, selected_ids, max_rows=10):
    print('\n' + str(path.relative_to(ROOT)))
    if not path.is_file():
        print('MISSING'); return
    table = pd.read_csv(path)
    print('Shape:', table.shape)
    print('Columns:', table.columns.tolist())
    ids = set(selected_ids)
    scores = {c: table[c].astype(str).isin(ids).sum() for c in table.columns}
    key = max(scores, key=scores.get) if scores else None
    if key is not None and scores[key] > 0:
        subset = table[table[key].astype(str).isin(ids)].copy()
        print('Matching ID column:', key, '| matched unique IDs:', subset[key].nunique(), '/', len(ids))
    else:
        subset = table
        print('No exact ID-column match; showing example rows, not verified matches.')
    print(subset.head(max_rows).to_string(index=False, max_colwidth=120))


def main():
    cfg = json.loads(CONFIG.read_text())
    buildings = set(cfg['buildings'])
    train_gms = set(cfg['training_gms'])
    dev_gms = set(cfg['dev_gms'])
    if train_gms & dev_gms:
        raise ValueError('Training/development GM overlap')
    print('FIXED DEBUG SUBSETS:', len(buildings), 'buildings;', len(train_gms), 'train GMs;', len(dev_gms), 'dev GMs')
    for split, records in [('train', train_gms), ('dev', dev_gms)]:
        with (DATA / f'{split}.pkl').open('rb') as f:
            rows = pickle.load(f)
        selected = [s for s in rows if s['building_id'] in buildings and s['record_id'] in records]
        expected = {(b, g) for b in buildings for g in records}
        assert len(selected) == len(expected) and {(s['building_id'], s['record_id']) for s in selected} == expected, 'Missing/duplicate pairs'
        print('\n' + split.upper(), '| selected pairs:', len(selected))
        print('Sample keys:', sorted(selected[0]))
        print('Structural vector lengths:', sorted({np.asarray(s['struct']).size for s in selected}))
        print('Sample metadata (excluding vector):', {k:v for k,v in selected[0].items() if k not in ('struct', 'drift') and np.isscalar(v)})
        if split == 'train':
            print('Example structural vector:', np.asarray(selected[0]['struct']))
        del rows, selected
    inspect_csv(DATA / 'buildings.csv', buildings)
    inspect_csv(DATA / 'records.csv', train_gms | dev_gms, max_rows=12)
    for name in ('normalization.json', 'manifest.json'):
        path = DATA / name
        print('\n' + name)
        if path.is_file():
            print(path.read_text()[:5000])
        else:
            print('MISSING')
    path = ROOT / 'build_dataset.py'
    print('\nDATASET BUILDER: lines relevant to time step, acceleration units and feature encoding')
    if path.is_file():
        lines = path.read_text().splitlines()
        pattern = re.compile(r'\bdt\b|delta.?t|time.?step|sampling|resampl|downsampl|interpol|period|normaliz|accel|struct_features|num_struct|g_to|gravity|9\.81|980\.665|386\.4', re.I)
        hits = [i for i, line in enumerate(lines) if pattern.search(line)]
        for i in hits[:130]:
            print(f'{i+1:4}: {lines[i]}')
        if len(hits) > 130:
            print(f'... {len(hits)-130} additional matches omitted.')
    else:
        print('MISSING')
    print('\nAudit complete. No files modified, no test data loaded, no training performed.')
    print('Confirm processed acceleration sampling intervals, amplitude scaling and period units before calculating spectra.')


if __name__ == '__main__':
    main()

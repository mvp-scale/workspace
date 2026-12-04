#!/usr/bin/env python3 -I
"""Id-space check (review G P1-4). Three id spaces must join: components.yaml component ids, card `component:` values, crosswalk tool/head values.
   python3 -I check_ids.py [PLAN_DIR]   (default: the folder this file is in). Reads only. Exit 0 = ok, 1 = a problem (each printed)."""
import csv, glob, os, sys, yaml
P = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
comps = yaml.safe_load(open(f'{P}/contract-v2.0-draft/components.yaml'))
ids = {x['id'] for st in comps['stages'] for x in st['components']}; consumers = {c['id'] for c in comps['consumers']}
cmap = yaml.safe_load(open(f'{P}/crosswalk/components-map.yaml')); known = {**cmap['tool'], **cmap['head']}
errs = []
tasks = yaml.safe_load(open(f'{P}/ledger-task-list.yaml'))['tasks']
errs += [f"task {t['id']}: component {t.get('component')!r} is not a components.yaml id" for t in tasks if t.get('component') not in ids]
cards = [(f, yaml.safe_load(open(f))) for f in sorted(glob.glob(f'{P}/crosswalk/cards/card-*.yaml'))]
for f, c in cards:
    n = os.path.basename(f)
    if c.get('component') not in ids: errs.append(f"card {n}: component {c.get('component')!r} is not a components.yaml id")
    if not isinstance(c.get('serves'), list) or not c['serves']: errs.append(f'card {n}: serves must be a non-empty list')
    for s in c.get('serves') or []:
        if s == 'unknown': continue
        if s.startswith('page:'):
            if s[5:] not in consumers or c.get('component') not in cmap['page_outputs'].get(s[5:], []): errs.append(f'card {n}: {s} is not a consumer read by that component')
        elif s not in known: errs.append(f'card {n}: serves {s!r} is not a crosswalk tool/head value')
        elif known[s] != c.get('component'): errs.append(f"card {n}: serves {s!r} but components-map says it belongs to {known[s]}")
rows = list(csv.DictReader(open(f'{P}/crosswalk/field_crosswalk_v0.csv', encoding='utf-8', newline='')))
vals = {r[col] for r in rows for col in ('tool', 'head')} - {'none'}
errs += [f'crosswalk value {v!r} has no entry in components-map.yaml' for v in sorted(vals - set(known))]
errs += [f'components-map {k!r} -> {v!r}: not a components.yaml id' for k, v in known.items() if v not in ids]
print(f'components {len(ids)}; tasks {len(tasks)} (components used: {sorted({t["component"] for t in tasks})}); cards {len(cards)}; crosswalk tool/head values {sorted(vals)}')
print('IDS OK' if not errs else 'IDS FAIL'); [print(' -', e) for e in errs]; sys.exit(1 if errs else 0)

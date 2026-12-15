#!/usr/bin/env python3
"""T346 B1: build seen-concepts.json from every window's slow_consolidate/consolidated.json.
Stdlib only, CPU, no network, no model. Output has no clock, sorted keys: two runs give the same bytes."""
import glob, json, os
ROOT = '/workspace/demo/mockups/structure-live'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seen-concepts.json')
files = sorted(glob.glob(ROOT + '/runs-e2e-*/trace/slow_consolidate/consolidated.json'))
wins = []
for f in files:
    d = os.path.dirname(os.path.dirname(os.path.dirname(f)))
    name = os.path.basename(d)
    started = None
    try:
        started = json.load(open(os.path.join(d, 'window.json'))).get('started')
    except Exception:
        pass
    wins.append((started is None, started or '', name, f))
wins.sort()  # dated first by started, then undated by folder name
recs = {}
for _, _, name, f in wins:
    for e in json.load(open(f)).get('edges', []):
        ids = {e.get(k) for k in ('anchor', 'subj', 'obj')}
        ids.discard(None); ids.discard('')
        arts = {fr.get('art') for fr in (e.get('fragments') or []) if fr.get('art')}
        for i in ids:
            r = recs.setdefault(i, {'days': set(), 'wins': [], 'edges': 0, 'pubs': set(), 'arts': set()})
            r['days'].update(e.get('days') or [])
            r['pubs'].update(e.get('publishers') or [])
            r['arts'].update(arts)
            r['edges'] += 1
            if name not in r['wins']:
                r['wins'].append(name)
out = {'v': 1, 'built_from': sorted(w[2] for w in wins), 'concepts': {}}
for i, r in recs.items():
    days = sorted(r['days'])
    out['concepts'][i] = {
        'first_seen_day': days[0] if days else None, 'last_seen_day': days[-1] if days else None,
        'windows_seen': r['wins'], 'first_seen_in_window': r['wins'][0], 'edges': r['edges'],
        'publishers': sorted(r['pubs']), 'article_ids': sorted(r['arts'])}
with open(OUT, 'w') as fh:
    json.dump(out, fh, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
print(len(out['concepts']), 'concepts from', len(wins), 'windows ->', OUT)

#!/usr/bin/env python3
"""T344: read saved files, write the small JSON the World news concept cards need for the 20 resource: concepts.
Inputs (saved, read only): resources.csv (names), slow_consolidate/consolidated.json + ticks.jsonl (sources), concepts feed ids from --concepts (a saved copy of /sim/concepts?src=area:mix).
Output: resource_cards.json (id -> name, group, edges, fragments, ticks, publishers, days). No network, no model."""
import csv, json, sys, collections
D = '/workspace/demo/mockups/structure-live/area-mix/trace/slow_consolidate/'
CSV = '/workspace/probes/persona/rules_v2/resources.csv'
concepts, out = sys.argv[1], sys.argv[2]
ids = [c['id'] for c in json.load(open(concepts))['concepts'] if c['id'].startswith('resource:')]
names = {'resource:' + r['id']: r for r in csv.DictReader(open(CSV))}
tick = {}
for l in open(D + 'ticks.jsonl'):
    t = json.loads(l); tick[t['id']] = t['tick']
edges = collections.defaultdict(list)
for e in json.load(open(D + 'consolidated.json'))['edges']:
    if e.get('kind') == 'resource': edges[e['subj']].append(e)
res = {}
for i in sorted(ids):
    n, E = names.get(i), edges.get(i, [])
    fr = [f for e in E for f in e.get('fragments', [])]
    res[i] = {'name': n['name'] if n else None, 'group': n['group'] if n else None, 'edges': len(E), 'fragments': len(fr),
              'ticks': sorted({tick[f['art']] for f in fr if f['art'] in tick}), 'publishers': sorted({f['pub'] for f in fr if f.get('pub')}),
              'days': sorted({f['day'] for f in fr if f.get('day')})}
json.dump(res, open(out, 'w'), separators=(',', ':'), sort_keys=True)
print(len(res), 'resources;', sum(1 for r in res.values() if r['name']), 'named;', sum(1 for r in res.values() if r['fragments']), 'sourced')

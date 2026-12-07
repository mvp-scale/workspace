#!/usr/bin/env python
"""T213 gate 2: independent publisher count vs known syndication clusters on ONE window. Prints counts and ids only, no text.
Window: runs-e2e-102/trace (904 items; the only e2e window with copies: 8 copy + 4 republished). Window 104 has 0 copies (n_in=0).
Pipeline counter under test: slow_consolidate/consolidated.json (written by the pipeline's own run; not recomputed here): observations[].story (story root per item), edges[].independent.sources (one per syndication group).
Known clusters (script-side, independent of the story-key hash and the Jaccard rule): items whose normalised title (lowercase alphanumerics) is identical and whose publishers differ (>=2 distinct sources).
Per cluster PASS: the pipeline gives the cluster's items ONE story root (counted independent unit = 1), i.e. counted == 1 while raw distinct publishers == k >= 2.
Second view (edges): for every assertion edge with >=2 distinct articles of one cluster among its fragments, the cluster is ONE source in edge.independent.sources.
Usage: CUDA_VISIBLE_DEVICES= python -I g2_clusters.py [window_dir]"""
import json, sys, re, collections, os
w = sys.argv[1] if len(sys.argv) > 1 else '/workspace/demo/mockups/structure-live/runs-e2e-102'
tr = os.path.join(w, 'trace'); rows = [json.loads(json.loads(l)['line']) for l in open(os.path.join(tr, 'chain.jsonl')) if l.strip()]
nt = lambda t: re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()
g = collections.defaultdict(list)
for r in rows:
    if nt(r.get('title')): g[nt(r['title'])].append(r)
cl = [v for v in g.values() if len(v) > 1 and len({x['source'] for x in v}) > 1]
D = json.load(open(os.path.join(tr, 'slow_consolidate', 'consolidated.json'))); obs = {o['id']: o for o in D['observations']}
print('window', w, 'items', len(rows), 'observations', len(obs), 'known clusters', len(cl))
ok = 0; miss = []; sum_counted = 0; sum_expected = len(cl)
for i, v in enumerate(cl):
    roots = {obs[x['id']]['story'] for x in v if x['id'] in obs}; pubs = {x['source'] for x in v}; kinds = collections.Counter(x['journal']['dup']['kind'] for x in v)
    counted = len(roots); sum_counted += counted; p = counted == 1 and len(roots) and all(x['id'] in obs for x in v); ok += bool(p)
    if not p: miss.append(i)
    print('cluster c%02d items=%d raw_publishers=%d story_roots=%d counted_independent=%d kinds=%s %s' % (i, len(v), len(pubs), counted, counted, dict(kinds), 'PASS' if p else 'MISS'))
print('gate2a clusters n_in=%d n_pass=%d value=%.1f%% %s | window sum of counted units=%d vs clusters=%d' % (len(cl), ok, 100.0 * ok / max(1, len(cl)), 'PASS' if cl and ok == len(cl) else 'FAIL', sum_counted, sum_expected))
cid = {x['id']: i for i, v in enumerate(cl) for x in v}
pairs = pp = 0; edge_miss = []
for e in D['edges']:
    if e['kind'] != 'assertion': continue
    by = collections.defaultdict(set)
    for f in e['fragments']:
        if f['art'] in cid: by[cid[f['art']]].add(f['art'])
    for c, arts in by.items():
        if len(arts) < 2: continue
        pairs += 1; n_src = sum(1 for s in e['independent']['sources'] if set(s['arts']) & arts)
        if n_src == 1: pp += 1
        else: edge_miss.append((e['id'], 'c%02d' % c, n_src))
print('gate2b (edge,cluster) pairs with >=2 cluster articles n_in=%d n_pass=%d %s %s' % (pairs, pp, 'PASS' if pairs and pp == pairs else ('FAIL' if pairs else 'NO CASES'), 'THIN' if pairs < 30 else ''))
print('edge misses (edge id, cluster, sources):', edge_miss[:20])
print('misses at cluster level:', ['c%02d' % i for i in miss])
print('THIN: %d clusters; proxy truth is title equality, not a labelled syndication set' % len(cl))

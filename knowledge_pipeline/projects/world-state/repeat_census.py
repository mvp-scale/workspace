#!/usr/bin/env python3
"""I6 / T194 repeat census (definitions fixed in the ledger prediction). Read only on sealed window traces; writes one result json. python3 -I repeat_census.py"""
import json, glob, os, collections, datetime as dt
S = '/workspace/demo/mockups/structure-live'; H = os.path.dirname(os.path.abspath(__file__))
def share(a, b): return {'n': a, 'of': b, 'pct': round(100.0 * a / b, 2) if b else None}
res = {}
for w in ('101', '102'):
    td = '%s/runs-e2e-%s/trace' % (S, w)
    k = json.load(open(td + '/slow_consolidate/knowledge.json'))
    kinds = collections.Counter(); ids = set(); pub = []
    for f in glob.glob(td + '/a/*.json'):
        a = json.load(open(f))['article_line']; ids.add(a['id']); kinds[((a.get('journal') or {}).get('dup') or {}).get('kind', 'missing')] += 1
        if a.get('published'): pub.append(dt.datetime.fromisoformat(a['published'].replace('Z', '+00:00')))
    anch = collections.defaultdict(set); slot_rep = 0; slotted = 0; slotted_rep = 0
    for e in k['edges'].values():
        arts = {f['art'] for f in e['fragments']}; anch[e['anchor']] |= arts; slot_rep += len(arts) >= 2
        if e.get('slot') is not None: slotted += 1; slotted_rep += len(arts) >= 2
    in_edges = set().union(*anch.values())
    shared = set().union(*[v for v in anch.values() if len(v) >= 2]) if anch else set()
    pub.sort()
    res[w] = {'stories': len(ids), 'dup_kinds': dict(kinds),
        'story_repeat': share(sum(v for k_, v in kinds.items() if k_ not in ('first', 'no_key', 'missing')), len(ids)),
        'anchor_repeat': share(sum(len(v) >= 2 for v in anch.values()), len(anch)),
        'fact_slot_repeat': share(slot_rep, len(k['edges'])), 'edges_with_non_null_slot': share(slotted, len(k['edges'])), 'non_null_slot_repeat': share(slotted_rep, slotted),
        'same_anchor_stories_of_all': share(len(shared & ids), len(ids)), 'same_anchor_stories_of_stories_with_edges': share(len(shared & in_edges & ids), len(in_edges & ids)),
        'edge_articles_not_in_trace': len(in_edges - ids), 'published_span_days': round((pub[-1] - pub[0]).total_seconds() / 86400, 2),
        'published_share_in_last_3_days': share(sum(p >= pub[-1] - dt.timedelta(days=3) for p in pub), len(pub))}
os.makedirs(H + '/runs/pulse/repeat_census', exist_ok=True)
json.dump(res, open(H + '/runs/pulse/repeat_census/repeat_census.json', 'w'), indent=1)
print(json.dumps(res, indent=1))

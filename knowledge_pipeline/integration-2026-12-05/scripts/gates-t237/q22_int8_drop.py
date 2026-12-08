#!/usr/bin/env python
"""T237 Q22: int8 vs fp32 on dev, largest drop per output (limit: at most 0.01). Read-only.
Usage: CUDA_VISIBLE_DEVICES= python -I q22_int8_drop.py
Reads the saved int8_check.json (bge-small v2 fine-tune, topic output) and rebuilds n of the dev set (vt) with the
same selection lines as train_ft2.py (no model, no torch)."""
import json, glob, numpy as np
W = '/workspace/knowledge_pipeline/projects/world-state/'
r = json.load(open(W + 'runs/snapshots/int8_check.json'))
J = lambda p: [json.loads(l) for l in open(p, encoding='utf-8')]
old = {}; sn = {}
for f in glob.glob(W + 'runs/p7/chunk*/labels.jsonl'):
    for x in J(f): old[x['item_id']] = x['label']
for f in glob.glob(W + 'runs/p7b/*/labels.jsonl'):
    for x in J(f): sn[x['item_id']] = x['label']
pool = {x['id']: x for x in J(W + 'data/pool_train.jsonl')}
oi = sorted(old); dto = np.array([pool[i]['date'] or '' for i in oi]); o = np.argsort(dto, kind='stable'); o = o[dto[o] != '']
test = [oi[k] for k in np.array_split(o, 5)[4]]; vt = [i for i in test if i in sn]
n = len(vt)
drops = {'topic_top2': round(r['fp32']['top2'] - r['int8']['top2'], 3), 'topic_top1': round(r['fp32']['top1'] - r['int8']['top1'], 3)}
v = max(drops.values()); n_pass = int(sum(d <= 0.01 for d in drops.values()))
print('n_in', n, 'outputs_measured', len(drops), 'n_pass', n_pass, 'value(largest drop)', v, 'limit 0.01',
      'verdict', 'PASS' if v <= 0.01 else 'MISS', '(only the topic output was measured; story/cond/dir/size outputs not)')

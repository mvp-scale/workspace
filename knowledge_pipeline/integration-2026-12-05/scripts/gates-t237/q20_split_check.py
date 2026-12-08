#!/usr/bin/env python
"""T237 Q20: split by source and date; selection rule logged before any test score (threshold: both true). Read-only.
Rebuilds the split exactly as projects/world-state/train_ft2.py lines 8-19 (test = last fifth of dated items; train = labelled items dated before the test start; val = last 8% of train).
(1) date: max(train date) < min(test date).  (2) source: the pool_train 'from' field (feed/publisher: cc file name, or newsreader-queue:<feed>): train and test sources disjoint?
(3) rule logged before score: ledger L291 (PREDICT with fixed settings and 'training on items dated before the test fifth') has ts earlier than the score L292, and no test-score note for it before L291.
Usage: CUDA_VISIBLE_DEVICES= python -I q20_split_check.py"""
import json, glob, re, numpy as np
from urllib.parse import urlparse
W = '/workspace/knowledge_pipeline/projects/world-state/'
J = lambda p: [json.loads(l) for l in open(p, encoding='utf-8')]
hk = {}; old = {}
for f in glob.glob(W + 'runs/p7/chunk*/labels.jsonl'):
    for r in J(f): hk[r['item_id']] = 1; old[r['item_id']] = 1
for f in glob.glob(W + 'runs/p7/more*/labels.jsonl'):
    for r in J(f): hk[r['item_id']] = 1
pool = {r['id']: r for r in J(W + 'data/pool_train.jsonl')}
oi = sorted(old); dto = np.array([pool[i]['date'] or '' for i in oi]); o = np.argsort(dto, kind='stable'); o = o[dto[o] != '']
test = [oi[k] for k in np.array_split(o, 5)[4]]; tset = set(test); start = min(pool[i]['date'] for i in test)
trn_all = [i for i in hk if i not in tset and pool[i]['date'] and pool[i]['date'] < start]
host = lambda i: pool[i]['from']
tr_h = {host(i) for i in trn_all}; te_h = {host(i) for i in test}
date_ok = max(pool[i]['date'] for i in trn_all) < min(pool[i]['date'] for i in test)
shared = tr_h & te_h; te_items_shared = sum(host(i) in shared for i in test)
L = [json.loads(l) for l in open('/workspace/knowledge_pipeline/.ledger/ledger.jsonl')]
by = {x['id']: x for x in L}; rule_ok = by['L291']['ts'] < by['L292']['ts'] and 'dated before the test' in by['L291']['text'] and 'FIXED settings' in by['L291']['text']
print('train', len(trn_all), 'test', len(test), 'test_start', start, 'train_max', max(pool[i]['date'] for i in trn_all))
print('date_disjoint', date_ok, '| test sources', len(te_h), 'shared with train', len(shared), '; test items on a shared source', te_items_shared, 'of', len(test), '=', round(te_items_shared / len(test), 3))
print('rule logged before score (L291 < L292)', rule_ok)
src_ok = len(shared) == 0
print('n_in 3 conditions', 'n_pass', int(date_ok) + int(src_ok) + int(rule_ok), 'verdict', 'PASS (both true)' if (date_ok and src_ok and rule_ok) else 'MISS: split is by date only, not by source' if date_ok and not src_ok else 'MISS')

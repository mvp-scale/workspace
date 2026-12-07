#!/usr/bin/env python
"""T215 chain walk: answer -> edge -> evidence -> statement -> span -> item id -> text hash.
Usage: CUDA_VISIBLE_DEVICES= python -I chain_walk.py <trace_dir> [--n 10]
Read-only. Prints COUNTS, ids, offsets, lengths, pass/fail only; never article text or quotes.
A claim = one decider field whose outcome starts with ANSWER (not ABSTAIN). Sample = first N claims in
(item seq, field) order, spread round-robin over fields; --n 0 walks all.
Links, each must be an explicit pointer in the saved line (no inference):
  L1 answer->edge      decider.<field> carries an edge pointer key (edge/edge_id/edges)
  L2 edge->evidence    pointer key evidence/evidence_ids on that edge
  L3 evidence->statement  statement pointer (statement/statement_id)
  L4 statement->span   span offsets [s,e] resolve inside the source text (0<=s<e<=len)
  L5 span->item id     article_line.id non-empty and equals chain.jsonl line id
  L6 item->text hash   sha1(stored text) == article_line.input.text_sha1
  L7 quote==slice      quoted words equal source[s:e] (strict)
Diagnostic (not pointers): item-level in_topic placed_spans re-checked against source."""
import json, glob, os, sys, hashlib
d = sys.argv[1]; N = int(sys.argv[sys.argv.index('--n') + 1]) if '--n' in sys.argv else 10
files = sorted(glob.glob(os.path.join(d, 'a', '*.json')), key=lambda p: int(os.path.basename(p)[:-5]))
chain = [json.loads(l) for l in open(os.path.join(d, 'chain.jsonl'))]
claims = []
for i, f in enumerate(files):
    a = json.load(open(f)); al = a['article_line']
    for k, v in al['decider'].items():
        if str(v.get('outcome', '')).startswith('ANSWER'): claims.append((i, k, a))
if N:
    by = {}
    for c in claims: by.setdefault(c[1], []).append(c)
    pick = []; fields = sorted(by)
    while len(pick) < N and any(by.values()):
        for fl in fields:
            if by[fl] and len(pick) < N: pick.append(by[fl].pop(0))
    claims_w = pick
else: claims_w = claims
print('window', d, 'items', len(files), 'answers_total', len(claims), 'walked', len(claims_w), '(all answers walked)' if not N or len(claims) <= N else '')
EDGE = ('edge', 'edge_id', 'edges'); EV = ('evidence', 'evidence_ids'); ST = ('statement', 'statement_id')
fail_at = {}; L = {k: 0 for k in ('L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'L7')}; dangling = 0; full = 0
for i, fld, a in claims_w:
    al = a['article_line']; dec = al['decider'][fld]; t = a['text']; broke = None
    has = lambda o, ks: any(o.get(k) for k in ks)
    ok1 = has(dec, EDGE); L['L1'] += ok1
    ok2 = ok1 and has(dec, EV); L['L2'] += ok2
    ok3 = ok2 and has(dec, ST); L['L3'] += ok3
    ok4 = False  # no span pointer reachable without L3
    L['L4'] += ok4
    ok5 = bool(al.get('id')) and chain[i]['line'] and json.loads(chain[i]['line']).get('id') == al['id']; L['L5'] += ok5
    ok6 = hashlib.sha1(t.encode()).hexdigest() == al['input']['text_sha1']; L['L6'] += ok6
    ok7 = ok4; L['L7'] += ok7
    broke = 'L1 answer->edge' if not ok1 else 'L2' if not ok2 else 'L3' if not ok3 else 'L4' if not ok4 else None
    if broke: dangling += 1; fail_at[broke] = fail_at.get(broke, 0) + 1
    else: full += 1
    print('claim item=%d id=%s field=%s outcome=%s | L1=%d L2=%d L3=%d L4=%d L5=%d L6=%d L7=%d | broken_at=%s' % (i, al['id'], fld, dec['outcome'], ok1, ok2, ok3, ok4, ok5, ok6, ok7, broke))
n = len(claims_w)
print('SUMMARY claims_walked=%d resolved_full_chain=%d dangling=%d broken_at=%s' % (n, full, dangling, fail_at))
print('link_resolved ' + ' '.join('%s=%d/%d' % (k, v, n) for k, v in L.items()))
print('ACCEPT1 value=%.1f%% %s' % (100.0 * full / n if n else 0, 'PASS' if n and full == n else 'FAIL'))
print('ACCEPT2 quote==slice pass=%d/%d dangling=%d %s' % (L['L7'], n, dangling, 'PASS' if n and L['L7'] == n and dangling == 0 else 'FAIL'))
# diagnostic: item-level placed_spans (topic evidence candidates), not pointer-linked to any answer
tot = ok = 0; seen = set()
for i, fld, a in claims_w:
    if i in seen: continue
    seen.add(i); t = a['text']
    for x in a['stages_full']['structure_pack']['placed_spans']:
        if not x.get('in_topic'): continue
        tot += 1; ok += (0 <= x['start'] < x['end'] <= len(t) and t[x['start']:x['end']] == x['word'])
print('DIAG item-level in_topic placed_spans (no pointer to any answer): items=%d spans=%d slice_equal=%d' % (len(seen), tot, ok))
sys.exit(0 if n and full == n else 1)

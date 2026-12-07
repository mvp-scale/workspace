#!/usr/bin/env python
"""Q41 and Q49 checks (T209). Prints counts and ids only.
Q41: each field outcome (trace/a/<n>.json article_line.decider.<field>) carries a non-empty reason text (key 'reason', str, >=3 chars).
     Also printed, not the gate: outcome code present (every field has one), and ABSTAIN fields with reason.
Q49: each field input (article_line.stages[], 24 per item) names a producer (non-empty 'version') or is marked not attached (state == 'not_attached').
Usage: CUDA_VISIBLE_DEVICES= python -I q41_q49_check.py <trace_dir>"""
import json, glob, os, sys, collections
d = sys.argv[1]
files = sorted(glob.glob(os.path.join(d, 'a', '*.json')), key=lambda p: int(os.path.basename(p)[:-5]))
n_items = len(files); q41_n = q41_ok = code_ok = 0; q49_n = q49_ok = q49_na = 0
miss41 = collections.Counter(); miss49 = collections.Counter(); outcomes = collections.Counter()
for f in files:
    al = json.load(open(f))['article_line']
    for k, v in al['decider'].items():
        q41_n += 1; r = v.get('reason'); outcomes[v.get('outcome')] += 1
        code_ok += bool(v.get('outcome'))
        if isinstance(r, str) and len(r.strip()) >= 3: q41_ok += 1
        else: miss41[k] += 1
    for s in al['stages']:
        q49_n += 1; ver = s.get('version')
        if s.get('state') == 'not_attached': q49_na += 1; q49_ok += 1
        elif isinstance(ver, str) and ver.strip(): q49_ok += 1
        else: miss49[s['name']] += 1
print('window', d, 'items', n_items)
print('Q41 field outcomes n_in=%d n_pass=%d value=%.1f%% %s | outcome_code_present=%d' % (q41_n, q41_ok, 100.0 * q41_ok / q41_n, 'PASS' if q41_ok == q41_n else 'FAIL', code_ok))
print('Q41 missing reason by field:', dict(miss41)); print('outcome counts:', dict(outcomes))
print('Q49 field inputs n_in=%d n_pass=%d (not_attached=%d) value=%.1f%% %s' % (q49_n, q49_ok, q49_na, 100.0 * q49_ok / q49_n, 'PASS' if q49_ok == q49_n else 'FAIL'))
print('Q49 missing producer by stage:', dict(miss49))

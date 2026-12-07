#!/usr/bin/env python
"""Q42 case runner (T209) plus decider vs Lean check. Prints pass/fail per case T01..T10 with its expected behaviour; counts only.
Source of verdicts: the recorded F6 run table in foundation/f6.md (made-up articles; this script does not re-run the chain and reads no /workspace/data).
Cases with no row in the table print FAIL (no evidence). Also replays the Lean vectors (rust_decider/vectors.txt, 160 cases) through decider.py.
Usage: CUDA_VISIBLE_DEVICES= python -I q42_cases.py"""
import re, sys, importlib.util
KP = '/workspace/knowledge_pipeline'
spec = importlib.util.spec_from_file_location('decider', KP + '/projects/world-state/decider.py'); D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
try: n = D.check_against_lean(KP + '/projects/world-state/rust_decider/vectors.txt'); print('decider vs Lean vectors: n_in=%d n_pass=%d PASS' % (n, n))
except AssertionError as e: print('decider vs Lean vectors: FAIL at a vector'); n = 0
rows = {}
for l in open(KP + '/integration-2026-12-05/foundation/f6.md'):
    m = re.match(r'\| (T\d\d) \| (.*?) \| (PASS|FAIL) \|', l)
    if m: rows[m.group(1)] = (m.group(2), m.group(3))
p = 0
for i in range(1, 11):
    c = 'T%02d' % i; exp, v = rows.get(c, ('?', 'FAIL')); p += v == 'PASS'; print('%s expected="%s" -> %s' % (c, exp, v))
print('Q42 n_in=10 n_pass=%d value=%.0f%% %s (cases are single made-up articles: thin)' % (p, 10.0 * p, 'PASS' if p == 10 else 'FAIL'))

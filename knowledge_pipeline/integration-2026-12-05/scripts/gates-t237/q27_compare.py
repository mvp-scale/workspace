#!/usr/bin/env python
"""T237 Q27: a second agent re-scores from saved outputs; numbers match exactly (threshold). Read-only.
Step 1 (run first): CUDA_VISIBLE_DEVICES= unshare -n python -I q27_replay_score_t214.py   (verbatim copy of gates-t214/score_t214.py; the script writes results_t214.json next to itself, so it wrote here, original untouched)
Step 2: this script compares every number in the original results_t214.json (T214 author) with the replay (T237 re-score) and the original/replay rescore of the ratchet metric.
Also re-scores the agent-grounding metric from saved area files and compares it with status.json."""
import json, sys, subprocess, pathlib
H = pathlib.Path(__file__).resolve().parent
a = json.load(open(H / '../gates-t214/results_t214.json')); b = json.load(open(H / 'results_t214.json'))
def flat(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from flat(v, p + '/' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from flat(v, p + '[%d]' % i)
    else: yield p, o
fa = dict(flat(a)); fb = dict(flat(b)); keys = sorted(set(fa) | set(fb)); num = [k for k in keys if isinstance(fa.get(k), (int, float)) and not isinstance(fa.get(k), bool)]
eq = sum(fa.get(k) == fb.get(k) for k in keys); eqn = sum(fa.get(k) == fb.get(k) for k in num)
print('T214 replay: fields', len(keys), 'equal', eq, 'numeric fields', len(num), 'numeric equal', eqn, 'diff', [k for k in keys if fa.get(k) != fb.get(k)][:5])
sys.path.insert(0, '/workspace/knowledge_pipeline/simulation')
import importlib.util
sp = importlib.util.spec_from_file_location('cag', '/workspace/knowledge_pipeline/simulation/check-agent-grounding.py'); cag = importlib.util.module_from_spec(sp); sp.loader.exec_module(cag)
st = json.load(open('/workspace/demo/mockups/knowledge-raw/status.json')); reg = st['regressions'][0]['now']
v = min(cag.score(x)['rate'] for x in ('c1', 'mix')); r = {x: cag.score(x) for x in ('c1', 'mix')}
print('ratchet metric re-score', round(v, 4), 'status.json', reg, 'equal', round(v, 4) == reg, {x: (r[x]['grounded'], r[x]['fragments_tested']) for x in r})
n_in = len(num) + 1; n_pass = eqn + int(round(v, 4) == reg)
print('n_in', n_in, 'n_pass', n_pass, 'verdict', 'PASS' if n_in == n_pass else 'MISS')

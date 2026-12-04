#!/usr/bin/env python3
"""I10c / T200 weight grid. Rebuilds the resource snapshot per cell with ledger_split constants overridden in a child process; scores with resource_truth.score_events.
Writes only under a temp folder and runs/pulse/weight_grid/. Never writes the saved snapshot. Stops itself after 40 minutes."""
import sys, os, json, itertools, subprocess, tempfile, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import resource_truth as RT
CHILD = "import sys,json; sys.path.insert(0,%r); import ledger_split as L; c=json.loads(sys.argv[1]); L.TALK=c['talk']; L.BIG=c['big']; L.DW.update(c['dw']); sys.argv=['ledger_split.py']+sys.argv[2:]; L.main()" % H
real = subprocess.run
cell = {}
def patched(cmd, **kw): return real([cmd[0], '-c', CHILD, json.dumps(cell)] + cmd[2:], timeout=900, **kw)
RT.subprocess.run = patched
DW = {'ones': (1, 1, 1), 'current': (1, .5, .25), 'steeper': (1, .25, .1)}
ev = RT.load_events(); saved = json.load(open(RT.SNAP)); out = []; t0 = time.time(); tmp = tempfile.mkdtemp(prefix='weight-grid-')
for talk, big, d in itertools.product((0.1, 0.2, 0.4), (1.0, 2.0, 4.0), DW):
    if time.time() - t0 > 2400: print('time cap reached'); break
    cell.clear(); cell.update(talk=talk, big=big, dw=dict(zip(('ANSWER_L1', 'EVIDENCE_ONLY', 'ABSTAIN'), DW[d])))
    s = RT.build_snapshot(out=tmp + '/snap.json'); e = RT.score_events(s, ev)
    out.append({'talk': talk, 'big': big, 'dw': d, 'checkable': e['checkable'], 'hits': e['hits'], 'chance': e['secondary']['chance_rate'], 'chain_same_as_saved': s['chain_sha256'] == saved['chain_sha256']})
    print(out[-1], flush=True)
base = next(c for c in out if (c['talk'], c['big'], c['dw']) == (0.2, 2.0, 'current')); s0 = RT.score_events(saved, ev)
res = {'cells': out, 'default': base, 'saved_snapshot': {'hits': s0['hits'], 'checkable': s0['checkable']}, 'max_move': max(abs(c['hits'] - base['hits']) for c in out), 'hits_range': [min(c['hits'] for c in out), max(c['hits'] for c in out)], 'checkable_range': [min(c['checkable'] for c in out), max(c['checkable'] for c in out)]}
os.makedirs(H + '/runs/pulse/weight_grid', exist_ok=True); json.dump(res, open(H + '/runs/pulse/weight_grid/weight_grid.json', 'w'), indent=1)
print({k: res[k] for k in ('default', 'saved_snapshot', 'max_move', 'hits_range', 'checkable_range')}, 'cells', len(out), 'seconds', round(time.time() - t0))

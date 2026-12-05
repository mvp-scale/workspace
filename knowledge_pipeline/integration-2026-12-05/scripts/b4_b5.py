"""B4 (method step 6) and B5 (step 9) on CPU, released by D-0006 + research D61. AGREEMENT WITH CLEF majority labels, not accuracy; closes no step (step 3 open).
Inputs read only: data/step2/labels.jsonl, runs/pulse/eng-c-keystudent/eng_c_oof_scores.jsonl (out-of-fold, F-0139)."""
import json, pathlib, numpy as np
from sklearn.model_selection import KFold
W = '/workspace/'; R = W + 'knowledge_pipeline/projects/world-state/runs/pulse/'
lab = [json.loads(l) for l in open(W + 'data/step2/labels.jsonl')]
sc = [json.loads(l) for l in open(R + 'eng-c-keystudent/eng_c_oof_scores.jsonl')]
assert [r['id'] for r in lab] == [r['id'] for r in sc] and len(lab) == 880
keys = sorted(sc[0]['student_p']); P = np.array([[r['student_p'][k] for k in keys] for r in sc]); Y = np.array([[k in r['keys'] for k in keys] for r in lab])
flags = []; per4 = {}
for j, k in enumerate(keys):
    p, y = P[:, j], Y[:, j]; t1 = p[y].mean(); t0 = (1 - p[~y]).mean()
    fn = (~y) & (p >= t1) & ((1 - p) < t0); fp = y & ((1 - p) >= t0) & (p < t1)
    per4[k] = {'t_yes': round(float(t1), 4), 't_no': round(float(t0), 4), 'clef_yes': int(y.sum()), 'flag_clef_no_student_yes': int(fn.sum()), 'flag_clef_yes_student_no': int(fp.sum())}
    flags += [{'id': lab[i]['id'], 'key': k, 'clef': bool(y[i]), 'p': round(float(p[i]), 4)} for i in np.where(fn | fp)[0]]
nno = sum(not f['clef'] for f in flags)
d = pathlib.Path(R + 'q-b4-flags'); d.mkdir(exist_ok=False)
json.dump({'what': 'confident-learning style disagreement flags against Clef labels; not errors, not accuracy', 'cells': int(Y.size), 'flagged': len(flags), 'share': round(len(flags) / Y.size, 4),
  'flags_on_clef_no': nno, 'flags_on_clef_yes': len(flags) - nno, 'per_key': per4, 'flags': flags}, open(d / 'flags.json', 'x'), indent=1)
G = np.unique(np.quantile(P, np.linspace(0, 1, 801)))
def j_of(p, y, t): 
    h = p >= t; return h[y].mean() - h[~y].mean()
held_s = np.zeros_like(Y); held_k = np.zeros_like(Y)
for tr, te in KFold(5, shuffle=True, random_state=0).split(Y):
    ts = max(G, key=lambda t: np.mean([j_of(P[tr, j], Y[tr, j], t) for j in range(len(keys))]))
    for j in range(len(keys)):
        tk = max(G, key=lambda t: j_of(P[tr, j], Y[tr, j], t)); held_k[te, j] = P[te, j] >= tk; held_s[te, j] = P[te, j] >= ts
def rates(H, j):
    h, y = H[:, j].astype(bool), Y[:, j]; return {'tpr': round(float(h[y].mean()), 4), 'fpr': round(float(h[~y].mean()), 4), 'j': round(float(h[y].mean() - h[~y].mean()), 4)}
per5 = {k: {'shared': rates(held_s, j), 'per_key': rates(held_k, j)} for j, k in enumerate(keys)}
ms = np.mean([v['shared']['j'] for v in per5.values()]); mk = np.mean([v['per_key']['j'] for v in per5.values()])
d = pathlib.Path(R + 'q-b5-thresholds'); d.mkdir(exist_ok=False)
json.dump({'what': 'thresholds chosen on 4 folds, scored on the 5th; against Clef (agreement)', 'mean_j_shared': round(float(ms), 4), 'mean_j_per_key': round(float(mk), 4), 'gain': round(float(mk - ms), 4),
  'target_reference': 'F-0020: TPR 0.95 with FPR 0.0025', 'keys_meeting_target_per_key': int(sum(v['per_key']['tpr'] >= .95 and v['per_key']['fpr'] <= .0025 for v in per5.values())), 'per_key': per5}, open(d / 'thresholds.json', 'x'), indent=1)
print('B4', len(flags), 'of', Y.size, 'clef-no', nno); print('B5 shared', round(float(ms), 4), 'per-key', round(float(mk), 4))
for k, v in per5.items(): print(k, v['per_key'])

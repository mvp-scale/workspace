"""Queue S11p (method row 11), protocol dry run on CPU: potion-base-8M vs potion-base-32M key students. AGREEMENT WITH CLEF MV labels, not accuracy; closes no step.
Prediction on record: potion-32M beats potion-8M with a Holm-corrected significant paired bootstrap on at most 3 keys.
Fixed before running: same student, 880 stories, 5 folds; 3 seeds = 3 fold splits (0, 1, 2; the head starts at zero and trains full batch, so there is no other randomness).
Per key: delta AP = mean over seeds of AP(32M) - AP(8M); paired story bootstrap, 20,000 resamples shared by both models and all seeds; two-sided p = 2*min share on either side of 0, add-one.
Primary family: the 7 macro keys (8-key family also reported). Holm at 0.05; Bonferroni count p < 0.05/7; Wilcoxon signed-rank (two-sided) over the per-key deltas."""
import os, json, time, pathlib, numpy as np
from ks_common import *
from sklearn.model_selection import KFold
from sklearn.metrics import average_precision_score
from scipy.stats import wilcoxon
OUT = pathlib.Path(os.environ["OUT"]); OUT.mkdir(parents=True, exist_ok=False); T0 = time.time()
lab, src, reads, keys, main, pos, Y, W = load()
M = ["potion-base-8M", "potion-base-32M"]; oof = {}; info = {}
for m in M:
    body = Body(m, [src[r["id"]] for r in lab]); info[m] = {"snapshot": body.snapshot, "dim": int(body.X.shape[1])}
    O = np.zeros((3, 880, len(keys)), dtype=np.float32)
    for s in range(3):
        for tr, te in KFold(5, shuffle=True, random_state=s).split(Y): O[s, te] = body.fit_predict(tr, te, Y[tr], W[tr])
        print(m, "seed", s, round(time.time() - T0), flush=True)
    oof[m] = O
np.savez_compressed(OUT / "oof.npz", m8=oof[M[0]], m32=oof[M[1]], keys=keys, ids=[r["id"] for r in lab])
NB = 20000; C = boot_counts(880, NB)
def chunked(y, p): return np.concatenate([wap(y, p, C[i:i + 2000]) for i in range(0, NB, 2000)])
per = {}; boots = {}
for j, k in enumerate(keys):
    y = Y[:, j]; ap = {m: [float(average_precision_score(y, oof[m][s, :, j])) for s in range(3)] for m in M}
    d = np.mean([chunked(y, oof[M[1]][s, :, j]) - chunked(y, oof[M[0]][s, :, j]) for s in range(3)], axis=0); d = d[~np.isnan(d)]; boots[k] = d
    p = min(1.0, 2 * (min((d <= 0).sum(), (d >= 0).sum()) + 1) / (len(d) + 1))
    delta = float(np.mean(ap[M[1]]) - np.mean(ap[M[0]]))
    per[k] = {"mv_positives": pos[k], "in_macro_of_7": k in main, "ap_8M": round(float(np.mean(ap[M[0]])), 4), "ap_32M": round(float(np.mean(ap[M[1]])), 4),
              "delta_by_seed": [round(ap[M[1]][s] - ap[M[0]][s], 4) for s in range(3)], "delta": round(delta, 4), "ci95": [round(float(v), 4) for v in np.quantile(d, [0.025, 0.975])],
              "ci95_half_width": round(float(np.diff(np.quantile(d, [0.025, 0.975]))[0] / 2), 4), "p_boot": round(float(p), 6)}
def family(ks):
    order = sorted(ks, key=lambda k: per[k]["p_boot"]); run = 0.0; adj = {}
    for i, k in enumerate(order): run = max(run, min(1.0, (len(ks) - i) * per[k]["p_boot"])); adj[k] = run
    md = np.mean([boots[k][:min(len(boots[x]) for x in ks)] for k in ks], axis=0)
    w = wilcoxon([per[k]["delta"] for k in ks])
    return {"keys": len(ks), "holm_p": {k: round(adj[k], 6) for k in ks}, "holm_significant_32M_better": [k for k in ks if adj[k] < 0.05 and per[k]["delta"] > 0],
            "holm_significant_8M_better": [k for k in ks if adj[k] < 0.05 and per[k]["delta"] < 0], "bonferroni_count_32M_better": sum(per[k]["p_boot"] < 0.05 / len(ks) and per[k]["delta"] > 0 for k in ks),
            "keys_with_positive_delta": sum(per[k]["delta"] > 0 for k in ks), "wilcoxon_statistic": float(w.statistic), "wilcoxon_p": round(float(w.pvalue), 6),
            "macro_delta": round(float(np.mean([per[k]["delta"] for k in ks])), 4), "macro_delta_ci95": [round(float(v), 4) for v in np.quantile(md, [0.025, 0.975])]}
F7 = family(main); F8 = family(keys); n = len(F7["holm_significant_32M_better"])
json.dump({"what": "protocol dry run of method step 11 against Clef MV labels (agreement, not accuracy; no reference set; closes no method step)", "models": info, "seeds": "fold splits 0,1,2", "resamples": NB, "epochs": EPOCHS,
  "per_key": per, "primary_7_keys": F7, "all_8_keys": F8, "macro7_ap": {m: round(float(np.mean([np.mean([average_precision_score(Y[:, keys.index(k)], oof[m][s, :, keys.index(k)]) for s in range(3)]) for k in main])), 4) for m in M},
  "prediction_at_most_3_keys": bool(n <= 3), "keys_32M_holm_significant": n, "seconds": round(time.time() - T0)}, open(OUT / "compare.json", "x"), indent=1)
for k in keys: print(k, per[k])
print(json.dumps(F7)); print("8keys", F8["holm_significant_32M_better"], F8["wilcoxon_p"]); print("DONE", round(time.time() - T0))

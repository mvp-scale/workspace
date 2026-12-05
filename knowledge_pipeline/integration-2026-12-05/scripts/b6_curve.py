"""Queue B6 (method row 10) on CPU: learning curve of the potion-base-32M key student. AGREEMENT WITH CLEF majority-of-3 labels, not accuracy; closes no step.
Prediction on record: for at least 4 of the 7 keys the stories needed for average precision (AP) 0.8 are above 5,000 or unreachable.
Fixed before running: 5 folds (seed 0) over the 880; training sizes 88, 176, 352, 528, 704 stories = first n of a shuffled training fold (nested); 5 shuffle seeds;
error = 1 - mean over seeds of out-of-fold AP; fit error = a + b*n^-c, 0<=a<=1, b>=0, 0.05<=c<=2, weighted by 1/var of the mean error from 500 story resamples;
n needed solves a + b*n^-c = 0.2, in TRAINING stories; a >= 0.2 = unreachable. Intervals: the same resamples, refitted.
Extrapolation marked NOT TRUSTWORTHY if any: c or a on a bound; weighted chi-square (2 degrees of freedom) > 5.99; error not falling at every size step;
n needed > 7,040 (10x the largest size); fewer than 90% of resamples on the same side of the 5,000 line as the point estimate."""
import os, json, time, pathlib, numpy as np
from ks_common import *
from sklearn.model_selection import KFold
from sklearn.metrics import average_precision_score
from scipy.optimize import lsq_linear
OUT = pathlib.Path(os.environ["OUT"]); OUT.mkdir(parents=True, exist_ok=False); T0 = time.time()
lab, src, reads, keys, main, pos, Y, W = load()
body = Body("potion-base-32M", [src[r["id"]] for r in lab])
SIZES = [88, 176, 352, 528, 704]; SEEDS = list(range(int(os.environ.get("NSEEDS", "5"))))
O = np.zeros((len(SIZES), len(SEEDS), 880, len(keys)), dtype=np.float32)
folds = list(KFold(5, shuffle=True, random_state=0).split(Y))
for s in SEEDS:
    for f, (tr, te) in enumerate(folds):
        order = np.random.default_rng(1000 * s + f).permutation(tr)
        for i, n in enumerate(SIZES):
            if n == 704 and s > 0: O[i, s, te] = O[i, 0, te]; continue
            sub = tr if n == 704 else np.sort(order[:n]); assert len(sub) == n
            O[i, s, te] = body.fit_predict(sub, te, Y[sub], W[sub])
        print("seed", s, "fold", f, round(time.time() - T0), flush=True)
np.savez_compressed(OUT / "oof.npz", oof=O, sizes=SIZES, keys=keys)
NB = 500; C = boot_counts(880, NB)
cs = np.linspace(0.05, 2.0, 391); N = np.array(SIZES, float)
def fit(err, w):
    best = None; sw = np.sqrt(w)
    for c in cs:
        A = np.stack([np.ones(5), N ** -c], 1) * sw[:, None]
        r = lsq_linear(A, err * sw, bounds=([0, 0], [1, np.inf]), method="bvls")
        chi = float(np.sum((A @ r.x - err * sw) ** 2))
        if best is None or chi < best[0]: best = (chi, float(r.x[0]), float(r.x[1]), float(c))
    return best
def need(a, b, c):
    if a >= 0.2: return np.inf
    if b <= 0: return 0.0
    with np.errstate(over="ignore"): return float(np.float64(b / (0.2 - a)) ** (1 / c))
def num(x): return "unreachable" if np.isinf(x) else round(float(x))
res = {}
for j, k in enumerate(keys):
    y = Y[:, j]
    ap = np.array([[average_precision_score(y, O[i, s, :, j]) for s in SEEDS] for i in range(5)])
    boot = np.stack([np.mean([wap(y, O[i, s, :, j], C) for s in SEEDS], axis=0) for i in range(5)], 1)   # NB x 5
    boot = boot[~np.isnan(boot).any(1)]
    err = 1 - ap.mean(1); var = boot.var(0) + 1e-8; w = 1 / var
    chi, a, b, c = fit(err, w); n = need(a, b, c)
    bn = np.array([need(*fit(1 - boot[t], w)[1:]) for t in range(0, len(boot), 1 if NB <= 200 else 2)])
    above = float(np.mean(bn > 5000))
    why = []
    if c <= cs[0] + 1e-9 or c >= cs[-1] - 1e-9: why.append("c on bound")
    if a <= 1e-9 or a >= 1 - 1e-9: why.append("a on bound")
    if chi > 5.99: why.append("poor fit (chi-square)")
    if np.any(np.diff(err) >= 0): why.append("error not falling at every step")
    if np.isfinite(n) and n > 7040: why.append("more than 10x the largest size")
    if (above if n > 5000 else 1 - above) < 0.9: why.append("resamples cross the 5,000 line")
    res[k] = {"mv_positives": pos[k], "in_macro_of_7": k in main, "ap_by_size": [round(float(x), 4) for x in ap.mean(1)], "ap_seed_sd": [round(float(x), 4) for x in ap.std(1)],
              "error_se": [round(float(x), 4) for x in np.sqrt(var)], "fit": {"a": round(a, 4), "b": round(b, 4), "c": round(c, 3), "weighted_chi2_df2": round(chi, 3),
              "weighted_rmse": round(float(np.sqrt(np.sum(w * (a + b * N ** -c - err) ** 2) / w.sum())), 4)},
              "train_stories_needed_ap08": num(n), "positives_needed": None if np.isinf(n) else round(n * pos[k] / 880),
              "above_5000_or_unreachable": bool(n > 5000), "resample_share_above_5000_or_unreachable": round(above, 3), "resample_share_unreachable": round(float(np.mean(np.isinf(bn))), 3),
              "resample_n_p05_p50_p95": [num(x) for x in np.quantile(bn, [0.05, 0.5, 0.95], method="nearest")], "trustworthy": not why, "why_not": why}
    print(k, json.dumps(res[k]), flush=True)
cnt = sum(res[k]["above_5000_or_unreachable"] for k in main)
json.dump({"what": "learning curve of the potion-base-32M key student; out-of-fold agreement with Clef majority-of-3 key labels, not accuracy; closes no method step",
  "sizes_train_stories": SIZES, "order_seeds": len(SEEDS), "epochs": EPOCHS, "target_ap": 0.8, "per_key": res, "macro7_ap_by_size": [round(float(np.mean([res[k]["ap_by_size"][i] for k in main])), 4) for i in range(5)],
  "keys_of_7_above_5000_or_unreachable": cnt, "keys_of_7_trustworthy": sum(res[k]["trustworthy"] for k in main), "prediction_at_least_4_of_7": bool(cnt >= 4), "seconds": round(time.time() - T0)}, open(OUT / "curve.json", "x"), indent=1)
print("DONE count", cnt, "seconds", round(time.time() - T0))

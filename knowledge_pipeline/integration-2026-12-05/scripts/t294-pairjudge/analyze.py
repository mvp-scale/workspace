"""T294 analysis: merges last-run.json (pair judge) with baselines-last-run.json (T290 script recomputed) and T290's last-run.json; paired bootstrap over the 25 folds.
Run: /workspace/models/embed-zs/.venv/bin/python -I -B analyze.py > analysis.json"""
import json, os, inspect, numpy as np, scipy.stats as st
H = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(H + "/last-run.json")); B = json.load(open(H + "/baselines-last-run.json")); T = json.load(open(H + "/../t290-grouping/last-run.json"))
def f1(c):
    tp, fp, fn = c; P = tp / (tp + fp) if tp + fp else 0.0; R = tp / (tp + fn) if tp + fn else 0.0
    return 2 * P * R / (P + R) if P + R else 0.0
out = {"scipy_bootstrap_signature": str(inspect.signature(st.bootstrap)), "baselines_match_T290": {}}
for d in ("own", "shared"):
    for k in ("rule", "dev_frozen", "head", "head_frozen"):
        a, b = B[d]["summary"][k], T[d]["summary"][k]
        out["baselines_match_T290"][d + "/" + k] = {"recomputed": a["pooled_f1"], "T290": b["pooled_f1"], "equal_counts": [a["tp"], a["fp"], a["fn"]] == [b["tp"], b["fp"], b["fn"]]}
    out["baselines_match_T290"][d + "/per_fold_equal"] = all(r1[k] == r2[k] for r1, r2 in zip(B[d]["rows"], T[d]["rows"]) for k in ("rule", "dev_frozen", "head", "head_frozen"))
cnt = lambda rows, key=None: np.array([[(r[key] if key else r)[x] for x in ("tp", "fp", "fn")] for r in rows])
for d in ("own", "shared"):
    mr = M["rows"][d]; br = B[d]["rows"]; Am = cnt(mr)
    base = {k: cnt(br, k) for k in ("rule", "dev_frozen", "head", "head_frozen")}
    pooled = {k: round(f1(v.sum(0)), 4) for k, v in base.items()}; pooled["model"] = round(f1(Am.sum(0)), 4)
    best = max(("rule", "dev_frozen", "head"), key=lambda k: pooled[k])
    fm = np.array([r["f1"] for r in mr]); fb = np.array([r["f1"] for r in (b[best] for b in br)])
    rng = np.random.default_rng(294); n = len(mr); diffs = []
    for _ in range(10000):
        ix = rng.integers(0, n, n); diffs.append(f1(Am[ix].sum(0)) - f1(base[best][ix].sum(0)))
    dd = fm - fb; bs = st.bootstrap((dd,), np.mean, n_resamples=10000, confidence_level=0.95, method="percentile", random_state=294)
    nz = dd[dd != 0]
    out[d] = dict(pooled_f1=pooled, groups_out={"model": B and sum(r["groups"] for r in mr), "rule": B[d]["summary"]["rule"] and sum(r["rule"]["groups"] for r in br), "dev_frozen": sum(r["dev_frozen"]["groups"] for r in br), "head": sum(r["head"]["groups"] for r in br), "true": 50},
        best_baseline=best, gap_pooled=round(pooled["model"] - pooled[best], 4), pooled_gap_ci95=[round(float(np.percentile(diffs, 2.5)), 4), round(float(np.percentile(diffs, 97.5)), 4)],
        mean_fold_diff=round(float(dd.mean()), 4), mean_fold_diff_ci95=[round(float(bs.confidence_interval.low), 4), round(float(bs.confidence_interval.high), 4)], wilcoxon_p=round(float(st.wilcoxon(nz).pvalue), 4) if len(nz) else None,
        folds_model_below_head=int(sum(a["f1"] < b["head"]["f1"] for a, b in zip(mr, br))), folds_model_below_best=int((dd < 0).sum()), folds_model_below_rule=int(sum(a["f1"] < b["rule"]["f1"] for a, b in zip(mr, br))), folds_model_below_frozen=int(sum(a["f1"] < b["dev_frozen"]["f1"] for a, b in zip(mr, br))), model_mean_fold_f1=round(float(fm.mean()), 4))
g = out["shared"]
out["GATE_shared"] = dict(gap_pooled=g["gap_pooled"], gap_ge_003=g["gap_pooled"] >= 0.03, ci_low_above_0=g["pooled_gap_ci95"][0] > 0, PASS=g["gap_pooled"] >= 0.03 and g["pooled_gap_ci95"][0] > 0)
print(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)))

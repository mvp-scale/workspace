"""T294 baselines = verbatim copy of T290 leave_topic_out.py (only the output file name changed) to recompute the three baselines once. T290 leave-one-topic-out on ECB+ TRAIN ONLY (574 docs, 25 topics). The test split is never scored here.
Run: cd <this folder> && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B leave_topic_out.py
Reuse: executes lines 1-92 of simulation/check-developments-ecb.py UNCHANGED (fixture load, window, sim_matrix, avg, prf definitions; it stops before line 93 where the test matrices and scoring start).
Registered before the run (primary choices, fixed here before any result was seen):
 - PRIMARY: each fold's held-out topic is its own window (similarity matrix built on that topic's docs only, as the test is built on its own docs); the other 24 topics form the tuning window (matrix built on them). Threshold = SWEEP argmax of pooled pairwise F1 on the tuning window, tie -> smaller thr (same rule as script line 109).
 - PRIMARY baseline = headline-only at ITS OWN threshold chosen the same way on the same tuning window; headline-only at frozen 0.04 and the developments rule at frozen 0.04 are reported too.
 - SENSITIVITY (not the pass test): 'shared-IDF' variant, one 574-doc matrix, held-out and tuning docs are sub-matrices (document frequencies use all train docs, no labels).
 - Pooled F1 = micro: sum tp, fp, fn over folds, then P, R, F1. Pairs counted within the held-out topic only (a fold holds one topic).
 - PASS: pooled(rule) - pooled(headline-only primary) >= 0.03 AND pooled(rule) > pooled(frozen 0.04 rule) AND folds with F1(rule) < F1(headline) <= 3.
"""
import os, sys, json, time, collections
os.environ["CUDA_VISIBLE_DEVICES"] = ""
SIM = "/workspace/knowledge_pipeline/simulation"
src = open(SIM + "/check-developments-ecb.py").read().split("\n")
assert src[92].startswith("R = {"), "line 93 is not the test-scoring start; script changed"
G = {"__name__": "ecb_check", "__file__": SIM + "/check-developments-ecb.py"}
sys.argv = [SIM + "/check-developments-ecb.py"]
exec(compile("\n".join(src[:92]), SIM + "/check-developments-ecb.py", "exec"), G)
sim_matrix, avg, prf, SWEEP, DV, F = G["sim_matrix"], G["avg"], G["prf"], G["SWEEP"], G["DV"], G["F"]
FROZEN = DV.PARAMS["thr"]
train = [d for d in F["docs"] if d["split"] == "train"]
assert len(train) == 574 and all(d["split"] == "train" for d in train)
topics = sorted({d["topic"] for d in train}, key=int)

def counts(groups, docs):
    lab = {}
    for c, g in enumerate(groups):
        for i in g: lab[i] = c
    tp = fp = fn = 0
    for i in range(len(docs)):
        for j in range(i):
            p = lab[i] == lab[j]; t = docs[i]["sub"] == docs[j]["sub"]
            tp += p and t; fp += p and not t; fn += (not p) and t
    return tp, fp, fn
def f1(c):
    tp, fp, fn = c; P = tp / (tp + fp) if tp + fp else 0.0; R = tp / (tp + fn) if tp + fn else 0.0
    return 2 * P * R / (P + R) if P + R else 0.0
def sub(S, idx): return [[S[i][j] for j in idx] for i in idx]
def tune(S, docs):
    sw = {t: f1(counts(avg(S, t), docs)) for t in SWEEP}
    return max(SWEEP, key=lambda t: (sw[t], -t))
bytes_raw = lambda docs: sum(len(s.encode()) for d in docs for s in d["sentences"])
def compact_bytes(groups, docs):
    return sum(len((docs[g[0]]["title"] + "\n" + "\n".join(sorted({e for i in g for e in docs[i]["ents"]}))).lower().encode()) for g in groups)

T0 = time.time()
def run_variant(name):
    rows = []
    if name == "shared":
        FS = {w: sim_matrix(train, w) for w in (True, False)}
    for k, tp_ in enumerate(topics):
        ho = [i for i, d in enumerate(train) if d["topic"] == tp_]; rest = [i for i, d in enumerate(train) if d["topic"] != tp_]
        hd = [train[i] for i in ho]; rd = [train[i] for i in rest]
        M = {}
        for w in (True, False):
            if name == "own": Sh, Sr = sim_matrix(hd, w), sim_matrix(rd, w)
            else: Sh, Sr = sub(FS[w], ho), sub(FS[w], rest)
            M[w] = (Sh, tune(Sr, rd))
        row = {"topic": tp_, "docs": len(hd), "true_groups": len({d["sub"] for d in hd}), "raw_bytes": bytes_raw(hd), "thr_dev": M[True][1], "thr_head": M[False][1]}
        for key, w, thr in (("rule", True, M[True][1]), ("dev_frozen", True, FROZEN), ("head", False, M[False][1]), ("head_frozen", False, FROZEN)):
            g = avg(M[w][0], thr); c = counts(g, hd)
            row[key] = {"thr": thr, "groups": len(g), "tp": c[0], "fp": c[1], "fn": c[2], "f1": round(f1(c), 4), "bytes_ratio": round(compact_bytes(g, hd) / row["raw_bytes"], 4)}
        rows.append(row); print(name, k + 1, tp_, "rule thr", M[True][1], "head thr", M[False][1], "F1 rule %.3f head %.3f %.0fs" % (row["rule"]["f1"], row["head"]["f1"], time.time() - T0), flush=True)
    return rows

import numpy as np, scipy.stats as st
def summarise(rows):
    out = {}
    for key in ("rule", "dev_frozen", "head", "head_frozen"):
        c = [sum(r[key][x] for r in rows) for x in ("tp", "fp", "fn")]; out[key] = {"pooled_f1": round(f1(c), 4), "tp": c[0], "fp": c[1], "fn": c[2], "mean_fold_f1": round(float(np.mean([r[key]["f1"] for r in rows])), 4)}
    out["folds_rule_below_head"] = sum(r["rule"]["f1"] < r["head"]["f1"] for r in rows)
    out["folds_rule_below_head_frozen"] = sum(r["rule"]["f1"] < r["head_frozen"]["f1"] for r in rows)
    out["folds_rule_equal_head"] = sum(r["rule"]["f1"] == r["head"]["f1"] for r in rows)
    out["thr_counts_rule"] = dict(collections.Counter(r["thr_dev"] for r in rows)); out["thr_counts_head"] = dict(collections.Counter(r["thr_head"] for r in rows))
    out["gap_pooled_vs_head"] = round(out["rule"]["pooled_f1"] - out["head"]["pooled_f1"], 4); out["gap_pooled_vs_frozen_rule"] = round(out["rule"]["pooled_f1"] - out["dev_frozen"]["pooled_f1"], 4)
    # paired bootstrap over folds (resample folds with replacement; same folds for both methods)
    d = np.array([r["rule"]["f1"] - r["head"]["f1"] for r in rows])
    b1 = st.bootstrap((d,), np.mean, n_resamples=10000, confidence_level=0.95, method="percentile", random_state=290)
    cnt = lambda key: np.array([[r[key]["tp"], r[key]["fp"], r[key]["fn"]] for r in rows])
    A, B = cnt("rule"), cnt("head"); rng = np.random.default_rng(290); n = len(rows); diffs = []
    for _ in range(10000):
        ix = rng.integers(0, n, n); a = A[ix].sum(0); b = B[ix].sum(0); diffs.append(f1(a) - f1(b))
    out["boot_mean_fold_diff"] = {"mean": round(float(d.mean()), 4), "ci95": [round(float(b1.confidence_interval.low), 4), round(float(b1.confidence_interval.high), 4)], "se": round(float(b1.standard_error), 4)}
    out["boot_pooled_diff"] = {"point": out["gap_pooled_vs_head"], "ci95": [round(float(np.percentile(diffs, 2.5)), 4), round(float(np.percentile(diffs, 97.5)), 4)]}
    nz = d[d != 0]
    out["wilcoxon_fold_diff"] = {"n_nonzero": int(len(nz)), "p_two_sided": round(float(st.wilcoxon(nz).pvalue), 4) if len(nz) else None}
    out["pass_line"] = {"gap_ge_0.03": out["gap_pooled_vs_head"] >= 0.03, "above_frozen_rule": out["gap_pooled_vs_frozen_rule"] > 0, "folds_below_le_3": out["folds_rule_below_head"] <= 3}
    out["PASS"] = all(out["pass_line"].values())
    return out

R = {"folds_per_variant": len(topics), "docs": len(train), "frozen_thr": FROZEN, "sweep": SWEEP}
for name in ("own", "shared"):
    rows = run_variant(name); R[name] = {"rows": rows, "summary": summarise(rows)}
R["seconds"] = round(time.time() - T0)
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "baselines-last-run.json"), "w"), indent=1)
for name in ("own", "shared"): print(name, json.dumps(R[name]["summary"]))
print("PRIMARY (own window) PASS LINE:", "PASS" if R["own"]["summary"]["PASS"] else "FAIL")

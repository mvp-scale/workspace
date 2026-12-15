"""T277 steps 1-2: drop-one ablation of the reader's inputs on DEV only (t274-freeze/dev.ids, 1,084 stories). CPU only, no hosted call, never prints text.
Run: cd /workspace && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B knowledge_pipeline/integration-2026-12-05/scripts/t277-ablation/run.py
SEAL-A and SEAL-B are never opened (only dev.ids is read).

STEP 1 - SEPARABLE INPUTS (final list, written to the output before any scoring):
  1 content_text      : text = title only instead of (title + ". " + content)[:500]
  2 share_damping     : landing code taken from raw cosines, without the 0.5*share damping (only changes the agree_landing feature)
  3 reranker          : re-ranker replaced by plain landing evidence: per-class posterior = softmax(best card cosine of each class / 0.05) over the re-ranker's classes
                        (no learned weights, no live_mix); calibration line still applied to its features (log_q1, margin, agree_landing)
  4 cal_log_q1        : calibration feature log_q1 set to its training mean (contributes 0 after scaling)
  5 cal_margin        : calibration feature margin set to its training mean
  6 cal_agree_landing : calibration feature agree_landing set to its training mean
  (live_mix is part of the re-ranker, not separate; 'human interest' items excluded from both denominators exactly as in T275.)
RULES chosen before running (plainer choice):
  - Full reader = T275 stand-in reader at its DEV-chosen cut 551 (answered share 0.7002 on 944 non-HI items); right = top1 or top2 equals gold.
  - Each dropped variant: cut re-chosen on DEV so its answered share is closest to the full reader's answered share (ties to the higher cut), as T275 dev_step.closest_cut.
  - Bootstrap: 200 item resamples of the 1,084 DEV items, seed 20261215, cuts held fixed at their DEV values; paired = the same resample for full and dropped.
  - Margin of error = bootstrap standard error (1 SE) of the paired difference (full minus dropped), in points per 100.
  - CUT CANDIDATE iff diff < 3 points per 100 AND diff < 2 * SE.
"""
import os, sys, json, math, pickle, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t275-run")
import t275_common as C, numpy as np
t_start = time.time(); DEV = "/workspace/data/probe-runs-v2/t274-freeze/dev.ids"; OUTP = "/workspace/data/probe-runs-v2/t277/dev-ablation.json"
INPUTS = ["content_text", "share_damping", "reranker", "cal_log_q1", "cal_margin", "cal_agree_landing"]
print("INPUT LIST (before scoring):", INPUTS, flush=True)
json.dump(dict(stage="inputs_listed_before_scoring", inputs=INPUTS), open(OUTP, "w"))
ids, rows = C.load_rows(DEV); assert len(ids) == len(set(ids)) == 1084
import reranker as RR, spacy
from structure_pack import Pack; from pack_view import Landing
from mnds_codes import gold_codes
W = C.W; OUT = C.OUT
m = pickle.load(open(OUT + "/primary_reranker.pkl", "rb")); cal = json.load(open(W + "/specs/rerank_calibration_v1.json"))
P = Pack(spacy.blank("en")); L = Landing(P, alias=False); codes = list(m["classes"]); card_ids = list(L.ids); l1c = np.array([P.chain(q)[0] for q in card_ids])
share = np.array([json.load(open(W + "/specs/landing_calibration_v1.json"))["share"].get(q, 0.0) for q in card_ids])
mm = RR.Reranker.__new__(RR.Reranker); mm.mean, mm.scale, mm.W, mm.b, mm.live = np.array(m["scaler_mean"]), np.array(m["scaler_scale"]), np.array(m["coef"]), np.array(m["intercept"]).ravel(), np.array(m["live_mix"])
def cos(texts): V = L.emb.encode(texts, batch_size=64, normalize_embeddings=True, convert_to_numpy=True).astype(np.float32); return (V @ L.E.T).astype(np.float32).astype(np.float64)
S_full = cos([(r["title"] + ". " + r["content"])[:500] for r in rows]); S_title = cos([r["title"] for r in rows])
gold = np.array([(gold_codes({"l1": r["category_level_1"]})[0] or "") for r in rows]); name = np.array([r["category_level_1"] for r in rows])
fn = cal["features"]; mean = np.array(cal["scaler_mean"]); scale = np.array(cal["scaler_scale"]); coef = np.array(cal["coef"])
cls_idx = [np.where(l1c == c)[0] for c in codes]
def run(S, damp=True, rerank=True, drop_feat=None):
    n = len(S); Q = RR.Reranker.posterior(mm, S) if rerank else None
    if not rerank:
        cm = np.stack([S[:, ix].max(1) if len(ix) else np.full(n, -9.0) for ix in cls_idx], 1) / 0.05; cm -= cm.max(1, keepdims=True); Q = np.exp(cm); Q /= Q.sum(1, keepdims=True)
    land = np.array([l1c[j] for j in (S - (0.5 * share if damp else 0.0)).argmax(1)]); t1, t2, pm = [], [], []
    for k in range(n):
        q = Q[k]; o = np.argsort(-q, kind="stable")[:2]; c = codes[int(o[0])]; f = RR.cal_features(q, c == land[k])
        x = (np.array([f[a] for a in fn], float) - mean) / scale
        if drop_feat is not None: x[fn.index(drop_feat)] = 0.0
        p = 1 / (1 + math.exp(-(float(x @ coef) + cal["intercept"]))); t1.append(c); t2.append(codes[int(o[1])]); pm.append(int(1000 * p))
    return dict(top1=np.array(t1), top2=np.array(t2), pm=np.array(pm), gold=gold, name=name)
variants = {"full": run(S_full), "content_text": run(S_title), "share_damping": run(S_full, damp=False), "reranker": run(S_full, rerank=False),
            "cal_log_q1": run(S_full, drop_feat="log_q1"), "cal_margin": run(S_full, drop_feat="margin"), "cal_agree_landing": run(S_full, drop_feat="agree_landing")}
nonhi = name != C.HI; print("n", len(ids), "scored non-HI", int(nonhi.sum()), flush=True)
full = variants["full"]; CUT_FULL = 551; _, A0, sh0, r0 = C.curve_point(full, CUT_FULL); print("full reader cut", CUT_FULL, "answered share", round(sh0, 4), "right_on_answered", round(r0, 4), flush=True)
def pick_cut(d, target):
    cuts = sorted(set(int(x) for x in d["pm"]) | {0, 1000}); return min(cuts, key=lambda c: (abs(C.curve_point(d, c)[2] - target), -c))
rng = np.random.default_rng(20261215); n = len(ids); B = rng.multinomial(n, np.ones(n) / n, size=200).astype(float)
bf = np.array([C.curve_point(full, CUT_FULL, w)[3] for w in B]); se_full = float(np.nanstd(bf, ddof=1))
res = dict(inputs=INPUTS, n_items=n, n_scored_non_hi=int(nonhi.sum()), dev_ids_only=True, seal_a_touched=False, seal_b_touched=False, bootstrap="200 item resamples, seed 20261215, cuts fixed", rule="CUT CANDIDATE iff diff<3 points per 100 AND diff<2*SE (SE = paired bootstrap std error of full minus dropped)",
           full=dict(cut=CUT_FULL, answered_share=round(sh0, 4), right_on_answered=round(float(r0), 4), se=round(se_full, 4), se_points_per_100=round(100 * se_full, 2)), dropped={})
for k in INPUTS:
    d = variants[k]; c = pick_cut(d, sh0); _, A, sh, r = C.curve_point(d, c); bd = np.array([C.curve_point(d, c, w)[3] for w in B]); diffs = bf - bd
    diff = 100 * (r0 - r); se = 100 * float(np.nanstd(diffs, ddof=1)); cand = bool(diff < 3 and diff < 2 * se)
    res["dropped"][k] = dict(cut=int(c), answered_share=round(float(sh), 4), right_on_answered=round(float(r), 4), diff_points_per_100=round(float(diff), 2), margin_se_points_per_100=round(se, 2), cut_candidate=cand)
    print(k, res["dropped"][k], flush=True)
res["candidates"] = [k for k in INPUTS if res["dropped"][k]["cut_candidate"]]; res["run_seconds"] = round(time.time() - t_start, 1)
json.dump(res, open(OUTP, "w"), indent=1); print("candidates", res["candidates"], "seconds", res["run_seconds"])

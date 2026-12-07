"""T214 scorer (read-only). Decider topic field = re-ranker (reranker.py, adopted r1) + calibrated line (specs/rerank_calibration_v1.json), the stage live_trace uses.
Card scores come from the r1 cache (same bge-small landing, text[:2000]). Gold: MN-DS fresh2 level-1 code. Prints counts and scores only.
Run: CUDA_VISIBLE_DEVICES= unshare -n /workspace/models/embed-zs/.venv/bin/python score_t214.py"""
import os, sys, json, math, pickle
os.environ["CUDA_VISIBLE_DEVICES"] = ""
W = "/workspace/knowledge_pipeline/projects/world-state"; sys.path.insert(0, W); os.chdir(W)
import numpy as np, reranker as RR
from mnds_codes import gold_codes
OUT = W + "/runs/pulse/topic_loop/r1"
z = np.load(OUT + "/cache_cpu.npz", allow_pickle=False); order = [str(i) for i in z["order"]]; Sm = z["Sm"].astype(np.float64); card_ids = [str(c) for c in z["card_ids"]]
m = pickle.load(open(OUT + "/primary_reranker.pkl", "rb")); cal = json.load(open(W + "/specs/rerank_calibration_v1.json")); sp = json.load(open(W + "/specs/topic_loop_split_v1.json"))
assert card_ids == list(m["card_ids"]) and cal["model_sha16"] == RR.sha_file(OUT + "/primary_reranker.pkl")[:16]
codes = list(m["classes"]); live = np.array(m["live_mix"]); line = cal["line_permille"]
from structure_pack import Pack; import spacy; P = Pack(spacy.blank("en")); l1c = np.array([P.chain(q)[0] for q in card_ids])
cal0 = json.load(open(W + "/specs/landing_calibration_v1.json")); share = np.array([cal0["share"].get(q, 0.0) for q in card_ids]); land_l1 = np.array([l1c[j] for j in (Sm - 0.5 * share).argmax(1)])
mm = RR.Reranker.__new__(RR.Reranker); mm.mean, mm.scale, mm.W, mm.b, mm.live = np.array(m["scaler_mean"]), np.array(m["scaler_scale"]), np.array(m["coef"]), np.array(m["intercept"]).ravel(), live
Q = RR.Reranker.posterior(mm, Sm); idx = {i: k for k, i in enumerate(order)}
G = json.load(open("/workspace/data/anchors/mn_ds/gold_fresh2.json")); f2 = []; [f2.append(json.loads(l)["id"]) for l in open("/workspace/data/anchors/mn_ds/items_fresh2.jsonl")]
uniq = list(dict.fromkeys(f2)); part = {}
for k in ("train", "select", "confirm"):
    for i in sp["ids"][k]: part[i] = k
rows = []
for i in uniq:
    if i not in idx: rows.append(dict(id=i, part="not_cached")); continue
    k = idx[i]; q = Q[k]; o = np.argsort(-q, kind="stable")[:2]; code = codes[int(o[0])]; f = RR.cal_features(q, code == land_l1[k]); pm = int(1000 * RR.cal_prob(f, cal)); g = gold_codes(G[i])[0]
    rows.append(dict(id=i, part=part[i], pm=pm, ans=pm >= line, top1=code == g, top2=g in (codes[int(o[0])], codes[int(o[1])]), landing=land_l1[k] == g))
def ci(x, n, b=4000):
    x = np.array(x, float); r = np.random.default_rng(0).choice(x, (b, len(x))).mean(1); return [round(float(np.percentile(r, 2.5)), 3), round(float(np.percentile(r, 97.5)), 3)] if len(x) else None
def score(R, name):
    n = len(R); A = [r for r in R if r["ans"]]; B = [r for r in R if not r["ans"]]; na = len(A)
    d = dict(subset=name, n_in=n, answered=na, abstained=len(B), coverage=round(na / n, 3) if n else None)
    if na: p = sum(r["top1"] for r in A) / na; d.update(answered_precision=round(p, 3), precision_ci95=ci([r["top1"] for r in A], na), unsupported_claim_rate=round(1 - p, 3), margin_vs_bar_0_686=round(p - 0.686, 3))
    if B: d.update(abstain_right_top1_wrong=round(sum(not r["top1"] for r in B) / len(B), 3), abstain_right_strict_gold_not_in_top2=round(sum(not r["top2"] for r in B) / len(B), 3), abstain_wrong_model_top1_was_right=round(sum(r["top1"] for r in B) / len(B), 3))
    d["all_items_top1"] = round(sum(r["top1"] for r in R) / n, 3) if n else None; d["landing_alone_top1"] = round(sum(r["landing"] for r in R) / n, 3) if n else None; return d
sc = [r for r in rows if r["part"] != "not_cached"]; ho = [r for r in rows if r["part"] in ("select", "confirm")]
res = dict(unique_ids=len(uniq), repeated_id_lines=len(f2) - len(uniq), not_cached_dropped_as_dup_or_no_publisher=len(rows) - len(sc), line_permille=line,
           subsets=[score(sc, "all_cached_fresh2 (904 are in the re-ranker TRAIN split: in-sample, inflated)"), score([r for r in rows if r["part"] == "train"], "in re-ranker train (in-sample)"), score(ho, "HELD-OUT select+confirm (publisher-held-out, no T28 repeats by construction)"), score([r for r in rows if r["part"] == "select"], "select only"), score([r for r in rows if r["part"] == "confirm"], "confirm only")])
json.dump(res, open(os.path.dirname(os.path.abspath(__file__)) + "/results_t214.json", "w"), indent=1); print(json.dumps(res, indent=1))

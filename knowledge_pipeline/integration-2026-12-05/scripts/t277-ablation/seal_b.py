"""T277 step 3: ONE-SHOT SEAL-B confirm. Full reader (cut 551) vs reduced reader (content text->title only, no share damping, cal_margin and cal_agree_landing set to training mean, together).
Reduced cut chosen on DEV only (answered share closest to full reader's DEV share, ties to higher cut). SEAL-A never opened. SEAL-B scored once; marker written after.
Verdict: CUTS FAIL if reduced loses >=3 points per 100 or >=2 margins (paired bootstrap SE, 200 resamples, seed 20261215); else CUTS HOLD."""
import os, sys, json, math, pickle, time, datetime
sys.path.insert(0, "/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t275-run")
import t275_common as C, numpy as np
FZ = "/workspace/data/probe-runs-v2/t274-freeze/"; DEV = FZ + "dev.ids"; SEALB = FZ + "seal-b.ids"
MARK = "/workspace/data/probe-runs-v2/t277/seal-b.spent"; OUTP = "/workspace/data/probe-runs-v2/t277/seal-b-result.json"
if os.path.exists(MARK): print("STOP: seal-b.spent exists"); sys.exit(2)
import reranker as RR, spacy
from structure_pack import Pack; from pack_view import Landing
from mnds_codes import gold_codes
W = C.W; OUT = C.OUT
m = pickle.load(open(OUT + "/primary_reranker.pkl", "rb")); cal = json.load(open(W + "/specs/rerank_calibration_v1.json"))
P = Pack(spacy.blank("en")); L = Landing(P, alias=False); codes = list(m["classes"]); card_ids = list(L.ids); l1c = np.array([P.chain(q)[0] for q in card_ids])
share = np.array([json.load(open(W + "/specs/landing_calibration_v1.json"))["share"].get(q, 0.0) for q in card_ids])
mm = RR.Reranker.__new__(RR.Reranker); mm.mean, mm.scale, mm.W, mm.b, mm.live = np.array(m["scaler_mean"]), np.array(m["scaler_scale"]), np.array(m["coef"]), np.array(m["intercept"]).ravel(), np.array(m["live_mix"])
def cos(texts): V = L.emb.encode(texts, batch_size=64, normalize_embeddings=True, convert_to_numpy=True).astype(np.float32); return (V @ L.E.T).astype(np.float32).astype(np.float64)
fn = cal["features"]; mean = np.array(cal["scaler_mean"]); scale = np.array(cal["scaler_scale"]); coef = np.array(cal["coef"])
def run(S, gold, name, damp=True, drop_feats=()):
    n = len(S); Q = RR.Reranker.posterior(mm, S)
    land = np.array([l1c[j] for j in (S - (0.5 * share if damp else 0.0)).argmax(1)]); t1, t2, pm = [], [], []
    for k in range(n):
        q = Q[k]; o = np.argsort(-q, kind="stable")[:2]; c = codes[int(o[0])]; f = RR.cal_features(q, c == land[k])
        x = (np.array([f[a] for a in fn], float) - mean) / scale
        for df in drop_feats: x[fn.index(df)] = 0.0
        p = 1 / (1 + math.exp(-(float(x @ coef) + cal["intercept"]))); t1.append(c); t2.append(codes[int(o[1])]); pm.append(int(1000 * p))
    return dict(top1=np.array(t1), top2=np.array(t2), pm=np.array(pm), gold=gold, name=name)
def readers(rows):
    gold = np.array([(gold_codes({"l1": r["category_level_1"]})[0] or "") for r in rows]); name = np.array([r["category_level_1"] for r in rows])
    Sf = cos([(r["title"] + ". " + r["content"])[:500] for r in rows]); St = cos([r["title"] for r in rows])
    return run(Sf, gold, name), run(St, gold, name, damp=False, drop_feats=("margin", "agree_landing"))
CUT_FULL = 551
ids, rows = C.load_rows(DEV); assert len(ids) == len(set(ids)) == 1084
fd, rd = readers(rows); _, _, sh_dev, r_dev = C.curve_point(fd, CUT_FULL)
cuts = sorted(set(int(x) for x in rd["pm"]) | {0, 1000}); CUT_RED = min(cuts, key=lambda c: (abs(C.curve_point(rd, c)[2] - sh_dev), -c))
_, _, sh_red_dev, r_red_dev = C.curve_point(rd, CUT_RED)
print("DEV choice: full cut", CUT_FULL, "DEV answered share", round(sh_dev, 4), "| reduced cut", CUT_RED, "DEV answered share", round(sh_red_dev, 4), flush=True)
# ---- SEAL-B: single scoring pass ----
if os.path.exists(MARK): print("STOP: seal-b.spent exists"); sys.exit(2)
ids_b, rows_b = C.load_rows(SEALB); assert len(ids_b) == len(set(ids_b))
fb, rb = readers(rows_b)
_, Af, shf, rf = C.curve_point(fb, CUT_FULL); _, Ar, shr, rr = C.curve_point(rb, CUT_RED)
open(MARK, "w").write("%s seal_b.py scored once\n" % datetime.date.today().isoformat())
n = len(ids_b); rng = np.random.default_rng(20261215); B = rng.multinomial(n, np.ones(n) / n, size=200).astype(float)
dif = np.array([C.curve_point(fb, CUT_FULL, w)[3] - C.curve_point(rb, CUT_RED, w)[3] for w in B])
diff = 100 * (rf - rr); se = 100 * float(np.nanstd(dif, ddof=1)); margins = diff / se if se else float("nan")
fail = bool(diff >= 3 or margins >= 2); verdict = "CUTS FAIL" if fail else "CUTS HOLD"
res = dict(n_items=n, n_scored_non_hi=int((fb["name"] != C.HI).sum()), full=dict(cut=CUT_FULL, dev_answered_share=round(sh_dev, 4), answered_share=round(float(shf), 4), right_on_answered=round(float(rf), 4)),
  reduced=dict(cut=int(CUT_RED), dev_answered_share=round(sh_red_dev, 4), answered_share=round(float(shr), 4), right_on_answered=round(float(rr), 4)),
  diff_points_per_100=round(float(diff), 2), margin_se_points_per_100=round(se, 2), gap_in_margins=round(float(margins), 2), bootstrap="200 resamples, seed 20261215", verdict=verdict, seal_a_touched=False)
json.dump(res, open(OUTP, "w"), indent=1); print(json.dumps(res)); print("VERDICT:", verdict)

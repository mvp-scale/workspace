"""T275 shared reader code. Stand-in reader = T214 scorer's reader: bge-small landing cosines on (title + '. ' + content)[:500] (same text form as items_fresh2, checked 300/300),
re-ranker r1 (primary_reranker.pkl) + calibrated line (specs/rerank_calibration_v1.json). CPU only. Never prints text."""
import os, sys, json, math, pickle, time
os.environ["CUDA_VISIBLE_DEVICES"] = ""; os.environ.setdefault("OMP_NUM_THREADS", "8")
W = "/workspace/knowledge_pipeline/projects/world-state"; sys.path.insert(0, W); os.chdir(W)
import numpy as np
MN = "/workspace/data/anchors/mn_ds/"; OUT = W + "/runs/pulse/topic_loop/r1"
HI = "human interest"
def load_rows(ids_path):
    ids = [l.strip() for l in open(ids_path) if l.strip()]; seen = {}
    for l in open(MN + "train.jsonl"):
        r = json.loads(l); seen.setdefault(str(r["data_id"]), r)
    miss = [i for i in ids if i not in seen]; assert not miss, "ids not in train.jsonl: %d" % len(miss)
    return ids, [seen[i] for i in ids]
def read(rows):
    """-> dict(top1 code, top2 code, pm (permille), ans) arrays for rows; runs the CPU encoder."""
    import reranker as RR, spacy
    from structure_pack import Pack; from pack_view import Landing
    from mnds_codes import gold_codes
    m = pickle.load(open(OUT + "/primary_reranker.pkl", "rb")); cal = json.load(open(W + "/specs/rerank_calibration_v1.json"))
    assert cal["model_sha16"] == RR.sha_file(OUT + "/primary_reranker.pkl")[:16]
    P = Pack(spacy.blank("en")); L = Landing(P, alias=False)
    assert L.cards_sha == cal["cards_sha"] == str(np.load(OUT + "/cache_cpu.npz")["cards_sha"]) and list(L.ids) == list(m["card_ids"])
    codes = list(m["classes"]); line = cal["line_permille"]; card_ids = list(L.ids); l1c = np.array([P.chain(q)[0] for q in card_ids])
    share = np.array([json.load(open(W + "/specs/landing_calibration_v1.json"))["share"].get(q, 0.0) for q in card_ids])
    texts = [(r["title"] + ". " + r["content"])[:500] for r in rows]; t0 = time.time()
    V = L.emb.encode(texts, batch_size=64, normalize_embeddings=True, convert_to_numpy=True).astype(np.float32); Sm = (V @ L.E.T).astype(np.float32).astype(np.float64)
    secs = round(time.time() - t0, 1)
    mm = RR.Reranker.__new__(RR.Reranker); mm.mean, mm.scale, mm.W, mm.b, mm.live = np.array(m["scaler_mean"]), np.array(m["scaler_scale"]), np.array(m["coef"]), np.array(m["intercept"]).ravel(), np.array(m["live_mix"])
    Q = RR.Reranker.posterior(mm, Sm); land = np.array([l1c[j] for j in (Sm - 0.5 * share).argmax(1)])
    t1, t2, pm = [], [], []
    for k in range(len(rows)):
        q = Q[k]; o = np.argsort(-q, kind="stable")[:2]; c = codes[int(o[0])]; f = RR.cal_features(q, c == land[k])
        t1.append(c); t2.append(codes[int(o[1])]); pm.append(int(1000 * RR.cal_prob(f, cal)))
    gold = [gold_codes({"l1": r["category_level_1"]})[0] for r in rows]
    return dict(top1=np.array(t1), top2=np.array(t2), pm=np.array(pm), gold=np.array([g or "" for g in gold]), name=np.array([r["category_level_1"] for r in rows]),
                encode_seconds=secs, line=line, model_sha16=cal["model_sha16"], cal_sha16=__import__("hashlib").sha256(open(W + "/specs/rerank_calibration_v1.json", "rb").read()).hexdigest()[:16])
def stats(d, cut, idx=None):
    """answered share and two-guess right on answered, human interest excluded (denominators = non-HI items)."""
    keep = d["name"] != HI
    if idx is not None: sel = np.zeros(len(keep), bool); sel[:] = False; keep = keep & np.isin(np.arange(len(keep)), idx)
    return keep
def curve_point(d, cut, w=None):
    """w = resample counts (n,) or None. Returns (n_nonHI, answered_n, answered_share, right_on_answered)."""
    n = len(d["pm"]); w = np.ones(n) if w is None else w; nh = (d["name"] != HI) * w
    ans = (d["pm"] >= cut); right = (d["top1"] == d["gold"]) | (d["top2"] == d["gold"])
    N = nh.sum(); A = (nh * ans).sum(); R = (nh * ans * right).sum()
    return N, A, (A / N if N else float("nan")), (R / A if A else float("nan"))
def two_guess_baseline(d):
    keep = d["name"] != HI; g = d["gold"][keep]; vals, c = np.unique(g, return_counts=True); s = np.sort(c)[::-1]
    return dict(n=int(keep.sum()), majority=round(float(s[0] / len(g)), 4), top2=[str(v) for v in vals[np.argsort(-c)[:2]]], two_guess_chance=round(float(s[:2].sum() / len(g)), 4))

"""FT1 (fable-team): CPU story skip gate, forward in time. Rules in ft1_card.txt (written first). AGREEMENT WITH CLEF, not accuracy; closes no step. Reads only; CPU only."""
import os, re, sys, json, time, pathlib, sqlite3, numpy as np
os.environ.update(CUDA_VISIBLE_DEVICES="", WORLD_GPU="0", WE_RULES="rules_v2", HF_HUB_OFFLINE="1")
sys.dont_write_bytecode = True
sys.path.insert(0, "/workspace/knowledge_pipeline/integration-2026-12-05/scripts"); sys.path.insert(0, "/workspace/probes/persona"); sys.path.insert(0, "/workspace/probes/world-engine")
from ks_common import Body, norm, B
import sensitivity as SN
from sklearn.model_selection import KFold, train_test_split
from sklearn.metrics import roc_auc_score as AUC
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from scipy.stats import rankdata
C = SN.C; OUT = pathlib.Path(__file__).parent; assert (OUT / "ft1_card.txt").exists() and not (OUT / "ft1_result.json").exists(); T0 = time.time()
J = lambda f: [json.loads(l) for l in open(f) if l.strip()]
reads = J(B + "newsreader/labels/clef-q4km.jsonl")
db = sqlite3.connect(f"file:{B}newsreader/queue.sqlite?mode=ro", uri=True)
pubof = lambda i: db.execute("select published from items where id=?", (i,)).fetchone()[0]
al = lambda t: re.sub(r"[\W_]+", "", t.lower())
frozen = J(B + "clef-labels/test_in.jsonl") + J(B + "trainset/testA.jsonl"); night = J(B + "trainset/night1.jsonl")
frozen += [night[i] for i in train_test_split(np.arange(len(night)), test_size=0.2, random_state=0)[1]]
fid = {r["id"] for r in frozen}; ft = {al(r["title"]) for r in frozen} - {""}
ids_ = {r["id"] for r in reads}; ext = [r for r in J(B + "newsreader/labels/clef-q4km-ext.jsonl") if r["id"] not in ids_]
train_ = [r for r in reads if r["id"] not in fid and al(r["title"]) not in ft]
tt = {al(r["title"]) for r in train_} - {""}; tx = {al(r["text"]) for r in train_}
test = [r for r in ext if pubof(r["id"])[:10] >= "2026-10-29" and al(r["title"]) not in tt and al(r["text"]) not in tx]
test.sort(key=lambda r: pubof(r["id"])); n, m = len(train_), len(test); print("train", n, "test", m, flush=True); assert n == 1461 and m == 750
def story(r):
    P = r["P"]; rd = C.read(P); w_ = C.type_weight(rd["gate"]["happened"], rd["gate"]["announced"], rd["gate"]["opinion"], P["g|forecast"])[0]; return {"id": r["id"], "w": w_, "keys": SN.presence(P)}
Str = [story(r) for r in train_]; S = [story(r) for r in test]
y = np.array([len(s["keys"]) > 0 for s in Str]); t = np.array([len(s["keys"]) > 0 for s in S]); nk = np.array([len(s["keys"]) for s in S])
print("non-empty share train", y.mean().round(4), "test", t.mean().round(4), flush=True)
# ---- arms
body = Body("potion-base-32M", train_ + test); Y1 = y[:, None].astype(np.float32); one = np.ones_like(Y1); kf = list(KFold(5, shuffle=True, random_state=0).split(y))
oofA = np.zeros(n)
for tr, te in kf: oofA[te] = body.fit_predict(tr, te, Y1[tr], one[tr])[:, 0]
fwdA = body.fit_predict(np.arange(n), np.arange(n, n + m), Y1, one)[:, 0]; print("potion done", round(time.time() - T0), flush=True)
txt = lambda r: norm(r["title"] + ". " + r["text"]); Ttr = [txt(r) for r in train_]; Tte = [txt(r) for r in test]
def tfidf(tr_txt, ytr, te_txt):
    v = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, max_features=200000); X = v.fit_transform(tr_txt)
    return LogisticRegression(C=10, max_iter=2000, class_weight="balanced").fit(X, ytr).predict_proba(v.transform(te_txt))[:, 1]
oofB = np.zeros(n)
for tr, te in kf: oofB[te] = tfidf([Ttr[i] for i in tr], y[tr], [Ttr[i] for i in te])
fwdB = tfidf(Ttr, y, Tte); print("tfidf done", round(time.time() - T0), flush=True)
# rank-mean arm: ranks taken within train-oof+forward pooled so one threshold applies to both
pool = lambda a, b: rankdata(np.r_[a, b]) / (len(a) + len(b)); rA = pool(oofA, fwdA); rB = pool(oofB, fwdB); rM = (rA + rB) / 2
arms = {"potion32M": (oofA, fwdA), "tfidf_lr": (oofB, fwdB), "rank_mean": (rM[:n], rM[n:])}
# ---- replay
told = np.maximum(np.median(np.stack([np.abs((q := np.load(B + "step1/self3.npz"))[f"w{i}"] - q[f"w{j}"]) for i, j in ((0, 1), (0, 2), (1, 2))]), axis=0), np.load(B + "step1/noise.npz")["band"])
SN.G["stories"] = S; SN.build(); clean = SN.replay(SN.clean_readings(S))
def replay(skip):
    out = SN.replay([(SN.readings_of({} if skip[i] else s["keys"]), s["w"]) for i, s in enumerate(S)]); r = np.abs(out - clean) / told
    return {"skipped": int(skip.sum()), "skip_share": round(float(skip.mean()), 4), "nonempty_wrongly_skipped": int((skip & t).sum()), "share_of_nonempty_lost": round(float((skip & t).sum() / t.sum()), 4),
            "key_readings_lost_share": round(float(nk[skip].sum() / nk.sum()), 4), "max_ratio": round(float(r.max()), 4), "outputs_inside": int((r <= 1).sum()), "of": int(r.size), "pass": bool(r.max() <= 1)}
res = {"what": "FT1 story skip gate, forward; agreement with Clef, not accuracy; closes no step; tolerance borrowed from the 880", "card": "ft1_card.txt", "train": n, "test": m,
       "nonempty_share": {"train": round(float(y.mean()), 4), "test": round(float(t.mean()), 4)}, "arms": {}, "controls": {}, "diagnostics": {}}
assert replay(np.zeros(m, bool))["max_ratio"] == 0
res["controls"]["oracle_skip_all_empty"] = replay(~t); print("oracle", res["controls"]["oracle_skip_all_empty"], flush=True)
rng_share = {}
for name, (oof, fwd) in arms.items():
    a = {"oof_auc": round(float(AUC(y, oof)), 4), "forward_auc": round(float(AUC(t, fwd)), 4), "thresholds": {}}
    for keep in (0.95, 0.98, 0.99):
        th = float(np.quantile(oof[y], 1 - keep)); skip = fwd < th; a["thresholds"][str(keep)] = dict(replay(skip), threshold=round(th, 5), oof_skip_share=round(float((oof < th).mean()), 4))
        if name == "potion32M": rng_share[str(keep)] = int(skip.sum())
    res["arms"][name] = a; print(name, json.dumps(a), flush=True)
for keep, k in rng_share.items():
    for s in range(3):
        skip = np.zeros(m, bool); skip[np.random.default_rng(s).choice(m, k, replace=False)] = True; res["controls"][f"random_skip_same_n_as_potion_{keep}_seed{s}"] = replay(skip)
print(json.dumps(res["controls"], indent=0), flush=True)
# ---- diagnostics (not tests)
for name, (oof, fwd) in arms.items():
    o = np.argsort(fwd, kind="stable"); sw = {}
    for sh in (0.1, 0.2, 0.3, 0.4, 0.5):
        skip = np.zeros(m, bool); skip[o[:int(round(sh * m))]] = True; sw[str(sh)] = replay(skip)
    res["diagnostics"][f"sweep_{name}"] = sw
cur = {}
for size in (365, 730, 1461):
    sub = np.sort(np.random.default_rng(0).choice(n, size, replace=False)); cur[str(size)] = round(float(AUC(t, tfidf([Ttr[i] for i in sub], y[sub], Tte))), 4)
res["diagnostics"]["forward_auc_tfidf_by_training_size"] = cur
day = np.array([pubof(s["id"])[:10] for s in S]); res["diagnostics"]["days"] = {d: int((day == d).sum()) for d in sorted(set(day))}
res["seconds"] = round(time.time() - T0); json.dump(res, open(OUT / "ft1_result.json", "x"), indent=1)
np.savez_compressed(OUT / "ft1_scores.npz", ids=np.array([s["id"] for s in S]), t=t, nk=nk, fwd_potion=fwdA, fwd_tfidf=fwdB, fwd_rankmean=rM[n:], oof_potion=oofA, oof_tfidf=oofB, y=y, train_ids=np.array([s["id"] for s in Str]))
print(json.dumps(res["diagnostics"], indent=0)); print("seconds", res["seconds"])

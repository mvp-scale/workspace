"""FT2 (fable-team): story skip gate on the S05f forward period. Rules in ft2_card.txt (written first). AGREEMENT WITH CLEF; closes no step. Reads only; CPU only."""
import os, re, sys, json, time, pathlib, sqlite3, numpy as np
os.environ.update(CUDA_VISIBLE_DEVICES="", WORLD_GPU="0", WE_RULES="rules_v2")
sys.dont_write_bytecode = True; sys.path.insert(0, "/workspace/probes/persona"); sys.path.insert(0, "/workspace/probes/world-engine")
import sensitivity as SN
from sklearn.model_selection import KFold, train_test_split
from sklearn.metrics import roc_auc_score as AUC
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
C = SN.C; B = "/workspace/data/"; OUT = pathlib.Path(__file__).parent; assert (OUT / "ft2_card.txt").exists() and not (OUT / "ft2_result.json").exists(); T0 = time.time()
J = lambda f: [json.loads(l) for l in open(f) if l.strip()]; norm = lambda t: re.sub(r"\s+", " ", t).strip(); al = lambda t: re.sub(r"[\W_]+", "", t.lower())
reads = J(B + "newsreader/labels/clef-q4km.jsonl"); db = sqlite3.connect(f"file:{B}newsreader/queue.sqlite?mode=ro", uri=True)
day = {r["id"]: db.execute("select published from items where id=?", (r["id"],)).fetchone()[0] for r in reads}
frozen = J(B + "clef-labels/test_in.jsonl") + J(B + "trainset/testA.jsonl"); night = J(B + "trainset/night1.jsonl")
frozen += [night[i] for i in train_test_split(np.arange(len(night)), test_size=0.2, random_state=0)[1]]
fid = {r["id"] for r in frozen}; ft = {al(r["title"]) for r in frozen} - {""}
train_ = [r for r in reads if day[r["id"]][:10] <= "2026-10-16" and r["id"] not in fid and al(r["title"]) not in ft]
tt = {al(r["title"]) for r in train_} - {""}; tx = {al(r["text"]) for r in train_}
test = sorted([r for r in reads if day[r["id"]][:10] >= "2026-10-17" and al(r["title"]) not in tt and al(r["text"]) not in tx], key=lambda r: day[r["id"]])
n, m = len(train_), len(test); print("train", n, "test", m, flush=True)
def story(r):
    P = r["P"]; rd = C.read(P); return {"id": r["id"], "w": C.type_weight(rd["gate"]["happened"], rd["gate"]["announced"], rd["gate"]["opinion"], P["g|forecast"])[0], "keys": SN.presence(P)}
S = [story(r) for r in test]; y = np.array([len(SN.presence(r["P"])) > 0 for r in train_]); t = np.array([len(s["keys"]) > 0 for s in S])
txt = lambda r: norm(r["title"] + ". " + r["text"]); Ttr = [txt(r) for r in train_]; Tte = [txt(r) for r in test]
def tfidf(a, ya, b):
    v = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, max_features=200000); X = v.fit_transform(a)
    return LogisticRegression(C=10, max_iter=2000, class_weight="balanced").fit(X, ya).predict_proba(v.transform(b))[:, 1]
oof = np.zeros(n)
for tr, te in KFold(5, shuffle=True, random_state=0).split(y): oof[te] = tfidf([Ttr[i] for i in tr], y[tr], [Ttr[i] for i in te])
fwd = tfidf(Ttr, y, Tte)
told = np.maximum(np.median(np.stack([np.abs((q := np.load(B + "step1/self3.npz"))[f"w{i}"] - q[f"w{j}"]) for i, j in ((0, 1), (0, 2), (1, 2))]), axis=0), np.load(B + "step1/noise.npz")["band"])
SN.G["stories"] = S; SN.build(); clean = SN.replay(SN.clean_readings(S))
def replay(skip):
    out = SN.replay([(SN.readings_of({} if skip[i] else s["keys"]), s["w"]) for i, s in enumerate(S)]); r = np.abs(out - clean) / told
    return {"skipped": int(skip.sum()), "skip_share": round(float(skip.mean()), 4), "nonempty_wrongly_skipped": int((skip & t).sum()), "share_of_nonempty_lost": round(float((skip & t).sum() / t.sum()), 4), "max_ratio": round(float(r.max()), 4), "outputs_inside": int((r <= 1).sum()), "of": int(r.size)}
res = {"what": "FT2 story skip gate, S05f forward period; agreement with Clef; tolerance borrowed", "train": n, "test": m, "nonempty_share": {"train": round(float(y.mean()), 4), "test": round(float(t.mean()), 4)}, "oof_auc": round(float(AUC(y, oof)), 4), "forward_auc": round(float(AUC(t, fwd)), 4)}
for keep in (0.98, 0.95):
    th = float(np.quantile(oof[y], 1 - keep)); skip = fwd < th; res[f"tfidf_keep_{keep}"] = replay(skip)
    for s in range(3):
        rs = np.zeros(m, bool); rs[np.random.default_rng(s).choice(m, int(skip.sum()), replace=False)] = True; res[f"random_same_n_keep_{keep}_seed{s}"] = replay(rs)
res["oracle_skip_all_empty"] = replay(~t); res["seconds"] = round(time.time() - T0)
json.dump(res, open(OUT / "ft2_result.json", "x"), indent=1); print(json.dumps(res))

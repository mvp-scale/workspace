"""S08f: what differs between earlier and later stories. Agreement with Clef; closes no step."""
import os, collections, re, json, time, pathlib, sqlite3, numpy as np, torch
from ks_common import *
from sklearn.model_selection import KFold, train_test_split
from sklearn.metrics import average_precision_score as AP
OUT = pathlib.Path(os.environ["OUT"]); assert (OUT / "card.txt").exists() and not (OUT / "result.json").exists(); T0 = time.time()
J = lambda f: [json.loads(l) for l in open(f) if l.strip()]
lab, src, reads, keys, main, pos, Y880, W = load(); K = len(keys)
db = sqlite3.connect(f"file:{B}newsreader/queue.sqlite?mode=ro", uri=True)
day = {r["id"]: db.execute("select published from items where id=?", (r["id"],)).fetchone()[0][:10] for r in reads}
al = lambda t: re.sub(r"[\W_]+", "", t.lower())
frozen = J(B + "clef-labels/test_in.jsonl") + J(B + "trainset/testA.jsonl"); night = J(B + "trainset/night1.jsonl")
frozen += [night[i] for i in train_test_split(np.arange(len(night)), test_size=0.2, random_state=0)[1]]
fid = {r["id"] for r in frozen}; ft = {al(r["title"]) for r in frozen} - {""}
early = [r for r in reads if day[r["id"]] <= "2026-10-16"]; train_ = [r for r in early if r["id"] not in fid and al(r["title"]) not in ft]
tt = {al(r["title"]) for r in train_} - {""}; tx = {al(r["text"]) for r in train_}
late = [r for r in reads if day[r["id"]] >= "2026-10-17"]; test = [r for r in late if al(r["title"]) not in tt and al(r["text"]) not in tx]
pool = train_ + test; assert len(pool) == 1603 and len(train_) == 610
z = np.load(OUT.parent / "q-s05f" / "scores.npz"); assert list(z["ids"]) == [r["id"] for r in test]
def describe(rs):
    T = np.stack([single_rule(r["P"], keys) for r in rs]); w = [len(r["text"].split()) for r in rs]; o = collections.Counter(r["source"] for r in rs)
    return {"stories": len(rs), "outlets": len(o), "top10_outlets": o.most_common(10), "words_median": int(np.median(w)), "positive_share_per_key": {k: round(float(T[:, j].mean()), 4) for j, k in enumerate(keys)}}
def score(train_s, test_s, P):
    seen = {r["source"] for r in train_s}; late_ = np.array([day[r["id"]] >= "2026-10-17" for r in test_s]); s_ = np.array([r["source"] in seen for r in test_s]); T = np.stack([single_rule(r["P"], keys) for r in test_s])
    out = {"unseen_outlet_share_of_late": float((late_ & ~s_).sum() / late_.sum())}
    for name, m in (("all_late", late_), ("seen", late_ & s_), ("unseen", late_ & ~s_)):
        ap = [float(AP(T[m, j], P[m, j])) for j in range(len(keys)) if T[m, j].sum() > 0]
        out[name] = {"stories": int(m.sum()), "mean_ap": float(np.mean(ap)) if ap else None, "keys_scored": len(ap), "positives": int(T[m].sum())}
    return out
fwd = score(train_, test, z["P"]); runs = []
for seed in range(5):
    perm = np.random.default_rng(100 + seed).permutation(len(pool)); tr_ = [pool[i] for i in perm[:610]]; te_ = [pool[i] for i in perm[610:]]
    Y = np.stack([single_rule(r["P"], keys) for r in tr_]); body = Body("potion-base-32M", tr_ + te_); P = body.fit_predict(np.arange(610), np.arange(610, len(pool)), Y, np.ones_like(Y))
    runs.append(score(tr_, te_, P)); print(seed, runs[-1], round(time.time() - T0), flush=True)
mean = {n: float(np.mean([r[n]["mean_ap"] for r in runs if r[n]["mean_ap"] is not None])) if any(r[n]["mean_ap"] is not None for r in runs) else None for n in ("all_late", "seen", "unseen")}
res = {"what": "S08f; agreement with Clef single rule, not accuracy; closes no step", "card": "card.txt", "early_train": describe(train_), "late_scored": describe(test), "forward": fwd, "random_mean_ap": mean, "random_runs": runs,
       "gap_seen_outlets": mean["seen"] - fwd["seen"]["mean_ap"], "seconds": round(time.time() - T0)}
json.dump(res, open(OUT / "result.json", "x"), indent=1); print(json.dumps({k: res[k] for k in ("early_train", "late_scored", "forward", "random_mean_ap", "gap_seen_outlets")}))

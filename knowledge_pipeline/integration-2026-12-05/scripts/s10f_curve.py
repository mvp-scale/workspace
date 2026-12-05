"""S10f: learning curve on later days. Agreement with Clef; closes no step."""
import os, re, json, time, pathlib, sqlite3, numpy as np, torch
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
assert len(train_) == 610 and len(test) == 993
T = np.stack([single_rule(r["P"], keys) for r in test]); Y = np.stack([single_rule(r["P"], keys) for r in train_]); body = Body("potion-base-32M", train_ + test); te = np.arange(610, 1603)
sizes = (150, 300, 450, 610); runs = []
for seed in range(200, 205):
    perm = np.random.default_rng(seed).permutation(610); r = {"seed": seed}
    for n in sizes:
        tr = np.sort(perm[:n]); P = body.fit_predict(tr, te, Y[tr], np.ones_like(Y[tr]))
        r[str(n)] = {"mean_ap": float(np.mean([AP(T[:, j], P[:, j]) for j in range(len(keys))])), "per_key": {k: float(AP(T[:, j], P[:, j])) for j, k in enumerate(keys)}, "positives": int(Y[tr].sum())}
    runs.append(r); print(seed, {n: round(r[str(n)]["mean_ap"], 4) for n in sizes}, round(time.time() - T0), flush=True)
mean = {str(n): float(np.mean([r[str(n)]["mean_ap"] for r in runs])) for n in sizes}
res = {"what": "S10f learning curve on later days; agreement with Clef single rule, not accuracy; closes no step", "card": "card.txt", "mean_ap": mean, "gain_300_to_610": mean["610"] - mean["300"], "gain_per_seed": [round(r["610"]["mean_ap"] - r["300"]["mean_ap"], 4) for r in runs], "gain_450_to_610": mean["610"] - mean["450"],
       "per_key_mean": {k: {str(n): round(float(np.mean([r[str(n)]["per_key"][k] for r in runs])), 3) for n in sizes} for k in keys}, "runs": runs, "seconds": round(time.time() - T0)}
json.dump(res, open(OUT / "result.json", "x"), indent=1); print(json.dumps({k: res[k] for k in ("mean_ap", "gain_300_to_610", "gain_per_seed", "gain_450_to_610", "per_key_mean")}))

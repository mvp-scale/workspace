"""S08e: same-event leakage in random folds. Rules in runs/pulse/q-s08e/card.txt. AGREEMENT WITH CLEF, not accuracy; closes no step."""
import os, json, time, pathlib, sqlite3, datetime, collections, numpy as np
from ks_common import *
from sklearn.model_selection import KFold
from sklearn.metrics import average_precision_score as AP
from sklearn.feature_extraction.text import TfidfVectorizer
OUT = pathlib.Path(os.environ["OUT"]); assert (OUT / "card.txt").exists() and not (OUT / "result.json").exists(); T0 = time.time()
lab, src, reads, keys, main, pos, Y, W = load(); first = [src[r["id"]] for r in lab]; ids = {r["id"] for r in lab}; J = [keys.index(k) for k in main]
titles = {norm(r["title"]).lower() for r in first}; texts = {norm(r["text"]).lower() for r in first}
extra = [r for r in reads if r["id"] not in ids and norm(r["title"]).lower() not in titles and norm(r["text"]).lower() not in texts]; assert len(extra) == 855
S = first + extra; N = len(S)
db = sqlite3.connect(f"file:{B}newsreader/queue.sqlite?mode=ro", uri=True)
day = np.array([datetime.date.fromisoformat(db.execute("select published from items where id=?", (r["id"],)).fetchone()[0][:10]).toordinal() for r in S])
X = TfidfVectorizer(stop_words="english").fit_transform([r["title"] + " " + " ".join(r["text"].split()[:100]) for r in S]); C = (X @ X.T).toarray()
link = (C >= 0.35) & (np.abs(day[:, None] - day[None, :]) <= 3); par = list(range(N))
def find(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for a, b in zip(*np.where(np.triu(link, 1))): par[find(a)] = find(b)
g = np.array([find(i) for i in range(N)]); size = collections.Counter(g)
G880 = collections.defaultdict(list)
for i in range(880): G880[g[i]].append(i)
info = {"stories": N, "linked_pairs": int(np.triu(link, 1).sum()), "groups_over_1": sum(v > 1 for v in size.values()), "largest_group": max(size.values()),
        "of_880_sharing_a_group_with_another_story": int(sum(size[g[i]] > 1 for i in range(880))), "of_880_sharing_with_another_880": int(sum(len(G880[g[i]]) > 1 for i in range(880)))}
print(info, flush=True)
SE = np.stack([single_rule(r["P"], keys) for r in extra]); body = Body("potion-base-32M", S); one = np.ones_like
def run(folds, drop):
    oof = np.zeros_like(Y)
    for f, te in enumerate(folds):
        tr = np.setdiff1d(np.arange(880), te); keep = np.setdiff1d(np.arange(855), drop[f])
        oof[te] = body.fit_predict(np.r_[tr, 880 + keep], te, np.concatenate([Y[tr], SE[keep]]), np.concatenate([W[tr], one(SE[keep])]))
    return oof
res = []
for seed in range(3):
    rnd = [te for _, te in KFold(5, shuffle=True, random_state=seed).split(Y)]
    rng = np.random.default_rng(seed); gl = list(G880.values()); gl = [gl[i] for i in rng.permutation(len(gl))]; gl.sort(key=len, reverse=True); grp = [[] for _ in range(5)]
    for m in gl: min(grp, key=len).extend(m)
    grp = [np.array(sorted(x)) for x in grp]
    dg = [np.where(np.isin(g[880:], g[te]))[0] for te in grp]
    for f in range(5): assert not set(g[grp[f]]) & set(g[np.setdiff1d(np.arange(880), grp[f])])
    dc = [rng.choice(855, len(d), replace=False) for d in dg]; none = [np.array([], int)] * 5
    o = {"random": run(rnd, none), "grouped": run(grp, dg), "control": run(rnd, dc)}
    r = {"seed": seed, "extras_left_out_per_fold": [len(d) for d in dg], "fold_sizes": [len(x) for x in grp]}
    for a, p in o.items(): r[a] = {"macro7": float(np.mean([AP(Y[:, j], p[:, j]) for j in J])), "per_key": {keys[j]: float(AP(Y[:, j], p[:, j])) for j in J}}
    np.savez_compressed(OUT / f"oof_seed{seed}.npz", **o, keys=keys); res.append(r); print(seed, {a: round(r[a]["macro7"], 4) for a in o}, r["extras_left_out_per_fold"], flush=True)
mean = {a: float(np.mean([r[a]["macro7"] for r in res])) for a in ("random", "grouped", "control")}
out = {"what": "S08e same-event leakage; agreement with Clef majority labels, not accuracy; closes no step", "card": "card.txt", "groups": info, "mean_macro7": mean, "control_minus_grouped": mean["control"] - mean["grouped"],
       "per_key_control_minus_grouped": {k: float(np.mean([r["control"]["per_key"][k] - r["grouped"]["per_key"][k] for r in res])) for k in main}, "runs": res, "seconds": round(time.time() - T0)}
json.dump(out, open(OUT / "result.json", "x"), indent=1); print({k: out[k] for k in ("mean_macro7", "control_minus_grouped", "per_key_control_minus_grouped", "seconds")})

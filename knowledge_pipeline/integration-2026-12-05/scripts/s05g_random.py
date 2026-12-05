"""S05g: S05f sizes with random splits, to separate time shift from training size. Agreement with Clef; closes no step."""
import os, re, json, time, pathlib, sqlite3, numpy as np, torch
from ks_common import *
from sklearn.model_selection import KFold, train_test_split
from sklearn.metrics import average_precision_score as AP
OUT = pathlib.Path(os.environ["OUT"]); assert not (OUT / "result.json").exists(); T0 = time.time()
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
pool = train_ + test; fwd = json.load(open(OUT.parent / "q-s05f" / "result.json")); assert len(pool) == 1603 and len(train_) == 610
runs = []
for seed in range(5):
    perm = np.random.default_rng(100 + seed).permutation(len(pool)); train_s = [pool[i] for i in perm[:610]]; test = [pool[i] for i in perm[610:]]; n, m = len(train_s), len(test)
    Y = np.stack([single_rule(r["P"], keys) for r in train_s]); T = np.stack([single_rule(r["P"], keys) for r in test]); one = np.ones_like(Y)
    body = Body("potion-base-32M", train_s + test); oof = np.zeros_like(Y)
    for tr, te in KFold(5, shuffle=True, random_state=0).split(Y): oof[te] = body.fit_predict(tr, te, Y[tr], one[tr])
    P = body.fit_predict(np.arange(n), np.arange(n, n + m), Y, one)
    lg = lambda q: np.log(np.clip(q, 1e-6, 1 - 1e-6) / (1 - np.clip(q, 1e-6, 1 - 1e-6)))
    cal = np.zeros((m, K)); hard = np.zeros((m, K), bool); th = np.zeros(K); tpr = th.copy(); fpr = th.copy(); mp = th.copy(); mn = th.copy(); prior = Y.mean(0).astype(float)
    for j in range(K):
        y = Y[:, j] > 0.5; p = oof[:, j]; X1 = torch.tensor(np.c_[lg(p.astype(float)), np.ones(n)]); t = torch.tensor(y.astype(float)); w = torch.tensor([1.0, 0.0], dtype=torch.float64, requires_grad=True)
        o = torch.optim.LBFGS([w], max_iter=200, line_search_fn="strong_wolfe")
        def cl():
            o.zero_grad(); L = torch.nn.functional.binary_cross_entropy_with_logits(X1 @ w, t) + 1e-4 * ((w[0] - 1) ** 2); L.backward(); return L
        o.step(cl)
        with torch.no_grad(): cal[:, j] = torch.sigmoid(torch.tensor(np.c_[lg(P[:, j].astype(float)), np.ones(m)]) @ w).numpy()
        c = np.unique(p); a = np.array([(p[y] >= x).mean() for x in c]); b = np.array([(p[~y] >= x).mean() for x in c]); i = int(np.argmax(a - b)); th[j], tpr[j], fpr[j] = c[i], a[i], b[i]; hard[:, j] = P[:, j] >= c[i]; mp[j] = p[y].mean(); mn[j] = p[~y].mean()
    D = np.array([day[r["id"]] for r in test]); lm = D >= "2026-10-17"
    G = [np.where(D == d)[0] for d in sorted(set(D)) if (D == d).sum() >= 40]
    e1 = float(np.mean([np.abs(cal[g].sum(0) - T[g].sum(0)) for g in G])); e2 = float(np.mean([np.abs(len(g) * prior - T[g].sum(0)) for g in G]))
    ap_late = {k: float(AP(T[lm, j], P[lm, j])) for j, k in enumerate(keys)}; ap_all = {k: float(AP(T[:, j], P[:, j])) for j, k in enumerate(keys)}
    runs.append({"seed": seed, "days_scored": len(G), "late_test_stories": int(lm.sum()), "ap_late": ap_late, "mean_ap_late": float(np.mean(list(ap_late.values()))), "mean_ap_all": float(np.mean(list(ap_all.values()))), "calsum_err": e1, "prevalence_err": e2, "ratio": e1 / e2})
    print(seed, {k: round(v, 3) for k, v in runs[-1].items() if isinstance(v, float)}, len(G), flush=True)
f = float(np.mean(list(fwd["forward_ap"].values())))
res = {"what": "S05g random splits of the S05f sizes; agreement with Clef single rule, not accuracy; closes no step", "forward_mean_ap": f, "random_mean_ap_late": float(np.mean([r["mean_ap_late"] for r in runs])), "random_mean_ap_all": float(np.mean([r["mean_ap_all"] for r in runs])),
  "mean_ratio_calsum_over_prevalence": float(np.mean([r["ratio"] for r in runs])), "forward_ratio": fwd["mean_abs_error"]["calsum"] / fwd["mean_abs_error"]["prevalence"], "runs": runs, "seconds": round(time.time() - T0)}
res["gain"] = res["random_mean_ap_late"] - f
json.dump(res, open(OUT / "result.json", "x"), indent=1); print({k: v for k, v in res.items() if k not in ("runs", "what")})

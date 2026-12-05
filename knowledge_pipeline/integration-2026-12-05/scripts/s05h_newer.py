"""S05h: S05f repeated with all stories up to 10-19 for training and the later ext file for scoring. S05f header: forward-in-time daily count test. Rules in runs/pulse/q-s05f/card.txt, written before the run. AGREEMENT WITH CLEF, not accuracy; closes no step."""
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
ext = J(B + "newsreader/labels/clef-q4km-ext.jsonl"); ids_ = {r["id"] for r in reads}; ext = [r for r in ext if r["id"] not in ids_]
for r in ext: day[r["id"]] = db.execute("select published from items where id=?", (r["id"],)).fetchone()[0][:10]
early = list(reads); train_ = [r for r in early if r["id"] not in fid and al(r["title"]) not in ft]
tt = {al(r["title"]) for r in train_} - {""}; tx = {al(r["text"]) for r in train_}
late = [r for r in ext if day[r["id"]] >= "2026-10-29"]; test = [r for r in late if al(r["title"]) not in tt and al(r["text"]) not in tx]
n, m = len(train_), len(test); print("early", len(early), "train", n, "late", len(late), "test", m, flush=True)
Y = np.stack([single_rule(r["P"], keys) for r in train_]); T = np.stack([single_rule(r["P"], keys) for r in test]); one = np.ones_like(Y)
body = Body("potion-base-32M", train_ + test); oof = np.zeros_like(Y)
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
D = np.array([day[r["id"]] for r in test]); days = [d for d in sorted(set(D)) if (D == d).sum() >= 40]; G = [np.where(D == d)[0] for d in days]; nd = len(days)
def est(g, w):
    """counts per estimator for one day under story weights w (resample counts over g)"""
    N = w.sum(); tc = w @ T[g]; obs = (w @ hard[g]) / N; ms = (w @ P[g]) / N
    d = np.where(tpr - fpr > 0.05, tpr - fpr, 1.0)
    return tc, {"calsum": w @ cal[g], "prevalence": N * prior, "acc": N * np.where(tpr - fpr > 0.05, np.clip((obs - fpr) / d, 0, 1), obs), "pacc": N * np.clip((ms - mn) / np.maximum(mp - mn, 0.05), 0, 1)}
names = ("calsum", "prevalence", "acc", "pacc"); perday = []; err = {e: np.zeros((nd, K)) for e in names}
for i, g in enumerate(G):
    tc, E = est(g, np.ones(len(g)))
    for e in names: err[e][i] = np.abs(E[e] - tc)
    perday.append({"day": days[i], "stories": len(g), "true_counts": [int(x) for x in tc], **{e: [round(float(x), 1) for x in E[e]] for e in names}, "mean_abs_error": {e: round(float(err[e][i].mean()), 3) for e in names}})
rng = np.random.default_rng(1); diff = np.zeros(10000)
for r in range(10000):
    tot = 0.0
    for g in G:
        tc, E = est(g, np.bincount(rng.integers(0, len(g), len(g)), minlength=len(g)).astype(float)); tot += float(np.abs(E["prevalence"] - tc).mean() - np.abs(E["calsum"] - tc).mean())
    diff[r] = tot / nd
point = float(err["prevalence"].mean() - err["calsum"].mean()); ci = [round(float(v), 3) for v in np.quantile(diff, [0.025, 0.975])]
wins = sum(d["mean_abs_error"]["calsum"] < d["mean_abs_error"]["prevalence"] for d in perday)
old = [r for r in reads if day[r["id"]] <= "2026-10-16" and r["id"] not in fid and al(r["title"]) not in ft]; assert len(old) == 610
Y6 = np.stack([single_rule(r["P"], keys) for r in old]); b6 = Body("potion-base-32M", old + test); P6 = b6.fit_predict(np.arange(610), np.arange(610, 610 + m), Y6, np.ones_like(Y6))
res = {"mean_ap_full": float(np.mean([AP(T[:, j], P[:, j]) for j in range(K)])), "mean_ap_610": float(np.mean([AP(T[:, j], P6[:, j]) for j in range(K)])), "scored_days": days, "what": "S05h forward daily counts on 10-29..11-05; agreement with Clef single rule, not accuracy; closes no step", "card": "card.txt", "keys": keys, "train": n, "test": m, "train_dropped_frozen": len(early) - n, "test_dropped_duplicates": len(late) - m,
  "train_positives": [int(x) for x in Y.sum(0)], "test_prevalence": [round(float(x), 4) for x in T.mean(0)], "train_prevalence": [round(float(x), 4) for x in prior],
  "forward_ap": {k: round(float(AP(T[:, j], P[:, j])), 4) for j, k in enumerate(keys)}, "oof_ap_train": {k: round(float(AP(Y[:, j], oof[:, j])), 4) for j, k in enumerate(keys)},
  "mean_abs_error": {e: round(float(err[e].mean()), 3) for e in names}, "prevalence_minus_calsum": {"delta": round(point, 3), "ci95": ci}, "days_calsum_better": wins, "pass": bool(ci[0] > 0 and wins >= nd - 1), "per_day": perday, "seconds": round(time.time() - T0)}
json.dump(res, open(OUT / "result.json", "x"), indent=1); np.savez_compressed(OUT / "scores.npz", P=P, cal=cal, T=T, oof=oof, Y=Y, keys=keys, ids=[r["id"] for r in test])
print(json.dumps({k: res[k] for k in ("mean_ap_full", "mean_ap_610", "scored_days", "train", "test", "mean_abs_error", "prevalence_minus_calsum", "days_calsum_better", "pass", "forward_ap", "train_positives", "train_prevalence", "test_prevalence")}))
for d in perday: print(d["day"], d["stories"], d["mean_abs_error"], "\n  true", d["true_counts"], "\n  cal ", d["calsum"], "\n  prev", d["prevalence"])

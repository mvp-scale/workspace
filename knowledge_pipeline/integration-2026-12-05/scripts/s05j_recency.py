"""S05j: does adding recent labelled stories help on the next days. Rules in runs/pulse/q-s05j/card.txt. AGREEMENT WITH CLEF; closes no step."""
import os, re, sys, json, time, pathlib, sqlite3, numpy as np, torch
os.environ.update(CUDA_VISIBLE_DEVICES="", WORLD_GPU="0", WE_RULES="rules_v2")
sys.path.insert(0, "/workspace/probes/persona"); sys.path.insert(0, "/workspace/probes/world-engine"); sys.dont_write_bytecode = True; import sensitivity as SN
from ks_common import *
from sklearn.model_selection import KFold, train_test_split
from sklearn.metrics import average_precision_score as AP
C = SN.C; OUT = pathlib.Path(os.environ["OUT"]); assert (OUT / "card.txt").exists() and not (OUT / "result.json").exists(); T0 = time.time()
J = lambda f: [json.loads(l) for l in open(f) if l.strip()]
lab, src, reads, keys, main, pos, _, _ = load(); K = len(keys); ek = [tuple(k.split("|")) for k in keys]
db = sqlite3.connect(f"file:{B}newsreader/queue.sqlite?mode=ro", uri=True)
ids_ = {r["id"] for r in reads}; ext = [r for r in J(B + "newsreader/labels/clef-q4km-ext.jsonl") if r["id"] not in ids_]
pub = {r["id"]: db.execute("select published from items where id=?", (r["id"],)).fetchone()[0] for r in reads + ext}
al = lambda t: re.sub(r"[\W_]+", "", t.lower())
frozen = J(B + "clef-labels/test_in.jsonl") + J(B + "trainset/testA.jsonl"); night = J(B + "trainset/night1.jsonl")
frozen += [night[i] for i in train_test_split(np.arange(len(night)), test_size=0.2, random_state=0)[1]]
fid = {r["id"] for r in frozen}; ft = {al(r["title"]) for r in frozen} - {""}; ok = lambda r: r["id"] not in fid and al(r["title"]) not in ft
A = [r for r in reads if ok(r)]; add = [r for r in ext if "2026-10-29" <= pub[r["id"]][:10] <= "2026-11-02" and ok(r)]; Btr = A + add
tt = {al(r["title"]) for r in Btr} - {""}; tx = {al(r["text"]) for r in Btr}
test = sorted([r for r in ext if "2026-11-03" <= pub[r["id"]][:10] <= "2026-11-05" and al(r["title"]) not in tt and al(r["text"]) not in tx], key=lambda r: pub[r["id"]])
m = len(test); day = np.array([pub[r["id"]][:10] for r in test]); G = [np.where(day == d)[0] for d in sorted(set(day))]
def story(r):
    P = r["P"]; rd = C.read(P); w_, _, _ = C.type_weight(rd["gate"]["happened"], rd["gate"]["announced"], rd["gate"]["opinion"], P["g|forecast"]); return {"id": r["id"], "w": w_, "keys": SN.presence(P)}
S = [story(r) for r in test]; T = np.stack([single_rule(r["P"], keys) for r in test]); assert (np.array([[k in s["keys"] for k in ek] for s in S]) == (T > .5)).all()
told = np.maximum(np.median(np.stack([np.abs((q := np.load(B + "step1/self3.npz"))[f"w{i}"] - q[f"w{j}"]) for i, j in ((0, 1), (0, 2), (1, 2))]), axis=0), np.load(B + "step1/noise.npz")["band"])
SN.G["stories"] = S; SN.build(); clean = SN.replay(SN.clean_readings(S))
lg = lambda q: np.log(np.clip(q, 1e-6, 1 - 1e-6) / (1 - np.clip(q, 1e-6, 1 - 1e-6)))
res = {}; saved = {}
for name, tr in (("a", A), ("b", Btr)):
    n = len(tr); Y = np.stack([single_rule(r["P"], keys) for r in tr]); one = np.ones_like(Y); body = Body("potion-base-32M", tr + test); oof = np.zeros_like(Y)
    for f, v in KFold(5, shuffle=True, random_state=0).split(Y): oof[v] = body.fit_predict(f, v, Y[f], one[f])
    P = body.fit_predict(np.arange(n), np.arange(n, n + m), Y, one); cal = np.zeros((m, K))
    for j in range(K):
        y = Y[:, j] > .5; X1 = torch.tensor(np.c_[lg(oof[:, j].astype(float)), np.ones(n)]); t = torch.tensor(y.astype(float)); w = torch.tensor([1.0, 0.0], dtype=torch.float64, requires_grad=True)
        o = torch.optim.LBFGS([w], max_iter=200, line_search_fn="strong_wolfe")
        def cl():
            o.zero_grad(); L = torch.nn.functional.binary_cross_entropy_with_logits(X1 @ w, t) + 1e-4 * ((w[0] - 1) ** 2); L.backward(); return L
        o.step(cl)
        with torch.no_grad(): cal[:, j] = torch.sigmoid(torch.tensor(np.c_[lg(P[:, j].astype(float)), np.ones(m)]) @ w).numpy()
    prior = Y.mean(0); trs = [story(r) for r in tr]; stg = np.array([np.median([s["keys"][k] for s in trs if k in s["keys"]]) for k in ek])
    r = {"train": n, "mean_ap": float(np.mean([AP(T[:, j], P[:, j]) for j in range(K)]))}
    for est, count in (("calsum", lambda g, j: cal[g, j].sum()), ("prevalence", lambda g, j: prior[j] * len(g))):
        Am = np.zeros((m, K))
        for g in G:
            for j in range(K):
                c = min(float(count(g, j)), len(g)); order = g[np.argsort(-cal[g, j], kind="stable")]; k_ = int(np.floor(c + 1e-9)); Am[order[:k_], j] = 1
                if k_ < len(g) and c - k_ > 1e-9: Am[order[k_], j] = c - k_
        rs = []
        for i, s in enumerate(S):
            kk = {a: b for a, b in s["keys"].items() if a not in ek}
            for j, e in enumerate(ek):
                if Am[i, j] > 0: kk[e] = float(stg[j] * Am[i, j])
            rs.append((SN.readings_of(kk), s["w"]))
        out = SN.replay(rs); q = np.abs(out - clean) / told; saved[f"{name}_{est}"] = out
        r[est] = {"count_error": float(np.mean([np.abs(np.array([count(g, j) for j in range(K)]) - T[g].sum(0)).mean() for g in G])), "max_ratio": float(q.max()), "inside": int((q <= 1).sum())}
    res[name] = r; print(name, json.dumps(r), round(time.time() - T0), flush=True)
json.dump({"what": "S05j recency; agreement with Clef, not accuracy; closes no step; tolerance borrowed", "card": "card.txt", "added": len(add), "scored": m, "per_day": [len(g) for g in G], "arms": res, "pass": bool(res["b"]["calsum"]["max_ratio"] <= 1), "seconds": round(time.time() - T0)}, open(OUT / "result.json", "x"), indent=1)
np.savez_compressed(OUT / "outputs.npz", clean=clean, told=told, **saved); print("added", len(add), "scored", m, [len(g) for g in G])

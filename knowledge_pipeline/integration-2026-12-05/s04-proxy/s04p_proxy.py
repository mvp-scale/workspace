"""S04p: copy of lanes/eng/c_key_student.py (training part unchanged) plus proxy scoring. Proxy, not truth.
Run: OUT=<this dir> HF_HUB_OFFLINE=1 CUDA_VISIBLE_DEVICES= WORLD_GPU=0 timeout 2400 /workspace/models/embed-zs/.venv/bin/python -u s04p_proxy.py"""
import os, re, json, time, glob, pathlib, collections, numpy as np
os.environ["CUDA_VISIBLE_DEVICES"] = ""; os.environ["HF_HUB_OFFLINE"] = "1"
import torch
from model2vec import StaticModel
from sklearn.model_selection import KFold
from sklearn.metrics import average_precision_score
OUT = pathlib.Path(os.environ["OUT"]); OUT.mkdir(parents=True, exist_ok=True); T0 = time.time(); torch.manual_seed(0); torch.set_num_threads(4)
B = "/workspace/data/"
lab = [json.loads(l) for l in open(B + "step2/labels.jsonl")]; src = {r["id"]: r for r in map(json.loads, open(B + "newsreader/labels/clef-q4km.jsonl"))}
bud = json.load(open(B + "step1/budget.json")); ranks = [bud["limit_b"]["top10"], bud["limit_c"]["top10"], bud["limit_d"]["top10"], bud["limit_c"]["morris_top10"], bud["limit_d"]["morris_top10"]]
cnt = collections.Counter(k for v in ranks for k in {x[0] for x in v}); prio = sorted(k for k, n in cnt.items() if n >= 2); assert len(prio) == 16 and len(lab) == 880
pos = {k: sum(k in r["keys"] for r in lab) for k in prio}; keys = [k for k in prio if pos[k] >= 15]; main = [k for k in keys if pos[k] >= 20]
Y = np.array([[k in r["keys"] for k in keys] for r in lab], dtype=np.float32)
def votes(r, k): return max(sum(a["votes"]) for n, a in r["attributes"].items() if n.rsplit("|", 1)[0] == k)
V = np.array([[votes(r, k) for k in keys] for r in lab]); W = (np.maximum(V, 3 - V) / 3).astype(np.float32); assert ((V >= 0) & (V <= 3)).all()
snap = glob.glob(B + "hf/hub/models--minishlab--potion-base-32M/snapshots/*")[0]; sm = StaticModel.from_pretrained(snap); tk = sm.tokenizer; tk.no_truncation(); tk.no_padding()
wins = []; start = [0]
for r in lab:
    s = src[r["id"]]; t = re.sub(r"\s+", " ", s["title"] + ". " + s["text"]).strip(); off = tk.encode(t, add_special_tokens=False).offsets
    for a in range(0, max(len(off), 1), 128):
        part = off[a:a + 128]; wins.append(t[part[0][0]:part[-1][1]] if part else t)
    start.append(len(wins))
X = np.asarray(sm.encode(wins, max_length=None), dtype=np.float32); start = np.array(start); nw = np.diff(start); story = np.repeat(np.arange(len(lab)), nw)
print("windows", len(wins), "median per story", float(np.median(nw)), "dim", X.shape[1], round(time.time() - T0), flush=True)
oof = np.zeros_like(Y)
for fold, (tr, te) in enumerate(KFold(5, shuffle=True, random_state=0).split(Y)):
    mtr = np.isin(story, tr); mu = X[mtr].mean(0); sd = X[mtr].std(0) + 1e-6; Z = torch.from_numpy((X - mu) / sd)
    def logits(ids):
        idx = np.concatenate([np.arange(start[i], start[i + 1]) for i in ids]); seg = torch.from_numpy(np.repeat(np.arange(len(ids)), nw[ids]))
        return Z[torch.from_numpy(idx)], seg
    Ztr, seg = logits(tr); segk = seg[:, None].expand(-1, len(keys))
    p = Y[tr].mean(0).clip(1e-4, 1 - 1e-4); lin = torch.nn.Linear(X.shape[1], len(keys))
    with torch.no_grad(): lin.weight.zero_(); lin.bias.copy_(torch.from_numpy(np.log(p / (1 - p))))
    opt = torch.optim.AdamW(lin.parameters(), lr=0.01, weight_decay=0.01); yt = torch.from_numpy(Y[tr]); wt = torch.from_numpy(W[tr])
    def pooled(Zs, sk, n): return torch.full((n, len(keys)), -1e30).scatter_reduce(0, sk, lin(Zs), "amax", include_self=True)
    for ep in range(200):
        opt.zero_grad(); loss = torch.nn.functional.binary_cross_entropy_with_logits(pooled(Ztr, segk, len(tr)), yt, weight=wt); loss.backward(); opt.step()
    with torch.no_grad():
        Zte, s2 = logits(te); oof[te] = torch.sigmoid(pooled(Zte, s2[:, None].expand(-1, len(keys)), len(te))).numpy()
    print("fold", fold, "final train loss", round(float(loss), 4), round(time.time() - T0), flush=True)

# ---- S04p proxy scoring (added): one fit on all 880 with the same recipe, then score outside anchor rows. Anchors are never trained on. ----
import csv, hashlib
oofap = {k: round(float(average_precision_score(Y[:, j], oof[:, j])), 4) for j, k in enumerate(keys)}
orig = []
for f in glob.glob("/workspace/knowledge_pipeline/**/eng_c_keystudent.json", recursive=True):
    o = json.load(open(f)); orig.append({"file": f, "max_abs_ap_diff": max(abs(o["per_key"][k]["average_precision"] - oofap[k]) for k in keys)})
mu = X.mean(0); sd = X.std(0) + 1e-6; Z = torch.from_numpy((X - mu) / sd)
def pool(Zs, sk, n, lin): return torch.full((n, len(keys)), -1e30).scatter_reduce(0, sk, lin(Zs), "amax", include_self=True)
seg = torch.from_numpy(story)[:, None].expand(-1, len(keys)); p = Y.mean(0).clip(1e-4, 1 - 1e-4); lin = torch.nn.Linear(X.shape[1], len(keys))
with torch.no_grad(): lin.weight.zero_(); lin.bias.copy_(torch.from_numpy(np.log(p / (1 - p))))
opt = torch.optim.AdamW(lin.parameters(), lr=0.01, weight_decay=0.01); yt = torch.from_numpy(Y); wt = torch.from_numpy(W)
for ep in range(200):
    opt.zero_grad(); loss = torch.nn.functional.binary_cross_entropy_with_logits(pool(Z, seg, len(lab), lin), yt, weight=wt); loss.backward(); opt.step()
def score(texts):
    w = []; st = [0]
    for t in texts:
        t = re.sub(r"\s+", " ", t).strip(); off = tk.encode(t, add_special_tokens=False).offsets
        for a in range(0, max(len(off), 1), 128):
            part = off[a:a + 128]; w.append(t[part[0][0]:part[-1][1]] if part else t)
        st.append(len(w))
    Xa = np.asarray(sm.encode(w, max_length=None), dtype=np.float32); n = len(texts)
    sg = torch.from_numpy(np.repeat(np.arange(n), np.diff(st)))[:, None].expand(-1, len(keys))
    with torch.no_grad(): return pool(torch.from_numpy((Xa - mu) / sd), sg, n, lin).numpy()
A = "/workspace/data/anchors/"
mn = [json.loads(l) for l in open(A + "mn_ds/train.jsonl")]; Smn = score([(r["title"] or "") + ". " + (r["content"] or "") for r in mn])
sv = [json.loads(l) for s in ("train", "validation", "test") for l in open(A + "sentivent/data/sentivent_unified_document/%s.jsonl" % s)]; assert len(sv) == 288
Ssv = score([r["text"] for r in sv])
ev = collections.Counter((e["event_type"], e["event_subtype"]) for r in sv for e in r["annotations"] if e["kind"] == "event")
def has(r, pairs): return any((e["event_type"], e["event_subtype"]) in pairs for e in r["annotations"] if e["kind"] == "event")
MNL = "MN-DS labels CC BY 4.0 (Zenodo 7394851, attribution required; no licence file on disk; article-text terms unconfirmed); scoring only"
SVL = "SENTiVENT annotations CC BY 4.0 (news text excluded as third-party); scoring only"
spec = [("health_risk|up", "mn", ["diseases and conditions"], "accepted-by-both"), ("health_risk|down", "mn", ["health treatment"], "accepted-by-both"),
        ("social_division|up", "mn", ["discrimination"], "disputed"), ("job_security|up", "sv", [("Employment", "Start")], "accepted-by-both"),
        ("job_security|down", "sv", [("Employment", "End"), ("Facility", "Close")], "disputed"), ("prices|up", "sv", [("Expense", None)], "disputed")]
spec[-1] = ("prices|up", "sv", sorted(k for k in ev if k[0] == "Expense" and "increase" in str(k[1]).lower()), "disputed"); assert spec[-1][2]
out = {}
rng = np.random.default_rng(0)
for k, d, cats, status in spec:
    y = np.array([r["category_level_2"] in cats for r in mn] if d == "mn" else [has(r, set(cats)) for r in sv])
    ec = None if d == "mn" else {"/".join(map(str, c)): ev[c] for c in cats}
    e = {"label": "proxy, not truth", "readers": status, "dataset": "MN-DS train.jsonl" if d == "mn" else "SENTiVENT unified_document, 3 splits", "proxy_labels": cats if d == "mn" else ec,
         "licence": MNL if d == "mn" else SVL, "rows": len(y), "proxy_positives": int(y.sum()), "base_rate": round(float(y.mean()), 4)}
    if k not in keys: e["scored"] = False; e["why"] = "no head: fewer than 15 Clef-majority positives (%d)" % pos[k]
    else:
        s = (Smn if d == "mn" else Ssv)[:, keys.index(k)]; ap = float(average_precision_score(y, s))
        bs = []
        for _ in range(1000):
            i = rng.integers(0, len(y), len(y))
            if y[i].any(): bs.append(average_precision_score(y[i], s[i]))
        e.update(scored=True, average_precision=round(ap, 4), ap_95_bootstrap=[round(float(q), 4) for q in np.percentile(bs, [2.5, 97.5])], ap_over_base=round(ap / float(y.mean()), 2),
                 clef_positives_in_880=pos[k], oof_ap_vs_clef=oofap[k])
    out[k] = e
sc = [e for e in out.values() if e["scored"]]
res = {"what": "PROXY re-score of the first key student on weak open stand-ins; proxy, not truth, not accuracy; Clef not called", "fit": "one fit on all 880 Step 2 labels, same recipe as c_key_student.py (the original saves no full-data model)",
       "trained_keys": keys, "reproduction_vs_original": orig, "proxy_keys_listed": len(out), "scored": len(sc), "scored_under_2x_base": sum(e["ap_over_base"] < 2 for e in sc), "per_key": out, "seconds": round(time.time() - T0)}
json.dump(res, open(OUT / "proxy_scores.json", "x"), indent=1)
with open(OUT / "proxy_scores_rows.jsonl", "x") as f:
    for d, rows, S in (("mn_ds", mn, Smn), ("sentivent", sv, Ssv)):
        for i, r in enumerate(rows): f.write(json.dumps({"set": d, "id": r["id"], "p_logit": {k: round(float(S[i, keys.index(k)]), 4) for k, *_ in spec if k in keys}}) + "\n")
print(json.dumps(res, indent=1)); print("DONE")

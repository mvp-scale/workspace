"""Lane ENG proposal c (predictions R-0231, R-0232, concern C-0011; method row 8). First key-level student on Step 2 labels. Agreement with Clef majority-of-3 labels, NOT accuracy.
Body: potion-base-32M static embeddings; story = title + ". " + text of clef-q4km.jsonl, windows of at most 128 tokens; one linear head per key; story logit = maximum over window logits;
binary cross-entropy on MV key labels, weight = max(n, 3-n)/3 where n = highest yes-vote count over the key's attributes. Keys: the 16 priority keys with >= 15 MV positives.
5-fold by story (seed 0). Features standardised on the training folds. AdamW lr 0.01, weight decay 0.01, 200 full-batch epochs, bias started at the training log odds. No threshold tuning, no tuning after results.
Run (from projects/world-state): OUT=runs/pulse/eng-c-keystudent HF_HUB_OFFLINE=1 CUDA_VISIBLE_DEVICES= WORLD_GPU=0 /workspace/models/embed-zs/.venv/bin/python -u <this file>"""
import os, re, json, time, glob, pathlib, collections, numpy as np
os.environ["CUDA_VISIBLE_DEVICES"] = ""; os.environ["HF_HUB_OFFLINE"] = "1"
import torch
from model2vec import StaticModel
from sklearn.model_selection import KFold
from sklearn.metrics import average_precision_score
OUT = pathlib.Path(os.environ["OUT"]); OUT.mkdir(parents=True, exist_ok=False); T0 = time.time(); torch.manual_seed(0); torch.set_num_threads(4)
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
per = {k: {"mv_positives": pos[k], "base_rate": round(pos[k] / 880, 4), "average_precision": round(float(average_precision_score(Y[:, j], oof[:, j])), 4), "in_macro_of_7": k in main} for j, k in enumerate(keys)}
res = {"what": "out-of-fold agreement with Clef majority-of-3 key labels, not accuracy", "stories": 880, "windows": len(wins), "keys_trained": len(keys), "macro_keys": len(main),
       "macro_ap": round(float(np.mean([per[k]["average_precision"] for k in main])), 4), "macro_base_rate": round(float(np.mean([pos[k] / 880 for k in main])), 4), "per_key": per, "seconds": round(time.time() - T0)}
json.dump(res, open(OUT / "eng_c_keystudent.json", "x"), indent=1)
with open(OUT / "eng_c_oof_scores.jsonl", "x") as f:
    for i, r in enumerate(lab): f.write(json.dumps({"id": r["id"], "student_p": {k: round(float(oof[i, j]), 6) for j, k in enumerate(keys)}}) + "\n")
print(json.dumps(res, indent=1)); print("DONE", res["seconds"])

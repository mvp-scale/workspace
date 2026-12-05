"""Own copy of the key student from integration-2026-12-03/lanes/eng/c_key_student.py (same windows, standardisation, max over windows, optimiser, epochs),
made reusable. AGREEMENT WITH CLEF labels, not accuracy; closes no method step (step 3 open). Reads only; CPU only."""
import os, re, json, glob, collections, numpy as np
os.environ["CUDA_VISIBLE_DEVICES"] = ""; os.environ["HF_HUB_OFFLINE"] = "1"
import torch
from model2vec import StaticModel
torch.set_num_threads(4)
B = "/workspace/data/"; ATTR_MIN = 0.65
EPOCHS = int(os.environ.get("EPOCHS", "200"))
def norm(t): return re.sub(r"\s+", " ", t).strip()
def load():
    lab = [json.loads(l) for l in open(B + "step2/labels.jsonl")]
    reads = [json.loads(l) for l in open(B + "newsreader/labels/clef-q4km.jsonl")]; src = {r["id"]: r for r in reads}
    bud = json.load(open(B + "step1/budget.json")); ranks = [bud["limit_b"]["top10"], bud["limit_c"]["top10"], bud["limit_d"]["top10"], bud["limit_c"]["morris_top10"], bud["limit_d"]["morris_top10"]]
    cnt = collections.Counter(k for v in ranks for k in {x[0] for x in v}); prio = sorted(k for k, n in cnt.items() if n >= 2); assert len(prio) == 16 and len(lab) == 880
    pos = {k: sum(k in r["keys"] for r in lab) for k in prio}; keys = [k for k in prio if pos[k] >= 15]; main = [k for k in keys if pos[k] >= 20]
    Y = np.array([[k in r["keys"] for k in keys] for r in lab], dtype=np.float32)
    V = np.array([[max(sum(a["votes"]) for n, a in r["attributes"].items() if n.rsplit("|", 1)[0] == k) for k in keys] for r in lab]); assert ((V >= 0) & (V <= 3)).all()
    W = (np.maximum(V, 3 - V) / 3).astype(np.float32)
    return lab, src, reads, keys, main, pos, Y, W
def single_rule(P, keys):
    """The engine's single rule (sensitivity.presence with wording=None): key present if any attribute has mean of wordings 0 and 1 >= 0.65."""
    names = collections.defaultdict(list)
    for n in P:
        if n.startswith("a|"):
            _, d, dirn, i, w = n.split("|"); names[f"{d}|{dirn}"].append(i)
    return np.array([any((P[f"a|{k}|{i}|0"] + P[f"a|{k}|{i}|1"]) / 2 >= ATTR_MIN for i in set(names[k])) for k in keys], dtype=np.float32)
class Body:
    def __init__(self, name, records):
        snap = glob.glob(B + f"hf/hub/models--minishlab--{name}/snapshots/*"); assert len(snap) == 1
        self.snapshot = snap[0]; sm = StaticModel.from_pretrained(snap[0]); tk = sm.tokenizer; tk.no_truncation(); tk.no_padding()
        wins = []; start = [0]
        for s in records:
            t = norm(s["title"] + ". " + s["text"]); off = tk.encode(t, add_special_tokens=False).offsets
            for a in range(0, max(len(off), 1), 128):
                part = off[a:a + 128]; wins.append(t[part[0][0]:part[-1][1]] if part else t)
            start.append(len(wins))
        self.X = np.asarray(sm.encode(wins, max_length=None), dtype=np.float32); self.start = np.array(start); self.nw = np.diff(self.start)
    def rows(self, ids): return np.concatenate([np.arange(self.start[i], self.start[i + 1]) for i in ids])
    def fit_predict(self, tr, te, Ytr, Wtr):
        """tr, te: record indices; Ytr, Wtr: one row per entry of tr. Returns probabilities for te."""
        torch.manual_seed(0); K = Ytr.shape[1]
        Xtr = self.X[self.rows(tr)]; mu = Xtr.mean(0); sd = Xtr.std(0) + 1e-6
        def pack(ids, X): seg = torch.from_numpy(np.repeat(np.arange(len(ids)), self.nw[ids])); return torch.from_numpy((X - mu) / sd), seg[:, None].expand(-1, K)
        Ztr, seg = pack(tr, Xtr)
        p = Ytr.mean(0).clip(1e-4, 1 - 1e-4); lin = torch.nn.Linear(self.X.shape[1], K)
        with torch.no_grad(): lin.weight.zero_(); lin.bias.copy_(torch.from_numpy(np.log(p / (1 - p))))
        opt = torch.optim.AdamW(lin.parameters(), lr=0.01, weight_decay=0.01); yt = torch.from_numpy(Ytr); wt = torch.from_numpy(Wtr)
        def pooled(Z, sk, n): return torch.full((n, K), -1e30).scatter_reduce(0, sk, lin(Z), "amax", include_self=True)
        for _ in range(EPOCHS):
            opt.zero_grad(); loss = torch.nn.functional.binary_cross_entropy_with_logits(pooled(Ztr, seg, len(tr)), yt, weight=wt); loss.backward(); opt.step()
        with torch.no_grad():
            Zte, s2 = pack(te, self.X[self.rows(te)]); return torch.sigmoid(pooled(Zte, s2, len(te))).numpy()
def boot_counts(n, B_, seed=1):
    rng = np.random.default_rng(seed); return np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(B_)]).astype(np.float64)
def wap(y, p, C):
    """Average precision (sklearn definition, tied scores grouped) under story weights C (rows = resamples)."""
    o = np.argsort(-p, kind="stable"); ps = p[o]; ys = y[o].astype(np.float64); Co = C[:, o]
    end = np.r_[np.where(np.diff(ps) != 0)[0], len(ps) - 1]
    tp = np.cumsum(Co * ys, axis=1)[:, end]; n = np.cumsum(Co, axis=1)[:, end]
    prec = tp / np.maximum(n, 1e-12); d = np.diff(np.concatenate([np.zeros((len(C), 1)), tp], axis=1), axis=1)
    P = tp[:, -1]; return np.where(P > 0, (prec * d).sum(1) / np.maximum(P, 1e-12), np.nan)

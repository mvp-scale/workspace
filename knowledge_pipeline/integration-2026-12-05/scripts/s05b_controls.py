"""S05b-ctl: S05b plus controls (training prevalence as count; random story choice). S05b: copy of S05off with calibrated-sum, PACC and SLD/EMQ daily counts added (method row 5 names PACC and SLD/EMQ). Calibration: Platt on nested inner scores; no fold-f label. Original header: S05off (method step 5, OFFLINE; queue item S05off): ACC count correction of the first key student (F-0139) pushed through the Step 1 tolerance (d) harness (D-0004).
No engine change. AGREEMENT WITH CLEF, not accuracy; closes no method step.
Fixed before the run:
- Covered: the 8 keys of the student. All other 70 of 78 keys keep Clef's reading in every student variant.
- Thresholds (max TPR-FPR per key) and TPR/FPR come from NESTED scores: for scored fold f, each other fold g is scored by a student trained without f and g. No fold-f label enters them.
- Reference for thresholds and TPR/FPR (primary): the engine presence rule (the replay's clean reference). Secondary: Step 2 majority-of-3 labels.
- ACC per publication day (UTC): obs = share of the day's stories over their fold threshold; TPR/FPR = mean over the day's stories of their fold's values;
  p = clip((obs-FPR)/(TPR-FPR), 0, 1) (TPR-FPR <= 0.05: p = obs); count c = p*N goes to the day's top c stories by (score - fold threshold), the last one at fractional strength.
- Strength of a student yes: median positive engine strength of that key on the other folds.
- Pass: max over 180 outputs of |out - clean| / tolerance (d) <= 1.
Run (from knowledge_pipeline/projects/world-state): CUDA_VISIBLE_DEVICES= WORLD_GPU=0 WE_RULES=rules_v2 HF_HUB_OFFLINE=1 /workspace/models/embed-zs/.venv/bin/python -u ../../integration-2026-12-05/scripts/s05off_acc_replay.py"""
import os, sys, re, json, time, glob, pathlib, sqlite3, collections
os.environ.update(CUDA_VISIBLE_DEVICES="", WORLD_GPU="0", WE_RULES="rules_v2", HF_HUB_OFFLINE="1")
import numpy as np, torch
from model2vec import StaticModel
from sklearn.model_selection import KFold
B = "/workspace/data/"; KP = "/workspace/knowledge_pipeline/projects/world-state/runs/pulse/"
OUT = pathlib.Path(KP + "q-s05b-ctl"); OUT.mkdir(parents=True, exist_ok=True); assert not (OUT / "acc_replay.json").exists()
T0 = time.time(); torch.manual_seed(0); torch.set_num_threads(4)
sys.path.insert(0, "/workspace/probes/world-engine"); sys.dont_write_bytecode = True; import sensitivity as SN
LAB = B + "newsreader/labels/clef-q4km.jsonl"
W3 = {r["id"]: r["P3"] for r in map(json.loads, open(LAB.replace(".jsonl", "-w3.jsonl")))}
all_rows = [json.loads(l) for l in open(LAB)]; keep = [i for i, r in enumerate(all_rows) if r["id"] in W3]; assert len(keep) == 880
sa = SN.load_stories(); stories = [sa[i] for i in keep]; rows = [all_rows[i] for i in keep]; ids = [r["id"] for r in rows]; N = 880
SN.G["stories"] = stories; SN.build()
z = np.load(B + "step1/self3.npz"); band = np.load(B + "step1/noise.npz")["band"]
pairs = [np.abs(z[f"w{i}"] - z[f"w{j}"]) for i, j in ((0, 1), (0, 2), (1, 2))]; told = np.maximum(np.median(pairs, axis=0), band)   # sensitivity_report.py:150-152
clean = SN.replay(SN.clean_readings(stories)); clean_dev = float(np.abs(clean - z["clean"]).max()); assert clean_dev < 1e-8
# ---- student, as in lanes/eng/c_key_student.py
lab = [json.loads(l) for l in open(B + "step2/labels.jsonl")]; lid = [r["id"] for r in lab]; assert set(lid) == set(ids)
sc = [json.loads(l) for l in open(KP + "eng-c-keystudent/eng_c_oof_scores.jsonl")]; assert [r["id"] for r in sc] == lid
keys = sorted(sc[0]["student_p"]); K = len(keys); ek = [tuple(k.split("|")) for k in keys]
Y = np.array([[k in r["keys"] for k in keys] for r in lab], dtype=np.float32)
V = np.array([[max(sum(a["votes"]) for n, a in r["attributes"].items() if n.rsplit("|", 1)[0] == k) for k in keys] for r in lab]); Wt = (np.maximum(V, 3 - V) / 3).astype(np.float32)
src = {r["id"]: r for r in rows}
snap = glob.glob(B + "hf/hub/models--minishlab--potion-base-32M/snapshots/*")[0]; sm = StaticModel.from_pretrained(snap); tk = sm.tokenizer; tk.no_truncation(); tk.no_padding()
wins = []; start = [0]
for r in lab:
    s = src[r["id"]]; t = re.sub(r"\s+", " ", s["title"] + ". " + s["text"]).strip(); off = tk.encode(t, add_special_tokens=False).offsets
    for a in range(0, max(len(off), 1), 128):
        part = off[a:a + 128]; wins.append(t[part[0][0]:part[-1][1]] if part else t)
    start.append(len(wins))
X = np.asarray(sm.encode(wins, max_length=None), dtype=np.float32); start = np.array(start); nw = np.diff(start); story = np.repeat(np.arange(N), nw)
def train(tr, te):
    mtr = np.isin(story, tr); mu = X[mtr].mean(0); sd = X[mtr].std(0) + 1e-6; Z = torch.from_numpy((X - mu) / sd)
    def part(i):
        idx = np.concatenate([np.arange(start[a], start[a + 1]) for a in i]); return Z[torch.from_numpy(idx)], torch.from_numpy(np.repeat(np.arange(len(i)), nw[i]))[:, None].expand(-1, K)
    Ztr, sk = part(tr); p = Y[tr].mean(0).clip(1e-4, 1 - 1e-4); lin = torch.nn.Linear(X.shape[1], K)
    with torch.no_grad(): lin.weight.zero_(); lin.bias.copy_(torch.from_numpy(np.log(p / (1 - p))))
    opt = torch.optim.AdamW(lin.parameters(), lr=0.01, weight_decay=0.01); yt = torch.from_numpy(Y[tr]); wt = torch.from_numpy(Wt[tr])
    pooled = lambda Zs, s, n: torch.full((n, K), -1e30).scatter_reduce(0, s, lin(Zs), "amax", include_self=True)
    for ep in range(200):
        opt.zero_grad(); torch.nn.functional.binary_cross_entropy_with_logits(pooled(Ztr, sk, len(tr)), yt, weight=wt).backward(); opt.step()
    with torch.no_grad(): Zt, s2 = part(te); return torch.sigmoid(pooled(Zt, s2, len(te))).numpy()
folds = [te for _, te in KFold(5, shuffle=True, random_state=0).split(Y)]; fold = np.zeros(N, int)
for f, te in enumerate(folds): fold[te] = f
outer = np.zeros((N, K))
for f, te in enumerate(folds): outer[te] = train(np.where(fold != f)[0], te)
saved = np.array([[r["student_p"][k] for k in keys] for r in sc]); repro = float(np.abs(outer - saved).max()); print("outer reproduces saved scores, max abs diff", repro, round(time.time() - T0), flush=True)
inner = np.full((5, N, K), np.nan)
for f in range(5):
    for g in range(f + 1, 5):
        te = np.concatenate([folds[f], folds[g]]); p = train(np.where((fold != f) & (fold != g))[0], te); n = len(folds[f])
        inner[g, folds[f]] = p[:n]; inner[f, folds[g]] = p[n:]
    print("inner", f, round(time.time() - T0), flush=True)
# ---- align to harness order
o = np.array([lid.index(i) for i in ids]); P = saved[o]; inner = inner[:, o]; fold = fold[o]
Yeng = np.array([[k in s["keys"] for k in ek] for s in stories]); Ymv = Y[o].astype(bool)
db = sqlite3.connect(f"file:{B}newsreader/queue.sqlite?mode=ro", uri=True)
day = np.array([db.execute("select published from items where id=?", (i,)).fetchone()[0][:10] for i in ids]); days = sorted(set(day))
def fit(Yr):
    th = np.zeros((5, K)); tpr = th.copy(); fpr = th.copy(); stg = th.copy()
    for f in range(5):
        tr = fold != f
        for j in range(K):
            p, y = inner[f, tr, j], Yr[tr, j]; assert np.isfinite(p).all()
            c = np.unique(p); pos = np.sort(p[y]); neg = np.sort(p[~y])
            a = 1 - np.searchsorted(pos, c, "left") / len(pos); b = 1 - np.searchsorted(neg, c, "left") / len(neg); i = int(np.argmax(a - b))
            th[f, j], tpr[f, j], fpr[f, j] = c[i], a[i], b[i]
            v = [stories[s]["keys"][ek[j]] for s in np.where(tr)[0] if ek[j] in stories[s]["keys"]]; stg[f, j] = np.median(v)
    return th, tpr, fpr, stg
def assign(count_of, margin, groups):
    """share[story,key] in [0,1]: each group's count goes to its top-margin stories, last one fractional."""
    A = np.zeros((N, K))
    for g in groups:
        for j in range(K):
            c = count_of(g, j); order = g[np.argsort(-margin[g, j], kind="stable")]; n = int(np.floor(c + 1e-9)); A[order[:n], j] = 1
            if n < len(g) and c - n > 1e-9: A[order[n], j] = c - n
    return A
def readings(A, stg):
    out = []
    for i, s in enumerate(stories):
        k = {kk: v for kk, v in s["keys"].items() if kk not in ek}
        for j, kk in enumerate(ek):
            if A[i, j] > 0: k[kk] = float(stg[fold[i], j] * A[i, j])
        out.append((SN.readings_of(k), s["w"]))
    return out
results = {}; outs = {}; counts = {}
def score(name, rs):
    out = SN.replay(rs); outs[name] = out; r = np.abs(out - clean) / told; w = np.unravel_index(np.argmax(r), r.shape)
    results[name] = {"max_ratio": round(float(r.max()), 4), "median_ratio": round(float(np.median(r)), 4), "outputs_inside": int((r <= 1).sum()), "of": int(r.size), "pass": bool(r.max() <= 1), "worst_output_group_decision": [int(w[0]), int(w[1])]}
    print(name, results[name], round(time.time() - T0), flush=True)
bydate = [np.where(day == d)[0] for d in days]; allg = [np.arange(N)]; rates_out = {}
for ref, Yr in (("engine_rule", Yeng), ("mv3", Ymv)):
    th, tpr, fpr, stg = fit(Yr); H = P > th[fold]; margin = P - th[fold]
    def acc(g, j):
        obs = H[g, j].mean(); t = tpr[fold[g], j].mean(); f = fpr[fold[g], j].mean()
        return len(g) * (float(np.clip((obs - f) / (t - f), 0, 1)) if t - f > 0.05 else obs)
    cal = np.zeros((N, K)); prior = np.zeros((5, K)); mp = np.zeros((5, K)); mn = np.zeros((5, K))
    for f in range(5):
        tr = fold != f
        for j in range(K):
            p, y = inner[f, tr, j], Yr[tr, j]; mp[f, j] = p[y].mean(); mn[f, j] = p[~y].mean(); prior[f, j] = y.mean()
            lg = lambda q: np.log(np.clip(q, 1e-6, 1 - 1e-6) / (1 - np.clip(q, 1e-6, 1 - 1e-6)))
            X1 = torch.tensor(np.c_[lg(p), np.ones(len(p))]); t = torch.tensor(y.astype(float)); w = torch.zeros(2, dtype=torch.float64, requires_grad=True)
            with torch.no_grad(): w[0] = 1.0
            o = torch.optim.LBFGS([w], max_iter=200, line_search_fn="strong_wolfe")
            def cl():
                o.zero_grad(); L = torch.nn.functional.binary_cross_entropy_with_logits(X1 @ w, t) + 1e-4 * ((w[0] - 1) ** 2); L.backward(); return L
            o.step(cl); te = fold == f
            with torch.no_grad(): cal[te, j] = torch.sigmoid(torch.tensor(np.c_[lg(P[te, j]), np.ones(te.sum())]) @ w).numpy()
    def csum(g, j): return float(cal[g, j].sum())
    def pacc(g, j):
        a = mp[fold[g], j].mean(); b = mn[fold[g], j].mean()
        return len(g) * float(np.clip((P[g, j].mean() - b) / (a - b), 0, 1)) if a - b > 0.05 else csum(g, j)
    def sld(g, j):
        p0 = float(np.clip(prior[fold[g], j].mean(), 1e-6, 1 - 1e-6)); q = p0; c = cal[g, j]
        for _ in range(1000):
            u = c * q / p0; v = u / (u + (1 - c) * (1 - q) / (1 - p0)); n = float(v.mean())
            if abs(n - q) < 1e-9: break
            q = n
        return len(g) * q
    A_new = {n + "_" + s_: assign(fn, margin, grp) for n, fn in (("calsum", csum), ("pacc", pacc), ("sld", sld)) for s_, grp in (("daily", bydate), ("pooled", allg))}
    def prc(g, j): return len(g) * float(prior[fold[g], j].mean())
    A_new["prior_daily_student_rank"] = assign(prc, margin, bydate)
    for seed in range(5):
        rm = np.random.default_rng(seed).random((N, K))
        A_new["calsum_daily_random_rank%d" % seed] = assign(csum, rm, bydate); A_new["prior_daily_random_rank%d" % seed] = assign(prc, rm, bydate)
        A_new["oracle_daily_random_rank%d" % seed] = assign(lambda g, j: float(Yr[g, j].sum()), rm, bydate)
    print("calsum vs reference total counts", ref, [round(float(cal[:, j].sum()), 1) for j in range(K)], [int(Yr[:, j].sum()) for j in range(K)], "daily abs count err calsum", round(float(np.mean([np.abs(cal[g].sum(0) - Yr[g].sum(0)).mean() for g in bydate if len(g) >= 40])), 2), "prior", round(float(np.mean([np.abs(prior[fold[g]].sum(0) - Yr[g].sum(0)).mean() for g in bydate if len(g) >= 40])), 2))
    A = {"uncorrected": H.astype(float), "acc_daily": assign(acc, margin, bydate), "acc_pooled": assign(acc, margin, allg), "oracle_daily_count": assign(lambda g, j: float(Yr[g, j].sum()), margin, bydate)}
    A.update(A_new)
    for n, a in A.items():
        score(f"{ref}:{n}", readings(a, stg)); counts[f"{ref}:{n}"] = {k: round(float(a[:, j].sum()), 1) for j, k in enumerate(keys)}
    big = [g for g in bydate if len(g) >= 40]
    rates_out[ref] = {"days_with_40plus": len(big), "mean_abs_daily_rate_error_vs_reference": {n: round(float(np.mean([np.abs(a[g].mean(0) - Yr[g].mean(0)) for g in big])), 4) for n, a in A.items()},
        "per_key": {k: {"reference_count": int(Yr[:, j].sum()), "heldout_tpr": round(float(H[Yr[:, j], j].mean()), 4), "heldout_fpr": round(float(H[~Yr[:, j], j].mean()), 4),
                        "train_tpr_mean": round(float(tpr[:, j].mean()), 4), "train_fpr_mean": round(float(fpr[:, j].mean()), 4), "threshold_range": [round(float(th[:, j].min()), 4), round(float(th[:, j].max()), 4)]} for j, k in enumerate(keys)}}
    if ref == "engine_rule": ref_med = stg
# controls
score("control:delete_covered_keys", readings(np.zeros((N, K)), ref_med))
score("control:clef_exact_presence_median_strength", readings(Yeng.astype(float), ref_med))
wp = {w: [SN.presence({**r["P"], **W3[r["id"]]}, w) for r in rows] for w in (0, 1, 2)}
for w in (0, 1, 2):
    score(f"wording{w}:all_78_keys", [(SN.readings_of(wp[w][i]), s["w"]) for i, s in enumerate(stories)])
    mix = []
    for i, s in enumerate(stories):
        k = {kk: v for kk, v in s["keys"].items() if kk not in ek}; k.update({kk: wp[w][i][kk] for kk in ek if kk in wp[w][i]}); mix.append((SN.readings_of(k), s["w"]))
    score(f"wording{w}:covered_8_only", mix)
wpair = {lbl: {f"{i}v{j}": round(float((np.abs(outs[f"wording{i}:{lbl}"] - outs[f"wording{j}:{lbl}"]) / told).max()), 4) for i, j in ((0, 1), (0, 2), (1, 2))} for lbl in ("all_78_keys", "covered_8_only")}
d0 = np.abs(outs["control:delete_covered_keys"] - clean)
triv = {"outputs_total": 180, "inside_even_if_covered_keys_are_deleted": int((d0 / told <= 1).sum()), "unchanged_when_covered_keys_deleted_abs_lt_1e-9": int((d0 < 1e-9).sum())}
for n in ("engine_rule:uncorrected", "engine_rule:acc_daily", "engine_rule:acc_pooled"):
    r = np.abs(outs[n] - clean) / told; t = d0 / told <= 1; results[n]["inside_among_nontrivial"] = [int((r[~t] <= 1).sum()), int((~t).sum())]; results[n]["trivial_outputs_pushed_outside"] = int((r[t] > 1).sum())
res = {"what": "S05b offline replay (S05off plus calibrated sum, PACC, SLD); agreement with Clef, not accuracy; closes no method step", "stories": N, "covered_keys": keys, "keys_left_on_clef": 78 - K,
       "priority_keys": "student covers 8 of 16; the other 8 and all other keys keep Clef's reading", "tolerance": "D-0004 (d)", "clean_vs_saved_max_abs": clean_dev, "outer_scores_reproduce_max_abs": repro,
       "days": len(days), "stories_per_day_top": collections.Counter(day.tolist()).most_common(6), "primary": "engine_rule:sld_daily", "results": results, "wording_pairs_max_ratio": wpair,
       "trivial": triv, "rates": rates_out, "assigned_counts": counts, "seconds": round(time.time() - T0)}
json.dump(res, open(OUT / "acc_replay.json", "x"), indent=1); np.savez(OUT / "acc_replay_outputs.npz", clean=clean, told=told, **{k.replace(":", "__"): v for k, v in outs.items()})
print(json.dumps({k: res[k] for k in ("outer_scores_reproduce_max_abs", "wording_pairs_max_ratio", "trivial", "days", "seconds")})); print(json.dumps(rates_out, indent=1))

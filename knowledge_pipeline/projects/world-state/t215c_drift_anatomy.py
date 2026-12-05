"""T215 (next_steps 21, START HERE in GO.md): re-score the per-key router against the RECORDED tolerance (d), the yardstick of D-0004 and F-0020, not the bare noise band used by t211 to t214. Same harness as Step 1 (probes/world-engine/sensitivity.py) and the same arrays: the 880 Clef-read stories (those with a third wording in clef-q4km-w3.jsonl, in file order), data/step1/self3.npz (clean, wordings 0 to 2) and data/step1/noise.npz (band). Tolerance (d) per output = max(median over the three wording pairs of |w_i - w_j|, band) (sensitivity_report.py:150-154); the router passes when the largest ratio |router replay - clean replay| / tolerance over the 180 outputs is at most 1 (engine noise off, one deterministic replay). Router: per-key heads trained on the 8,545 state-text stories of data/clef-labels (t209, no overlap with these 880) read the story's title plus teaser; where a head is sure at its line the CPU answer replaces Clef's reading, otherwise Clef's own full-text reading is kept. Settings: quota 0.0010 with miss quota 0.05 (as t211), 0.0001 with 0.002 (strictest in t212), and no-only 0.0010 with 0.002. Also reports Clef's own wordings 0, 1, 2 against the clean replay under (d) as context. Known mismatch: the reference reading used the article text, the router reads title plus teaser. Prediction in card T148-Q.
Run (from projects/world-state): R=0 OUT=runs/pulse/t215 /workspace/kev/.venv/bin/python -u t215_router_tolerance_d.py"""
import os, sys, json, time, pathlib, sqlite3, numpy as np
os.environ.setdefault("WORLD_GPU", "0"); os.environ.setdefault("WE_RULES", "rules_v2")
OUT = pathlib.Path(os.environ.get("OUT", "runs/pulse/t215")); OUT.mkdir(parents=True, exist_ok=True); T0 = time.time(); N = int(os.environ.get("N", 0))
sys.path.insert(0, "/workspace/probes/world-engine"); sys.path.insert(0, "."); import sensitivity as SN
LAB = "/workspace/data/newsreader/labels/clef-q4km.jsonl"; w3ids = {json.loads(l)["id"] for l in open(LAB.replace(".jsonl", "-w3.jsonl"))}
all_rows = [json.loads(l) for l in open(LAB)]; keep = [i for i, r in enumerate(all_rows) if r["id"] in w3ids]; assert len(keep) == 880, len(keep)
stories_all = SN.load_stories(); stories = [stories_all[i] for i in keep]; rows = [all_rows[i] for i in keep]; assert [s["id"] for s in stories] == [r["id"] for r in rows]
SN.G["stories"] = stories; SN.G["med"] = SN.medians(stories); SN.build()
clean = SN.replay(SN.clean_readings(stories)); z = np.load("/workspace/data/step1/self3.npz"); band = np.load("/workspace/data/step1/noise.npz")["band"]
res = {"stories": len(stories), "clean_replay_max_abs_diff_vs_saved_self3": float(np.abs(clean - z["clean"]).max())}; print("clean check", res["clean_replay_max_abs_diff_vs_saved_self3"], round(time.time() - T0), flush=True)
ws = [z["w0"], z["w1"], z["w2"]]; pairs = [np.abs(ws[i] - ws[j]) for i, j in ((0, 1), (0, 2), (1, 2))]; told = np.maximum(np.median(pairs, axis=0), band)
res["tolerance_d_points_quantiles_5_50_95"] = [round(float(np.percentile(told, q)), 4) for q in (5, 50, 95)]; res["band_median_points"] = round(float(np.median(band)), 4)
ratio_d = lambda o: np.abs(o - clean) / told
res["clef_wordings_vs_clean_under_d"] = {f"w{k}": {"ratio_max": round(float(ratio_d(ws[k]).max()), 3), "share_outputs_within": round(float((ratio_d(ws[k]) <= 1).mean()), 3)} for k in range(3)}
# heads from the 8,545 state-text stories
rows8 = []; seen = set()
for f in ("test", "r3", "r5", "c1", "r1_local", "r1b"):
    for l in open("/workspace/data/clef-labels/" + f + ".jsonl"):
        try: r = json.loads(l)
        except Exception: continue
        if "P" in r and len(r["P"]) == 328 and r["id"] not in seen: seen.add(r["id"]); rows8.append(r)
assert not (seen & {r["id"] for r in rows}), "overlap with the 880"
keys = list(rows8[0]["P"]); Pm = np.array([[r["P"][k] for k in keys] for r in rows8], dtype=np.float32); Y = (Pm >= 0.5).astype(int); grp = np.array([r["id"] for r in rows8])
X8 = np.load("runs/pulse/t209/t209_embeddings.npy"); assert len(X8) == len(rows8)
db = sqlite3.connect("file:/workspace/data/newsreader/queue.sqlite?mode=ro", uri=True); texts = []
for r in rows:
    q = db.execute("select title, teaser from items where id=?", (r["id"],)).fetchone(); texts.append(((q[0] or "") + ". " + (q[1] or "")).strip())
from expert1_runtime import ExpertS
e = ExpertS("runs/expert1/expert1_v6b_student.pkl"); X880 = np.array([e.student(t) for t in texts], dtype=np.float32); print("embedded 880", round(time.time() - T0), flush=True)
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
mu = X8.mean(0); pca = PCA(256, random_state=0).fit(X8 - mu); Z8 = pca.transform(X8 - mu).astype(np.float32); sd = Z8.std(0) + 1e-6; Z8 /= sd; Z880 = (pca.transform(X880 - mu) / sd).astype(np.float32)
use = [j for j in range(len(keys)) if Y[:, j].sum() >= 10]; use = use[:N] if N else use; OOF = {}; H = {}
for jn, j in enumerate(use):
    y = Y[:, j]; oof = np.zeros(len(y))
    for a, b in GroupKFold(5).split(Z8, y, grp): oof[b] = LogisticRegression(C=0.3, max_iter=300).fit(Z8[a], y[a]).predict_proba(Z8[b])[:, 1]
    OOF[j] = oof; H[j] = LogisticRegression(C=0.3, max_iter=300).fit(Z8, y).predict_proba(Z880)[:, 1]
    if jn % 60 == 0: print("heads", jn, len(use), round(time.time() - T0), flush=True)
def fitline(s, yy, fp, fn):
    neg = np.sort(s[yy == 0])[::-1]; hi = neg[int(np.floor(fp * len(neg)))]; pos = np.sort(s[yy == 1]); lo = pos[int(np.floor(fn * len(pos)))]; return lo, hi
medpos = np.array([float(np.median(Pm[Y[:, j] == 1, j])) if Y[:, j].sum() else 0.9 for j in range(len(keys))], dtype=np.float32); akeys = [j for j, k in enumerate(keys) if k.startswith("a|")]
# t215c: drift anatomy of the failing setting (both, fq .001, mq .05). Per-output ratio to tolerance (d), then one dial at a time handed back to Clef. Descriptive; sets no bar.
yes_ = np.zeros((len(rows), len(keys)), bool); no_ = np.zeros((len(rows), len(keys)), bool)
for j in use:
    lo, hi = fitline(OOF[j], Y[:, j], 0.0010, 0.05); no_[:, j] = H[j] < lo; yes_[:, j] = H[j] > hi
router, ref = [], []
for i, r in enumerate(rows):
    P = dict(r["P"]); ref.append(SN.readings_of(SN.presence(r["P"])))
    for j in akeys:
        if yes_[i, j]: P[keys[j]] = float(medpos[j])
        elif no_[i, j]: P[keys[j]] = 0.0
    router.append(SN.readings_of(SN.presence(P)))
W = [s["w"] for s in stories]
o = SN.replay(list(zip(router, W))); d = ratio_d(o)
out = {"setting": "both fq .001 mq .05", "max_ratio": round(float(d.max()), 3), "ratio_by_output_9x20": np.round(d, 3).tolist(), "dials": []}
print("router max", out["max_ratio"], round(time.time() - T0), flush=True)
dials = sorted({x[0] for rs in router + ref for x in rs}); diff = {k: sum(([x for x in a if x[0] == k] != [x for x in b if x[0] == k]) for a, b in zip(router, ref)) for k in dials}
for n, k in enumerate(sorted(dials, key=lambda k: -diff[k])):
    if diff[k] == 0: continue
    if time.time() - T0 > 2900: out["stopped_at_time_guard_after"] = n; break
    mix = [[x for x in a if x[0] != k] + [x for x in b if x[0] == k] for a, b in zip(router, ref)]
    dk = ratio_d(SN.replay(list(zip(mix, W))))
    out["dials"].append({"dial": k, "stories_differing": diff[k], "max_ratio_if_handed_back": round(float(dk.max()), 3), "outputs_over_1_if_handed_back": int((dk > 1).sum())})
    json.dump(out, open(OUT / "t215c_drift_anatomy.json", "w")); print(n, k, diff[k], out["dials"][-1]["max_ratio_if_handed_back"], round(time.time() - T0), flush=True)
out["outputs_over_1"] = int((d > 1).sum()); out["seconds"] = round(time.time() - T0); json.dump(out, open(OUT / "t215c_drift_anatomy.json", "w")); print("DONE", out["seconds"])

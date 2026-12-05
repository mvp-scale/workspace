"""S07c: nearest-neighbour candidates around known Clef-majority positives for the 8 priority keys with < 15 positives. No labels, no story text written.
Rule fixed before running: story vector = L2-normalised mean of potion-base-32M window vectors (128 tokens, title + ". " + body); pool = lang en, depth full, non-empty body,
excluding the 880 (by id, queue story cluster, normalised title), one row per story cluster; per known positive take the 50 most cosine-similar pool stories; union per key; no similarity floor."""
import os, re, json, glob, sqlite3, collections, pathlib, numpy as np
os.environ["CUDA_VISIBLE_DEVICES"] = ""; os.environ["HF_HUB_OFFLINE"] = "1"
from model2vec import StaticModel
OUT = pathlib.Path(__file__).resolve().parent; B = "/workspace/data/"; K = 50
lab = [json.loads(l) for l in open(B + "step2/labels.jsonl")]; src = {r["id"]: r for r in map(json.loads, open(B + "newsreader/labels/clef-q4km.jsonl"))}
bud = json.load(open(B + "step1/budget.json")); ranks = [bud["limit_b"]["top10"], bud["limit_c"]["top10"], bud["limit_d"]["top10"], bud["limit_c"]["morris_top10"], bud["limit_d"]["morris_top10"]]
cnt = collections.Counter(k for v in ranks for k in {x[0] for x in v}); prio = sorted(k for k, n in cnt.items() if n >= 2); assert len(prio) == 16 and len(lab) == 880
pos = {k: [r["id"] for r in lab if k in r["keys"]] for k in prio}; low = [k for k in prio if len(pos[k]) < 15]; assert len(low) == 8
db = sqlite3.connect("file:" + B + "newsreader/queue.sqlite?mode=ro", uri=True)
norm = lambda t: re.sub(r"\W+", " ", (t or "").lower()).strip()
ex = {r["id"] for r in lab}; meta = {i: (s, t) for i, s, t in db.execute("select id, story, title from items")}
exs = {meta[i][0] for i in ex if i in meta and meta[i][0]}; ext = {norm(src[i]["title"]) for i in ex}
pool = []; seen = set()
for i, s, t, body in db.execute("select id, story, title, body from items where lang='en' and depth='full' and body is not null and length(trim(body))>0 order by id"):
    c = s or i
    if i in ex or c in exs or norm(t) in ext or c in seen: continue
    seen.add(c); pool.append((i, (t or "") + ". " + body))
sm = StaticModel.from_pretrained(glob.glob(B + "hf/hub/models--minishlab--potion-base-32M/snapshots/*")[0]); tk = sm.tokenizer; tk.no_truncation(); tk.no_padding()
def vec(texts):
    w = []; st = []
    for t in texts:
        t = re.sub(r"\s+", " ", t).strip(); off = tk.encode(t, add_special_tokens=False).offsets; st.append(len(w))
        for a in range(0, max(len(off), 1), 128):
            part = off[a:a + 128]; w.append(t[part[0][0]:part[-1][1]] if part else t)
    X = np.asarray(sm.encode(w, max_length=None), dtype=np.float32); n = np.diff(st + [len(w)])
    V = np.add.reduceat(X, st, axis=0) / n[:, None]; return V / np.linalg.norm(V, axis=1, keepdims=True).clip(1e-9)
P = vec([t for _, t in pool]); ids = sorted({i for k in low for i in pos[k]}); Q = vec([src[i]["title"] + ". " + src[i]["text"] for i in ids]); at = {i: n for n, i in enumerate(ids)}
summary = {}
with open(OUT / "candidates.jsonl", "x") as f:
    for k in low:
        best = {}
        for q in pos[k]:
            s = P @ Q[at[q]]
            for j in np.argsort(-s, kind="stable")[:K]:
                if j not in best or s[j] > best[j][0]: best[j] = (float(s[j]), q)
        rows = sorted(best.items(), key=lambda x: -x[1][0])
        for rank, (j, (sim, q)) in enumerate(rows, 1): f.write(json.dumps({"key": k, "rank": rank, "id": pool[j][0], "similarity": round(sim, 4), "nearest_positive_id": q}) + "\n")
        v = [r[1][0] for r in rows]
        summary[k] = {"known_positives": len(pos[k]), "candidates": len(rows), "sim_max": round(max(v), 4) if v else None, "sim_median": round(float(np.median(v)), 4) if v else None, "sim_min": round(min(v), 4) if v else None}
allids = [json.loads(l)["id"] for l in open(OUT / "candidates.jsonl")]
res = {"what": "unlabelled retrieval candidates; similarity is not a label", "pool_stories": len(pool), "per_positive_k": K, "keys_with_100_or_more": sum(v["candidates"] >= 100 for v in summary.values()),
       "rows": len(allids), "unique_candidate_ids": len(set(allids)), "overlap_with_880": len(set(allids) & ex), "already_clef_read_in_clef_q4km": len(set(allids) & set(src)), "per_key": summary}
json.dump(res, open(OUT / "summary.json", "x"), indent=1); print(json.dumps(res, indent=1))

"""S05i: engine replay of S05h counts on the newer stories. Rules in runs/pulse/q-s05i/card.txt. AGREEMENT WITH CLEF; closes no step."""
import os, re, sys, json, time, pathlib, sqlite3, numpy as np
os.environ.update(CUDA_VISIBLE_DEVICES="", WORLD_GPU="0", WE_RULES="rules_v2")
sys.path.insert(0, "/workspace/probes/persona"); sys.path.insert(0, "/workspace/probes/world-engine"); sys.dont_write_bytecode = True; import sensitivity as SN
C = SN.C; B = "/workspace/data/"; KP = pathlib.Path("/workspace/knowledge_pipeline/projects/world-state/runs/pulse"); OUT = pathlib.Path(os.environ["OUT"]); assert not (OUT / "result.json").exists(); T0 = time.time()
J = lambda f: [json.loads(l) for l in open(f) if l.strip()]
z = np.load(KP / "q-s05h/scores.npz"); keys = [str(k) for k in z["keys"]]; ek = [tuple(k.split("|")) for k in keys]; K = len(keys)
ext = {r["id"]: r for r in J(B + "newsreader/labels/clef-q4km-ext.jsonl")}; ids = [str(i) for i in z["ids"]]; cal, T, Y = z["cal"], z["T"], z["Y"]
db = sqlite3.connect(f"file:{B}newsreader/queue.sqlite?mode=ro", uri=True)
pub = [db.execute("select published from items where id=?", (i,)).fetchone()[0] for i in ids]; o = np.argsort(np.array(pub), kind="stable")
ids = [ids[i] for i in o]; cal, T = cal[o], T[o]; day = np.array([pub[i][:10] for i in o]); N = len(ids); assert N == 750
def story(r):
    P = r["P"]; rd = C.read(P); w_, _, _ = C.type_weight(rd["gate"]["happened"], rd["gate"]["announced"], rd["gate"]["opinion"], P["g|forecast"]); return {"id": r["id"], "w": w_, "keys": SN.presence(P)}
S = [story(ext[i]) for i in ids]; Tc = np.array([[k in s["keys"] for k in ek] for s in S]); assert (Tc == (T > 0.5)).all()
old = [story(r) for r in J(B + "newsreader/labels/clef-q4km.jsonl")]
stg = np.array([np.median([s["keys"][k] for s in old if k in s["keys"]]) for k in ek]); prior = Y.mean(0)
told = np.maximum(np.median(np.stack([np.abs((q := np.load(B + "step1/self3.npz"))[f"w{i}"] - q[f"w{j}"]) for i, j in ((0, 1), (0, 2), (1, 2))]), axis=0), np.load(B + "step1/noise.npz")["band"])
SN.G["stories"] = S; SN.build(); clean = SN.replay(SN.clean_readings(S))
G = [np.where(day == d)[0] for d in sorted(set(day))]
def assign(count, rank):
    A = np.zeros((N, K))
    for g in G:
        for j in range(K):
            c = min(float(count(g, j)), len(g)); order = g[np.argsort(-rank[g, j], kind="stable")]; n = int(np.floor(c + 1e-9)); A[order[:n], j] = 1
            if n < len(g) and c - n > 1e-9: A[order[n], j] = c - n
    return A
def readings(A):
    out = []
    for i, s in enumerate(S):
        k = {kk: v for kk, v in s["keys"].items() if kk not in ek}
        for j, kk in enumerate(ek):
            if A[i, j] > 0: k[kk] = float(stg[j] * A[i, j])
        out.append((SN.readings_of(k), s["w"]))
    return out
res = {}; outs = {}
def score(name, A):
    out = SN.replay(readings(A)); outs[name] = out; r = np.abs(out - clean) / told
    res[name] = {"max_ratio": round(float(r.max()), 4), "median_ratio": round(float(np.median(r)), 4), "outputs_inside": int((r <= 1).sum()), "of": int(r.size), "pass": bool(r.max() <= 1)}; print(name, res[name], flush=True)
cs = lambda g, j: cal[g, j].sum(); pv = lambda g, j: prior[j] * len(g)
score("calsum_student_rank", assign(cs, cal)); score("prevalence_student_rank", assign(pv, cal))
for s in range(3):
    rk = np.random.default_rng(s).random((N, K)); score(f"calsum_random_rank{s}", assign(cs, rk)); score(f"prevalence_random_rank{s}", assign(pv, rk))
score("delete_8_keys", np.zeros((N, K))); score("clef_presence_median_strength", Tc.astype(float))
json.dump({"what": "S05i engine replay on 750 newer stories; agreement with Clef, not accuracy; closes no step; tolerance borrowed from the 880", "card": "card.txt", "days": len(G), "results": res, "seconds": round(time.time() - T0)}, open(OUT / "result.json", "x"), indent=1)
np.savez_compressed(OUT / "outputs.npz", clean=clean, told=told, **outs)

"""FT0 (fable-team, 2026-12-05): descriptive count, no model. How many Clef-read stories give the engine nothing (no key present, or zero story weight)?
Reads only. CPU only. Agreement with Clef, not accuracy."""
import os, sys, json, numpy as np, collections
os.environ.update(CUDA_VISIBLE_DEVICES="", WORLD_GPU="0", WE_RULES="rules_v2")
sys.path.insert(0, "/workspace/probes/persona"); sys.path.insert(0, "/workspace/probes/world-engine"); sys.dont_write_bytecode = True
import sensitivity as SN
C = SN.C; B = "/workspace/data/newsreader/labels/"
out = {}
for f in ("clef-q4km.jsonl", "clef-q4km-ext.jsonl"):
    rows = [json.loads(l) for l in open(B + f) if l.strip()]
    nk = []; w = []; secs = []; allkeys = collections.Counter()
    for r in rows:
        P = r["P"]; rd = C.read(P); ww = C.type_weight(rd["gate"]["happened"], rd["gate"]["announced"], rd["gate"]["opinion"], P["g|forecast"])[0]
        k = SN.presence(P); nk.append(len(k)); w.append(ww); allkeys.update(k.keys())
        if "s" in r: secs.append(float(r["s"]))
    nk = np.array(nk); w = np.array(w)
    out[f] = {"stories": len(rows), "no_key_present": int((nk == 0).sum()), "zero_weight": int((w <= 0).sum()), "nothing_for_engine(no key or zero weight)": int(((nk == 0) | (w <= 0)).sum()),
              "share_nothing": round(float(((nk == 0) | (w <= 0)).mean()), 4), "mean_keys_per_story": round(float(nk.mean()), 3), "distinct_keys_seen": len(allkeys),
              "weight_quantiles": [round(float(x), 3) for x in np.quantile(w, [0, .1, .25, .5, .75, .9, 1])], "read_seconds_median": (round(float(np.median(secs)), 2) if secs else None), "read_seconds_mean": (round(float(np.mean(secs)), 2) if secs else None), "n_with_seconds": len(secs)}
print(json.dumps(out, indent=1))
json.dump(out, open("/workspace/knowledge_pipeline/integration-2026-12-05/fable-team/ft0_oracle.json", "w"), indent=1)

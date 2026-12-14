"""T312: run N saved stories (by queue id) through the stage chain of ONE code folder and save each stage's state, n and out, plus the topic_landing full record. Counts and codes only in the output; article text is read from the queue but never written.
Usage: THREADS=4 PYTHONHASHSEED=0 CUDA_VISIBLE_DEVICES= python run_side.py <code folder> <ids comma list> <out json>"""
import sys, os, json, sqlite3
d, ids, outp = sys.argv[1], sys.argv[2].split(","), sys.argv[3]
os.chdir(d); sys.path.insert(0, d)
import live_trace as LT
db = sqlite3.connect("file:%s?mode=ro" % LT.QUEUE, uri=True); ch = LT.Chain(); out = {}
for i in ids:
    r = db.execute(LT.select_sql("id = ?"), (i,)).fetchone()
    if r is None: out[i] = None; continue
    l, text, full = ch.trace(r)
    tl = (full or {}).get("topic_landing") or {}
    out[i] = {"state": l["state"], "stages": [[s["name"], s["state"], s["n"], s["out"]] for s in l["stages"]], "decider": l["decider"], "landing_full": {k: v for k, v in tl.items() if k in ("vote", "voted", "n_sent", "l1_code", "landing_l1_code", "vote_sentences")}, "n_chars": len(text)}
json.dump(out, open(outp, "w"))
print("wrote", outp, "stories", len(out))

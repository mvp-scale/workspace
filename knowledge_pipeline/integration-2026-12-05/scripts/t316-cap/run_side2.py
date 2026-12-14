"""T316: run saved stories (by queue id) through the stage chain of ONE code folder, saving each stage's name, state, n, out and ms, the decider and total_ms. Counts only; article text is never written.
Usage: THREADS=4 PYTHONHASHSEED=0 CUDA_VISIBLE_DEVICES= python run_side2.py <code folder> <ids file> <out json>"""
import sys, os, json, sqlite3
d, idsf, outp = sys.argv[1], sys.argv[2], sys.argv[3]; ids = open(idsf).read().split(",")
os.chdir(d); sys.path.insert(0, d)
import live_trace as LT
db = sqlite3.connect("file:%s?mode=ro" % LT.QUEUE, uri=True); ch = LT.Chain(); out = {}
for k, i in enumerate(ids):
    r = db.execute(LT.select_sql("id = ?"), (i,)).fetchone()
    if r is None: out[i] = None; continue
    l, text, full = ch.trace(r)
    out[i] = {"state": l["state"], "total_ms": l.get("total_ms"), "n_chars": len(text), "stages": [[s["name"], s["state"], s["n"], s["out"], s.get("ms")] for s in l["stages"]], "decider": l["decider"]}
json.dump(out, open(outp, "w")); print("wrote", outp, "stories", len(out))

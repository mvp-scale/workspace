"""T289 step 2a: re-run the fast-clock trace (Chain.trace, read only) on the 54 rows of window 107 with the edited live_trace.py,
and check every structure_pack placed span: slice(start,end) of the text == span "text" (new field, the surface words). Old "word" is the lemma.
Run: cd /workspace/knowledge_pipeline/projects/world-state && QUEUE_DB=<window>/trace/queue_rows.sqlite CUDA_VISIBLE_DEVICES= venv-python -I -B this.py
Writes only to /workspace/data/probe-runs-v2/t289-store/. Prints counts only."""
import os, sys, json, glob, sqlite3, time, collections
W = "/workspace/knowledge_pipeline/projects/world-state"; sys.path.insert(0, W); os.chdir(W)
TR = "/workspace/demo/mockups/structure-live/runs-e2e-107/trace"; OUT = "/workspace/data/probe-runs-v2/t289-store"
os.environ["QUEUE_DB"] = TR + "/queue_rows.sqlite"
import live_trace as LT
files = sorted(glob.glob(TR + "/a/*.json"), key=lambda p: int(os.path.basename(p)[:-5]))
db = sqlite3.connect("file:%s?mode=ro" % (TR + "/queue_rows.sqlite"), uri=True); t0 = time.time(); ch = LT.Chain(); load_s = round(time.time() - t0, 1)
c = collections.Counter(); fails = []
for f in files:
    a = json.load(open(f)); iid = a["article_line"]["id"]; row = db.execute(LT.select_sql("id = ?"), (iid,)).fetchone()
    line, text, full = ch.trace(row); c["items"] += 1
    c["text_equal_sealed"] += text == a["text"]
    new = full["structure_pack"]["placed_spans"]; old = a["stages_full"]["structure_pack"]["placed_spans"]
    c["spans"] += len(new); c["same_offsets_as_sealed"] += [(x["start"], x["end"], x["word"]) for x in new] == [(x["start"], x["end"], x["word"]) for x in old]
    for i, x in enumerate(new):
        ok = text[x["start"]:x["end"]] == x["text"]; c["pass"] += ok
        if not ok: fails.append((os.path.basename(f), i, x["start"], x["end"]))
c["load_s"] = load_s; c["seconds"] = round(time.time() - t0, 1)
json.dump({"counts": dict(c), "fails": fails}, open(OUT + "/replay-spans.json", "w"))
print(dict(c), "fails", len(fails))

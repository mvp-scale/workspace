"""INV: list local files of model readings with story dates and question set. Reads only; writes label-inventory.md."""
import json, glob, os, sqlite3, collections
R = "/workspace/"; db = sqlite3.connect(f"file:{R}data/newsreader/queue.sqlite?mode=ro", uri=True)
date = dict(db.execute("select id, substr(published,1,10) from items"))
base = [json.loads(l) for l in open(R + "data/newsreader/labels/clef-q4km.jsonl")]; QK = set(base[0]["P"]); bid = {r["id"] for r in base}
rows = []; skipped = []
files = sorted(glob.glob(R + "data/newsreader/labels/*.jsonl") + glob.glob(R + "data/clef-labels/*.jsonl") + glob.glob(R + "data/trainset/*.jsonl") + glob.glob(R + "data/jury/**/*.jsonl", recursive=True))
for f in files:
    n = full = 0; ids = set(); dates = []; new = 0; teachers = set()
    try:
        for l in open(f):
            if not l.strip(): continue
            r = json.loads(l); n += 1; i = r.get("id"); P = r.get("P")
            if r.get("teacher"): teachers.add(str(r["teacher"]))
            if isinstance(P, dict) and QK <= set(P):
                full += 1; ids.add(i)
    except Exception as e:
        skipped.append((f, str(e)[:60])); continue
    if not full: skipped.append((f, f"{n} lines, no row with all 328 questions")); continue
    d = [date[i] for i in ids if date.get(i)]
    meta = f.replace(".jsonl", ".meta.json")
    if os.path.exists(meta): teachers.add(str(json.load(open(meta)).get("teacher")))
    rows.append((f.replace(R, ""), n, len(ids), len(ids - bid), len(d), min(d) if d else "-", max(d) if d else "-", sum(x >= "2026-10-20" for x in d), ", ".join(sorted(teachers)) or "not recorded"))
out = ["# INV: files with all 328 engine questions answered (" + "2026-12-05, [S2])", "", "Script `scripts/inv_labels.py`. Dates are `items.published` in the news queue by id; ids not in the queue have no date. Other folders under `data/` were not searched.", "",
       "| File | Rows | Ids | Not in the 1,736 | Dated | First | Last | Dated 10-20 or later | Teacher |", "|---|---|---|---|---|---|---|---|---|"]
out += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
out += ["", "Searched, without a full 328-question row:", ""] + [f"- {a.replace(R, '')}: {b}" for a, b in skipped]
open(R + "knowledge_pipeline/integration-2026-12-05/label-inventory.md", "w").write("\n".join(out) + "\n"); print("\n".join(out[4:4 + len(rows) + 2])); print(len(skipped), "skipped")

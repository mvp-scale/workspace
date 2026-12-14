"""T315 guard: for each row of the status table in GAPS.md, every token listed for that gap in status_proofs.json must appear in the text of at least one ledger line the row cites. Prints a line per gap and exits 1 if any token is missing.
Usage: python3 check_status_cites.py"""
import json, re, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; GAPS = HERE.parents[1] / "plan-pack-2026-12-12" / "GAPS.md"; LEDGER = HERE.parents[2] / ".ledger" / "ledger.jsonl"
proofs = {k: v for k, v in json.load(open(HERE / "status_proofs.json")).items() if not k.startswith("_")}
text = {}
for l in open(LEDGER, encoding="utf-8"):
    try: d = json.loads(l)
    except Exception: continue
    text[d["id"]] = (d.get("text") or "") + " " + (d.get("title") or "")
bad = 0; rows = 0
for line in GAPS.read_text(encoding="utf-8").split("## Status updates")[-1].splitlines():
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) != 4 or not re.fullmatch(r"G\d+", c[0]): continue
    rows += 1; lines = re.findall(r"L\d+", c[3]); blob = " ".join(text.get(x, "") for x in lines); miss = [t for t in proofs.get(c[0], []) if t not in blob]
    if c[0] not in proofs: miss = ["(no proof tokens listed)"]
    if not lines or any(x not in text for x in lines): miss.append("(cited line missing)")
    print("%-4s %-9s lines %-22s %s" % (c[0], c[1], ",".join(lines), "OK" if not miss else "MISSING " + str(miss))); bad += bool(miss)
print("rows %d, rows with a problem %d" % (rows, bad)); sys.exit(1 if bad else 0)

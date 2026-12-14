"""T313: build the gap-loop panel for the world news page. Counts, ids and ledger lines only; no article text.
Reads GAPS.md (rows G1.. with a Covered cell), gap_cards.json (gap -> cards) and the research ledger. Writes demo/mockups/knowledge-news/loop.json.
Usage: python3 build_loop_panel.py"""
import json, re, pathlib, time
HERE = pathlib.Path(__file__).resolve().parent; GAPS = HERE.parents[1] / "plan-pack-2026-12-12" / "GAPS.md"; LEDGER = HERE.parents[2] / ".ledger" / "ledger.jsonl"
OUT = pathlib.Path("/workspace/demo/mockups/knowledge-news/loop.json"); STAGES = ["Read", "Understand", "Extract", "Connect", "Knowledge", "World state", "Decision", "All"]
cards = {k: v for k, v in json.load(open(HERE / "gap_cards.json")).items() if not k.startswith("_")}
tasks = {}; verdict = {}; done = {}; recent = []; last_line = None
for l in open(LEDGER, encoding="utf-8"):
    try: d = json.loads(l)
    except Exception: continue
    last_line = d.get("id"); t = d.get("task")
    if d.get("kind") == "task": tasks[t] = d.get("title")
    elif d.get("kind") == "verdict": verdict[t] = (d.get("result"), d.get("id")); recent.append({"task": t, "result": d.get("result"), "line": d.get("id")})
    elif d.get("kind") == "done": done[t] = d.get("id")
def card(t):
    v = verdict.get(t); return {"id": t, "title": tasks.get(t), "result": v[0] if v else ("done, no verdict yet" if t in done else "open"), "line": (v[1] if v else done.get(t))}
ST = {}
_txt = GAPS.read_text(encoding="utf-8")
for line in (_txt.split("## Status updates")[-1].splitlines() if "## Status updates" in _txt else []):
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) == 4 and re.fullmatch(r"G\d+", c[0]): ST[c[0]] = (c[1].lower(), c[3])
gaps = []
for line in GAPS.read_text(encoding="utf-8").splitlines():
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if not c or not re.fullmatch(r"G\d+", c[0]): continue
    if len(c) >= 8: gid, stage, miss, close, _, size, cov = c[:7]
    elif len(c) == 6: gid, stage, miss, close, size, cov = c
    else: continue
    gaps.append({"id": gid, "stage": stage, "miss": miss[:140], "size": size, "covered": cov.split(" ")[0].lower(), "status": ST.get(gid, ("", ""))[0], "receipt": ST.get(gid, ("", ""))[1], "owner": "owner" in close.lower() or ST.get(gid, ("",))[0] == "blocked", "cards": [card(t) for t in cards.get(gid, []) if t in tasks]})
bystage = [{"stage": s, "open": [g for g in gaps if g["stage"] == s and g["covered"] != "yes" and g["status"] not in ("closed", "parked")], "closed": sum(1 for g in gaps if g["stage"] == s and (g["covered"] == "yes" or g["status"] in ("closed", "parked")))} for s in STAGES]
data = {"built": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()), "ledger_line": last_line, "gaps_total": len(gaps), "gaps_open": sum(1 for g in gaps if g["covered"] != "yes" and g["status"] not in ("closed", "parked")), "stages": bystage, "recent": recent[-5:][::-1], "counts": {"pass": sum(1 for v in verdict.values() if v[0] == "pass"), "fail": sum(1 for v in verdict.values() if v[0] == "fail")}}
OUT.write_text(json.dumps(data, indent=1)); print("wrote", OUT, "| open gaps", data["gaps_open"], "of", data["gaps_total"], "| ledger line", last_line, "| recent", [(r["task"], r["result"]) for r in data["recent"]])

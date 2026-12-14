#!/usr/bin/env python3
"""World news story data (v3). Builds the small static evidence set embedded in the viewer's World news tab
(knowledge_pipeline/.ledger/viewer.html, between the WNS-DATA markers): the tallies of the newest full window
(answers, gaps, step states) and the gap-register rows (GAPS.md) that the opportunities cite. Counts and the
register's own words only; no article text. Article walk-throughs are fetched live by the page from the
simulation bench through the viewer's /sim/ forwarder."""
import json, re, glob, collections, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
WIN = "runs-e2e-109"
CH = ROOT / f"demo/mockups/structure-live/{WIN}/trace/chain.jsonl"
GAPS = ROOT / "knowledge_pipeline/integration-2026-12-05/plan-pack-2026-12-12/GAPS.md"
VIEWER = ROOT / "knowledge_pipeline/.ledger/viewer.html"
OUT = ROOT / "demo/mockups/knowledge-news/world-news-story.data.json"
rows = [json.loads(json.loads(l)["line"]) for l in open(CH)]
n = len(rows); dec = collections.defaultdict(collections.Counter); gaps = collections.Counter(); st = collections.defaultdict(collections.Counter)
for r in rows:
    for f, v in (r.get("decider") or {}).items(): dec[f][v.get("outcome")] += 1
    for g in r.get("gaps", []): gaps[g] += 1
    for s in r["stages"]: st[s["name"]][s["state"]] += 1
reg = {}
for line in GAPS.read_text().splitlines():
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if re.fullmatch(r"G\d+", c[0] if c else "") and len(c) >= 5 and c[1] in ("Read","Understand","Extract","Connect","Knowledge","World state","Decision","All"):
        reg.setdefault(c[0], {"stage": c[1], "gap": c[2], "type": c[3], "needs": c[3] if len(c) == 6 else c[4]})
status = {}
for line in GAPS.read_text().splitlines():
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) >= 3 and re.fullmatch(r"G\d+", c[0]) and c[1] in ("measured","closed","partly","diagnosed","parked","open"): status[c[0]] = {"word": c[1], "note": c[2][:260]}
# draft map from gap code to pipeline stage, following the rule text in projects/world-state/live_gaps.py and the register's own stage column (G3, G4, G22)
GAP_STAGE = {"TEASER_ONLY": "read", "SYNDICATED": "read", "WINDOW_CUT": "understand", "TOPIC_DISAGREE": "understand", "LANDING_SPLIT": "understand", "LANDING_WEAK": "understand", "RERANK_DISAGREE": "understand",
             "PLACE_DISAGREE": "understand", "UNPLACED_HIGH": "understand", "NOT_ATTACHED": "understand", "CHANGE_NO_CONDITION": "understand", "BUNDLE_NO_SIZE": "understand",
             "FACTS_ZERO": "extract", "UNBOUND_HIGH": "extract", "QUARANTINED": "extract", "INDEPENDENT_LOW": "extract", "DECIDER_ABSTAIN": "decision", "OVER_BUDGET": "decision", "STAGE_ERROR": "decision"}
ans = lambda f: sum(v for o, v in dec[f].items() if str(o).startswith("ANSWER"))
d = {"window": WIN, "n": n, "answered": {f: ans(f) for f in dec}, "gaps": dict(gaps.most_common()), "deferred": {k: v["deferred"] for k, v in st.items() if v.get("deferred")},
     "not_attached": {k: v["not_attached"] for k, v in st.items() if v.get("not_attached")}, "gap_stage": GAP_STAGE, "register": {g: reg[g] | ({"status": status[g]} if g in status else {}) for g in reg}}
OUT.write_text(json.dumps(d, indent=1)); print("wrote", OUT, OUT.stat().st_size, "bytes; stories", n, "; register rows", len(reg))
t = VIEWER.read_text()
if "/*WNS-DATA-START*/" in t:
    t = re.sub(r"/\*WNS-DATA-START\*/const WNS = .*?;/\*WNS-DATA-END\*/", lambda m: "/*WNS-DATA-START*/const WNS = " + json.dumps(d, separators=(",", ":")) + ";/*WNS-DATA-END*/", t, flags=re.S)
    VIEWER.write_text(t); print("viewer data refreshed")
else: print("viewer has no WNS markers yet")

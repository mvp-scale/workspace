#!/usr/bin/env python3
"""T337 check: (1) first Gulf article counts vs saved window growth row; (2) 20 random evidence lines (seed 20261215)
from the concept evidence trail each found verbatim in their saved article text. Read-only: GETs the viewer's /sim/ feeds
(local, CPU) and reads trace/a/<seq>.json. Writes ids and counts only to data/probe-runs-v2/t337/check.json."""
import json, re, random, urllib.request, collections, pathlib
B = "http://localhost:18766/sim/"; SRC = "area:mix"
DIR = pathlib.Path("/workspace/demo/mockups/structure-live/area-mix/trace/a")
get = lambda p: json.load(urllib.request.urlopen(B + p + "?src=" + urllib.request.quote(SRC)))
kd, cd = get("knowledge"), get("concepts"); K = kd["knowledge"]; AR = kd["articles"]; E = K["edges"]
norm = lambda s: re.sub(r"\s+", " ", s).strip()
txt = {a: norm(json.load(open(DIR / f"{m['seq']}.json"))["text"]) for a, m in AR.items()}
lines = sorted({(c["id"], eid, f["art"], f["sent"]) for c in cd["concepts"] for eid in c.get("edge_ids", []) for f in (E.get(eid) or {}).get("fragments", [])})
pick = random.Random(20261215).sample(lines, 20)
res = [{"concept": c, "edge": e, "art": a, "match": norm(s) in txt.get(a, "")} for c, e, a, s in pick]
ok = sum(r["match"] for r in res)
# counts for the first article from the same rule the page uses (new = first fragment seq, reinforced = later independent source, joined, kept apart)
first = {}; ev = collections.Counter(); seq0 = [a for a, m in AR.items() if m["seq"] == 0][0]; sq = lambda a: AR[a]["seq"] if a in AR else -1
for i, e in E.items():
    fr = sorted((sq(f["art"]), f["art"]) for f in e.get("fragments", []) if sq(f["art"]) >= 0)
    if fr: first[i] = fr[0][0]; ev["new"] += fr[0][0] == 0
    srcs = sorted(min(sq(a) for a in s["arts"] if sq(a) >= 0) for s in (e.get("independent") or {}).get("sources", []) if any(sq(a) >= 0 for a in s["arts"]))
    ev["reinforced"] += sum(1 for x in srcs[1:] if x == 0)
    if len((e.get("slot") or {}).get("members", [])) > 1 and fr: ev["joined_slots_first_seen_0"] += fr[0][0] == 0
for c in K["contested"]:
    if first.get(c["a"]) is not None and first.get(c["b"]) is not None: ev["apart"] += max(first[c["a"]], first[c["b"]]) == 0
g0 = sorted(K["growth"], key=lambda g: g["seq"])[0]
out = {"seed": 20261215, "lines_in_trail": len(lines), "picked": res, "matched": ok, "of": 20, "first_article": seq0, "saved_window_row": g0, "recomputed": dict(ev)}
pathlib.Path("/workspace/data/probe-runs-v2/t337/check.json").write_text(json.dumps(out, indent=1))
print(f"evidence lines matched: {ok} of 20 (trail has {len(lines)} lines)"); print("saved window first article:", g0); print("recomputed:", dict(ev))

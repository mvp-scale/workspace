"""ladder_v0: the window's articles placed on one ladder, all news -> developments (PROVISIONAL).
Method: playbook/design/knowledge-consolidation-method.md; levels: terminology.md zoom level L0-L3.
Top level = IPTC level 1 (stand-in for Domain: the code each article already carries in journal.ids.topic.l1), then Area (the article's best topic, decider.topic first value),
then the window's developments (developments_v0.build) under the Area most of their articles carry.
+N = articles after the cut in that row (the cut is developments_v0's: default last 25% of the window, or --cut <seq>).
Counts are exact: every article is counted once under its own domain and Area; a development is listed under the majority domain / Area of its members (tie: alphabetical).
No model call, no network, no model-written text. Deterministic.
    python3 ladder_v0.py <trace dir> [--cut <seq>] [--json]"""
import os, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import developments_v0 as DV

def _names():
    """IPTC level-1 code -> name, from the versioned table (specs/mnds_name_to_code_v1.json, level 1)."""
    t = json.load(open(os.path.join(HERE, "specs", "mnds_name_to_code_v1.json"), encoding="utf-8"))
    return {c: n for n, c in t["l1"].items()}

def _article_places(td):
    """article id -> (domain code or None, Area or 'other')"""
    out = {}
    for l in open(os.path.join(td, "chain.jsonl"), encoding="utf-8"):
        try:
            x = json.loads(l); ln = x.get("line")
            if isinstance(ln, str): ln = json.loads(ln)
            if not isinstance(ln, dict): ln = x if "stages" in x else None
        except Exception: continue
        if not ln or not ln.get("id"): continue
        topic = (((ln.get("journal") or {}).get("ids") or {}).get("topic") or {})
        ans = ((((ln.get("decider") or {}).get("topic") or {}).get("answer_or_proposed")) or "")
        area = ans.split(" / ")[0].strip() if ans and ans != "not run" else "other"
        out[ln["id"]] = (topic.get("l1"), area or "other")
    return out

def _majority(vals):
    c = collections.Counter(vals)
    if not c: return None, 0
    top = sorted(c.items(), key=lambda kv: (-kv[1], str(kv[0])))[0]
    return top[0], top[1]

def build(td, cut=None, sighting_log=None):
    td = os.path.abspath(td)
    r = DV.build(td, None, cut, sighting_log=sighting_log)
    known = set()
    if sighting_log:   # T196 (OFF by default): an article seen in another window is not counted as after the cut
        import t196_known as KN, sighting_store as SS
        known = KN.known_articles(KN.load(sighting_log), SS.window_label(td))
    if not r.get("exists"): return {"exists": False, "why": r.get("why") or "no developments for this window"}
    names = _names(); places = _article_places(td); arts = DV._articles(td)
    cut_seq = r["cut"]["seq"]
    dom_of = lambda a: (places.get(a["id"]) or (None, "other"))[0]
    area_of = lambda a: (places.get(a["id"]) or (None, "other"))[1]
    in_dev = {}
    homes = []
    for kind, lst in (("dev", r["developments"]), ("thin", r["thin"])):
        for x in lst:
            ms = x.get("members") or []
            for m in ms: in_dev[m["id"]] = x["id"]
            pairs = [places.get(m["id"]) or (None, "other") for m in ms]
            dc = collections.Counter(d for d, _ in pairs); split = sorted(dc.items(), key=lambda kv: (-kv[1], str(kv[0])))
            dcode = split[0][0] if split else None                                   # the domain most of its articles carry (a tie is broken by code order)
            area, _ = _majority([ar for d, ar in pairs if d == dcode]) if ms else ("other", 0)   # then the Area most of those articles carry, so the (domain, Area) pair always exists among the articles
            share = round(dc[dcode] / len(ms), 3) if ms else 1.0
            mixed = bool(ms) and dc[dcode] * 2 <= len(ms)   # no strict majority of its articles carries the domain it is listed under: the page says so
            after = sum(1 for m in ms if m.get("seq") is not None and m["seq"] > cut_seq and m["id"] not in known)
            moved = str(x.get("moved") or "").startswith("moved")
            homes.append({"id": x["id"], "kind": kind, "title": x["title"], "articles": x["articles"], "after": after, "moved": moved,
                          "certainty_word": x.get("certainty_word"), "disputed": bool(x.get("contradictions")), "domain": dcode, "area": area,
                          "domain_share": share, "mixed": mixed, "split": [[names.get(c, "unmapped"), n] for c, n in split[:4]]})
    doms = {}
    for a in arts:
        c = dom_of(a); d = doms.setdefault(c, {"code": c, "name": names.get(c, "unmapped"), "articles": 0, "after": 0, "in_development": 0, "areas": {}})
        ar = d["areas"].setdefault(area_of(a), {"area": area_of(a), "articles": 0, "after": 0, "developments": []})
        isafter = a["seq"] is not None and a["seq"] > cut_seq and a["id"] not in known
        d["articles"] += 1; ar["articles"] += 1
        if isafter: d["after"] += 1; ar["after"] += 1
        if a["id"] in in_dev: d["in_development"] += 1
    for h in homes:
        d = doms.get(h["domain"])
        if d is None: d = doms.setdefault(h["domain"], {"code": h["domain"], "name": names.get(h["domain"], "unmapped"), "articles": 0, "after": 0, "in_development": 0, "areas": {}})
        ar = d["areas"].setdefault(h["area"], {"area": h["area"], "articles": 0, "after": 0, "developments": []})
        ar["developments"].append(h)
    rows = []
    for d in doms.values():
        areas = []
        for ar in d["areas"].values():
            ar["developments"].sort(key=lambda h: (-h["after"], not h["moved"], -h["articles"], h["id"]))
            ar["top"] = next((h for h in ar["developments"] if h["kind"] == "dev"), None)
            areas.append(ar)
        areas.sort(key=lambda a: (-a["after"], -a["articles"], a["area"]))
        devs = [h for ar in areas for h in ar["developments"]]
        top = max((h for h in devs if h["kind"] == "dev"), key=lambda h: (h["after"], h["moved"], h["articles"], h["id"]), default=None)
        rows.append({"code": d["code"], "name": d["name"], "articles": d["articles"], "after": d["after"], "in_development": d["in_development"],
                     "developments": sum(1 for h in devs if h["kind"] == "dev"), "mixed": sum(1 for h in devs if h["kind"] == "dev" and h["mixed"]), "thin": sum(1 for h in devs if h["kind"] == "thin"),
                     "moved": sum(1 for h in devs if h["kind"] == "dev" and h["moved"]), "top": top, "areas": areas})
    rows.sort(key=lambda d: (-d["after"], -d["articles"], d["name"]))
    dcount = collections.Counter((a.get("published") or "")[:10] for a in arts if a.get("published"))
    days = sorted(d for d, n_ in dcount.items() if n_ >= 3)   # a day with fewer than 3 articles is a straggler, not a day read
    out = {"exists": True, "provisional": True, "window": r.get("window"), "cut": {k: r["cut"][k] for k in ("seq", "default_seq", "default_share", "articles_after")},
            "totals": {"articles": len(arts), "domains": len(rows), "areas": sum(len(d["areas"]) for d in rows), "developments": len(r["developments"]), "thin": len(r["thin"]),
                       "mixed": sum(r["mixed"] for r in rows), "after": sum(d["after"] for d in rows), "in_development": sum(d["in_development"] for d in rows), "days": days, "n_days": len(days)},
            "rows": rows,
            "notes": ["top level = IPTC level 1 (stand-in for Domain), from the code each article carries; 'unmapped' = no code",
                      "Area = the article's best topic (48 values + other), shown under the domain its article carries: it is a cross-tab, not a strict parent (about a third of articles disagree with their Area's usual domain)",
                      "a development is listed under the (domain, Area) most of its articles carry; mixed = no strict majority (a tie is broken by code order), and its split is kept",
                      "+N = articles after the cut; the cut is a default (last 25% of the window), not a stored last look",
                      "%d day(s) in this window: no trend or baseline is drawn" % len(days)]}
    if sighting_log:
        out["known_before"] = r.get("known_before"); out["notes"].append("known before = seen in another window of the sighting log: such an article is not counted after the cut")
    return out

if __name__ == "__main__":
    a = sys.argv[1:]; td = a[0]; cut = int(a[a.index("--cut") + 1]) if "--cut" in a else None
    o = build(td, cut, a[a.index("--sighting-log") + 1] if "--sighting-log" in a else None)
    if "--json" in a: print(json.dumps(o, ensure_ascii=False))
    elif not o.get("exists"): print(o)
    else:
        t = o["totals"]; print("articles %d  domains %d  areas %d  developments %d (+%d thin)  after cut %d  days %d" % (t["articles"], t["domains"], t["areas"], t["developments"], t["thin"], t["after"], t["n_days"]))
        for d in o["rows"][:12]: print("%-48s %4d  +%-4d dev %-3d  %s" % (d["name"][:48], d["articles"], d["after"], d["developments"], (d["top"] or {}).get("title", "")[:50]))

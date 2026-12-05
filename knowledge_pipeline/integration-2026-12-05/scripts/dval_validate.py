"""DVAL: literal-and-binding validator for direction claims. Rules: runs/pulse/q-dval/dval_card.md. Mechanical checks, not truth.
Run: dval_validate.py dev   (claims of stories NOT in the L3238 draw)  |  dval_validate.py score  (the 100 drawn, once; refuses to overwrite)"""
import collections, hashlib, json, math, pathlib, re, sys, time
WS = pathlib.Path("/workspace/knowledge_pipeline/projects/world-state"); sys.path.insert(0, str(WS))
import direction_v1 as dv
OUT = WS / "runs/pulse/q-dval"; CARD = OUT / "dval_card.md"; DRAW = WS / "runs/pulse/q-i5/i5_draw100.json"
T = pathlib.Path("/workspace/demo/mockups/structure-live/runs-v7/trace"); FIN = "medtop:04000000"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest(); hs = lambda s: hashlib.sha256(s.encode()).hexdigest()
MEAS = {"percent", "per", "cent", "%", "point", "bps", "basis", "million", "billion", "thousand", "trillion", "dollar", "euro", "pound", "year", "quarter", "month", "week", "day"}
PRT_V = {"be", "go", "move", "push", "drive", "shoot", "edge", "tick", "creep", "inch"}
def thing(t): return t.pos_ in ("NOUN", "PROPN") and t.lemma_.lower() not in MEAS and t.lower_ not in MEAS
def find_in(sent, field):
    """token lists of every literal occurrence (case-insensitive, whitespace collapsed) of field in the sentence"""
    if not field or not field.split(): return []
    rx = r"(?<!\w)" + r"\s+".join(re.escape(w) for w in field.split()) + r"(?!\w)"; out = []
    for m in re.finditer(rx, sent.text, re.I):
        lo, hi = sent.start_char + m.start(), sent.start_char + m.end()
        out.append([t for t in sent if t.idx < hi and t.idx + len(t.text) > lo])
    return out
def root_of(toks):
    ids = {t.i for t in toks}
    r = [t for t in toks if t.head.i == t.i or t.head.i not in ids]
    return r[0] if r else None
def dir_tokens(sent, c, row):
    rx = dv.UP if row["direction"] == "up" else dv.DOWN
    field = c.get("p") if row["evidence"] == "predicate" else c.get("o")
    words = [m.group(0).lower() for m in rx.finditer(dv.IDIOM.sub(" ", field or ""))]
    if not words: return []
    if row["evidence"] == "predicate":
        v = [t for t in sent if t.idx == c["v_span"][0]]
        if not v: return []
        zone = [v[0]] + [x for x in v[0].children if x.lower_ in field.lower().split()]
    else:
        zone = [t for occ in find_in(sent, field) for t in occ]
    out = []
    for w in words:
        first = w.split()[0]
        out += [t for t in zone if t.lower_ == first and t not in out]
    return out
def has_thing_obj(v): return any(x.dep_ in ("dobj", "obj") and thing(x) for x in v.children)
def subjects(v):
    s = [x for x in v.children if x.dep_ in ("nsubj", "nsubjpass")]
    h = v; hops = 0
    while not s and h.dep_ == "conj" and hops < 4: h = h.head; hops += 1; s = [x for x in h.children if x.dep_ in ("nsubj", "nsubjpass")]
    return s + [y for x in s for y in x.conjuncts]
def bindings(w):
    """(rule, H, need_root)"""
    out = []; h = w.head
    if w.pos_ == "VERB":
        objs = [x for x in w.children if x.dep_ in ("dobj", "obj")]
        out += [("B1", y, True) for x in objs for y in [x, *x.conjuncts] if thing(y)]
        if not has_thing_obj(w): out += [("B2", x, True) for x in subjects(w) if thing(x)]
    if w.pos_ == "NOUN":
        for ch in w.children:
            if ch.dep_ == "prep" and ch.lower_ in ("in", "of"): out += [("B3", y, False) for p in ch.children if p.dep_ == "pobj" for y in [p, *p.conjuncts] if thing(y)]
            if ch.dep_ in ("compound", "poss") and thing(ch): out.append(("B3", ch, False))
    if w.dep_ in ("amod", "compound", "advmod") and thing(h): out.append(("B4", h, False))
    if w.dep_ in ("acomp", "advmod", "prt") and h.pos_ in ("VERB", "AUX") and (w.dep_ != "prt" or h.lemma_.lower() in PRT_V) and not has_thing_obj(h):
        out += [("B5", x, True) for x in subjects(h) if thing(x)]
    return out
def check(doc, c, row):
    r = {"literal": False, "binding": False, "rule": None, "why": None}
    if not c.get("v_span"): r["why"] = "no v_span"; return r, None
    sent = next((s for s in doc.sents if s.start_char <= c["v_span"][0] < s.end_char), None)
    if sent is None: r["why"] = "no sentence"; return r, None
    ws = dir_tokens(sent, c, row)
    fields = [occ for f in ("s", "o") for occ in find_in(sent, c.get(f))]
    l2 = any(any(thing(t) for t in occ) for occ in fields)
    r["literal"] = bool(ws) and l2
    if not ws: r["why"] = "L1 direction word not located"
    elif not l2: r["why"] = "L2 no literal thing"
    for w in ws:
        for rule, H, need_root in bindings(w):
            for occ in fields:
                if (need_root and root_of(occ) == H) or (not need_root and H in occ):
                    r["binding"] = True; r["rule"] = rule; r["word"] = w.text; r["head"] = H.text; return r, sent
    if r["why"] is None: r["why"] = "B no rule binds a claim thing"
    return r, sent
def claims_of(text, nlp):
    cs = dv.v1().extract(text, nlp); rows = dv.read_claims(cs); doc = nlp(text); return doc, cs, rows
def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0.0, c - h), 4), round(min(1.0, c + h), 4)]
if __name__ == "__main__":
    mode = sys.argv[1]; D = json.load(open(DRAW)); drawn = {x["id"] for x in D["claims"]}; nlp = dv._nlp()
    if mode == "dev":
        chain = {}
        for l in open(T / "chain.jsonl"):
            d = json.loads(json.loads(l)["line"]); chain[d["id"]] = d
        cnt = collections.Counter(); ex = []; stories = 0
        for f in sorted((T / "a").glob("*.json"), key=lambda p: hs("dval-dev|" + p.stem)):
            if stories >= 150: break
            a = json.load(open(f)); aid = a["article_line"]["id"]
            l1 = (((chain.get(aid) or {}).get("journal") or {}).get("ids", {}).get("topic") or {}).get("l1")
            if aid in drawn or l1 is None or l1 == FIN: continue
            doc, cs, rows = claims_of(a["text"], nlp); fired = [x for x in rows if x["direction"] != "unknown"]
            if not fired: continue
            stories += 1; row = min(fired, key=lambda r: hs(f"{aid}|{r['i']}")); c = cs[row["i"]]
            res, sent = check(doc, c, row); cnt["n"] += 1; cnt["literal"] += res["literal"]; cnt["binding"] += res["binding"]; cnt["both"] += res["literal"] and res["binding"]; cnt[res["rule"] or res["why"]] += 1
            if len(ex) < 18: ex.append((row["direction"], row["evidence"], c["s"], c["p"], (c["o"] or "")[:60], res["literal"], res["rule"] or res["why"], re.sub(r"\s+", " ", sent.text)[:170] if sent else None))
        print(dict(cnt))
        for e in ex: print(json.dumps(e, ensure_ascii=False))
    elif mode == "score":
        assert not (OUT / "precision.json").exists()
        frozen = json.load(open(OUT / "dval_frozen.json")); assert frozen["card_sha256"] == sha(CARD) and frozen["script_sha256"] == sha(__file__)
        for n, h in D["inputs_sha256"].items():
            if n in ("direction_v1.py", "claims_v1.py", "claims-v1.py", "direction_gate.py"): assert sha(WS / n) == h, n
        cache = {}; items = []
        for x in D["claims"]:
            f = T / "a" / x["trace_file"]; assert sha(f) == x["trace_file_sha256"]
            text = json.load(open(f))["text"]; assert hs(text) == x["article_text_sha256"]
            doc, cs, rows = claims_of(text, nlp); row = rows[x["claim_index"]]; assert row["i"] == x["claim_index"]
            assert hs(json.dumps(row["claim"], sort_keys=True, ensure_ascii=False)) == x["claim_sha256"]
            row_match = hs(json.dumps(row, sort_keys=True, ensure_ascii=False)) == x["claim_row_sha256"]
            res, sent = check(doc, cs[row["i"]], row)
            items.append({"n": x["n"], "id": x["id"], "claim_index": x["claim_index"], "direction": row["direction"], "evidence": row["evidence"], "row_hash_match": row_match, "literal": res["literal"], "binding": res["binding"], "pass": bool(res["literal"] and res["binding"]), "rule": res["rule"], "why_fail": None if res["literal"] and res["binding"] else res["why"]})
        n = len(items); k = sum(i["pass"] for i in items)
        out = {"item": "DVAL", "ref": "T193", "draw_rule": "L3238", "label": "mechanical checks, not truth", "n": n, "pass": k, "pass_share": round(k / n, 4), "wilson95": wilson(k, n), "literal_pass": sum(i["literal"] for i in items), "binding_pass": sum(i["binding"] for i in items),
               "binding_without_literal": sum(i["binding"] and not i["literal"] for i in items), "bar": 0.80, "bar_met": k / n >= 0.80, "by_rule": dict(collections.Counter(i["rule"] for i in items if i["pass"])), "fail_reasons": dict(collections.Counter(i["why_fail"] for i in items if not i["pass"])),
               "row_hash_match": sum(i["row_hash_match"] for i in items), "frozen": frozen, "draw_sha256": sha(DRAW), "written": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "items": items}
        with open(OUT / "precision.json", "x") as f: json.dump(out, f, indent=1)
        print({a: out[a] for a in ("n", "pass", "pass_share", "wilson95", "literal_pass", "binding_pass", "bar_met", "by_rule", "fail_reasons", "row_hash_match")})

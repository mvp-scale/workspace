#!/usr/bin/env python3 -I
"""gen_crosswalk.py: READ-ONLY. Rebuilds the World Engine key list exactly as probes/world-engine/classify.py does
under WE_RULES=rules_v2, asserts 328 keys, adds one `country` row, and writes field_crosswalk_v1.{csv,json} next to this file.
Standard library only. Run:  python3 -I gen_crosswalk.py
Every column that cannot be filled from a named source is written `none` (or `n/a` for the sensitivity rank). Nothing is guessed."""
import ast, csv, json, os, re, sys
from collections import defaultdict

OUT = os.path.dirname(os.path.abspath(__file__))
RULES = "rules_v2"
R = "/workspace/probes/persona/" + RULES
WS = "/workspace/knowledge_pipeline/projects/world-state"
PATHS = {
    "attrs": R + "/dial_attributes.csv", "extra": R + "/dial_attributes_extra.csv", "dials": R + "/dials.csv",
    "iptc": WS + "/specs/iptc_condition_v0.json", "t105": WS + "/runs/pulse/t105/t105_engine_heads.json",
    "budget": "/workspace/data/step1/budget.json", "extract": WS + "/extract.py",
    "clef": "/workspace/data/newsreader/labels/clef-q4km.jsonl", "clefmeta": "/workspace/data/newsreader/labels/clef-q4km.meta.json",
}
# exact key names copied from classify.py:11 (EXTRA) and probes/persona/world_model.py:72-74 (GENRE, SCOPE); checked against classify.py text below
GENRE = ["happened", "announced", "opinion", "forecast"]
SCOPE = ["national", "local", "new"]
EXTRA = ["us_focus", "foreign_focus", "recent"]
# classify.py is read (not imported) and its literal dict keys are compared to the lists above, so a rename there fails this script
def _literal_keys(path, name):
    for n in ast.parse(open(path, encoding="utf-8").read()).body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id == name:
            return n.lineno, list(ast.literal_eval(n.value))
    raise SystemExit("not found: %s in %s" % (name, path))
CL = "/workspace/probes/world-engine/classify.py"; WM = "/workspace/probes/persona/world_model.py"
EXTRA_LINE, ek = _literal_keys(CL, "EXTRA"); assert ek == EXTRA, ("classify.py EXTRA changed", ek)
GENRE_LINE, gk = _literal_keys(WM, "GENRE"); assert gk == GENRE, ("world_model GENRE changed", gk)
SCOPE_LINE, sk = _literal_keys(WM, "SCOPE"); assert sk == SCOPE, ("world_model SCOPE changed", sk)

def read_csv(path):
    """rows with their physical line number in the file (header = line 1)"""
    with open(path, encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f); rows = []
        for r in rd: r["_line"] = rd.line_num; rows.append(r)
    return rows

# ---- keys, as classify.py:12-22 -------------------------------------------------
attr_rows = [dict(r, _file="dial_attributes.csv") for r in read_csv(PATHS["attrs"])]
extra_rows = [dict(r, _file="dial_attributes_extra.csv") for r in read_csv(PATHS["extra"])]
rows = [r for r in attr_rows if r["attribute"] != "todo"] + extra_rows           # classify.py:13
idx = defaultdict(list)
for r in rows: idx[(r["dial_id"], r["direction"])].append(r)                      # classify.py:14
keys = []                                                                          # classify.py:17-22: (key, kind, row)
for (d, dirn), lst in idx.items():
    for ai, r in enumerate(lst):
        keys.append(("a|%s|%s|%d|0" % (d, dirn, ai), "a", r, 0)); keys.append(("a|%s|%s|%d|1" % (d, dirn, ai), "a", r, 1))
keys += [("g|" + k, "g", None, None) for k in GENRE] + [("s|" + k, "s", None, None) for k in SCOPE] + [("x|" + k, "x", None, None) for k in EXTRA]
assert len(keys) == 328, "expected 328 engine keys under %s, got %d" % (RULES, len(keys))
assert len({k[0] for k in keys}) == 328, "duplicate keys"

# ---- lookups --------------------------------------------------------------------
dials = {r["id"]: r for r in read_csv(PATHS["dials"])}
iptc_rows = {r["condition"]: r for r in json.load(open(PATHS["iptc"], encoding="utf-8"))["rows"]}
t105 = json.load(open(PATHS["t105"], encoding="utf-8"))
T105_DIALS = set(t105["headline_teaser"]["dials"]); assert len(T105_DIALS) == 11, T105_DIALS
budget = json.load(open(PATHS["budget"], encoding="utf-8"))
PERKEY = budget["per_key"]      # 78 dial|direction cells; per_key[cell]["rank"] = rank at TPR .4 / FPR .01 (sensitivity.py:12); per_key[cell]["d"]["rank"] = rank under limit d
# change words: extract.py COND (five change types), read by ast, never imported
def _cond():
    for n in ast.parse(open(PATHS["extract"], encoding="utf-8").read()).body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id == "COND":
            return n.lineno, ast.literal_eval(n.value)
COND_LINE, COND = _cond()
CHANGE_WORDS = sorted({w for _, ws in COND.values() for w in ws.split()})
# my rule words (not from any file): quantity words and amount/date nouns
QTY = {"amount", "number", "numbers", "rate", "rates", "level", "levels", "price", "prices", "cost", "costs", "percent", "share", "count", "volume", "size", "wage", "wages", "pay", "income", "earnings"}
VALIDATOR_NOUNS = {"amount", "amounts", "date", "dates", "deadline", "fine", "fines", "fee", "fees", "quota", "budget", "deficit", "debt", "percent", "total", "sum"}
def _forms(w):  # the word and its regular inflections (rise -> rises, rising, rised; fall -> falls, falling)
    b = w[:-1] if w.endswith("e") else w
    return {w, w + "s", w + "es", w + "d", w + "ed", w + "ing", b + "ing", b + "ed", b + "es"}
def _hit(tok, w): return tok in _forms(w)
def _toks(t): return re.findall(r"[a-z]+", (t or "").lower())
def match(text, words):
    ts = _toks(text); return sorted({w for w in words for t in ts if _hit(t, w)})

EXPLICIT = {"up": {"up", "more", "higher", "longer", "faster", "greater", "worse"}, "down": {"down", "less", "lower", "fewer", "shorter", "slower"}}   # mine: words that state a direction in a definition
def tool_for(attribute, definition, direction):
    """The tool-column rule alone (pure; testable from three strings). validator: the attribute names an amount/date noun.
    change-lexicon+dial-noun: (a) a COND change word whose polarity (extract.py COND: rising/expanded = up, falling = down) equals the row's direction, or
    (b) a neutral COND word (delayed, disrupted) or a quantity word AND the definition states the row's direction explicitly (EXPLICIT). Else none. Returns (tool, signal)."""
    pol = {w: d for d, ws in COND.values() for w in ws.split()}
    cw = match(definition, CHANGE_WORDS); qw = match(definition, QTY); vw = match(attribute, VALIDATOR_NOUNS)
    ok = [w for w in cw if pol[w] == direction]; neutral = [w for w in cw if pol[w] == "none"]; wrong = [w for w in cw if pol[w] not in (direction, "none")]
    expl = [t for t in _toks(definition) if t in EXPLICIT.get(direction, ())]
    if vw: return "validator", "attribute names an amount/date noun: " + ",".join(vw)
    if ok: return "change-lexicon+dial-noun", "change word matching direction %s: %s" % (direction, ",".join(ok))
    if (neutral or qw) and expl: return "change-lexicon+dial-noun", "neutral/quantity word %s with explicit direction word %s" % (",".join(neutral + qw), ",".join(expl))
    why = "no change word with direction %s" % direction + ("; opposite-polarity word(s) ignored: " + ",".join(wrong) if wrong else "") + ("; quantity/neutral word(s) without explicit direction: " + ",".join(neutral + qw) if (neutral or qw) else "")
    return "none", why

# truth sources: outside gold only where a public set scores the thing the tool does (the cited ledger lines say what)
def truth_for(kind, key, tool, head):
    if kind == "a" and head == "t105-dial-head":
        return "agreement:clef-q4km", "t105 note: reference is Clef's stored reading, agreement not accuracy"
    if kind == "g" and key in ("g|opinion", "g|happened"):
        return "agreement:clef-q4km", "no outside score for this row: CheckThat AUC 0.791 (L2795) was measured on the sentence function head (function_head_v1), not on this row's tool or head"
    if kind == "g": return "agreement:clef-q4km", "no outside set for announced / forecast"
    if kind == "a": return "none-PROVISIONAL", "no outside set for conditions (fable-migration-plan.md section 2 part F)"
    return "none-PROVISIONAL", "no outside set found"

out = []
for key, kind, r, wi in keys:
    base = {"key": key, "teacher": "clef-q4km", "iptc": "none", "grounding_series": "none", "resource_id": "none", "dial_kind": "none", "dial": "none", "direction": "none", "sensitivity_rank": "n/a", "sensitivity_rank_d": "n/a", "tool_signal": ""}
    if kind == "a":
        d, dirn = r["dial_id"], r["direction"]; dl = dials.get(d)
        base.update(field=r["attribute"], dial=d, direction=dirn)
        if dl: base.update(dial_kind=dl["kind"], resource_id=dl["resource_id"] or "none", grounding_series=dl["grounding_series"] or "none")
        else: base.update(dial_kind="none", resource_id="none", grounding_series="none")   # dial absent from dials.csv (news_overload)
        ir = iptc_rows.get(d)
        if ir: base["iptc"] = ";".join("%s:%s" % (x["code"], x["name"]) for x in ir["iptc"]) or "none"
        tool, sig = tool_for(r["attribute"], r["definition"], dirn)
        head = "t105-dial-head" if d in T105_DIALS else "none"
        pk = PERKEY.get("%s|%s" % (d, dirn))
        if pk: base["sensitivity_rank"] = pk["rank"]; base["sensitivity_rank_d"] = pk["d"]["rank"]
        ts, tc = truth_for("a", key, tool, head)
        ev = "%s:%d (wording %d of rows; classify.py:12-22); tool: extract.py:%d COND + this script's QTY/VALIDATOR_NOUNS; head: t105_engine_heads.json dials; truth: direction_v1.py:14 / L2895" % (r["_file"], r["_line"], wi + 1, COND_LINE)
        hv = "head: t105_engine_heads.json dial %s" % d if head != "none" else "head: none"
        tv = "truth: Clef agreement, t105_engine_heads.json note" if ts.startswith("agreement") else "truth: none"
        tl = "tool: extract.py:%d COND + generator QTY/VALIDATOR_NOUNS (%s)" % (COND_LINE, sig) if tool != "none" else "tool: none (%s)" % sig
        if tool == "change-lexicon+dial-noun": tc += "; direction words only: SENTiVENT 0.859 (L2895) is direction on finance text, internal scoring only (L1727), not truth for this key"
        ev = "%s:%d (wording %d; classify.py:12-22); %s; %s; %s" % (r["_file"], r["_line"], wi + 1, tl, hv, tv)
        base.update(tool=tool, tool_signal=sig, head=head, truth_source=ts, truth_caveat=tc, evidence=ev)
    elif kind == "g":
        nm = key[2:]; base.update(field="genre:" + nm, tool="story-type-map", tool_signal="engine G|happened/announced -> fact, opinion -> opinion, forecast -> forecast (t101_engine_shadow.py:7, specs/world_state_v1.json:16)", head="v6b-story-type")
        ts, tc = truth_for("g", key, "story-type-map", "v6b-story-type"); base.update(truth_source=ts, truth_caveat=tc,
            evidence="world_model.py:%d GENRE; classify.py:20; head runs/expert1/expert1_v6b_student.pkl via expert1_runtime.py:17; truth: Clef agreement only, reference key g| in P of data/newsreader/labels/clef-q4km.jsonl; no outside score for this row" % GENRE_LINE)
    elif kind == "s":
        base.update(field="scope:" + key[2:], tool="none", head="none", tool_signal="no recipe found", truth_source="none-PROVISIONAL", truth_caveat="no outside set found",
            evidence="world_model.py:%d SCOPE; classify.py:20; no tool or head found in the files read" % SCOPE_LINE)
    else:
        nm = key[2:]
        if nm == "recent": base.update(field="focus-recency:recent", tool="date-arith", tool_signal="published vs read_at (chain.jsonl fields, val-H5 Part 1 table)")
        else: base.update(field="focus-recency:" + nm, tool="none", tool_signal="focus derivable from the place linker (val-H5: not verified)")
        base.update(head="none", truth_source="none-PROVISIONAL", truth_caveat="no outside set found", evidence="classify.py:%d EXTRA; classify.py:20" % EXTRA_LINE)
    base["status"] = "tool-recipe-named" if base["tool"] != "none" else "head-only" if base["head"] != "none" else "teacher-only" if base["teacher"] != "none" else "none"
    out.append(base)
# country row (asked separately: classify.py:40-58)
out.append({"key": "country", "field": "country", "dial": "none", "direction": "none", "dial_kind": "none", "resource_id": "none", "grounding_series": "none", "iptc": "none",
    "tool": "place-linker", "tool_signal": "structure_pack.link_place (named in fable-migration-plan.md section 2 part A; not read by this script)", "head": "none",
    "teacher": "none", "truth_source": "none-PROVISIONAL", "truth_caveat": "no labelled country file found in data/newsreader/labels (clef-q4km.jsonl P has 328 keys, no country); country is not stored in reads.jsonl (val-H5 Part 1 (d))",
    "status": "tool-recipe-named", "sensitivity_rank": "n/a", "sensitivity_rank_d": "n/a", "evidence": "classify.py:40-58 ask_country_detailed; countries_world100.csv (100 rows)"})
rows_out = out
assert len(rows_out) == 329, len(rows_out)

COLS = ["key", "field", "dial", "direction", "dial_kind", "resource_id", "grounding_series", "iptc", "tool", "tool_signal", "head", "teacher", "truth_source", "truth_caveat", "status", "sensitivity_rank", "sensitivity_rank_d", "evidence"]
with open(OUT + "/field_crosswalk_v1.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows({c: o[c] for c in COLS} for o in rows_out)
# key_order_check: generated list (a| g| s| x|, country excluded) vs the first record's P keys in clef-q4km.jsonl (read-only, first line only); exit 2 on any mismatch
def key_order_check():
    first = json.loads(open(PATHS["clef"], encoding="utf-8").readline()); got = [o["key"] for o in rows_out if o["key"] != "country"]; want = list(first["P"])
    if got != want:
        print("key_order_check FAIL: same set=%s, same order=%s, generated %d vs P %d" % (set(got) == set(want), False, len(got), len(want)), file=sys.stderr); sys.exit(2)
    return "ok (328 keys, same set and same order)"
KOC = key_order_check()
meta = {"rules": RULES, "n_rows": len(rows_out), "n_engine_keys": 328, "sources": PATHS, "budget_per_key_holds": "78 dial|direction cells, each with rank (TPR .4/FPR .01 ordering, sensitivity.py:12) and d.rank (limit d); not per question key, so the two wordings and all attributes of a cell share a rank",
        "tool_rules_mine": {"QTY": sorted(QTY), "VALIDATOR_NOUNS": sorted(VALIDATOR_NOUNS), "CHANGE_WORDS_from": "extract.py:%d COND" % COND_LINE}, "status_meaning": "tool-recipe-named = a recipe is NAMED for the key and is UNSCORED until rounds I4/I5 (captain plan); it is not coverage", "columns": COLS}
json.dump({"meta": meta, "rows": [{c: o[c] for c in COLS} for o in rows_out]}, open(OUT + "/field_crosswalk_v1.json", "w", encoding="utf-8"), indent=1)

# ---- summary ----------------------------------------------------------------------
n = len(rows_out)
def share(pred): c = sum(1 for o in rows_out if pred(o)); return "%d/%d = %.1f%%" % (c, n, 100.0 * c / n)
from collections import Counter
print("key_order_check: " + KOC); print("rules: %s" % RULES); print("total rows: %d (328 engine keys + country)" % n)
print("tool=none: " + share(lambda o: o["tool"] == "none")); print("head=none: " + share(lambda o: o["head"] == "none"))
print("truth_source=none-PROVISIONAL: " + share(lambda o: o["truth_source"] == "none-PROVISIONAL"))
print("tool=none AND head=none: " + share(lambda o: o["tool"] == "none" and o["head"] == "none"))
print("status counts: " + json.dumps(dict(Counter(o["status"] for o in rows_out)), sort_keys=True))
print("tool counts: " + json.dumps(dict(Counter(o["tool"] for o in rows_out)), sort_keys=True))
print("truth_source counts: " + json.dumps(dict(Counter(o["truth_source"] for o in rows_out)), sort_keys=True))
print("sensitivity_rank filled: " + share(lambda o: o["sensitivity_rank"] != "n/a"))
print("wrote %s/field_crosswalk_v1.csv and .json" % OUT)

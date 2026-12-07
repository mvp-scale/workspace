"""sighting_store (ledger T195, round I7): an append-only log of repeat sightings, built from TRACE inputs (chain.jsonl, the window's G4 store, the journal) and never from the sealed knowledge.json.
Row = one sighting: kind story | assertion | contested | capability. Every row carries language, date_kind and owner (or the literal 'owner unknown'); the writer REFUSES a row missing any of the three (absent, None or empty).
The literal 'unknown' is a recorded value, not a gap: language is 'unknown' on every row because the pipeline has no language check (plan B.2: criterion NOT MET for language, no tool added). stats() counts the unknowns so the miss stays visible.
Row id (`key`) = sha256 of [window label, kind, ref, art, sub]: content only, no clock, no absolute path, so a replay writes 0 new rows. CPU only, no model, no network. Default log: <this folder>/runs/sighting/sighting_log.jsonl (git-ignored)."""
import os, sys, json, hashlib, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
NEED = ("language", "date_kind", "owner"); SCHEMA = 1
DEFAULT_LOG = os.path.join(HERE, "runs", "sighting", "sighting_log.jsonl")
def window_label(trace):
    """a folder-independent name for the window: the parent folder of .../trace (e.g. runs-e2e-101), else the folder's own name"""
    t = os.path.abspath(trace); return os.path.basename(os.path.dirname(t)) if os.path.basename(t) == "trace" else os.path.basename(t)
def row_key(r): return hashlib.sha256(json.dumps([r.get(k) for k in ("window", "kind", "ref", "art", "sub")], ensure_ascii=False).encode()).hexdigest()
def missing(r): return [f for f in NEED if r.get(f) is None or (isinstance(r.get(f), str) and not r[f].strip())]
class SightingLog:
    """append-only JSONL. add(rows) -> (new, refused, already_there); a row missing language, date_kind or owner is refused and never written; a row whose key is there is not written again."""
    def __init__(self, path):
        self.path = path; self.keys = set()
        if os.path.exists(path):
            for l in open(path, encoding="utf-8"):
                if l.strip(): self.keys.add(json.loads(l)["key"])
    def add(self, rows):
        new = refused = dup = 0; buf = []
        for r in rows:
            if missing(r): refused += 1; continue
            k = row_key(r)
            if k in self.keys: dup += 1; continue
            self.keys.add(k); buf.append(json.dumps({**r, "key": k, "v": SCHEMA}, sort_keys=True, ensure_ascii=False) + "\n"); new += 1
        if buf:
            os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
            with open(self.path, "a", encoding="utf-8") as f: f.writelines(buf); f.flush(); os.fsync(f.fileno())
        return new, refused, dup
def read_rows(path, window=None):
    out = []
    if os.path.exists(path):
        for l in open(path, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                if window is None or r.get("window") == window: out.append(r)
    return out
def stats(rows):
    """per-field counts for the record: rows lacking a field (must be 0) and rows carrying the recorded value 'unknown' / 'owner unknown'"""
    return {"rows": len(rows), "rows_lacking_a_field": sum(bool(missing(r)) for r in rows), "language_unknown": sum(r.get("language") == "unknown" for r in rows), "date_kind_unknown": sum(r.get("date_kind") == "unknown" for r in rows), "owner_unknown": sum(r.get("owner") == "owner unknown" for r in rows)}
def read_chain_lang(chain):
    """chain.jsonl -> {item id: language} ONLY where the traced line itself carries a language value (line.language or line.input.language); nothing is inferred. No such field is known to exist (grep of the stage code found none), so this returns {} on current data and the rows say 'unknown'."""
    out = {}
    for ln in open(chain, encoding="utf-8"):
        if not ln.strip(): continue
        l = json.loads(json.loads(ln)["line"])
        if l.get("state") != "traced": continue
        inp = l.get("input") if isinstance(l.get("input"), dict) else {}
        v = l.get("language") or inp.get("language")
        if v and isinstance(v, str): out[l["id"]] = v
    return out
def rows_of(window, trace_items, journal_items, stores, edges, pairs, lang_of=None):
    """-> list of rows. trace_items / journal_items = consolidate.load_trace / load_journal results; stores = consolidate.load_g4 results; edges = consolidate edges (assertion kind used); pairs = the kept contested pairs (slow_consolidate.contested_pairs or the knowledge body's `contested`)."""
    import consolidate as C
    lang_of = lang_of or {}; items_all = list(trace_items) + list(journal_items); ST = C.Stories(list(items_all), stores); C.owner_of("")
    tr = {i["id"]: i for i in trace_items}; jr = {i["id"]: i for i in journal_items}
    def meta(art, pub):
        if (tr.get(art) or {}).get("day"): dk = "published"          # chain line's published date (live_trace stage record)
        elif (jr.get(art) or {}).get("day"): dk = "journal_day"      # journal.py row day: its origin is not checked here, so it is named apart
        elif (ST.arts.get(art) or {}).get("day"): dk = "g4_store_day"
        else: dk = "unknown"
        return {"language": lang_of.get(art) or "unknown", "date_kind": dk, "owner": C._OWN[0].get(pub) or "owner unknown"}
    A = [e for e in edges if e["kind"] == "assertion"]; by_id = {e["id"]: e for e in A}; rows = []
    for it in sorted(trace_items, key=lambda x: x["id"]):
        k = it.get("keys") or {}
        rows.append({"window": window, "kind": "story", "ref": it["id"], "art": it["id"], "sub": "", "pub": it.get("source"), "day": it.get("day"), "title_key": k.get("title"), "prefix_key": k.get("prefix"), **meta(it["id"], it.get("source"))})
    for e in A:
        for n, s in enumerate((e.get("independent") or {}).get("sources") or []):   # one row per (assertion, independent source, article)
            for a in s["arts"]:
                rows.append({"window": window, "kind": "assertion", "ref": e["id"], "art": a, "sub": "src%d" % n, "anchor": e.get("anchor"), "pub": s["pub"], "source_owner": s["owner"], "day": ST.day(a), **meta(a, s["pub"])})
    for c in pairs:
        for side in ("a", "b"):
            for art in sorted({f["art"] for f in by_id[c[side]]["fragments"]}):
                pub = ST.pub(art); rows.append({"window": window, "kind": "contested", "ref": c[side], "art": art, "sub": "%s|%s|%s" % (c["a"], c["b"], c["kind"]), "pub": pub, "day": ST.day(art), **meta(art, pub)})
    caps = {}
    for art, it in ST.by.items():
        for c in it.get("caps") or []: caps[(c["id"], art)] = (it.get("area"), it.get("source"))
    for cid, m in C.open_caps(ST, edges).items():
        for art, pub in m["arts"].items(): caps.setdefault((cid, art), ((ST.by.get(art) or {}).get("area"), pub))
    for (cid, art), (area, pub) in sorted(caps.items()):
        rows.append({"window": window, "kind": "capability", "ref": cid, "art": art, "sub": area or "", "area": area, "pub": pub, "day": ST.day(art), **meta(art, pub)})
    return rows
def counters(rows):
    """the four knowledge counters from log rows ONLY -> {name: set of ids}. new = assertion ids; reinforced = assertions with >= 2 distinct source owners; contested = ids on a side of a kept pair; bridging = capabilities seen in >= 2 areas."""
    own = collections.defaultdict(set); new = set(); con = set(); cap = collections.defaultdict(set)
    for r in rows:
        if r["kind"] == "assertion":
            new.add(r["ref"])
            if r.get("pub"): own[r["ref"]].add(r.get("source_owner"))
        elif r["kind"] == "contested": con.add(r["ref"])
        elif r["kind"] == "capability" and r.get("area"): cap[r["ref"]].add(r["area"])
    return {"new": new, "reinforced": {e for e, o in own.items() if len(o) >= 2}, "contested": con, "bridging": {c for c, a in cap.items() if len(a) >= 2}}

"""T286: run the pipeline's Read + Extract tools on the 206 ECB+ test docs, offline, CPU only.
Run (see report.md): cd projects/world-state && CUDA_VISIBLE_DEVICES= HF_HUB_OFFLINE=1 unshare -n <venv python> -I -B <this file>
Reuses (not rewritten): extract.py (spaCy NER + place_country), scan_gate.scan, facts_lib.facts_for/quarantine, span_rules.spans.
Output: one JSON per doc in OUT; no article text is written (ids, types, char offsets, lengths only)."""
import sys, os, json, re, time, hashlib, collections, pathlib
WS = "/workspace/knowledge_pipeline/projects/world-state"; os.chdir(WS); sys.path.insert(0, WS)
FIX = "/workspace/knowledge_pipeline/simulation/fixtures/knowledge/"; OUT = pathlib.Path("/workspace/data/probe-runs-v2/t286-ecbplus-tools")
t0 = time.time()
import extract as EX, scan_gate as SG, facts_lib as FL, span_rules as SR
EX.init()   # loads spaCy en_core_web_sm (with NER) + GeoNames tables, as extract.py does
docs = [d for d in json.load(open(FIX + "ecbplus-docs.json"))["docs"] if d["split"] == "test"]
OUT.mkdir(parents=True, exist_ok=True)
ANCHOR = "2026-01-01T00:00:00Z"   # ECB+ docs carry no publish date; same default live_trace.py uses
tot = collections.Counter(); per_doc = {}
for d in docs:
    text = " ".join(d["sentences"]); M = []   # Read: document text = its mention sentences joined by one space (no title, no cap)
    doc = EX.nlp(text); ents = [(x.text.strip(), x.label_, x.start_char, x.end_char) for x in doc.ents]
    explicit = {EX.ALIAS.get(re.sub(r"^the ", "", e[0], flags=re.I)) or EX.ctry.get(re.sub(r"^the ", "", e[0], flags=re.I)) for e in ents if e[1] in ("GPE", "LOC", "FAC")} - {None}
    for nm, lab, a, b in ents:
        m = {"type": "ner:" + lab, "tool": "spacy-ner", "s": a, "e": b}
        if lab in ("GPE", "LOC", "FAC"): m["country"] = EX.place_country(nm, "", explicit)[0]
        M.append(m)
    spots, _ = SG.scan(text, ANCHOR); M += [{"type": "scan:" + s[2], "tool": "scan_gate", "s": s[0], "e": s[1]} for s in spots]
    ff = FL.facts_for(text, ANCHOR); kept, _held = FL.quarantine(ff[0], text); M += [{"type": "fact:" + f["kind"], "tool": "facts_lib", "s": f["s"], "e": f["e"], "status": f["status"]} for f in kept]
    sp = SR.spans(text, ANCHOR); skept, _ = FL.quarantine(sp, text); M += [{"type": "span:" + x["kind"], "tool": "span_rules", "s": x["s"], "e": x["e"]} for x in skept]
    M.sort(key=lambda m: (m["s"], m["e"], m["type"]))
    rec = {"id": d["id"], "n_chars": len(text), "n_sentences": len(d["sentences"]), "text_sha256": hashlib.sha256(text.encode()).hexdigest(), "mentions": M}
    (OUT / (d["id"] + ".json")).write_text(json.dumps(rec, ensure_ascii=False)); c = collections.Counter(m["type"] for m in M); tot.update(c); per_doc[d["id"]] = (text, ents)
files = sorted(OUT.glob("*.json")); sha = hashlib.sha256("".join(f"{f.name}  {hashlib.sha256(f.read_bytes()).hexdigest()}\n" for f in files).encode()).hexdigest()
sha_names = hashlib.sha256("".join(f.name + "\n" for f in files).encode()).hexdigest()
# Agreement with the gold ENTITY list in the fixture (ents = 'kind:name', no offsets): exact lower-case string match of NER spans. NOT the L2953 rule.
gold = tp = pred = 0; gl = 0
for d in docs:
    g = {e.split(":", 1)[1].lower() for e in d["ents"]}; p = {e[0].lower() for e in per_doc[d["id"]][1]}; gold += len(g); pred += len(p); tp += len(g & p)
print(json.dumps({"docs_with_file": len(files), "docs": len(docs), "mentions_total": sum(tot.values()), "per_type": dict(sorted(tot.items())), "folder_listing_sha256_names": sha_names, "folder_listing_sha256_name_plus_filehash": sha,
  "gold_event_mentions_L2953": 1780, "entity_string_match_counts_NOT_A_SCORE": {"gold_unique_entity_strings": gold, "ner_unique_strings": pred, "exact_match": tp}, "elapsed_s": round(time.time() - t0, 1)}, indent=1))

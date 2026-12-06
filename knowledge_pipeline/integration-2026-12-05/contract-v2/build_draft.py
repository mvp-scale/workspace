#!/usr/bin/env python3
"""C2B: build the contract v2.0 DRAFT folder from released v1.0 plus the seven run-time stages and the C2A inventory.
Writes only contract-v2/draft/. Never touches .ledger.   python3 build_draft.py"""
import json, pathlib, re, shutil
import yaml

H = pathlib.Path(__file__).resolve().parent; KP = H.parents[1]; V1 = KP / ".ledger" / "contract" / "v1.0"
D = H / "draft"; C = D / "contract"
WS = "projects/world-state/"


class Q(str): pass
yaml.add_representer(Q, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s, style='"'))


def flow(d): return "{" + ", ".join("%s: %s" % (k, json.dumps(v, ensure_ascii=False)) for k, v in d.items()) + "}"


STAGES = [  # id, name, question, goal, domain id, domain name, domain goal, definition, capabilities
    ("read", "Read", "What came in, from where, and may we use it?", "Every item is resident text with a source record.", "D09", "Intake record",
     "Each item enters once with its source, time, hash and permission", "Holds items and source envelopes from any adapter. Not what the text says.", ["source-intake"]),
    ("understand", "Understand", "What kind of item is this?", "Each item is placed by topic, function and condition, or the pipeline says it cannot place it.", "D10", "Item reading",
     "Every item gets per-field readings with a confidence or an abstention", "Holds sparse and encoder readings per item. Not the facts inside it.", ["item-classification"]),
    ("extract", "Extract", "What does the text state, and about whom?", "Spans, assertions and entities point back to the exact words.", "D11", "Evidence record",
     "Every statement kept can be followed to its source characters", "Holds spans, dates, places, assertions and entities of one item. Not links between items.",
     ["structural-scan", "assertion-extraction", "entity-resolution"]),
    ("connect", "Connect", "What supports, contradicts or repeats this?", "Statements are linked across items with their evidence, and the ontology changes only by rule.", "D12", "Connected evidence",
     "Linked observations keep their sources, conflicts and identities", "Holds observation, assertion and concept layers and ontology revisions. Not narratives.", ["evidence-alignment", "ontology-evolution"]),
    ("knowledge", "Knowledge", "What is developing, and how has it changed?", "Developments and concepts are carried across windows with stable ids.", "D13", "Developments",
     "What is going on is grouped, named and carried forward", "Holds developments, ladder placements and concepts over windows. Not the state of a resource.", ["developments", "concept-ladder"]),
    ("world-state", "World state", "What is the state of each tracked resource now?", "Each resource shows its state, its evidence and how fresh and covered it is.", "D14", "Resource state",
     "A resource's state is shown only with the evidence that moves it", "Holds resource rows, pressure, novelty, conflict, uncertainty and ranking. Not advice.", ["resource-state", "relevance-ranking"]),
    ("decision", "Decision", "What can we answer, and what must we leave open?", "Every field answers, is marked provisional, or abstains with a reason, and every answer shows its claims.", "D15", "Answers",
     "Each answer carries its outcome, reason and sources", "Holds per-field outcomes, answers and their rendering. Not the evidence itself.",
     ["decide-or-abstain", "answer-render", "meaning-projection", "reader-state"]),
]
# capability: name, definition, tier, status, truth, files, measured, goals[(slug, title, why, [acceptance])]
CAPS = {
 "source-intake": ("Source intake", "take in items from any authorised source with their source record", "v2 must", "PROVISIONAL", "structural checks only",
   [WS + "live_trace.py", WS + "journal.py", WS + "source_adapters.py"], "no outside truth; structural pass on 64 items (L3021)",
   [("record", "Every item carries its source, times, text hash and permission", "without it nothing downstream can be traced",
     ["100% of traced items have publisher, time and text hash (00 section 14, provenance)", "A missing language, tenant or permission value is shown as missing, never filled by default"]),
    ("replay", "The same input gives the same record in any chunking", "a record that depends on delivery cannot be replayed",
     ["Same bytes in 1 KiB, 64 KiB and whole-file chunks give identical output (00 section 12, T10)"])]),
 "item-classification": ("Item classification", "place each item by topic, function, condition and direction on CPU, sparse first, encoder where needed", "v2 must", "weak",
   "public datasets per field, where one is on disk",
   [WS + "live_trace.py", WS + "expert1_runtime.py", WS + "reranker.py", WS + "direction_v1.py", WS + "route.py"],
   "reproduced 12-05 (foundation/f5.md): topic top-1 0.696; function AUC 0.791, bar 0.85 not met; factuality balanced accuracy 0.56 to 0.63, bar 0.80; direction 0.859 on finance text; time and novelty have no model",
   [("placed", "Each field reads every item or abstains with a reason", "a silent default reads as a finding",
     ["Per field: precision, recall, coverage, calibration and abstention on a public truth set, or the words no public truth on disk (00 section 14, classification)",
      "A bar is stated before the run; recorded bars stay: function AUC 0.85, factuality balanced accuracy 0.80 (L2795)",
      "100% of abstentions carry a reason text (F4 failed this on 12-05)"]),
    ("speed", "The per-item chain stays on CPU inside its budget", "the reader has to keep up with the stream",
     ["p50 at most 300 ms and p90 at most 600 ms per story with no model server and no network (L2898 budget; provisional)"])]),
 "structural-scan": ("Structural scan", "find spans, clause cues, dates, places and entity candidates with offsets", "v2 must", "PROVISIONAL", "GeoNames for places; none for dates and spans",
   [WS + "scan_gate.py", WS + "span_rules.py", WS + "structure_pack.py", WS + "rust_pulse/src"],
   "places: contained-name mislinks 0, 122 of 125 names answered with one country (L2852, reproduced 12-05); dates and spans never measured",
   [("offsets", "Every span resolves to the exact source characters", "evidence that cannot be pointed at is not evidence",
     ["100% of spans resolve to an item id and character offsets holding the quoted words", "10 MiB scan time is measured and reported (00 section 14; no bar yet, provisional)"])]),
 "assertion-extraction": ("Assertion extraction", "turn clauses into subject, predicate, object statements with qualifiers such as denial and forecast", "v2 must", "weak", "CaRB",
   [WS + "claims_v1.py", WS + "claims_units.py", WS + "facts_lib.py"],
   "CaRB test F1 0.563, in-house scorer, official matcher not on disk (L2863, reproduced 12-05)",
   [("claims", "Statements keep who said what, with denial, forecast and attribution", "a prediction read as an event is a false claim",
     ["F1 on CaRB test with the scorer named; unseen-name split reported (00 section 14, open-world extraction)",
      "Cases T03 (forecast) and T04 (denial) of 00 section 12 keep their qualifier"])]),
 "entity-resolution": ("Entity resolution", "type entities and decide which mentions are the same thing", "v2 must", "weak", "Few-NERD for types; Wikidata cache for identity (cannot settle short names)",
   [WS + "fewnerd_typing.py", WS + "g4_align.py", WS + "wikidata_cache.py"],
   "types: Few-NERD test F1 0.713 coarse, 0.566 fine (L2883); identity: alias conflict rate 0.904 on a frozen 11-21 merge list (L2885)",
   [("typed", "Entities, seen or unseen, are typed and their identity is shown as settled or open", "a wrong merge poisons every link after it",
     ["Type F1 on Few-NERD with unseen names reported", "Identity is scored against an outside identity set before any merge is shown as settled (none on disk: provisional)"])]),
 "evidence-alignment": ("Evidence alignment", "link statements across items into support, conflict and repetition", "v2 must", "PROVISIONAL", "ECB+ for the fact join; none for contradiction",
   [WS + "fact_join.py", WS + "consolidate.py", WS + "slow_consolidate.py", WS + "slow_clock.py"],
   "fact join ECB+ test F1 0.513, bar 0.49 (L2956, reproduced 12-05); contradictions never measured",
   [("linked", "Linked observations keep every source and every conflict", "a merged claim without its sources is an assertion of our own",
     ["Fact join F1 on ECB+ at or above 0.49 (L2956)", "Copies of one story count as one independent source (00 section 12, T07)", "Replay adds no duplicate evidence member (00 section 14)"]),
    ("replay", "The same inputs give the same sealed files", "knowledge that changes on replay cannot be audited",
     ["Two replays of one window give equal hashes for every sealed file; a model that cannot load stops the run (F2 failed this on 12-05)"]),
    ("private", "Private evidence never reaches a public answer", "one leak ends the trust",
     ["0 unauthorised disclosures in the policy test cases (00 section 14, T09; no tenant scoping in code yet)"])]),
 "ontology-evolution": ("Ontology evolution", "hold unknown terms as provisional and promote them only by rule", "v2 must", "PROVISIONAL", "none on disk",
   [WS + "evolve.py", WS + "lean/Props.lean"], "never measured; 0 promotions recorded (L2881)",
   [("promoted", "A new concept appears only after evidence across windows, and changes keep graph rules", "instant promotion turns noise into structure",
     ["Committed changes satisfy the typed graph invariants (00 section 14; no-cycle rule proved in Props.lean)",
      "Repeated mentions of an unknown term give a provisional concept, not a promotion (00 section 12, T08)",
      "Promotion precision, duplicate concepts and unsupported merges are reported (no bar yet: provisional)"])]),
 "developments": ("Developments", "group connected evidence into what is going on and carry it forward", "v2 must", "weak", "ECB+ document groups",
   [WS + "developments_v0.py", WS + "developments_history.py"],
   "ECB+ F1 0.636 to 0.705 against headline-only 0.740 to 0.778: fails (L3020, L3039, L3043, reproduced 12-05)",
   [("grouped", "Developments group items better than the headline alone", "otherwise the grouping adds nothing",
     ["F1 on ECB+ above the headline-only score on the same split", "At least 90% of development ids survive a reorder with 0 collisions (L3016 control)"])]),
 "concept-ladder": ("Concept ladder", "place developments on a ladder from specific to broad and build concepts", "v2 must", "PROVISIONAL", "none on disk",
   [WS + "ladder_v0.py", WS + "concepts_v0.py"], "never measured; ties decide 45 of 96 placements (L3036)",
   [("placed", "Every placement shows why, and a tie is shown as a tie", "a hidden tie reads as a judgement",
     ["Each placement names its deciding evidence or is marked tied", "A placement bar waits for an outside truth set (none on disk: provisional)"])]),
 "resource-state": ("Resource state", "keep per-resource pressure, change, novelty, conflict and uncertainty from linked evidence", "v2 must", "weak", "Wikipedia Current Events",
   [WS + "ledger_split.py", WS + "resource_truth.py", WS + "resource_rule.py"],
   "event-peak hit rate 0.205 against chance 0.206, recorded bar 0.80: at chance (L2885, L3130, reproduced 12-05); resource list partly from the older consumer's files",
   [("state", "A resource's state is shown with its evidence, coverage and freshness, or as unknown", "a state without evidence is a guess",
     ["Event-peak hit rate against Wikipedia Current Events with chance beside it; recorded bar 0.80 (L2885)",
      "Coverage and freshness are shown as separate numbers", "The resource list is defined from the pipeline's own sources"])]),
 "relevance-ranking": ("Relevance ranking", "order what the reader should see", "later", "weak", "persistence after a freeze",
   ["simulation/check-ranking-hindsight.py"], "no rule beats recency and random (L3119)",
   [("ranked", "The order beats recency and random on items that arrived after a freeze", "otherwise recency is the honest order",
     ["Persistence after a freeze above recency and random, rule stated before the run"])]),
 "decide-or-abstain": ("Decide or abstain", "give each field an answer, a provisional value or an abstention with its reason", "v2 must", "PROVISIONAL", "per field: that field's truth set; rule replay for the decider",
   [WS + "decider.py", WS + "lean/Decide.lean"],
   "decider matches 160 of 160 Lean cases (rule consistency, not accuracy); 12-05 window of 303: 0 answers; change, size and traits not admitted on all (foundation/f4.md)",
   [("outcome", "Every field of every item has an outcome and a reason", "an unexplained blank cannot be trained on",
     ["100% of field outcomes carry a reason text", "An answer is given only by a field that passed its bar; the rest are provisional or abstain",
      "Decider output equals the Lean cases on every case"])]),
 "answer-render": ("Answer and render", "show short answers with their claims, evidence and neighbouring concepts", "v2 must", "PROVISIONAL", "none on disk",
   [WS + "educate.py", "simulation/server.py"], "never measured; pointers resolve on fixtures (L2882, structural)",
   [("sourced", "Every shown statement opens its source sentence", "the reader must be able to check us",
     ["100% of statements in the answer index resolve to an item id and character span holding the quoted words", "Escalations to a model per 1,000 items, with reason and cost, are reported (00 section 14)"])]),
 "meaning-projection": ("Meaning and projection", "state what follows and what is expected, marked as such", "later", "none", "none on disk",
   [], "level 7 blocked in 00.1; forward statements name their speaker 8 of 17 (00.1)",
   [("marked", "Meaning and forecasts are never shown as observed", "inference shown as fact is the worst failure",
     ["Every forward statement names who said it or is not shown"])]),
 "reader-state": ("Reader state", "show what is new to this reader since their last look", "later", "none", "none (deterministic)",
   [], "view across cuts only (L3022); no stored per-reader state",
   [("since", "What changed since the last look is reproducible", "a reader should not re-read the same thing",
     ["The same two cuts give the same list"])]),
}
RUN_GATES = [  # id, stage, side, population, dimension, test, threshold, basis, status
    ("Q30", "read", "exit", "item", "provenance", "accepted items with a valid source record", "100%", "00 section 14", "rule"),
    ("Q31", "read", "exit", "chunk schedules", "consistency", "normalised output across supported chunkings", "identical", "00 section 14; T10", "rule"),
    ("Q32", "understand", "exit", "field", "accuracy", "per-field scores on public truth with coverage and abstention", "the field's bar, stated before the run", "00 section 14", "provisional"),
    ("Q33", "understand", "exit", "item", "validity", "per-item chain latency with no model server and no network", "p50 300 ms, p90 600 ms; p95 and p99 recorded", "L2898", "provisional"),
    ("Q34", "extract", "exit", "span and statement", "provenance", "statements that resolve to source characters", "100%", "00 section 14", "rule"),
    ("Q35", "extract", "exit", "entities and relations", "accuracy", "strict entity F1 and relation F1 including unseen names", "reported; bar per truth set stated before the run", "00 section 14", "provisional"),
    ("Q36", "connect", "exit", "replay", "uniqueness", "duplicate evidence members after replay", "zero", "00 section 14", "rule"),
    ("Q37", "connect", "exit", "answers", "validity", "unauthorised disclosure in policy test cases", "zero", "00 section 14; T09", "rule"),
    ("Q38", "connect", "exit", "ontology change", "consistency", "typed graph invariants on committed changes", "all hold", "00 section 14", "rule"),
    ("Q39", "knowledge", "exit", "developments", "accuracy", "grouping F1 on ECB+ against headline only", "above headline only", "L3020", "provisional"),
    ("Q40", "world-state", "exit", "resource rows", "accuracy", "event-peak hit rate against Wikipedia Current Events", "0.80, chance reported beside it", "L2885", "provisional"),
    ("Q41", "decision", "exit", "field outcome", "completeness", "outcomes carrying a reason", "100%", "foundation-map.md step 4", "rule"),
    ("Q42", "decision", "exit", "case set", "coverage", "the ten cases T01 to T10 run through all stages", "every case shows its expected behaviour; pass or fail printed per case", "00 section 12", "rule"),
    ("Q43", "read", "entry", "item", "validity", "items entering with a named adapter and a permission value", "100%", "00 section 2 G0; section 14", "rule"),
    ("Q44", "understand", "entry", "item", "provenance", "items entering with their Read record id and text hash", "100%", "00 section 14, provenance", "rule"),
    ("Q45", "extract", "entry", "item", "provenance", "items entering with their Read record id and text hash", "100%", "00 section 14, provenance", "rule"),
    ("Q46", "connect", "entry", "statement", "provenance", "statements entering with item id and character span", "100%", "00 section 14, provenance", "rule"),
    ("Q47", "knowledge", "entry", "linked evidence", "provenance", "evidence members entering with their source statements", "100%", "00 section 14, provenance", "rule"),
    ("Q48", "world-state", "entry", "evidence edge", "provenance", "edges entering with a source pointer", "100%", "00 section 14, provenance; L2848", "rule"),
    ("Q49", "decision", "entry", "field input", "completeness", "field inputs entering with a producer name, or marked not attached", "100%", "foundation-map.md step 4", "rule"),
]


def toolchain():
    """every table row of the three inventory parts, with its stage"""
    rows = []
    for part in ["playbook", "stage-code", "kit-proofs-draft", "page-views", "stage-code-g2"]:
        stage, head = None, None
        for n, line in enumerate((H / "parts" / (part + ".md")).read_text().splitlines(), 1):
            if line.startswith("#"):
                m = re.match(r"### (?:Stage: )?(Read|Understand|Extract|Connect|Knowledge|World state|Decision|Cross-stage)", line)
                stage = m.group(1).lower().replace(" ", "-") if m else None; head = None; continue
            if not stage or not line.startswith("|"): head = None if not line.startswith("|") else head; continue
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            if head is None: head = cells; continue
            if set("".join(cells)) <= set("-: "): continue
            rows.append({"stage": stage, "from": "%s.md:%d" % (part, n), **{h: c for h, c in zip(head, cells)}})
    return rows


def main():
    if D.exists(): shutil.rmtree(D)
    (C / "capabilities").mkdir(parents=True); (C / "rules").mkdir()
    shutil.copy(H / "draft-readme.md", D / "README.md")
    for f in sorted((V1 / "capabilities").glob("*.yaml")): shutil.copy(f, C / "capabilities" / f.name)
    shutil.copy(V1 / "rules" / "ledger.yaml", C / "rules" / "ledger.yaml")
    g = C / "capabilities" / "gold-and-agreement.yaml"; t = g.read_text()
    old = '"At least 30 items rated by two independent raters per output, with a 95% interval (D1)"'
    assert old in t and '"Marked provisional while models stand in for people"' in t
    t = t.replace(old, '"Truth comes from a trusted public dataset with its licence recorded, at least 30 items per output, with a 95% interval; no human raters are hired (L192)"')
    t = t.replace('"Marked provisional while models stand in for people"', '"Where only models agree, the result is called agreement and marked provisional"')
    g.write_text(t.replace("a model cannot be judged more exactly than its raters agree", "a model cannot be judged more exactly than its truth set allows"))

    j = (V1 / "journey.yaml").read_text().splitlines()
    s0 = next(i for i, l in enumerate(j) if l.startswith("stages:")); d0 = next(i for i, l in enumerate(j) if l.startswith("domains:"))
    run_s = ["  - " + flow({"id": s[0], "name": s[1], "question": s[2], "goal": s[3]}) for s in STAGES]
    run_d = ["  - " + flow({"id": s[4], "stage": s[0], "name": s[5], "goal": s[6], "definition": s[7], "capabilities": s[8]}) for s in STAGES]
    head = ["# Contract v2.0 DRAFT. Two sides: the seven run-time stages every item passes (the product), then the seven build stages of one model (v1.0, unchanged ids).",
            "definitions:",
            '  stage: "A step an item passes at run time, or a step in the life of one model at build time."',
            '  domain: "A bucket of work inside one stage, named as a noun, never a goal; it holds the records its work produces, first to last."',
            '  capability: "What the pipeline can do inside one domain; it owns its records, and its goals serve the domain goal."',
            '  function: "The way a capability achieves one of its goals."',
            "lifecycle: read, understand, extract, connect, knowledge, world-state, decision (run time); frame, define, teach, train, prove, ship, learn (build time)"]
    (C / "journey.yaml").write_text("\n".join(head + ["stages:"] + run_s + j[s0 + 1:d0] + ["domains:"] + run_d + j[d0 + 1:]) + "\n")

    for cid, (name, definition, tier, status, truth, files, measured, goals) in CAPS.items():
        for f in files: assert (KP / f).exists(), f
        doc = {"id": cid, "name": name, "definition": definition, "tier": tier, "confirmed": None, "status": status, "truth_source": truth,
               "files": files, "measured": measured, "entities": [{"name": name, "note": "the record this capability owns"}],
               "goals": [{"id": "%s.%s" % (cid, s), "title": ti, "why": why, "acceptance": acc, "serves_via": [], "functions": []} for s, ti, why, acc in goals]}
        (C / "capabilities" / (cid + ".yaml")).write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=200))

    q = (V1 / "quality.yaml").read_text().rstrip("\n")
    keys = ["id", "stage", "side", "population", "dimension", "test", "threshold", "basis", "applies_to", "status"]
    add = ["  # run-time gates, new in v2.0 (00 section 14 and the 12-05 foundation checks). The ratchet above applies to them; the 0.8 x agreement formula is a build-side gate (Q25) only."] + ["  - " + flow(dict(zip(keys, r[:8] + ("both", r[8])))) for r in RUN_GATES]
    lines = q.split("\n"); last = max(i for i, l in enumerate(lines) if l.startswith("  - {id: Q"))
    allq = lines[:last + 1] + add + lines[last + 1:]
    v12 = {m.group(1): m.group(2) for m in re.finditer(r"\{id: (Q\d+),.*?truth_source: ([^,}]+)", (KP / "integration-2026-12-03" / "plan" / "contract-v2.0-draft" / "quality.yaml").read_text())}
    ts_new = {"Q30": "validator", "Q31": "replay-equality", "Q32": "none-PROVISIONAL", "Q33": "none-PROVISIONAL", "Q34": "validator", "Q35": "outside-gold:few-nerd-and-carb", "Q36": "validator", "Q37": "validator", "Q38": "validator",
              "Q39": "outside-gold:ecb-plus", "Q40": "none-PROVISIONAL", "Q41": "validator", "Q42": "validator", "Q43": "validator", "Q44": "validator", "Q45": "validator", "Q46": "validator", "Q47": "validator", "Q48": "validator", "Q49": "validator"}
    n_eng = 0; out_q = []
    for l in allq:
        m = re.match(r"  - \{id: \"?(Q\d+)\"?,", l)
        if m:
            t = ts_new.get(m.group(1)) or v12.get(m.group(1), "none-PROVISIONAL")
            if t == "engine-tolerance-d": t = "none-PROVISIONAL"; n_eng += 1
            l = l[:-1] + ", truth_source: " + t + "}"
        out_q.append(l)
    allq.insert(0, "# truth_source (G4, 2026-12-06): validator | outside-gold:<set> | agreement:<model> | replay-equality | none-PROVISIONAL. Q01-Q29 take the 12-03 draft value; a value that rested on the older consumer is not carried and reads none-PROVISIONAL.")
    (C / "quality.yaml").write_text("\n".join([allq[0]] + out_q) + "\n"); print("gates with engine-tolerance-d turned into none-PROVISIONAL:", n_eng)

    ns = {"name": "Knowledge pipeline",
          "statement": "Read a stream of short content in real time on CPU through seven stages, Read, Understand, Extract, Connect, Knowledge, World state and Decision, and keep what it states as claims with their evidence, without the data leaving the machine.",
          "promise": "Every answer shows its sources and whether it is proved, provisional or left open; every part ships with its measured result against outside truth, or the words never measured.",
          "measure": "Per stage: the run-time gates in quality.yaml, on public truth. Per model: the build gates. A weak result is a training event and is shown as such.",
          "positioning": "A fixed chain of tools and small CPU models, not an agent and not a wrapper around a large model. Not dependent on any hosted or large model to read an item.",
          "factory": "The v1.0 promise stands for the build side: small trusted models from teacher labels, with measured accuracy, speed and evidence."}
    (C / "north-star.yaml").write_text("# DRAFT north star, an agent reading of owner words D69 and D70 and CLAUDE.md Goal. The owner edits it before release (T182).\n" + yaml.safe_dump(ns, sort_keys=False, allow_unicode=True, width=200))

    method = {"principle": "Tools first. A validated tool answer meets a field's gate without a student. A head (small trained CPU classifier) only where tools leave a gap. A teacher (large model writing labels) only for what is left. Judges last.",
      "order": ["tool", "head", "teacher", "judge"],
      "rules": [
        {"id": "P1", "rule": "A validated tool answer meets a field's gate without a student.", "source": "playbook 15 rule 2"},
        {"id": "P2", "rule": "A head only where tools leave a gap; a teacher label only for what is left.", "source": "owner direction 2026-12-03"},
        {"id": "P3", "rule": "A judging model reads write-ups, plans and code last; its agreement is reported as agreement, with which one ran; article text never goes to a hosted service.", "source": "D73"},
        {"id": "P4", "rule": "A prediction and a pass line that can fail go in the ledger before every run; the score goes in after; a bar never moves after results.", "source": ".ledger/AGENTS.md rules 9; CLAUDE.md"},
        {"id": "P5", "rule": "No human raters. Truth comes from trusted public datasets with labels. Agreement is never accuracy.", "source": "L192; projects/world-state/lean/PulseDone.lean"},
        {"id": "P6", "rule": "No unattended job over 1 hour; a recorded negative stays a negative.", "source": "CLAUDE.md"},
        {"id": "P7", "rule": "Weak quality is not a blocker: every stage is wired end to end with provisional output.", "source": "L2901; CLAUDE.md"},
        {"id": "P8", "rule": "Any view or plan starts from the full stage list; nothing is narrowed silently.", "source": "CLAUDE.md"}],
      "practice_rules_from_amendments": [
        {"id": "A1", "rule": "A task closes only on cited evidence checked against raw ledger lines; taking over a held task needs the owner's authorisation (D44, D46)."},
        {"id": "A2", "rule": "Needs-you holds only owner calls to action, each with question, options, recommendation and what it unlocks (D44, D45)."},
        {"id": "A3", "rule": "Finished tasks without a verdict are counted apart and never listed as owner actions (D44)."},
        {"id": "A4", "rule": "not-owner, step-order and acceptance-too-long are enforced (D46 to D48; carried by their decision lines)."},
        {"id": "A5", "rule": "Before saying an owner question is open, search the whole ledger for decision lines on the topic."},
        {"id": "A6", "rule": "At session start run kit/live/session_start.py first; run needs_you_audit.py and contract_check.py before listing anything to the owner."}]}
    (C / "method.yaml").write_text("# Method of work, new in v2.0. The ledger tool does not enforce this file; rules/ledger.yaml holds the enforced rules (unchanged from v1.0).\n" + yaml.safe_dump(method, sort_keys=False, allow_unicode=True, width=200))

    rows = toolchain()
    (C / "toolchain.yaml").write_text("# Every tool, technique, model, gate, proof and rule row of the C2A inventory, copied unchanged. A row is a record, not a verified claim: open its source before quoting a figure.\n"
                                      + yaml.safe_dump({"rows": rows}, sort_keys=False, allow_unicode=True, width=200))
    n = {p: sum(r["from"].startswith(p + ".md") for r in rows) for p in ["playbook", "stage-code", "kit-proofs-draft"]}
    print("capabilities", len(list((C / "capabilities").glob("*.yaml"))), "new gates", len(RUN_GATES), "toolchain rows", n)


if __name__ == "__main__": main()

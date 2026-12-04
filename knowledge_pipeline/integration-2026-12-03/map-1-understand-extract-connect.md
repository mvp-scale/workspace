# Map 1: complexity of Understand / Extract / Connect modules

Scope: /workspace/knowledge_pipeline/projects/world-state/ (18 modules) plus /workspace/knowledge_pipeline/simulation/raw-units.py.
Read-only run. No hosted calls, no GPU, no services, no ledger writes, no browser.
Stage labels (Understand, Extract, Connect, Other) are this mapper's reading, not an owner-approved mapping.

## Method and limits
- Line counts: wc -l. Branch lines: count of lines starting with if/elif/for/while/try/except/with. Quoted strings: count of quoted literals of 2+ chars. Const blocks: top-level ALL_CAPS assignments to a list, dict, set or tuple.
- Test refs: number of other .py files in simulation/ or world-state/ that name the module. This counts mentions, not measured coverage; no coverage tool was run.
- Ledger: grep of /workspace/knowledge_pipeline/.ledger/ledger.jsonl (3066 lines). L#### = ledger line number. Measured numbers are the ones with a unit in the ledger text.
- Purposes come from each file's header docstring (first 6 lines read) plus the code metrics. Function bodies were not read line by line.
- MM3 (local reviewer only) was used on two requests: MM3-0009 (g4_align.py) and MM3-0010 (live_trace.py + claims_v1.py). Both are in the table notes.

## Per-module table

| # | Module (path under world-state/ unless noted) | Lines | Branch lines | Quoted strings | Const blocks | Env flags | Test refs | Stage (mapper) | What it does (one sentence) | Inputs -> outputs | Dependencies | CPU latency / measured number |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | g4_align.py | 1123 | 486 | 2359 | 44 | 3 | 7 | Connect | Entity identity, assertions and contradiction/hierarchy edges on one graph store (G4/G5 v1, marked "unmeasured" in its own header). | units + records -> Store (edges with via and evidence spans) | spaCy, numpy, IPTC, WordNet lists, lexicons.py | Fast chain p50 334 / p90 748 ms and slow clock 0.9-1.0 s per article (L2974). Identity p90 ~600 ms vs predicted +150-300 (L2884). |
| 2 | ../../simulation/raw-units.py | 391 | 117 | 859 | 9 | 4 | 8 | Other (page orchestrator; mixes all stages) | Raw-mode page: random real articles through the live chain, then units, merge rule and page output. | queue articles -> units, graph, page JSON | live_trace, raw_core, g4_align, claims_units, fewnerd_typing, journal, ledger_split, tokenizers, sqlite3, subprocess | 85 s for c1 final check (L2950). Page-only, not timed per stage. |
| 3 | live_trace.py | 402 | 103 | 1179 | 10 | 15 | 13 | Other (chain runner for all stages) | Runs the whole local chain in-process on each news-queue article and writes a hash-chained per-step trace. | news queue rows -> trace/chain.jsonl | onnx, spacy, numpy, pickle, sqlite3, IPTC, WordNet, urllib; imports journal, live_trace_v4 | Budget 600 ms p90 per article (L2884, L2898). Stage p50/p90 listed in L2898. |
| 4 | claims_v1.py | 241 | 96 | 512 | 11 | 0 | 3 | Extract | Add-only claim rules (subject, predicate, object, negation, modality, attribution) on top of spo_chains. | parsed sentences -> claim units | spo_chains (sibling module), lexicons.py | 37 ms for a 680-word article with the lg parser (docstring). |
| 5 | raw_core.py | 303 | 85 | 852 | 20 | 3 | 2 | Connect (record builder and merge rule) | Shared record builder: units, lg typing, claims v0, pronoun resolver, merge rule, build_rec. | article -> rec (units, merged graph) | ledger_split, g4_align, claims_units, fewnerd_typing, spaCy, pickle, IPTC | No own timing recorded. |
| 6 | slow_consolidate.py | 288 | 74 | 732 | 3 | 1 | 12 | Connect | Slow-clock consolidation: merges assertions, counts independent publishers, IsA links, writes sealed outputs. | finished window trace + g4 store -> consolidated.json, developments | subprocess, numpy, IPTC, WordNet, consolidate.py (sibling) | Cap 60 min (--cap-min); L3033 predicts under 45 min. |
| 7 | facts_lib.py | 124 | 46 | 283 | 8 | 0 | 5 | Extract | Stated-facts layer: amounts, dates, names, who-did-what triples, each checked against the text. GENERATED COPY, edit stated_facts.py and regenerate. | sentence + parse -> facts with status stated/unbound/invalid | spaCy, numpy, scan_gate.py, size_quantity.py (sibling) | Literal check: 100% of 7613 mutants flagged, 0 false alarms on 545 originals (L2584). |
| 8 | span_rules.py | 90 | 33 | 128 | 10 | 0 | 3 | Extract | Plain-regex date, year, duration, age and number-word spans missed by scan_gate and facts_lib. | text -> spans (kind, s, e, value) | spaCy only for the recall audit, not at run time | 2.3 ms median per article (L1130). |
| 9 | slow_clock.py | 161 | 36 | 408 | 2 | 3 | 6 | Other (slow-pass orchestrator) | Runs the parts too slow for the 600 ms chain (claims, direction, decider change, heads) once per finished window. | window trace -> slow.jsonl | threads, signal, fewnerd, decider.py (read-only), raw_core | 0.9-1.0 s per article (L2974). |
| 10 | live_trace_v4.py | 131 | 19 | 345 | 12 | 4 | 2 | Other (chain stages) | Five extra chain stages (journal, Few-NERD, claims, identity, contradictions), each behind an env flag that is off by default. | per-article chain state -> stage results | live_trace (imports as V4M), fewnerd_typing, claims_units, raw_core, g4_align, journal | Total p90 583.6 and 595.8 ms, under 600 by 4-16 ms only, no headroom (L2898). |
| 11 | fewnerd_typing.py | 42 | 8 | 63 | 5 | 0 | 2 | Understand | Few-NERD fine entity typing (66 types) with one spaCy pass per article. | text -> (fine type, s, e) list | spaCy model at runs/pulse/names_fewnerd_v2 (CC BY-SA 4.0 derivative) | Stage p50/p90 4.2/35.4 ms and 3.7/36.2 ms (L2898). |
| 12 | analyze2.py | 120 | 23 | 280 | 8 | 0 | 5 | Understand | Consolidated one-call tool: article in, Pulse out, with the working (encoder, decider, facts, parse). | article -> Pulse fields + evidence | onnxruntime, tokenizers, numpy, pickle, decider.py, facts_lib, span_rules, extract.py | Budget 300 ms median, 600 ms p90 (L2641). Prediction p50 about 250 ms, no measured value recorded in the ledger lines read. |
| 13 | expert1_runtime.py | 84 | 9 | 223 | 6 | 0 | 6 | Understand | Serves the expert-1 artefact: reads Pulse fields from a pickle with model2vec. | headline + description -> answered/unknown per field | model2vec, scipy, numpy, pickle | One-thread read p50 2.72 ms, p95 4.47 ms for all fields, 400 items (L0275). |
| 14 | scan_gate.py | 43 | 11 | 61 | 8 | 0 | 5 | Extract | G1 regex scanner: one alternation pass that finds number, unit and money spots. | text -> spots [start, end, class] | size_quantity.py (sibling) | No timing in ledger lines found. |
| 15 | claims_units.py | 57 | 12 | 105 | 3 | 1 | 3 | Extract | Shared claim-units wrapper: extracts claims once (parse with en_core_web_lg) and hands them to the claims v1 hook. | text -> claim units | claims_v1, spaCy en_core_web_lg | Parse cost stated in claims_v1 docstring (37 ms). |
| 16 | source_adapters.py | 124 | 28 | 187 | 5 | 0 | 2 | Other (input) | Source adapters: news queue (existing path) and Wikipedia current-events snapshots, both read-only. | sources -> queue-shaped rows | sqlite3, html.parser, local snapshot folder | Not timed. |
| 17 | evolve.py | 110 | 25 | 281 | 4 | 0 | 6 | Connect | G5 evolution v0: residual clusters of unplaced terms by shared head word, offline and deterministic. | G4 store + ticks -> evolved.json | consolidate.py, IPTC, WordNet | Not timed. |
| 18 | journal.py | 71 | 19 | 125 | 1 | 0 | 14 | Other (ingest dedupe) | Duplicate detection per article: title and body-prefix keys, classes first/copy/republished, and a mirror rule for boilerplate. | items -> classify result | none (pure functions) | Not timed. Most-referenced module (14 test refs). |
| 19 | lexicons.py | 27 | 2 | 20 | 4 | 1 | 3 | Other (data loader) | Loads domain word lists from lexicons.json; KP_LEXICONS=off empties them. | class name -> word list | lexicons.json, os | Not timed. Low complexity by itself, but it is a shared hidden input to claims_v1 and g4_align. |


## Top 10 most complex or fragile (mapper ranking, judgement with the numbers above)

1. g4_align.py (1123 lines, 486 branch lines, 44 const blocks, 2359 quoted strings). Holds identity, assertion and contradiction rules in one file, and hard-codes many lists. MM3-0009 agrees on the first points (see below).
2. raw-units.py (391 lines, 117 branch lines, 4 env flags). Still the page orchestrator and has its own copy of logic that later moved to the shared modules.
3. live_trace.py (402 lines, 103 branch lines, 15 env flags, 36 functions). Most env flags of any module; the largest single entry point. MM3-0010 gate fail on the design question about several stages in one file.
4. claims_v1.py (241 lines, 96 branch lines, 66 if/elif). Densest rule file for its size. MM3-0010 says it branches on more than five conditions in one function.
5. raw_core.py (303 lines, 85 branch lines, 852 quoted strings, 20 const blocks). Shared record builder with several "defaults to the old behaviour" switches. Only 2 test refs.
6. slow_consolidate.py (288 lines, 74 branch lines, 732 quoted strings, subprocess and temp files). 12 test refs, so coverage is the best here, but it has the most file I/O.
7. facts_lib.py (124 lines, 46 branch lines, 37% of lines are branches). Small but very branchy. It is a generated copy: a change made here is overwritten by regeneration from stated_facts.py, so drift risk is high.
8. span_rules.py (90 lines, 33 branch lines, 10 const blocks). Hand-written date and number regexes, tuned by a recall audit; fragile to new formats.
9. slow_clock.py (161 lines, 36 branch lines, threads, signal, 3 env flags). Timing-sensitive background pass.
10. live_trace_v4.py (131 lines, 4 env flags, 5 stages behind flags). The p90 margin is 4-16 ms under the 600 ms budget (L2898) and it has only 2 test refs.

Next tier (not in top 10): source_adapters.py (HTML parsing), analyze2.py (budget at risk, L2641), lexicons.py (hidden input to two large modules).

## MM3 results (local reviewer only)

- MM3-0009 (pilot), goal "g4_align.py can be changed safely in one edit", quick depth, 3 ranges. Gate fail. Scores (probability of the affirmative answer): Q1 holds identity, span and contradiction rules together = yes 0.93; Q2 reads word lists from lexicons at import = yes 0.83; Q3 literal thresholds inside functions = yes 0.86; Q4 a function branches on more than five conditions = yes 0.95; Q5 imports a module not in its header = yes 0.84; Q6 one rule failure stops the run = no 0.25 (pass); Q7 a check script in simulation/ exercises the rules = 0.23 (fail); Q8 each rule labelled in comments = 0.25 (fail); Q9 visible-scope = 0.29 (fail, the code shown did not cover the whole file, as expected). Severity: high 0.58. Route: fix 0.42 (unsure).
  - Disagreement with the grep: MM3 says no check script exercises the rules (0.23), but grep finds 7 scripts in simulation/ that name g4_align (see the test-refs column). The MM3 answer may be about the three ranges shown, not about the file. Recorded as a conflict; not resolved here.
- MM3-0010 (live_trace.py and claims_v1.py, quick depth, gate fail, consensus SPLIT, escalate true). Q1 live_trace holds several stages in one module = yes 0.94; Q2 claims_v1 hard-codes a closed verb or object list = no 0.21 (pass; lists come from lexicons.py); Q3 live_trace reads env flags = yes 0.91; Q4 claims_v1 branches on more than five conditions = yes 0.89; Q5 live_trace depends on an external model in visible lines = yes 0.93; Q6 one stage failure stops the others = no 0.20 (pass); Q7 each stage labelled = 0.40 (unsure); Q8 claims_v1 has a check script that calls it = 0.17 (fail; grep finds 3 mentions, so the same conflict as above); Q9 visible-scope = 0.37. Severity high 0.44 (weak). Route: ship 0.61 (unsure gate).
- Not run: drill, scan, or a hosted reviewer. No hosted calls were made.

## Not verified
- Function-level reading was not done for most modules; complexity numbers are counts, not measured complexity.
- No test coverage tool was run. "Test refs" counts only name mentions.
- Latency numbers come from ledger text; none were re-measured here.

# Map 3: generality and the world-state resource layer

Read-only. Only local MM3 (Clef Flash Q4 on 127.0.0.1:8018, via tools/mm3local) was used. No hosted call, no GPU, no service change, no ledger write.
Model/effort label for this session: [H?] Haiku 5.5; effort digit unknown (effortLevel not found in /root/.claude/settings.json).
Note on MM3 routing: the MCP `mm3` tool's default route is https://api.typesafe.ai (hosted). I used it only for free dry runs. Live runs used tools/mm3local only.

## 1. Source and module generality (what is hardcoded, what is data)

Data already: knowledge_pipeline/projects/world-state/lexicons.json holds 22 word classes (attack.*, status.*, relation.*, change.*, amount.*, forward.*), read by name through lexicons.py. The file has an "about" and "domain" note: news-domain (armed conflict, life status, triage change groups). KP_LEXICONS=off empties them all (lexicons.py:6-7).

Still literal in code:
- resource_truth.py:14-28 KEYMAP: 25 resource ids mapped to regex word lists ("war", "famine", "bank", "election"...). Comment says PROVISIONAL, a guess. Not in a data file.
- developments_v0.py:32 GEN: a literal news stopword set ("says say said after days amid live news photos video...").
- concepts_v0.py:83, 455, 472: literal wn_gloss("war") calls.
- educate.py: the output templates are news-shaped ("stated in {stories} stories by {strength} independent publishers", lines 20-35).

Source adapters that exist (source_adapters.py):
- NewsAdapter (line 24): the news queue, SQLite at /workspace/data/newsreader/queue.sqlite (line 10), read only.
- CurrentEventsAdapter (line 80): Wikipedia current events (ce1), saved snapshots in /workspace/data/anchors/current_events (lines 11-12); owners from simulation/fixtures/knowledge/ce1/outlet-owners.json (line 13).
- Paths are absolute /workspace paths, not config.

News-only assumptions that would break a new source type:
- ALLOW list (source_adapters.py:15): id, url, source, title, teaser, body, published, ready_at. "source" and "teaser" are news fields.
- developments_v0.py:84 _articles: publisher = row "source"; read depth "full" or "teaser"; 96-hour time decay (line 5).
- Owner-of-record lookup by publisher name (concepts_v0.py:45, publisher-owners.json; source_adapters.py:71-74 owners file). An item with no publisher name has no owner.
- "Independent publisher" is the unit of evidence across g4_align.py, educate.py, developments_v0.py, and raw-units (simulation/raw-units.py:31-50). One documentation site or one filing registry would count as one publisher, so no evidence set can form.
- analyze2.py: 64-piece input window with the headline first (analyze2.py:13-14). Long documents are cut.
- raw_core.py and live_trace_v4.py: queue-row shape with 'publisher'.

What a new source needs today:
- Level 0-1 only (00.1). Write a new adapter class in source_adapters.py that returns the ALLOW shape. Map its owner field. Supply an owners file. Time and read-depth come from the adapter.
- Problem: the ALLOW shape has no slot for doc type, filing date vs event date, or a source-type tag. The windowing code (developments_v0, ledger_split) reads "publisher" directly, so a new adapter must invent publishers. That is the break point.
- A documentation set, patents, filings or social posts each need: a publisher-equivalent (owner) field, a date kind, a read-depth rule that fits long text, and a language/format check (claims_v1.py regex on English news sentences, claims_units.py).

Measured: MM3-0765 (local, gate fail): q1 "does the code require a publisher or source field on every item" yes at p=0.95 (news-fields concern fails). q2 headline/teaser by name: no, p=0.06. q3 fails on missing date: no, p=0.03. So the concern fails only because of the publisher/source requirement. One run, not a verdict on the whole pipeline.

## 2. World-state resource layer

Files:
- Spec: knowledge_pipeline/projects/world-state/specs/iptc_condition_v0.json, 26 resources ("water" ... "knowledge", "attention"), status "derived from the engine's guess (reference)... Not a published crosswalk".
- Engine seed: probes/persona/rules_v2/resources.csv, 26 rows (header + 26), all "draft v2 (guess)". Sources cited as "[memory]" (UN SEEA classes from memory).
- Engine dials: probes/persona/rules_v2/dials.csv, 39 rows, kinds "condition" and "media", each with resource_id. All 39 resource_ids are in resources.csv (checked).
- Engine code: probes/world-engine/classify.py and engine.py use WE_RULES (env) to pick the rules folder (world_service2.py, sensitivity.py set WE_RULES=rules_v2). engine.py:2 says every strength is a guess until backtested.
- Ledger: knowledge_pipeline/.ledger/ledger.jsonl line 2885 (T174(c)): 122 checkable (day, resource) units, 25 hits = 20.5 pct, bar 80 pct: FAIL; chance rate 20.6 pct. Raw-mass peak 33 hits; local-spike reading 66 hits (54 pct). Prediction (line 2880) was 15-40 pct.
- Event truth: Wikipedia Portal:Current_events, 408 event bullets with a source link over 23 days (line 2885 (a)).

Code: resource_truth.py and ledger_split.py read the resource list from the spec (N-agnostic). They do NOT hardcode 26 except comments and a print slice rows[:26] (ledger_split.py:273). But:
- KEYMAP (resource_truth.py:14-28) is a literal per-resource word list. A new resource needs a code edit. "attention" (news_overload) has no words, so its row cannot be scored.
- ledger_split.py:10 and :98 say the list is the engine seed and PROVISIONAL "until the owner picks a seed list".
- Half-lives are hand-set guesses (dials.csv half_life_ticks; ledger_split.py:7 "Every link is the engine's guess").
- IPTC -> condition -> resource chain (spec "rule"): topic_to_iptc_v1 and mnds_name_to_code_v1 names. A non-news target state has no IPTC route.

Verdict on 26 vs N: the code reads the resource list and dials from data files, so the wiring is N-capable. The scoring words (KEYMAP), the IPTC route, and the half-lives are per-resource hand-set and are 25/26 literal. Adding a resource or a different target state: a data row (resources.csv, dials.csv, spec row) plus a KEYMAP code edit, plus a new truth source (the event peak check uses one Wikipedia feed). A different target state (for example, patent categories) needs a new route and a new truth source, which is code.

World Engine target states: the states are defined in probes/persona/rules_v2/ (resources.csv, dials.csv). The "dials" are the engine's "conditions" (e.g. water_stress, half-life 200 ticks, draft). The engine's topic->condition links were hand-set (spec derived_from text) and never fitted.

## 3. Top 10 generality risks (ranked)

1. Resource words are code, not data: KEYMAP resource_truth.py:14-28 (25 ids, PROVISIONAL). The one scored resource result (ledger line 2885: 25 of 122, 20.5 pct, chance 20.6) was tested with these words. Words decide the score.
2. The source model is news-shaped: ALLOW list source_adapters.py:15; publisher read directly developments_v0.py:84; MM3-0765 p=0.95 on "publisher or source required".
3. Evidence unit = independent publisher everywhere (g4_align, educate, developments_v0, raw-units). A single-publisher corpus (docs, filings, one registry) cannot form evidence.
4. Owner lookup by publisher name (concepts_v0.py:45, publisher-owners.json; source_adapters.py:71-74). Unknown source names have no owner.
5. Truth is a news event feed: Wikipedia current events (resource_truth.py:2-4, 408 bullets, 23 days). Nothing outside news can be checked against it, and the 20.5 pct result has no non-news control.
6. Target-state vocabulary is fixed in three places: spec 26 rows, resources.csv 26 rows, KEYMAP 25 words. "attention" is unscoreable. Adding a state means editing code.
7. Hand-set time constants: 96-hour decay (developments_v0.py:5), per-resource half-lives (dials.csv), MIN_ITEMS=20 (resource_truth.py:17). No backtest; a dated filing or a monthly series would need its own clock.
8. Text-length assumption: 64-piece window, headline first (analyze2.py:13-14); teaser vs full read (chain rows); MIN_TEXT_CHARS 400 (source_adapters.py:14). Long documents are cut or labelled teaser.
9. English news regex and rule layer: claims_v1.py, claims_units.py, g4_align.py (1123 lines), span_rules.py; WordNet only for gloss (concepts_v0.py). A non-English or non-news text would miss most rules.
10. Absolute paths and one queue DB: source_adapters.py:10-13 (/workspace/data/...), resource_truth.py:17-18 (TRACE, EVENTS, SNAP fixed paths). A second source set needs new config, not an adapter alone.

## 4. What a new source needs (levels 0-1 only)

- One adapter class in source_adapters.py returning the ALLOW shape, plus a date kind and a read-depth rule.
- An owner map for its source names (data file, with provenance).
- A windowing unit that is not "publisher" (or a publisher alias for every item), otherwise the evidence rule collapses.
- A truth set for that source type (not the Wikipedia news feed), or no outside check.
- Lexicon classes for the new domain in lexicons.json (data), with KP_LEXICONS=off as the general-path control.

## 5. What a new target state needs

- Data: one row in resources.csv, one in dials.csv (if a condition), one in the spec (rows, resources), and a half-life guess.
- Code: a KEYMAP entry (resource_truth.py) unless the words move to a lexicon class (recommended: data, with provenance).
- A truth source that says when that state peaks or changes. Without one, the state cannot be scored.
- IPTC or another taxonomy route if the topic -> condition chain is used.

## 6. MM3 runs (all local Clef, via tools/mm3local)

- MM3-0764: resource_truth.py keeps keyword lists as data with provenance. Gate fail. literal-words concern fails (q1 0.83, q2 0.91, q3 0.88 that literals are in code). provenance concern fails (q4 0.28, q5 0.14, q6 0.68: the file does name ledger/provisional). Severity high (0.66). Route fix (0.86). Consensus SPLIT, escalate true.
- MM3-0765: source intake runs unchanged for a non-news source. Gate fail. news-fields concern fails (publisher required, q1 0.95). owner-map unsure. adapter-count unsure (q7 0.45, q8 0.85, q9 0.84). Severity high (0.60). Route fix (0.62). Consensus SPLIT, escalate true. MM3 flags a stale check (MM3-0759) on older code; not used.

MM3 spend: $4.99 of $5.00 left (local, so about zero); 9729 of 10000 runs left.

## 7. Limits

- One pilot request per goal, not a sweep. Per the MM3 rules, a gate fail with a split is a route to drill, not a verdict. I did not drill.
- The MCP mm3 tool was used for dry runs only; they routed to the hosted API, so no live run went there.
- I did not check every module (only the 19 named plus raw-units). Hit counts came from grep, not reading every line.
- The resource scores (MM3 not used) are from ledger text, not re-run.

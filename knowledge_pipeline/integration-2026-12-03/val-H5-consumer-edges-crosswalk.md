# H5 plan-only review: World Engine consumer edges and key crosswalk

Read-only. Nothing in the repo was edited, no ledger writes, no hosted calls, no GPU, no service restarts. Only the MM3 local reviewer was used (one pilot). "(mine)" marks my own reading or counts.

## Part 1: key inventory

### (a) Question keys built by classify.py

- `classify.py:12-16` `attributes()`: loads `dial_attributes` and drops rows where `attribute == "todo"`, then appends `dial_attributes_extra`.
- `classify.py:17-22` `questions()`: for each (dial, direction) group, adds `a|dial|dir|i|0` and `a|dial|dir|i|1` (the two wordings). Then `g|` (4 GENRE keys), `s|` (3 SCOPE keys), `x|` (3 EXTRA keys).
- Ruleset: `probes/persona/rules.py:5` reads `WE_RULES`, default `rules` (v1). The only filter is the `todo` drop. There is no status filter.

Counts (mine, `python3 -I`, same logic as classify.py, run on the folders directly):

| WE_RULES | attr rows after todo drop | extra rows | a| keys (x2) | g| | s| | x| | total |
|---|---|---|---|---|---|---|---|---|
| unset (default `rules`, v1) | 47 (52 raw, 5 todo dropped) | 22 | 138 | 4 | 3 | 3 | **148** |
| `rules_v2` | 157 (157 raw, 0 todo) | 2 | 318 | 4 | 3 | 3 | **328** |

Command used: a small `python3 -I -c` that reads `/workspace/probes/persona/{rules,rules_v2}/dial_attributes.csv` and `dial_attributes_extra.csv` with `csv.DictReader`, drops `attribute=='todo'`, and prints `2*len(rows)+4+3+3`.

**Why 328 vs 148:** the code is the same. The difference is the ruleset folder. The live :8112 world service sets `WE_RULES: rules_v2` (`service.yaml:120`). The `world-v1` profile sets `WE_RULES: rules` (`service.yaml:48`), which gives 148. Evidence that the live service writes 328: all 2,499 lines of `data/world-engine/reads.jsonl` have `rules: rules_v2` and a 328-key `P` (mine).

Other "key" counts that are not question keys (do not mix them up):
- `data/step1/budget.json` `grid.keys` = 78 (dial|direction cells in the sensitivity grid, mine). This matches 78 dial-direction groups in rules_v2.
- `dials.csv` = 39 rows. The world model adds `news_overload` (`world_model.py` DIAL_ORDER), which is not in dials.csv.

### (b) Rule CSVs (rules_v2, mine)

| file | rows | columns |
|---|---|---|
| dial_attributes.csv | 157 | dial_id, direction, attribute, definition, question_1, question_2, status (no resource_id, no grounding_series) |
| dial_attributes_extra.csv | 2 | same 7 columns |
| dials.csv | 39 | id, name, kind, definition, half_life_ticks, **grounding_series**, status, **resource_id**, up_means |
| resources.csv | 26 | id, name, group, definition, source, status, replaces, notes (the key is `id`; no resource_id column) |

Status of the rules_v2 attribute rows: all 159 say "draft v2 (guess, untested)". Under v1 the 47 rows say "draft v1; needs 3 differently-angled questions".

### (c) reads.jsonl (mine)

- `data/world-engine/reads.jsonl`: 2,499 lines, 38 MB.
- One line (first record, `at` 2026-10-19) has these fields: `at, source, reader, rules, title, text, published, entry, P, readings, gate, gate_ok`. Newer records also have `reader_label` and `reader_kind`. `P` has 328 keys.
- Writer: `world_service2.py:14-20` `log_read`. No schema_version field exists.
- Count by `reader`: bitmob-cpu 2,295; clef-flash-q4km 132; jev 51; bitmob-clef 21.
- Count by `reader_kind`: bitmob-cpu-only 2,295; llm 136; bitmob+clef 21; missing 47 (older records).
- `entry` prefix: COUNTRY 2,104; WORLD 395.

### (d) Country

- Asked in `classify.py:40-58` `ask_country_detailed`: two steps when the list is large (region first, then country). Options come from `probes/world-engine/data/countries_world100.csv` (100 rows; columns include `id`, `iso2`, `iso3`, `region`). The engine's id is a lowercase 3-letter code (e.g. `ind`=India, iso2 `IN`), not iso2.
- Not stored in reads.jsonl as a country. The record only has `entry` (`COUNTRY:<id>` or `WORLD:world`). The country probability and the region path are not written.
- Two sources write `entry` (mine): `classify.py` read() sets `entry` from the focus flag (`COUNTRY:usa` by default, `WORLD:world` if foreign focus), so it is not the asked country. `world_service2.py:169` `request_event` sets `entry` from `ask_country_detailed`. The record does not say which path wrote it.

### (e) What the run-time evidence record produces today

- `knowledge_pipeline/projects/world-state/analyze2.py` header (mine): one `Reader` (BitMob domain v6b-student) over article windows; output is `Proposal` (source, confidence, validated, answer, how). I read only the top ~30 lines.
- `live_trace.py` / `live_trace_v4.py`: per-article line written to `demo/mockups/structure-live/runs-e2e-101/trace/chain.jsonl`. Outer keys: `seq, prev, sha, line` (`line` is a JSON string). Inner keys (first line, mine): `decider, gaps, id, input, journal, lag_s, over_budget, published, read_at, ready_at, seq, skip_reason, source, stages, state, title, total_ms, url`. `decider` keys: `change, size, story_type, topic, topic_node, traits`. `input` keys: `body_chars, capped, chars, has_body, pct_read_per_model, read, text_sha1`.
- Example decider values in that line: `story_type` = "fact" (BELOW_BAR, ABSTAIN_LOW_CONFIDENCE); `topic` = "pollution_nature / natural_disasters" (ANSWER_PROVISIONAL); `traits` = "not run" (pending slow clock).

### NEEDS vs PRODUCES

Gap key: **produced** = a field exists in the run-time output now; **derivable (how)** = can be computed from fields that exist; **missing** = nothing produces it.

| Engine need | Run-time produces now (field, file) | Gap |
|---|---|---|
| 318 attribute yes/no keys (159 attrs x 2 wordings), each with its own probability | Only a coarse "BitMob condition reading" (`classify.py:61-62` attr_label) and `decider.change` per story (chain.jsonl). No per-attribute probabilities. | **missing** (per attribute); dial-level only |
| genre: happened / announced / opinion / forecast | `decider.story_type` (e.g. "fact") in chain.jsonl | **derivable** (story_type to genre mapping; mapping not verified) |
| scope: national / local / new | nothing in the trace | **missing** |
| focus (us_focus, foreign_focus) and recency (x|recent) | nothing for focus; `published` and `read_at` exist in chain.jsonl | recency **derivable** (published vs read_at); focus **missing** (or derivable from country) |
| country (100-list, iso2 mismatch) | nothing in chain.jsonl inner keys; place linker not read | **missing** in trace; possibly derivable from the place linker (not verified) |
| topic (engine rules input; limits allowed dials) | `decider.topic` (IPTC-style names, different ids) | **produced, different ontology**: mapping needed (not verified) |
| dials and resources | engine rules derive them from conditions (engine-internal; `resource_truth.py` not read) | **derivable** (engine rules) |

## Part 2: consumer edges

Priority: P1 = blocks a trustworthy engine read; P2 = needed before a pass claim; P3 = tidy-up.

| # | Edge | How it shows up | DETECT | FALLBACK | PRIO |
|---|---|---|---|---|---|
| 1 | Engine needs fields the run-time does not produce (per-attribute, scope, focus, country) | engine reads with missing inputs or a silent default | schema check: list each engine key against the trace fields (table above) | none that keeps the Scope Never Shrinks rule (memory: every head stays on); a degraded read must be labelled, not silently 0 | P1 |
| 2 | Key count: 328 vs 148 | 148 appears when `WE_RULES` is unset (v1 default, `rules.py:5`) | assert `len(QS) == 328` and `rules == rules_v2` on every run and in reads.jsonl | refuse a read whose `rules` field is not rules_v2 | P1 (cheap fix) |
| 3 | Pass rule (three candidates, below) | F-0020 TPR/FPR vs share-inside-(d) vs max-ratio | decide the rule before the next pass claim | report the share and the max, never a single pass word | P1 (owner decision) |
| 4 | Missing reader answer | `classify.py:24-28` `ask()` keeps only the keys the reader returns; `classify.py:70-71` `read()` indexes `P[...]` directly, so a missing key raises KeyError and the story fails. Nothing turns a missing answer into "no" (mine, code read, not run). | a test with one key removed from the answer dict | record the missing keys explicitly and mark the story unread; never fill 0 | P1 |
| 5 | Two wordings disagree (mean-of-2 vs MV-of-3) | `classify.py:70-71` averages the two wordings and needs mean >= 0.65 (`ATTR_MIN`). C-0009 (main ledger): the two rules differ by 3.7x tolerance (d); which is closer is unknown. | rerun on the step 2/3 reference set where they disagree | keep mean-of-2 labelled as the engine rule; do not claim it is more accurate | P2 |
| 6 | Latency budget | Live feeder: one headline every `LIVE['interval']` = 7.0 s by default (min 3, max 60; `world_service2.py:489,616`), only while a page polls `/live` (`:509`). Queue size, last 24 h (L2782): 1,256 full + 897 teaser + 208 paywall/blocked + 107 short + 29 rate-limited = **2,497** (mine, sum). The brief's 2,361 is not in L2782; ledger line 2361 is an unrelated T20 start. Chain p90 558 to 676 ms (L2898; claims variant over 600 ms). Clef ~6 s per story (CLAUDE.md). | the feeder can take 2,497 x 7 s = 4.9 h of continuous feed per day; Clef at 6 s = 4.2 h of GPU per day if every queued story were read | queue depth vs interval, at each boot | CPU chain fits the 7 s slot; Clef barely does; choose interval or sample the queue | P2 |
| 7 | Old reads.jsonl formats after reader changes | 47 records lack `reader_kind`/`reader_label`; no schema_version; all 2,499 have 328 P keys and rules_v2 | a schema_version field on write; consumers check the P key set | consumers skip records whose key set differs | P2 |
| 8 | Country mismatch | engine ids are 3-letter lowercase (`ind`), iso2 is `IN`; `world_service2.py:486` maps ticker iso2 to engine ids; place linker not read | a mapping test on the 100 rows | label unmatched countries as WORLD, not country | P2 |
| 9 | Engine rules read topic that the reader is never asked for | C-0013 (main ledger): topic is never asked, taken from feed tags, newsreader items carry none. But `classify.py:91-100` `place()` asks a domain choice plus per-domain yes/no, so topic may already be asked by a second read. Contradiction to settle. | which read supplies topic for newsreader items | use `place()` output, or mark topic missing and drop the allowed-dials limit (`classify.py:121-127`) | P1 |
| 10 | Per-story labels vs daily rates | Fable method, bottom line item 4 (`docs/research/2026-10-18 Fable method.md` line 10): the downstream consumes daily rates with ACC correction, not per-article labels. The live service applies per-story readings: `world_service2.py:117` `apply`, `:464` `apply_feed`, and logs each read (`:14-20`). | an owner decision on which consumer the engine is | keep per-story reads for the engine (what runs now); add rate-level checks as a separate track | P1 (owner) |

### The three candidate pass rules

1. **F-0020 (main ledger):** "pass at TPR .95 with FPR up to .0025, and at TPR .9 with FPR .001". This is a per-key operating point. It applies to a classifier with a measured TPR and FPR on a reference set. It is not a router-replay rule.
2. **Share inside tolerance (d)** (L2566): router 66.7% of 180 engine outputs inside (95% interval 44.3 to 95.9, 38 resamples). Clef against its own second wording: 81.1% inside. The no-only setting 99.4 to 100% inside is from t215 (L2898), not L2566. The "~38% answered" figure is **not found** in L2566 or L2898. No threshold for "pass" is written in F-0020 for this rule.
3. **Max ratio <= 1** (L2566 says "needs max <= 1"): router max 1.501 fails; Clef vs its own second wording max 1.71 also fails. Under this rule no reader passes on the 880-story set.

What the router numbers say: under rule 3 the router and Clef both fail. Under rule 2 the router is at 66.7% and Clef at 81.1% against itself, so the router is in the same range as a second Clef wording. The decider is evidence we do not have: a held-out 800-story set (L2898 says not measured; tolerance (d) exists only for the 880), plus the step 1 per-key ratios. `budget.json` grid: 72 of 78 keys fail at the reference cell; 4 keys pass everywhere (mine).

## MM3 runs

- **MM3-0769** (local reviewer, `tools/mm3local class`, depth quick, 9 concern questions + severity + route; `where`: classify.py:12-23, :63-77, world_service2.py:14-20, :152-170; goal "The engine treats a missing reader answer explicitly and records which reader answered"). Dry run first: 1 call, 12 questions, route custom, base URL 127.0.0.1:8018 (local Clef, which was already running; not started by me).
  - gate: **fail**; consensus **SPLIT**; escalate true.
  - missing (correctness): q1 0.40, q2 0.15, q3 0.02 → fail (no explicit missing handling found).
  - recording (design): q4 0.91, q5 0.93, q6 0.90 → **pass** (the record does name the reader).
  - consumption (availability): q7 0.08, q8 0.13, q9 0.03 → fail (no stop on partial answers, no cap, no recovery).
  - severity: unsure, top medium (p 0.27). route: none_fits (p 0.48).
  - This agrees with my code reading of edge 4 and edge 7.
- Budget after the run: "$4.99 left of $5.00". Not hosted; not the MCP tool.

**Not run:** no second or third MM3 run (the brief allowed up to two more; one run already localised the gap and a replication would not change the report). No `drill`. No `view`/`scan`.

## Not verified

- `live_trace.py` per-article output dict: only the chain.jsonl record's keys were read, not the code that builds them.
- `analyze2.py` full output: only the header was read.
- `limit_d` in `data/step1/budget.json`: not read (only `noise_band` and `grid`).
- Place linker (iso2/WORLD mapping) and `resource_truth.py`: not read.
- The "~38% answered" claim for the no-only setting: not found in L2566 or L2898.
- The brief's "2,361 stories in 24 h": not found as a volume. L2782 gives 2,497.
- Whether `request_event` catches an exception on a partial answer: not read beyond line 169.
- The engine's actual per-day read count: only queue counts (L2782) were used, not measured reads.
- No code was run: the missing-answer KeyError path (edge 4) is from reading, not a test.
- Where `place()` (classify.py:91-100) fits with C-0013's "topic is never asked": not settled.

# STRATEGY: one path from today's chain to the owner's compact knowledge store (Phase 2, 2026-12-12)
Author `[F?]` (Fable, owner-named L4291; effort unknown, settings.json has no `effortLevel`). Read-only except this file. No run, no ledger write, no hosted call, no MM3 (questions in section 7).
Receipts: L#### ledger line; F file; CMD = counted today by a read-only command (command given once, bottom); INFERRED = no receipt. Words: tool = fixed rule; BitMob model = small trained CPU head; window = one batch of stories; development = a group of articles about one event; saga = developments about one actor or outbreak linked over time; store = the compact file a person or agent reads instead of the articles.

## 0. Three measured facts that shape the path
1. Today's output is an expansion, not a compaction. Window 107: 54 articles, 159,835 bytes of title, teaser and body; the files derived from them are 7,019,187 bytes, 43.9 times the text (CMD-1). No compact store exists.
2. The live windows hold nothing to compress. Windows 107 and 108: `multi_publisher_stories 0`, `max_publishers 1` (CMD-2); 3 of 1,282 assertions reinforced (CMD-2); story repeats 0.86% and 2.21% on 464 and 904 stories (L3122). Property 1 of TARGET.md cannot be shown on 54 to 69 item windows.
3. Grouping can work but the rule cannot. Developments beat a headline-only list on ECB+ only with a threshold tuned on ECB+ train (0.8537 against 0.7776); three label-free threshold rules failed; parked for the owner (L3020, L3039, L3043). A learned same-event judge is the one place a BitMob model is clearly needed.

## 1. The end-to-end path and the store
| Stage | Hands to the next | Kept in the store | Dropped, and when |
|---|---|---|---|
| Read | clean text, source record (url, publisher, published, text hash) | source record only | raw body: after the item's slow pass ends and its quotes verify (C3); until then the queue's 7 days (CLAUDE.md) is the safety margin |
| Understand | concept, sub-concept, topic, theme per article, each answered, provisional or abstained | ladder entry ids and outcome | model scores below the answer line |
| Extract | claims (subject, predicate, object, status), entities, dates, each with an exact span | claim rows and one stored quote per span | sentences that carry no claim; fragments that fail the literal check |
| Connect | same-event joins, copy or independent per publisher, what is new per article | join edges, independence count, new flag | duplicate quotes (one quote row serves many claims) |
| Knowledge | developments, ladder placement, saga links across windows | development, ladder, saga rows with stable ids | per-window working files (the 7 MB of fact 1) |
| World state | change per saga between windows (waits, section 5) | nothing new in waves 1 to 3 | |
| Decision | pull-out answers by template (`educate.py`, F projects/world-state/educate.py:1) | a full-text index without a second copy of the text | |

Store outline (one SQLite file; names are a proposal):
- `source(id, url, publisher, owner, published, text_sha1, depth)`
- `quote(id, source_id, start, end, text)`: the evidence words, sentence length at most; the only article text kept.
- `claim(id, subject, predicate, object, status asserted|reported|denied|planned, quote_id, strength proved|rule|weak, state proved|provisional|open)`
- `development(id, title_quote_id, first_day, last_day, n_articles, n_independent_owners, mixed)`; `development_member(development_id, source_id, is_copy, n_new_claims)`
- `ladder(entity_or_development_id, concept, sub_concept, topic, theme, outcome)`
- `saga(id, anchor_entity, first_window, last_window)`; `saga_link(saga_id, development_id, window)`
- Index: SQLite FTS5 in contentless or external-content mode keeps the index and no private copy of the text (Context7 `/websites/sqlite_docs`, FTS5 section 4.4); FTS5 loads in the pipeline venv, SQLite 3.45.1 (CMD-3).

## 2. Per stage: tools alone, rule gaps, model gaps
"Tools alone" is read from the `kind` field of the World News chain run (F phase1/world-news.md:10-18). That run is a mix of tools and models and has no run id (L4293), so the tools-alone column is the tool steps inside it.
| Stage | Tools alone already do | Closed by a rule or tool | Needs a BitMob model: what it learns, from what |
|---|---|---|---|
| Read | adapter, permission, hash, dates on every item (L4207) | G31 drop gate (C3); G25 health. G1, G2 wait: not on the target path | none |
| Understand | IPTC and WordNet pack, decider rules (STATE.md:21) | G3 attach the factuality tagger as claim status (B3); G5, G6 scoring (T275 to T277, T282, T283) | topic and sub-concept reader, already built: learns nothing new; needs a publisher-clean score (L4289). G4: size falls out of the independence count (B2), change out of the cross-window diff (C1); traits is an owner call |
| Extract | facts, spans, dates, places (world-news.md:14) | G9 offsets, 4,511 of 4,893 literal (L3596) (A3); G10 scoring. G7 stops: claims stay on the slow clock, the store is a slow-clock product, so the 600 ms miss (L2900) is off the path | G8 name typing from context, name-masked retrain on Few-NERD (L3664), only if the saga rule fails (C4) |
| Connect | journal keying only; no cross-article join at run time (connect.md:14) | G11 run the slow pass per window (A1); G14 replay pin (A2); independence by publisher owner (B2); "what is new" by set difference of joined claims (B3) | G13 and G15, one model: same event or only same topic for a pair of articles, from ECB+ train pairs (574 documents, public, on disk, L3020) (B1) |
| Knowledge | developments, ladder, history files exist as tools (knowledge.md:6) | G16, G30 cross-window carry (C1); G18 mixed flag kept; G28 size meter (A4, A5); G17 by T279 and T280 | none beyond B1 |
| World state | nothing above chance (L2885) | waits; G19 to G21 not on the path | none now |
| Decision | decider and template answers; 110 of 110 pointers resolve (STATE.md:68) | G29 pull-out test (B5); G23 by A3. G22, G24 wait | none |
Model list, whole strategy: one new (B1 pair judge), one existing (topic reader), one conditional (G8). No new capture, no hand-made list.

## 3. Three waves
Baselines are measured figures; every pass line is written here before any run. Who: `[H1]` Haiku low, `[S2]` Sonnet medium, `[S3]` Sonnet high, MAIN = main session, OWNER.

### Wave 1: make the store exist and make it measurable (tools only)
| Id | Work | Input | Output | Pass line (fails if not met) | Who, CPU, cost |
|---|---|---|---|---|---|
| A1 | One complete window chosen so stories repeat: up to 600 queue stories from the last 7 days, picked by shared story key | news queue | window with slow pass, consolidation, developments | `complete: true`; slow records equal traced (baseline 761 of 904 on w102, foundation-map:83; 54 of 54 on w107, L3971); under 60 min; `multi_publisher_stories` at least 1 (baseline 0, CMD-2), else the finding "the feed has no redundancy at this size" is recorded and A5 carries property 1 alone | `[S2]` prepares, MAIN runs; CPU; low |
| A2 | Replay pin and guard (first half of T278) | A1 window | two replays | all 8 file hashes equal twice; a missing module stops with an error (baseline 6 of 8 files differ, foundation-map:84) | `[S2]`; CPU; low |
| A3 | Evidence spans literal; topic answers cite their span (T276 merges here) | A1 window, w104 | fixed offsets | 4,893 of 4,893 on w104 (baseline 4,511, L3596); 100% of answered topics resolve (baseline 0 of 98, L3725); any miss fails | `[S2]`, `[H1]` recount; CPU; low |
| A4 | Store writer v0 and size meter (G28) | A1, w107 outputs | one SQLite store, bytes per article | store bytes at most 1.0 times raw text bytes on w107 (baseline 43.9, CMD-1); every claim row has a quote that passes the literal check | `[S2]`; CPU; medium |
| A5 | Measurement harness on ECB+ test (206 documents, 20 true groups, L3020) | F simulation/fixtures/knowledge/ecbplus-docs.json | per method: developments out, pairwise F1, bytes ratio, slot retention | the harness reproduces 0.6357 with 11 groups and 0.7776 with 27 groups (L3020) within 0.005, else the harness is wrong; it prints headline-only retention and bytes, which fix the B-wave bars | `[S2]`, `[H1]` blind recount; CPU; low |
| A6 | Register judge, metric, n, baseline and bar for every row here and for the store's heads (T282 widened) | this file | ledger rows | fails if any package runs without its row | `[H1]`; none; low |

### Wave 2: compress correctly (one model, three rules)
| Id | Work | Input | Output | Pass line | Who, CPU, cost |
|---|---|---|---|---|---|
| B1 | Same-event pair judge, then average-link grouping on 1 minus its probability | ECB+ train pairs; features `developments_v0.py` already computes | small tree model exported like `fact_join` (L2956) | ECB+ test, one run: F1 at least 0.828 (headline-only 0.7776 plus the 0.05 margin registered at L3020); groups between 16 and 24 (truth 20; baselines 11 and 27); frozen-window gates re-proved (L3020 route). T278's ECB+ score is the baseline row | `[S3]`; CPU; medium |
| B2 | Independence by publisher owner: sibling feeds count once; copies by the existing 0.7 word-overlap rule (connect.md:6) | A1 window | `n_independent_owners` | 0 developments count two feeds of one registered domain as independent (baseline: Guardian US and World, BBC UK and Business counted apart, L2962). Shown as "never measured against outside truth" | `[S2]`; CPU; low |
| B3 | What is new per article; claim status from the factuality tagger | ECB+ gold event mentions (F fixtures/knowledge/ecbplus-join.json) | `n_new_claims`, `status` | beats the "everything is new" baseline by 2 standard errors on ECB+ test; baseline measured on train and the bar fixed before the test | `[S2]`; CPU; medium |
| B4 | Ladder into the store: concept, sub-concept, topic, theme, mixed flag. T277 (input ablation), T279 (hidden topics), T283 narrowed to the heads the store uses | DEV slice, MN-DS level-2 codes | ladder rows; scores or "never measured" | cards' own lines (MERGED.md:9, 11, 15); 52 of 96 mixed stays visible (L3036) | `[S2]`, `[H1]`; CPU; medium |
| B5 | Pull-out test v1 (G29), section 4 | A5 harness, B1 store | retention, time and bytes per answer | retention at least headline-only retention plus 2 standard errors at equal or fewer bytes (both printed by A5 first) | `[S2]`; CPU; medium |

### Wave 3: go deep over time (saga, retention)
| Id | Work | Input | Output | Pass line | Who, CPU, cost |
|---|---|---|---|---|---|
| C1 | Carry development ids across 3 windows in a row; reuse `developments_history.py` and `sighting_store.py` (T195 failed, L3535; reuse, do not rebuild) | 3 windows like A1 | one store over 3 windows | 3 of 3 complete under 60 min; at least 90% of ids survive a real rebuild, 0 collisions (baselines 97.5% cheap replay, 5 of 6 real rebuild, L3016; 90% bar foundation-map:122) | `[S2]`, MAIN runs; CPU; medium |
| C2 | Saga link rule: developments joined across windows by the same resolved named subject and the same sub-concept; T280 promotion rule plugs in here | Wikipedia Current Events bullets on disk, text only | `saga`, `saga_link` | section 4 saga test; two fails park it and open C4 | `[S3]` design, `[S2]` build; CPU; medium |
| C3 | Retention gate (G31): raw text may go once the item's quotes are stored and verified | owner policy, A3 | drop rule, "what is lost" list | pull-out answers from the store are byte-equal with and without the queue text present | `[S2]`; CPU; low |
| C4 | Conditional: name-masked entity typing (G8); contradiction score (G12) | Few-NERD on disk; a public contradiction set (INFERRED, licence check first) | one head, one score | unseen-name F1 above 0.6126 (baseline 0.5957, L3664) | `[S3]`; CPU; medium |

Order and reasons. A1 first: nothing can be measured without one complete window, and no window is complete (STREAMS.md:10). A2 before any score, or equal inputs give different knowledge (foundation-map:147). A3 before C3: once text is dropped a bad offset can never be repaired. A5 before B1, B3, B5: it prints the baselines their bars come from. B1 before C1 and C2: sagas link developments, so wrong developments make wrong sagas. A5, B1, B3, B5 share one fixture and one harness; A1, A2, A3, A4 share one window. Cards: T274 done; T275 held for the owner; T276 into A3; T277 kept in B4; T278 split into A2 and the B1 baseline; T279 kept in B4; T280 moves to C2; T281 waits; T282 becomes A6; T283 narrowed in B4.

## 4. Measuring the five properties (public or already-held truth; no human raters)
| Property | Measure | Truth | Baseline to beat |
|---|---|---|---|
| 1 Redundancy compressed | documents in to developments out; pairwise F1; independent owners per development | ECB+ test: 206 documents, 20 groups (L3020) | 11 groups F1 0.6357 (over-merged); headline-only 27 groups F1 0.7776 |
| 2 Saga | pairwise F1 over bullet pairs on different days that share a parent story | Wikipedia Current Events on disk: 23 days, 737 bullets, 382 with a parent story, 228 stories, 39 on 2 or more days, 16 on 3 or more (CMD-4; CC BY-SA, L2885). The `wikilinks` field is hidden from the pipeline | "no link" and "shares any capitalised name", both measured first; bar = the better one plus 2 standard errors, fixed before the run |
| 3 Compact store | store bytes over raw text bytes; list of dropped kinds | sizes only | 43.9 on w107 (CMD-1); 1.0 is the Wave 1 bar |
| 4 Fast pull-out | slot questions made by rule from ECB+ gold mentions (who, where, when of each group): share found in the store over share found in the raw documents by the same string matcher; lookup time and bytes read per answer | ECB+ gold mentions (Apache-2.0, CMD-5) | headline-only store, printed by A5 |
| 5 Evidence stays | share of claims whose quote is literally in the source at its offsets, checked at write time; the rest marked provisional or open | the text itself | 92.19% (L3596); bar 100% |
Limit: ECB+ is short, undated, 2010s news; live news stays the judge for speed and feed shape (A1, C1), ECB+ and the bullets for correctness.

## 5. Streams: one board
| Stream (STREAMS.md number) | Call | Runs now |
|---|---|---|
| 1 Topic reader, cards | merge into waves as section 3 | A3, A6; T275 held |
| 5 Chain windows | becomes A1 and C1; no other window runs | A1 |
| 3 Live feed | keep; A1 and C1 are its first scheduled consumers | as is |
| 4 Health, loop, sweep | fix the stale monitor only (G25) | MAIN, low |
| 2 Ledger tool | keep; record only | as is |
| 6 Viewer pages, 7 World News page | stop new pages; one store view after B5 | wait |
| 8 Heads and training | stop new heads except B1; retrain scheduler (G26) waits | wait |
| 9 Resident CPU services | keep | as is |
| 10 Contract v2 branch | wait for the owner; nothing here needs a release | wait |
| 11 Build-loop plan, 28 aspects | wait; this path touches aspects 5, 13, 22 and 28 (breakdown C rows) | wait |
| World state (T281, G19 to G21), levels 7, 8, 10 (G24), latency (G22), claims in 600 ms (G7), second source and language (G1, G2) | wait until Wave 3 closes | nothing |
| 13 Older consumer, 14 other repos | reference only, untouched | nothing |

## 6. Owner-only decisions, risks, unsupported statements
Decisions (one question each):
1. May developments, parked after two fails (L3043), reopen as a new registered round that uses a pair judge trained on ECB+ train?
2. Is a stored quote of at most one sentence per claim acceptable under "no raw paragraphs", and may raw text be dropped when the slow pass ends (G31)?
3. How is SEAL-A labelled and used: an item-clean upper bound now, or held until a publisher-clean slice exists (L4289)?
4. What is the rule for promoting a new topic or saga without human review (T280, MERGED.md:12)?
5. May a 600-story window run through the chain now, or does the standing hold cover it (foundation-map:132 did not check)?
6. Which run is "the working World News run" (no run id, L4293)?
7. Does World state wait until Wave 3 closes, and is the traits field kept or dropped (breakdown C row 27)?
8. Is ECB+ test acceptable for B1 after three earlier scored runs on it by threshold rules (L3020, L3039, L3043), stated on the result?
Risks: (a) the feed may hold too little redundancy even at 600 stories; then property 1 rests on ECB+ only. (b) With no redundancy a claim store may not be smaller than the text: 1,282 claims for 54 articles at a mean 777 bytes each today (CMD-2); the 1.0 bar can fail. (c) ECB+ test is worn; B1 could pass by luck of the split. (d) Current Events parents are editors' groupings of bullets, not of articles; the saga score may not transfer. (e) Queue text older than 7 days is gone (CLAUDE.md), so the 20,355 queued stories (foundation-map:8) cannot be replayed with text: INFERRED, not checked. (f) Slow clock at 3.1 s a story (foundation-map:92) caps a window near 600 stories. (g) `developments_v0.py` may not use scikit-learn; if B1 does, `distance_threshold` needs `n_clusters=None` and a precomputed distance matrix with average linkage (Context7 `/websites/scikit-learn_stable`; venv has 1.9.1, CMD-3).
Statements in STATE.md or GAPS.md the data does not support:
- GAPS.md:33 (G27) says the blind check was not run; it ran, 5 of 30 wrong (GAPS.md:38, L4293).
- STATE.md:42 gives the fact join one figure; L2956 has 0.506 on the full ECB+ test and 0.5133 on a 4-topic fixture.
- MERGED.md:10 fails T278 if the join F1 is under 0.778; that figure is document grouping, a different task (connect.md:12), so the line cannot be met meaningfully.
- STATE.md:51 "0.636, 0.636, 0.705 vs 0.778": the second run's baseline was 0.7404 (L3039).
- GAPS G16 and G30 "no cross-window store": `developments_history.py` and `sighting_store.py` exist; what is missing is use across windows and a pass (L3016, L3535).
- GAPS G29 "no pull-out": the answer tool exists (`educate.py`); the test is what is missing.
- GAPS G1: window 107 has 24 of 54 items at teaser depth (CMD-1); the w108 figure stays unestablished (GAPS.md:40).
- STATE.md:2 and TARGET.md assume windows show redundancy; CMD-2 shows none in 107 and 108.

## 7. Questions for Phase 3 and for MM3
Cost and tokens: (1) Can A2, A3 and A4 be one `[S2]` builder on one window pack instead of three? (2) Is `[S3]` needed for B1 and C2, or does `[S2]` with a `[H1]` blind recount do? (3) Which packages can be one script with no agent at all?
Measurement and outside truth: (1) Is the slot-match pull-out measure a fair stand-in for "answers a question", and what does it miss? (2) Is ECB+ test still usable after three scored runs, and is there an open-licence event-grouping set to replace it? (3) Does the bullet parent field measure a saga or only a topic?
Sequencing and dependencies: (1) Does anything in Wave 2 truly need A1, or can A5 start today in parallel? (2) Does holding T275 block B4? (3) Which owner decision blocks the most packages if it is late?
Simplest path, what to delete: (1) Can B3 or B2 be dropped without failing a TARGET.md property? (2) Is a SQLite store needed, or does trimming `knowledge.json` meet the 1.0 bar? (3) Which of the 31 gaps should be closed as "will not do"?
MM3 questions for the main session (plan and code text only; record which reviewer ran):
1. Does STRATEGY.md give every work package a pass line that can fail and a measured baseline? Files: STRATEGY.md
2. Does each of the 5 TARGET.md properties have a measure with a named truth set in STRATEGY.md? Files: STRATEGY.md, TARGET.md
3. Is any gap G1 to G31 neither assigned to a package nor marked wait or stop? Files: STRATEGY.md, GAPS.md
4. Does developments_v0.py store article text beyond quoted sentences in its output? Files: projects/world-state/developments_v0.py
5. Can sighting_store.py and developments_history.py carry one id across two windows as written? Files: those two files
6. Does educate.py answer only from stored edges, with no read of raw article text? Files: projects/world-state/educate.py
7. Does any Wave 1 package depend on an output of Wave 2 or 3? Files: STRATEGY.md
8. Is each card T274 to T283 given exactly one fate (done, held, merged, kept, waits)? Files: STRATEGY.md, MERGED.md

Commands. CMD-1: sqlite3 read-only on `runs-e2e-107/trace/queue_rows.sqlite` (`sum(length(title||teaser))`, `sum(length(body))`, `group by depth`) and `os.path.getsize` over `chain.jsonl`, `slow.jsonl`, `slow_consolidate/*`. CMD-2: `run.json` key `journal` of windows 107 and 108; `slow_consolidate/knowledge.json` keys `funnel`, `yield`, `edges` of 107. CMD-3: venv python, `sklearn.__version__`, `sqlite3.sqlite_version`, `create virtual table t using fts5(a)`. CMD-4: count of `parent` over `/workspace/data/anchors/current_events/2*.json`. CMD-5: `license` key of `ecbplus-docs.json`.
Context7 ids used: `/websites/scikit-learn_stable`, `/websites/sqlite_docs`. `/ekzhu/datasketch` was resolved, not queried and not used (not installed; the existing overlap rule is kept).

# Foundation map: the seven-stage knowledge pipeline, as it stands on 2026-12-05

Written by [F2], read-only pass. Source of the goal: owner words D69 (L3344) and D70 (L3345), and the Goal section of `/workspace/GO.md`. Nothing here uses Clef agreement or the Step 1 tolerance as a bar.

## Result first

1. **The pipeline exists in code for all seven stages and its fast half runs with no model server.** Checked today: 12 real stories from the news queue went through the per-article chain with networking removed from the process (no loopback, no internet), CPU only. Every model it uses is a file loaded in-process.
2. **No real story has gone through all seven stages since 2026-11-26.** The newest full window is `runs-e2e-102` (904 stories). The queue has taken in 20,355 stories since then (10,572 full text). No chain process is running. The 12-03 plan scheduled no fresh run.
3. **That newest window is not a clean foundation.** Its own `window.json` says `complete: false`: the slow pass covered 761 of 904 stories and two runner steps failed. Today's replays of its consolidation did not reproduce the sealed files, and showed why a replay cannot be trusted yet: the result depends on which Python runs it, with no error raised (section 3, item 5).
4. **The Decision stage has never given a full answer on that window.** Of 5,424 per-field outcomes (6 fields x 904 stories), 0 are `ANSWER`; three fields (change, size, traits) abstain on 904 of 904; four chain stages (time, novelty, sentence function, story factuality) are "not attached" on 904 of 904.
5. **Measured against outside truth, the stages split in three.** Passed a stated bar: entity types, claims, fact join, direction (finance text). Failed or at chance: developments (three fails), world state (at chance). Never measured: facts, area and domain roll-up, contradictions, linking, concepts, the answers. Weak results are training events, listed, not blockers.
6. **The 12-03 plan covered 5 of the 21 tasks' worth of this pipeline.** 11 tasks were ledger and contract work, 5 were judged against Clef or the engine tolerance, and none named a gate G0 to G6. Extract, Connect, ladder, concepts and the answer stage had no task. Section 3 lists 16 omissions with evidence.

## Terms

- **Stage**: one of the seven run-time steps a story passes through: Read, Understand, Extract, Connect, Knowledge, World state, Decision.
- **Gate (G0 to G6)**: playbook 00's name for a processing step (00 section 2). A stage is made of one or more gates.
- **Level (0 to 11)**: playbook 00.1's breakdown of knowledge, from intake up to the rendered view.
- **Fast clock / slow clock**: the per-article chain (budget 600 ms) and the pass that runs after a window of articles is finished (claims, identity, consolidation).
- **Window**: one batch of real stories run through the chain, stored in one folder under `/workspace/demo/mockups/structure-live/`.
- **Model server**: a separate process answering over the network (Clef, Jev, a classifier port). A model file loaded inside the chain process is not a server.
- **Outside truth**: a public data set with answers written by people who never saw our system (Few-NERD, CaRB, ECB+, SENTiVENT, CheckThat, GeoNames, Wikipedia Current Events). Agreement between our own systems is not outside truth.
- **PROVISIONAL**: output that runs and is shown, with no accuracy bar passed.
- **Sealed**: an output file stored with a hash of its content, so a later re-run can be compared to it.

## 1. How "runs without a model server" was checked

| Code | Check | What it covers |
|---|---|---|
| **A** | Ran today: `unshare -n ... live_trace.py --time 12` (network namespace with no interfaces, `HF_HUB_OFFLINE=1`, throwaway journal in scratch). 12 traced, 0 skipped. p50 573 ms, p90 910 ms on 10 stories after 2 warm-up (budget 300 / 600; recorded warm figure p90 541, L2898; today's sample is small and the machine was shared). | The fast clock: read, dates, spans, places, facts, entity types, topic, condition, decider, journal |
| **B** | Ran today: `unshare -n python3 slow_consolidate.py --trace runs-e2e-102/trace --out <scratch>`; exit 0, 33 s, all 8 output files written, but in a reduced mode: the fact-join model did not load under the system Python and the code fell back to a simpler rule on 340 merges (text in the output: "fact_join unavailable: No module named 'numpy'"). The full mode (venv Python, fact-join model loaded in-process) was started with networking on and stopped at my 10-minute cap before finishing, so the full mode is **not verified today**. | Consolidation, evolution, resource state, truth snapshot, answer index (reduced mode only) |
| **C** | Not run today. Search of the file for network calls (`requests`, `urllib.request`, `httpx`, `localhost`, port numbers, `backends`): 0 hits; the file ran on 2026-11-26 per `runs-e2e-102/window.json`. | Slow clock: claims, identity, contradictions, saved heads |
| **D** | Not run today. Same search: 0 hits. | Developments, ladder, concepts |

One exception found by the search: `wikidata_cache.py` fetches from Wikidata over the internet. It builds a cache offline and is not in the chain. Build-time is a separate matter: the trained heads learned from labels written by Clef, Jev, Sonnet and Haiku (`contract-v2.0-draft/components.yaml`, heads, `truth_source: agreement:clef`). Run-time needs none of them.

## 2. The map: every stage, gate, section and level, once

Columns: **Runs, no server** uses the codes A to D above. **Outside truth** gives the number and its ledger line, or "never measured". **12-03 plan** gives the round id from `integration-2026-12-03/plan/ledger-task-list.yaml` (I-ids) or `fable-migration-plan.md` (M-ids), or "not planned". Files are under `projects/world-state/` unless a path is given. Counts marked "w102" were read today from `runs-e2e-102/trace/chain.jsonl`.

| Stage | Item | Code (file) | Runs, no server | Measured against outside truth | Missing | 12-03 plan |
|---|---|---|---|---|---|---|
| Read | **G0** Normalize and identify | `live_trace.py`, `journal.py`, `source_adapters.py` | A | never measured. Counts only: w102 481 full text, 423 teaser only; read depth L2782 | language check, tenant and permission policy (one fixed value `public-news`), formats beyond news and Wikipedia bullets | I9 (config file only) |
| Read | **Level 0** Intake | same; second source adapter | A | never measured. Round C structural pass, 64 items (L3021) | email, chat, docs, transcripts adapters | not planned |
| Extract | **G1** Scan | `scan_gate.py`, `span_rules.py`, `structure_pack.py` (places) | A | places: GeoNames names test 64 mislinks to 0 on 125 names (L2852). Dates and spans: never measured (933 of 933 "resolved" is a count) | the Rust scan of 00 (Python regex today; `rust_pulse` is 54 lines); 10 MiB timing | not planned |
| Extract | **Level 1** Fragments | `facts_lib.py`, `analyze2.py` | A | never measured (status row `g2_facts`: unmeasured) | any accuracy figure for facts | not planned |
| Extract | **G2** Semantic solver | `facts_lib.py`, `fewnerd_typing.py`, `claims_v1.py`, `claims_units.py` | A (facts, entity types); C (claims, deferred to slow clock on 904 of 904, w102) | entity types: Few-NERD test F1 0.713 coarse, 0.566 fine (L2883). Claims: CaRB test F1 0.563, in-house scorer, official matcher not on disk (L2863) | claims inside the 600 ms budget (p90 676, L2898); official CaRB scorer; unseen-name split | not planned |
| Extract | **Level 2** Assertions | `claims_v1.py`, `g4_align.py` | C | CaRB as above; who-did-it 94.1% and 93.0% is an automatic check, not outside truth (L2962) | wrong-agent errors confirmed on real edges (L2962) | not planned |
| Extract | **Level 3** Entities | `fewnerd_typing.py`, `g4_align.py`, `wikidata_cache.py` (offline) | A, C | types: Few-NERD above. Identity: alias conflicts 85 of 94 against a Wikidata name search, a check the note itself calls unable to settle short names (L2885); 1 wrong merge in 61 on internal review (L2900) | an identity truth set | not planned |
| Understand | **G3a** Sparse classify | `landing_calibrate.py`, `reranker.py`, `expert1_runtime.py`, `direction_v1.py`, saved heads under `runs/pulse/` | A | topic: +10.7 points agreement with the publisher's own section, no forward gain (L2850). Direction: SENTiVENT 0.859, finance text only (L2895). Function head: CheckThat AUC 0.791 on 300 human-labelled items (L2795). Area, function and domain roll-up: never measured. Time, novelty: no truth, rejected (L2791) | w102: time, novelty, sentence function, story factuality not attached on 904 of 904; topic node abstains on 405 of 904; the hashed n-gram model of 00 is not in the chain (encoders are) | I1b, I5, I10a, I10b (all framed on engine keys or Clef); M6 has no task |
| Understand | **G3b** Deeper CPU classify, abstain | encoder heads in `live_trace.py`; `route.py`, `decider.py` | A | decider rules replay 160 of 160 Lean cases (rule consistency, not accuracy) | per-head escalation: no measured comparison of "encoder on every item" against "sparse first" on the same data | I4 (as engine replay) |
| Understand | **00 section 13** Classifier training and rollout | `kit/teacher`, `kit/student`, `kit/eval`, `runs/label_store`, `leakage_check.py`, `forward_test.py` | n/a (build-time; teachers are model servers) | per head as in G3a | drift monitor; retrain shown to help (forward test: no gain, L2850) | I10b |
| Connect | **G4** Align | `g4_align.py`, `fact_join.py`, `consolidate.py` | C; B for consolidate | fact join: ECB+ F1 0.513, bar 0.49 (L2956). Contradictions: never measured (one synthetic control; 7 real pairs on one area, L2955) | contradiction truth; tenant-scoped indexes | not planned |
| Connect | **Level 4** Corroboration, contradiction | `consolidate.py`, `slow_consolidate.py` | B | ECB+ join above. Independence and reinforced precision are internal checks (L2962) | w102: 250 reinforced, 2 contested out of 15,450 assertions | I6, I7 (repeat counting and store) |
| Connect | **G5** Evolve | `evolve.py`, `structure_pack.py` (IPTC, WordNet link) | B | never measured. 57% of entities get their IPTC place only from the article topic (L2796) | nothing has ever been promoted: 0 candidates (L2881); today's replay 2 candidates, 2,531 clusters fail the "seen in several windows" gate | not planned |
| Connect | **00 section 8** Observation, assertion, concept | `slow_consolidate.py` (three layers in `consolidated.json`) | B | ECB+ join above | match weights per 00 formula not reported separately | I7 |
| Connect | **00 section 9** Dynamic ontology | `evolve.py`, `lean/Props.lean` (no-cycle rule) | B | never measured (no promotion to score) | comparison with stream clustering; a promotion ever happening | not planned |
| Knowledge | **Level 5** Developments | `developments_v0.py`, `ladder_v0.py`, `concepts_v0.py` | D | ECB+ document groups: FAIL three times, F1 0.636, 0.636, 0.705 against headline-only 0.778 (L3020, L3039, L3043). Ladder: no placement bar; ties decide 45 of 96 (L3036). Concepts: never measured (fact coverage 37.5% is internal, L2991) | a developments method that beats headline-only | I8 (warm replay; not quality) |
| Knowledge | **Level 6** Change over time | `developments_history.py`, `repeat_census.py` | D | seeded reorder control: ids survive 97.5%, 0 collisions (L3016). Repeat counts are internal (L3122, L3200) | cross-window store (not built); only two usable windows | I6, I7, I8 |
| Knowledge | **00 section 18** Consolidation (items 1 to 9) | `consolidate.py`, `slow_clock.py`, `slow_consolidate.py`, `journal.py` (copies) | B, C | none for the section; structural checks 22 of 22 (L2859) | 10k-article checkpoint (windows are 464 and 904); syndication detection scored against truth; item 9's "not built" line is out of date | I6, I7, I8; M12 (proposal only) |
| World state | **00 section 10** Macro Pulse | `ledger_split.py` (V, change, novelty, conflict, uncertainty per resource), `resource_truth.py`, `resource_rule.py` | B | Wikipedia Current Events: 25 of 122 = 20.5%, chance 20.6%, bar 80% (L2885); 27-cell weight grid stays near chance (L3130); 0 of 26 resources earn a scored row (L3153). w102: 0 checkable units | all 26 resources are guesses; coverage and freshness not shown as separate numbers | I10c |
| World state | **Level 9** Relevance and rank | `simulation/check-ranking-hindsight.py` | D | persistence after a freeze: no rule beats recency and random (L3119) | any ranking signal | M8 scored it; no follow-up |
| Decision | **G6** Educate | `decider.py`, `educate.py` | A (decider); B (answers) | never measured. Pointers resolve 100% on fixtures (L2882), a structural check | w102: 0 `ANSWER` outcomes of 5,424; change, size, traits abstain 904 of 904; today's replay: 10 names with statements | not planned |
| Decision | **Level 7** Meaning | none | n/a | never measured | everything; 00.1 marks it blocked | not planned |
| Decision | **Level 8** Projection | `developments_v0.py` (forward statements by wording) | D | never measured; speaker named 8 of 17 (00.1) | truth of forward statements | not planned |
| Decision | **Level 10** Reader state | view across cuts in the developments page (L3022) | D | not needed (deterministic); no test found | stored per-reader state (searched page and server, found only display preferences) | not planned |
| Decision | **Level 11** Render | `demo/mockups/knowledge-raw/index.html`, `simulation/server.py`, `simulation/raw-units.py` | page server running (pid seen); loads local models only (not re-checked for network) | grounding checks are structural | page shows windows up to 102 only | not planned |
| All | **00 section 11** Lean | `lean/` (22 files); `Props.lean` proves evidence merge and no-cycle rules (L2878); `SpanDates.lean`; `Decide.lean` | offline | n/a (proofs) | roadmap phases P2 (chunk invariance), P3, P5, P6: no file found | not planned |
| All | **00 section 12** Test corpus T01 to T10 | none found by search (the ten cases appear only in the playbook) | n/a | never run | the ten cases as a runnable fixture | not planned |
| All | **00 section 14** Release gates (10 metrics) | pieces: `simulation/check-*.py` (27 files), `check-durable`, timing mode | A for timing | provenance: 4,556 of 4,556 state rows carry evidence (L2848). Replay: see section 3 item 5. Latency p50 and p90 only | tenant access, stream invariance, escalations per 1,000, p95 and p99, 10 MiB input, promotion precision | M11 latency (no task) |
| All | **00 section 15** Repository structure | Python prototypes in one folder (596 files); `rust_pulse`, `rust_decider` | n/a | n/a | the Rust crates, `tests/`, `benches/` layout | not planned |
| All | **00 section 16** Implementation checklist (7 items) | covered by the rows above: 1 timing, 2 trace schema, 3 heads, 4 claims, 5 `g4_align`, 6 `evolve`, 7 Pulse and answers | as above | as above | no item is ticked in 00; items 3 and 4 differ in method from 00 (encoders, dependency parse) | not planned as a list |

What one real story gets today, by stage (w102, 904 stories): Read 904 read (423 teaser only). Extract: facts 904, entity types 880, places 734; claims on 761 after the window. Understand: topic 499 placed, condition ran 807, three fields off. Connect: 15,450 assertions, 250 reinforced, 2 contested. Knowledge: developments and ladder built on request by the page. World state: 26 resource rows, all guesses. Decision: provisional story type on 775 and topic on 695; nothing else.

## 3. What the planning left out

Each line: the omission, then the evidence.

1. **No inventory by stage or gate.** The task list never names G0 to G6 (search count 0 in `ledger-task-list.yaml`, `framing.md`, validation plan). Of 21 tasks, 11 are contract or ledger kit, 5 are judged against Clef or the engine tolerance (I1b, I4, I5, I10a, I10b), 5 touch the knowledge pipeline (I6, I7, I8, I9, I10c).
2. **Whole stages with no task.** Components `evidence-record` (Extract), `identity-join` and `consolidation` (Connect), `ladder`, `concepts`, `pointers` (Decision) are named by 0 of 21 tasks.
3. **No fresh run through all stages.** Newest window folder is dated 2026-11-26; queue newest item 2026-12-05 21:53; `ps` shows only the page server.
4. **The base window was incomplete and used as sealed input.** `runs-e2e-102/window.json`: `complete: false`, "slow: cut, 761 slow records for 904 traced articles", "consol: failed rc=3", "align: failed rc=3". I6, I7 and I8 read this window.
5. **Replay equality was assumed and is not demonstrated.** Four components carry `truth_source: replay-equality`. Today's replay of window 102 consolidation recorded the same inputs as the sealed run (same chain hash, same store hash, 761 slow lines) with code files last changed 2026-11-24, yet 6 of 8 files differ: assertion edges 15,676 against 15,450; merged slots 339 against 526. Cause found for my run, see "Replay isolation" at the end: a silent fallback under the system Python, plus the output folder's path written inside the files. A like-for-like replay did not finish, so equality with the seal is neither shown nor refuted.
6. **The Decision stage's empty output.** Counts in result 4; no task mentions the answer stage (`educate` appears once in each plan document, never in the task list).
7. **Four stages built but not attached.** Function and factuality heads were trained and saved (L2795); the chain records them `not_attached` on every story; no attach task.
8. **Failed outside-truth results with no follow-up.** Developments failed ECB+ three times (L3020, L3039, L3043); I8 is a replay round, not a quality round. World state is at chance (L2885, L3130).
9. **Nothing can be promoted, and no round tests promotion.** `evolve.py` needs a term seen across windows; 0 promotions ever (L2881).
10. **00 section 12 corpus.** Not in code; not in the plan (one passing mention).
11. **00 section 11 proofs.** Phases P2, P3, P5, P6 have no file; "Lean" appears in the plans only as a "must not touch".
12. **00 section 14 gates without any number.** Tenant access, stream invariance, escalations per 1,000, promotion precision.
13. **Speed of the slow clock.** 2,379 s for 761 stories, about 3.1 s a story (`window.json`). At 00.1's 10,000 stories a day that is about 8.7 hours of single-process work a day, against a one-hour job cap. Round S is not scheduled.
14. **00.1 levels 7, 8, 10, 11.** Search counts in the task list for meaning, projection, reader state, render: 0.
15. **Run-time and build-time dependence were not separated.** The run-time chain needs no server (check A); the plan's rounds kept a Clef comparison in the loop for run-time questions (I4, I5 pass rules).
16. **The frame itself.** "Clef" appears 11 times in the task list and 17 in the migration plan; the migration plan's title is about moving tools into the model refiner, not about bringing the seven-stage pipeline in. This is what D70 rejects.

## 4. Completeness check

Every item of playbook 00 named in the brief and every 00.1 level appears in exactly one row of the table in section 2.

| Source | Items | Rows |
|---|---|---|
| 00 gates | G0, G1, G2, G3a, G3b, G4, G5, G6 | 8 of 8 (G3 is two rows, as in 00 section 2) |
| 00 sections | 8, 9, 10, 11, 12, 13, 14, 15, 16, 18 | 10 of 10 |
| 00.1 levels | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 | 12 of 12 (00.1 prints 0 and 1 on one line; split here) |
| Stages | Read, Understand, Extract, Connect, Knowledge, World state, Decision | 7 of 7, each with at least 2 rows |

Total 30 rows. Not in the table by the brief's scope: 00 sections 1 to 7 and 17 (design text and decisions; their content is carried by the gate rows).

## 5. Foundation sequence

Each step ships something a person can look at on real stories through all seven stages. Output may be PROVISIONAL. A weak score is recorded as a training event and does not stop the next step. Each check can fail, and step 2's check is not met today.

| # | Step | What becomes visible | Check that can fail (the pipeline's own goal it serves) |
|---|---|---|---|
| 1 | Run one fresh window of queue stories through the existing runner (`kit/live/chain_windows.py`: fast clock, slow clock, consolidation, status), chain processes with networking removed | A new window on the knowledge page with all seven steps filled for today's stories | `window.json` says `complete: true`; slow records equal traced stories (was 761 of 904); each of the seven stages has output for at least one story; 0 network calls (00: "no LLM is required to classify an incoming item") |
| 2 | Make that window replay to the same files | A "replays equal: yes or no" line per sealed file | Two replays from the window's own folder give equal hashes for all 8 files and equal the seal (00 section 14, replay safety); a missing model stops the run with an error instead of a quiet fallback. Not met today on window 102 |
| 3 | Follow every shown statement back to its text | On the page, each answer line opens its source sentence | 100% of statements in the answer index resolve to a story id and a character span whose text contains the quoted words (00 section 14, provenance; 00.1 S4). Any miss fails |
| 4 | Show the Decision stage per story, field by field, with outcome and reason; attach the four saved-but-off stages as PROVISIONAL | A per-field table: answered, provisional, abstained, and why | Page counts equal chain counts; every abstain has a recorded reason; the number of fields at 100% "not admitted" is printed and must drop below 3 of 6 or be listed as training events with the truth each one lacks |
| 5 | One command re-scores every stage that has a public truth set on disk, on the frozen code of step 1 | One scoreboard: stage, truth set, score, recorded score, "never measured" where none | Each re-score reproduces its ledger figure within its stated noise, else fail; every row of section 2 shows a number or the words "no public truth on disk" |
| 6 | Run the ten cases of 00 section 12 through all stages as a fixture | Ten rows, expected behaviour against actual | Pass or fail per case, printed. Expected today: several fail (private evidence, chunked input); those are the gap list |
| 7 | Run three windows in a row, carrying identity and developments forward | "What changed since the last window" on the page | 3 of 3 windows complete inside the one-hour cap; at least 90% of development ids survive with 0 collisions (00.1 round D bar); slow-clock seconds per story times stories per window stays under the window length |

Order: 1 before all because nothing else can be looked at without a current window. 2 before 3 to 7 because their numbers mean nothing if the same inputs give different outputs. 3 and 4 make the claims-and-evidence chain and the decision visible. 5 and 6 put the pipeline's own bars beside it. 7 is the first step that exercises the slow consolidation across windows, which promotion (00 section 9) depends on.

## Not verified

- Slow clock, developments, ladder and concepts were not executed today (codes C and D): file search and the 11-26 run record only.
- Ledger lines were opened for the figures quoted; the first 430 characters of each, except L2885 read to 1,500. Later caveats inside those lines may be missed.
- The page server's own code was not checked for network calls beyond a count of matching lines (9, not read one by one).
- "Never measured" means no outside-truth score was found in `demo/mockups/knowledge-raw/status.json` (dated 2026-11-26), the component list of 12-03, or the ledger lines after L3061. The whole ledger was not read.
- Whether a fresh chain run is covered by the standing HOLD (D57, L3037) was not checked.

## Replay isolation

Three replays of window 102's consolidation were run today into scratch folders (nothing in the window folder was touched).

| Run | Interpreter, network | End state | Assertion edges | Merged slots |
|---|---|---|---|---|
| Sealed, 2026-11-26 | venv, on | done, 630 s | 15,450 | 526 |
| 1 | system `python3`, removed | done, 33 s | 15,676 | 339 |
| 2 | system `python3`, removed | done, 35 s | 15,676 | not read |
| 3 | venv, on | stopped at the 600 s cap, 2 of 8 files written | none | none |

What this shows:

- **Silent fallback.** Runs 1 and 2 could not load the fact-join model ("No module named 'numpy'" under the system Python) and merged by a simpler rule 340 times. The run still ended `done` with exit 0. The sealed file has 0 such fallbacks. The script's own docstring gives `python3 slow_consolidate.py` as the command; the runner uses the venv. Same inputs, different knowledge, no error.
- **Folder path inside the files.** Runs 1 and 2 used the same command and differ in file hash, because 908 resource edges carry the output folder's path (`"source": "<out>/ticks.jsonl"`). `knowledge.json`, `resource_state.json` and `ticks.jsonl` were equal between them. A replay into any folder but the original can never hash-equal the seal.
- **Like-for-like not done.** Run 3 is the only one comparable to the seal and it did not finish inside 10 minutes (the sealed run took 630 s, and run 3 shared the machine with run 2).

Scratch outputs: `/tmp/claude-0/s/980667683010/scratchpad/sc102`, `/tmp/claude-0/s/980667683010/scratchpad/sc102b`, `/tmp/claude-0/s/980667683010/scratchpad/sc102c` (temporary).

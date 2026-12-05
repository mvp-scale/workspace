# Decision layer (planner A, 2026-12-05)

Written by planner A `[O2]` (letter: Opus, from the system prompt; digit as assigned by the caller, not confirmed live). Design only; no ledger writes. Asked for by the owner in D59 (research ledger L3195). Planner B covers the work list and loop mechanics.

Ids: `L####` = research ledger line (`knowledge_pipeline/.ledger/ledger.jsonl`); `D-`, `F-`, `C-`, `S-` = World Engine ledger (`node tools/ledger.mjs show <id>`). Lines I opened: L2446, L2752, L3037, L3055, L3084, L3090, L3092, L3095, L3136, L3142, L3148, L3149, L3161, L3163, L3165, L3167, L3178, L3180, L3184, L3194, L3195. Anything else is cited from GO.md or the 12-03/12-04 plan files and is not re-checked by me.

## 0. What the layer is, and what it is not

- **Decision layer:** a fixed procedure that turns a blocked question into a recorded decision when files and measurements can answer it, and into one line on the owner's review sheet when they cannot.
- **It decides:** facts (a file or command says so) and reversible engineering choices (options scored on evidence, marked PROVISIONAL).
- **It never decides:** the owner's meaning, words or preferences; permissions (GPU, money, commit, restarts, page or live pipeline changes, engine change, contract release, licence, raters); any pass bar. It never sets, moves or rewords a bar (L2446), and a failed round stays failed. Agreement between models is not accuracy.
- **Classes:** (A) a measurement or file settles it. (B) a reversible engineering choice, settled by options + evidence, marked PROVISIONAL. (C) the owner's meaning or preference; work may continue only under a reversible PROVISIONAL default, with the redo cost written down. (D) hard gate: stop; it goes on the review sheet.
- **PROVISIONAL:** in force until the owner's review; every PROVISIONAL line names what is redone if overturned.

## 1. Every open question, classified

GO.md asks (five, split where one ask holds several questions):

| # | Question | Class | Can work go on? What is redone if the owner chooses otherwise |
|---|---|---|---|
| G1a | What the CPU reading is judged on, what makes it worth using (= T182 q3, decision 3, T192) | C (I4 run: D) | REVIEW 2026-12-05: the sealed I4 run below is withdrawn. L3165 says decision 3 "must be written before the run (L2446)" and ledger-task-list I4 owner_needs adds decision 4 and a HOLD lift by name; a sealed run is still a run. T192/T193/T198 are `gate:decision-3` in queue.yaml. Original text, for the record: The Fable method's Step 1 tolerance (d) (D-0004, F-0020) is a recorded bar, so results may be *reported against it as "Step 1 tolerance, as recorded"*, never as "worth using". The I4 tool arm (T192) must not run open: run it **sealed** (script saves per-story answers and all candidate measures, prints only the file's sha256; nobody opens it until the owner's rule is in the ledger). Redo if the owner picks another unit: re-score the sealed file, no new reads. Weakness: sealing is by promise, not by lock; record that. |
| G1b | May the engine run with unanswered questions (classify.py raises on a missing key) | D | No. Engine change (method step 5). |
| G2 | What counts as truth where no public set exists (Step 3, S-0003; blocks steps 4, 5, 11) | C (with an A part) | The A part runs: per-key truth map (which of the 16 keys have an open-licence public set that covers the question). For the rest, nothing is called accuracy; results say "agreement with Clef". Redo: none, the map is reused. Human raters are banned (feedback_no_human_labels), so the layer cannot offer them. |
| G3 | Knowledge page: first view, where the flow is off, what a sub-concept is (= T179 q1, q2) | C (+ D to change the page) | Evidence only: measure today's first screen (words, timings) and list candidate sub-concept sources with cost. No page edit. Redo: none. |
| G4a | Is D58 (an agent's reading of owner words, L3092) right, and does it reach knowledge evidence work | C | The layer cannot rule on what the owner meant. Default: read D58/D59 narrowly (plan rounds on copies, CPU, no page/live change). Redo if the owner reads it wider: nothing lost, only delay. |
| G4b | GPU on the 5090: owner grant L2752 (2026-11-20, jobs up to 1 h) vs loop_permissions.json (written 2026-11-08) and GO.md RULES (12-04, agent text) listing GPU as needing a yes | D | A file shows the dates, but a permission conflict is not a data question. Apply the stricter reading: no GPU. |
| G4c | Apply the I3a patch and restart the ledger viewer (T188) | D | No. Tool change + restart. The A part is done: who criterion NOT MET as worded (524 of 3066 lines, L3180); it stays not met, never reworded by the layer. |
| G4d | T184 takeover | D | Closing a task another session holds. Prepare the close packet (A), do not close. I did not verify what "takeover" refers to beyond GO.md. |
| G4e | Daily token limit for the loop | C | Default (review: one budget for both files): work-and-loop.md section 4, at most 6 Sonnet builders, 12 Haiku checks, 20 local MM3 runs, 600k helper tokens, 0 USD, 0 GPU min a day, PROVISIONAL. Redo: none, only pace changes. |
| G5a | Ledger shape: upgrade in place (A) or new (B) (= T182 q1) | C to choose, D to apply | No further rehearsals (four done). Applying either is a contract/tool change. Redo: none until applied. |
| G5b | North-star sentence and layer names | C, no default | Must be the owner's words; no provisional text. Blocks I-pre, I2, I3b-d, I11a (and T187). |
| G6 | Method order: may steps 4-11 run on CPU against Clef (agreement only) while step 3 is open and cannot run as written (raters banned)? | D (added by review) | CLAUDE.md: "12 steps, in order, as written" and act inside the current step. No recorded decision. Queue B4, B5, B6, S04p, S05off, S07c, S08b, S11p are `gate:method-order`; F-0139 (step 8) already ran ahead of order. One owner yes releases eight items. |

NEEDS YOU lines (session_start.py, 2026-12-05 09:01):

| Item | Question | Class | Notes / provisional default / redo |
|---|---|---|---|
| T171 | Resource seed: 26-row list or 6 | C | Default recorded: 26 rows PROVISIONAL (D57 V5, L3037). Redo: rerun resource-state rounds on the owner's list (CPU, under 1 h). |
| T173 | Train on SENTiVENT + crosswalk; MAVEN-FACT scoring-only or drop | D | Licence/anchor-data. A part done: no licence found for MAVEN-FACT (L3167), so training stays off; scoring-only stands. |
| T175 | Place grain: country or finer | C | Default recorded: country (D57 V5). Redo: re-aggregate at the finer grain. |
| T176 | Approve R7 wording and READINGS text | C (+ D for the page) | No default shown to readers. |
| T177 | Hosted cap 2.5 or 10 USD | D | Money. Loop spends 0 hosted. |
| T178 | World-state weights | C | Current weights stay, labelled PROVISIONAL (D57: 2-1 hold). Redo: recompute world-state scores (deterministic, minutes). Becomes A only if an outside outcome set to fit against is found. |
| T179 q1, q2 | Which flow is off; sub-concept source | C | See G3. |
| T179 q3 | Park round C2 | B | Default: park (no work lost). Redo: run C2. |
| T180 | Grouping fix a, b or c | D until D58 scope is answered (queue KN `gate:scope-D58`) | Then: a and b scored offline on copies against the bar already registered for B2/B3 (rule R-T180 below). c stays until the owner. |
| T182 | Four conversion decisions | see G1a, G5a, G5b, T173 | q4 (MAVEN) is a D confirm. |
| T183 | Engine-figures note on C-0013 or F-0020 | A | Rule R-T183. |
| T184, T185, T200 | All steps ticked: finish or close | A (T184 close is D, G4d) | Rule R-CLOSE. T184 packet needs the L3194 correction first. |
| T187 | Regenerate final list | none of its own | Waits on G5a/G5b. |
| T188 | Patch apply | D | See G4c. |
| T192 | Tool arm | D: waits on decision 3 + HOLD lift | No run, sealed or descriptive (review; L3165). |
| T194 | Partial (2 of 4 windows) | A | Rule R-T194. Rebuilding v7/fwd4 is not a B choice: the I6 abandon rule says do not rebuild (D, `gate:abandon-rule`). |
| T199 | Failed at 72.7% flagged (L3178) | A, already settled | FAIL stands. No owner step (its own line says so). No successor unless fresh evidence and a rule written first. |
| T42 | Stalled 24 days | A | Rule R-T42. |
| no-acceptance / no-steps | Make two warnings refuse | D | Changes the ledger tool's behaviour. |
| contract | D55, D58, D59 not in amendments.json | B | Add as pending amendments (not a release); reversible. |
| handoff, pages | GO.md 13 h stale; 6 pages stale | B (GO.md) / D (pages) | GO.md refresh is the main session's own handoff. Page rebuilds are "free" in loop_permissions.json but under HOLD in GO.md: apply the stricter reading. |

Counts before review (32 rows; review added G6 and moved G1a's I4 run, T180, T194 rebuild to D), by main class: A 5 (T183, T184/185/200, T194, T199, T42); B 4 (T179 q3, T180, contract amendments, GO.md refresh); C 12 (G1a, G2, G3, G4a, G4e, G5a, G5b, T171, T175, T176, T178, T179 q1-q2); D 8 (G1b, G4b, G4c, G4d, T173, T177, T188, rule enforcement; G4c and T188 are the same gate; page rebuilds also D); 3 inherit (T182, T187, T192). A parts inside C/D rows: G2 truth map, G4c who-count, T173 licence check. Plain reading: almost everything that blocks the goal is C or D. The layer can clear bookkeeping and evidence, not the owner's three big answers (G1a, G2, G5).

## 2. Pre-registered rules for A and B items (written before looking at any outcome)

- **R-T183.** Evidence: `node tools/ledger.mjs show C-0013` and `show F-0020`. Rule: the note goes on the item whose title or definition names the engine tolerance or its figures. Exactly one does: write the note there citing L3148, and record T183's criterion "note on C-0013" as NOT MET with that reason (the criterion text is not edited). Both or neither: park, review sheet.
- **R-CLOSE (T184, T185, T200).** Evidence: each task's acceptance lines in the research ledger + its close packet in `integration-2026-12-03/lanes/int/`. Rule: "passed" only if every criterion has a ledger line or file showing it met, and a blind Haiku recount agrees on each; any criterion unmet or unconfirmed: verdict PARTIAL or FAIL with the line ids. Denominator: criteria per task. T184: verdict text prepared, close waits on G4d.
- **R-T194.** Evidence: `find knowledge_pipeline/projects/world-state/runs/pulse -path '*v7*' -name knowledge.json` and the same for fwd4 (L3161 did this). Rule: zero sealed files for those windows means verdict PARTIAL, 2 of 4 windows, criterion 1 not met. Any found: the task is re-scored on them, nothing rebuilt.
- **R-T42.** (Review: T42/T148/T158 were already reviewed and kept open at L3057-L3059; apply only if a later line names new evidence; the queue's TRIAGE uses this pattern on the engine tasks.) Evidence: all T42 lines and the lines its open steps cite. Rule: each open step whose round or page is superseded by a named later line gets that line cited; all superseded: close as "stalled, superseded"; any step still live: keep open with one named next action. I have not opened T42's lines.
- **R-T180.** Evidence: a new held-out split never used in B2/B3 (L3039-L3043). The bar is the one already registered for those rounds, copied verbatim into the new card before any run. Rule: an option passes only if it clears that bar on the new split; the earlier FAILs stay. One passes: PROVISIONAL pick, page unchanged. Both pass: record both, owner picks. Neither: both FAIL, c stands, park. Needs the main session to record that D58/D59 covers offline scoring on copies (an agent reading, on the review sheet).
- **R-G2 truth map.** Evidence: per key (16), the set's name, licence text or file, whether its question matches the key, on disk or not; no downloads. Rule: a key "has truth" only if all three hold (open licence, covers the question, label present); otherwise "agreement only". Denominator: 16.
- **R-T179q3 / contract / GO.md.** Default applied, one note each, on the review sheet.

## 3. Protocol: blocked question to recorded decision

1. **Write it down.** One sentence, the task it blocks, which ledger owns it (engine items: World Engine ledger, `node tools/ledger.mjs`; pipeline items: research ledger, `cd knowledge_pipeline/.ledger && node cp.mjs`).
2. **Self-answerable?** Search both ledgers for a decision or owner words that answer it, then loop_permissions.json, CLAUDE.md, GO.md RULES. Found: apply, write a note citing the line. Stop.
3. **Classify** with these tests, in order. D: does acting need a permission on the hard-gate list or a flagged keyword? C: would the answer have to quote the owner's intent, words, priorities or values? B: are there two or more options, each reversible within 1 h CPU, with no bar touched? Else A. If unsure between C and B, it is C.
4. **D or C:** add one row to the review sheet (section 5). For C, apply the recorded default if one exists, else the cheapest reversible default, and write its redo list. Never invent a bar.
5. **A or B: pre-register** before looking: the evidence (file, command, denominator), the rule, and the action on each outcome. Engine: `ledger add decision ... --authorised-by D-....|method:N` and `ledger predict <ID> "..." --p 0.x --check ".."`. Research: `node cp.mjs note <T> "PRE-REG ..."` (or the card fields of `kit/live/run_round.py`). Record id first, then run.
6. **Gather.** Run the command; pin the output under `integration-2026-12-05/decisions/<item>/` with the command line in the file.
7. **Blind Haiku `[H1]`.** Given the file, the command and the question, never the expected value. It recomputes the number or reads the line.
8. **Local MM3.** `tools/mm3local class` on the pinned file only, 3 to 9 narrow yes/no questions that each name the file, one "none fits" option. Read the per-question p only (section 4). Cite the MM3 id.
9. **Combine.** Data rule result = R. Haiku matches R and every MM3 question agrees at p >= 0.70 / <= 0.30: record the decision (A: FACT; B: PROVISIONAL) with the three references. For B items MM3 checks only the factual premises (numbers and lines in the pinned files), never which option is better: calibration did not test judgments. Any disagreement or MM3 unsure: record it as a SPLIT with all three values, item stays open. Never pick a side.
10. **Two tries then park.** A split or failed check gets one retry with a changed method (different command or recount, never a changed rule or bar), with a new pre-registration. Second split or failure: park, with both ids, onto the review sheet. No third variant; no re-run on the same data until it passes.
11. **Record format** (both ledgers, one line): `DECISION-LAYER <class> <PROVISIONAL|FACT|SPLIT|PARKED> | Q: <one sentence> | RULE: <pre-reg id> | EVIDENCE: <file sha256, command> | HAIKU: <value> | MM3: <id, per-question p> | RESULT: <what follows> | REDO IF OVERTURNED: <list> | who [Xn]`.

## 4. How reliable is local MM3? Calibration result

Design (files in `calibration/`): 27 yes/no questions whose answers are settled by files in this repo, 13 true and 14 false, the answer key written and hashed before each run (`answer-key.md`, sha256 aeef52f7...; `answer-key-run3.md` written after runs 1-2, before run 3). Runs 1-2: direct lookups in decision-3-brief.md, loop_permissions.json, tools/mm3local, GO.md lines 1-6, ledger L3092, L3165, L3178. Run 3: one-step inferences (compare two numbers, count passing rows, a value against a bar). Hit = p >= 0.70 on a true question or p <= 0.30 on a false one.

| Run | Questions | Hits | Wrong | Unsure | Goal p | Gate |
|---|---|---|---|---|---|---|
| MM3-0893 | 9 (5 T, 4 F) | 9 | 0 | 0 | 0.50 | fail |
| MM3-0894 | 9 (4 T, 5 F) | 9 | 0 | 0 | 0.52 | fail |
| MM3-0895 | 9 (4 T, 5 F) | 9 | 0 | 0 | 0.26 | fail |
| Total | 27 | **27 (100%)** | 0 | 0 | | |

Per-question p ranged 0.89-0.98 on true and 0.01-0.14 on false. All three runs ran locally (baseURL 127.0.0.1:8018, cost 0).

What the number means:
- On narrow questions about a named short file, local MM3 read correctly every time. With 27 of 27 the true error rate could still be up to about 11% (rule of three, 95%).
- The **goal p and the gate are not reliable verdicts.** Every run "failed" its gate and the goal sat at 0.26-0.52 while every answer was right; the gate fails whenever a category mixes yes and no answers. The recent "failed or split" runs MM3-0883..0892 were mostly on plan-level goals; I did not check their per-question answers against truth, so I cannot say whether they were wrong or just rolled up badly.
- Scope limit (review): the calibrated files were 48-74 lines or single ledger lines. MM3's vote counts only on a pinned excerpt of that size (cut long JSON to the lines the question names); on longer inputs it is a flag, not a vote.
- Not tested: long files, judgments about plans, whether something is "enough" or "ready", questions written by someone blind to the answer (I wrote these knowing the key, which makes them cleaner than real use).

Weight (by the rule fixed in answer-key.md, top tier): **MM3 is one of two independent readers for A items** (with the blind Haiku), only via per-question p on pinned files. It never decides a C or D item, never closes anything alone, and its goal/gate line is ignored. An MM3 "unsure" or disagreement on an A item is a SPLIT (step 9), not a fail. Re-run this calibration (new questions, written by a Haiku that has not seen the answers) if MM3's model or wrapper changes.

## 5. Owner review: one sheet

The main session keeps one file, `integration-2026-12-05/review-sheet.md`, rebuilt at each loop END from the ledger lines tagged DECISION-LAYER. One row per item: id, class, question (one sentence), what was decided or defaulted, evidence ids (file, Haiku, MM3), redo list and its cost (minutes CPU), and an empty column KEEP / OVERTURN / ANSWER. C and D rows carry a short context brief link (feedback_context_brief_before_decision: open-ended, options at equal length, no recommendation in the framing). The sheet is sent once, at loop END, not item by item.

On the owner's reply: write the owner's words verbatim to the owning ledger first; for each OVERTURN, a superseding line naming the line it replaces, then run its redo list as new pre-registered rounds. Nothing the owner did not touch changes.

## 6. Main risks

1. The big blockers (G1a, G2, G5b) are C. The layer can make the loop look busy without moving the goal; planner B's loop must not count A/B closes as progress toward the CPU reader.
2. Sealed runs (G1a) rely on discipline; anyone who opens the file before the owner's rule breaks pre-registration. Record the sha256 at creation and again at scoring.
3. Successor rounds (T180, any I10b/I1b successor) can lower a bar by another route. Only on fresh data, with the old bar copied verbatim.
4. D58/D59 are agent readings. Every step that rests on them is marked as such on the sheet.
5. MM3's clean score is on easy, cleanly written questions; it is not evidence that MM3 can judge plans.

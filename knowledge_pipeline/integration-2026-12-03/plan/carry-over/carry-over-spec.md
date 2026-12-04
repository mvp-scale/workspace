# Carry-over spec: what v1 hands to v2, under each ledger shape

Author: Helper D, `[S?]` (letter Sonnet from the system prompt; effort digit inherited, level unknown: `~/.claude/settings.json` has no effortLevel). Plan only. Nothing here was applied to a real ledger (HOLD D57, L3037). "(mine)" = my own reading. `L####` = line number of `/workspace/knowledge_pipeline/.ledger/ledger.jsonl` (3,066 lines, sha256 `087bbe58...0e2f`), read with `sed -n 'NNNNp'`. `v1:L####` = the same line cited from inside a v2 ledger.

Words used: **carry** = copy a fact into the new record. **Shape A** = release contract v2.0 in place inside `.ledger`; ids continue. **Shape B** = a new sibling project `.ledger-v2`; v1 frozen. **Status word** = FAIL, PASS, WITHDRAWN, supersed(ed), PROVISIONAL, NOT decided, no gain, at chance, SCORE (the words the plan's round I2 says must survive verbatim). **Void** = a later line that withdraws or supersedes an earlier one.

Files in this folder (all generated or written by me, none touches a real ledger):
- `gen_carry_list.py` builds `carry_list.json` / `carry_list.csv` from v1 by rule (`python3 -I gen_carry_list.py`).
- `void_review.json` is my hand review of the void candidates the script finds (19 near candidates: 15 confirmed, 4 not voids).
- `carry_apply.py` turns the list into `node cp.mjs ... --project <copy>` commands, refuses id collisions, and runs the string check (`--verify`).
- `append_marker.mjs` appends a note with extra fields (`withdraws`, `supersedes`, `by`) through the kit's own writer, because the `note` verb cannot set extra fields.

## 1. What the generator selects (rule, then count)

Rule (the plan's I2/V4 list, §3 row I2 and §5 V4 of `fable-integration-validation-plan.md`, plus two labelled extensions):

| Reason | Rule | Rows |
|---|---|---|
| decision | every `decision` line | 57 |
| status-note | every `note` matching, case-insensitive, `SCORE|FAIL|PASS|WITHDRAWN|supersed|PROVISIONAL|NOT decided|no gain|at chance`, or the capitalised word `MISS` / `MISSED` (added after review G P1-9: 270 lines hold it, 17 of them no other status word) | 1,462 |
| verdict (added, review G P1-9) | every `verdict` line (13). It has no free text, so the row text is composed from its fields (`VERDICT FAIL on T5 (v1 verdict line, text 'T5 fail'); criteria: [result] criterion; ...`). `result` fail is a carry-negative (1 line: L111), any other result a carry-fact | 13 |
| open-block | every `block` of a task whose replayed final status is ready, in_progress or blocked (replay of task/start/block/done/verdict/drop) | 9 |
| engine-card | every note with an `engine` object | 60 |
| measure | every note with `measures` | 26 |
| rule-mode | every decision with `rule`/`mode` | 7 (D15-D18, D46-D48) |
| focus | every `focus` line | 2 (L216, L964) |
| open-task (my extension) | a task still ready or in_progress with no block line | 8 (T42, T148, T152-T155, T158, T181) |

Total 1,637 rows (was 1,607 before MISS and verdicts), by class: carry-fact 755, carry-negative 721 (was 529: +174 MISS lines moved from fact to negative, +17 MISS-only notes, +1 failed verdict), engine-card 60, carry-decision 52, measure 26, carry-open-ask 8, carry-open-task 8, rule-mode 7. Regenerate with `python3 -I gen_carry_list.py` (same sha256 on two runs). Line ids all match `L<line number>` (checked; the script exits 2 on a mismatch).

Two things the rule as written gets wrong or leaves open (mine):
1. **It is wide.** SCORE and PASS alone select 1,445 of 2,062 notes (70%). So "carry every matching note" means about 1,445 notes. I carry them all in the dry run (755 plain facts, 721 negatives) to measure the cost; the cheaper option is `--tier core`, which skips the 755 plain facts and keeps the negatives (it is safe only because both the generator and `carry_apply.py` ASSERT that no skipped carry-fact row holds a negative signal: a FAIL/WITHDRAWN/supersed/PROVISIONAL/NOT decided/no gain/at chance word, MISS/MISSED, or a failed verdict; a violation exits with an error instead of skipping it), decisions, open asks, engine cards and measures. Both are supported; the owner picks.
2. **Open work without a block line is invisible to the rule.** T42, T148 and T158 are in progress; T152-T155 and T181 are ready. None has a block line, so the rule skips them. I added `open-task` as a labelled extension (it is not in the plan's list).

Void rule: a later line that names `L<n>` (whole token) together with `withdraw`/`supersed`; a token written "by L<n>" is the replacement, not the target (so L3036 is not voided by "superseded by L3036"). 63 rows are named by such a line; 19 sit within 80 characters of the word ("near"); I reviewed all near candidates by hand in `void_review.json`: 15 confirmed voids, 4 false (for example L3057 cites L2442 as the OPEN ask; L2454 only restates L2446). The 46 "far" mentions are not treated as voids.

## 2. How each shape carries (one table)

| | Shape A (v2.0 in place) | Shape B (new `.ledger-v2`) |
|---|---|---|
| Line ids | continue (L3067 next); a v1 line keeps its id | restart at L1; every carried line cites `v1:L####` in its text (notes) or `--evidence file:knowledge_pipeline/.ledger/ledger.jsonl#L####` (decisions) |
| What is added | only void markers (15 notes with `withdraws:`/`supersedes:` and `by:`), the two enforce decisions (D63 `no-acceptance` and D64 `no-steps` once I-pre has written D58-D62; D58/D59 on today's ledger), and drop-and-refile of the SEVEN stepless open tasks (T148, T171, T173, T175, T176, T177, T178; `--refile all`) | everything below, in this order: T182 carry-over; decisions and focus with old D-ids; notes (negatives, facts); void markers; engine cards and measures; open asks and open tasks refiled; rule-mode decisions; D58/D59 |
| Decision ids | D1-D57 stay (D58-D62 from I-pre) | D1-D57 (and D58-D62 if I-pre ran in v1 first) re-recorded with the same ids FIRST; new decisions start at the v1 highest + 1 |
| Task ids | T1-T181 stay | T182 = carry-over; open asks refile as T183-T190; open tasks as T191-T198 (map in `carry_list.json` summary) |
| Evidence form | the line itself | `v1:L####` prefix on notes and in the refiled task's `why` (on a NEEDS YOU block the tag goes after the text, so the block still starts with "NEEDS YOU", amendment A2); `file:...ledger.jsonl#L####` on decisions; `<project>/carry-trace.json` maps each v1 line to the v2 line it became |

New ids start above v1's highest (D57, T181, L3066). **Collision rule:** carries run first; the script reads the target ledger and refuses, writing nothing, when a carried D-id is already there, when a planned T-id is there, or when a planned new id is not above the v1 highest. The kit does the same on its own for decisions: a second line with an existing decision id is refused as `settled` (`engine.mjs:223`: `if (l.for !== prior.id) bad('settled' ...)`; `settled` is in `DAY_ONE`, `engine.mjs:22-24`, so it cannot be turned off). A fresh v2 `D1` before the carry would therefore make the carry of v1 D1 impossible; shape A hits the same refusal if anyone retypes `D1`/`D2` (AGENTS.md uses D1 as its example id); the enforce decisions must be new ids above the highest, not D1 and D2 (shown in the report).

**One id rule (review G P1-7).** I-pre (`ledger-task-list.yaml`) records the owner's five decisions as D58-D62 BEFORE the carry or the release. The enforce decisions are therefore **D63 (`no-acceptance`) and D64 (`no-steps`)**. They are never typed: `carry_apply.py` computes them at run time as (highest `D` in the ledger it reads: the target in shape A, the v1 source in shape B) + 1 and + 2, and falls back on nothing stale. **Regenerate the carry list after I-pre** (`python3 -I gen_carry_list.py`): the list records the sha256 of the source ledger, and `carry_apply.py` refuses a list that no longer matches it (`the list is STALE ... regenerate`; shown in `H-fix-report.md`). On the ledger as it is today (no I-pre) the same code gives D58/D59.

## 3. Per old open item: classification, evidence, how it is carried

Classes: **carry** (a live fact or ask), **moot** (answered or dissolved by a recorded line), **drop** (no longer applies), **re-ask** (the question changed shape). The script is mechanical: in shape B it refiles ALL eight blocked asks as new tasks T183-T190 with the verbatim ask. The class below is what a person does after the carry (for example closing a moot one with a note citing its answering line). H1's Part 1 table (`val-H1-ledger-items-governance.md`) is the starting point; where I disagree I say so.

### 3.1 Research-ledger tasks

| Item | Evidence (line) | Class | What is carried and how (A / B) |
|---|---|---|---|
| T42 | task L965 (4 steps, 4 acceptance); L2310 REVIEW "still the umbrella"; L3057 "NOT closed ... same open ask as T148"; no block line; status in_progress | carry (task) + moot (the question it waits on) | The task is open. A: stays. B: refiled as T191 with its own 4 steps and acceptance, `start`, then `step` to v1's position (1 of 4). The question it waits on (L2442) was withdrawn at L2446; L3057 still cites L2442 as open: that conflict is carried as two lines, both with their status words |
| T148 | task L2177 (0 steps, 0 acceptance); block L2442 -> withdrawn L2446 ("WITHDRAWN: ... not answered"); restart L2452; L2454 clears the listing; L3058 keeps it "blocked on L2442" | carry (task) + drop (the question) | The question is carried as a NEGATIVE: L2442 text verbatim plus the void marker `withdraws: L2442 by: L2446`. The task has no steps and no acceptance (seventh stepless open task; H1 listed six): A: it is in progress, so it is not refused today, but a block-and-restart is refused once no-steps is enforced, so it is on the drop-and-refile list (`--refile all` refiles it as T190 with authored steps and acceptance marked `[AUTHORED by carry_apply, restate with the owner]`). B: T192, with authored steps and acceptance marked `[AUTHORED by carry_apply, restate with the owner]` |
| T158 | task L2635 (3 steps, 1 acceptance); in progress; L3059 "kept open ... B2 FAILED (L3039), B3 FAILED twice (L3041, L3043) ... PASS labels at L3031 and L3035 superseded by L3036" | carry (task) + carry-negatives | 144 of its lines are selected (most of any task). B: T197. The negatives are carried verbatim (section 4) |
| T171 | task L2805 (0 steps); block L2824 "26 rows ... PROVISIONAL"; warning L2823 | moot (working default) | D57 V5 (L3037) keeps the 26-row seed PROVISIONAL. The owner has not chosen (mine, agrees with H1 row 1). A: drop and refile (T171 is stepless; `start` is refused under enforced no-steps); I refiled it as T182 in the dry run. B: T183 carries the block verbatim; after the carry, close it with a note citing `v1:L3037` V5 |
| T172 | task L2807; block L2827; done L3048 "Closed 2026-12-03 as answered: ... L2870 records the owner yes ... build scored L2884" | moot (closed) | Not carried as open. The closing evidence and L2884/L2885 stay in v1; the score lines are carried as facts or negatives by the generator |
| T173 | task L2809 (0 steps); block L2830 two halves; D57 V3 keeps it open; L3037 lists "T173 crosswalk and MAVEN" as NOT decided | carry (half 2) + moot (half 1) (mine) | **Finding H1 missed:** L2870 ("OWNER YES 2026-11-21 'yes to all' on L2869") records T173 as "scored (not trained) on SENTiVENT"; L2869 says "do NOT train on SENTiVENT (LICENCE.txt project rule T96 scoring-only)". So half 1 ("grant training on SENTiVENT?") is answered in substance as no training (an agent's record of the yes; the T172 close, L3048, calls it that). Half 2 (MAVEN-FACT keep scoring-only or drop; licence gap, L724 per H1) and the crosswalk remain NOT decided (L3037). B: T184 carries the verbatim two-part block; the re-ask should name L2870 |
| T174 | task L2811; block L2833; done L3049 "Closed 2026-12-03 as answered ... US weekly series deferred (re-ask when a round needs it); scored L2885 (23 of 23 days)" | moot (closed); one deferred re-ask | The L2885 score (below) is carried as a negative. "US weekly series deferred" is a re-ask when a round needs it: carried only inside the done text, which is not a selected line; add a note when the round exists |
| T175 | task L2813; block L2836; warning L2835 | moot (working default) | D57 V5 (L3037) adopts country grain PROVISIONAL; the pre-registered agreement check (>= 0.80, 745 stories; H1 citing 131-T175) never ran. Same handling as T171 |
| T176 | task L2815; block L2839; D57 V4 "close T176 with a residual ask to approve R7 wording" | re-ask | B: T186 carries the block; the re-asked wording is "approve the replacement panel wording as PROVISIONAL, and readings R1/R2 separately" (H1 row 4) |
| T177 | task L2817; block L2842 "keep 2.5 USD (D43) or raise to 10"; D57 lists "which hosted cap governs" NOT decided; D12 L119, D35 L2020, D38 L2067, D43 L2169 | re-ask | B: T187 carries the block; D12/D35/D38/D43 are carried as decisions with old ids; the re-ask is "which single cap governs" (H1 row 5) |
| T178 | task L2819; block L2845; D57 "T178 weights (2-1 hold)" NOT decided | re-ask | B: T188 carries the block; "owner yes L2744" cited by the task was not opened (H1 not verified) |
| T179 | task L3050 (2 steps); block L3054 six asks; D57 V8 NOT decided | carry | The six asks are one block line: carried verbatim as one ask (H1 splits item 5 into 5a/5b; the block does not). B: T189 |
| T180 | task L3051 (2 steps); block L3055 options a/b/c; L3043 parked B3 | re-ask | B: T190 carries the block; the re-ask keeps option (c) PROVISIONAL unless a new pre-registered round is licensed (H1 row 14) |
| T181 | task L3056 ready (2 steps, 1 acceptance), no block | carry (task) | Missed by H1 (it lists asks only). B: T198 |

### 3.2 Decision D55 and amendments A1-A6

| Item | Evidence | Class | Carried how |
|---|---|---|---|
| D55 (L3010) | decision, owner 2026-11-24, accepts playbook 00.1 defaults D2-D6, "D1 stays no, D7 stays wait"; `contract_check.py` flags it UNRECORDED (H1 row 17) | carry (decision) | A: stays; propose amendment A7 in v2.0 text. B: re-recorded as D55 first (text verbatim after the prefix, evidence `file:...ledger.jsonl#L3010` plus its original `playbook/00.1...` file), and A7 in the v2.0 text |
| A1 (D44, L2327) closing rule: close only on evidence checked against raw lines; takeover needs owner authorisation | `contract/amendments.json` | carry (into v2.0 text, not into the ledger) | The decision D44 itself is a carried decision line. The v2.0 text is Helper B's draft; the amendment becomes moot as a pending item when v2.0 contains it. A: `amendments.json` resets with `reviewed_through` L3066. B: the file is not copied; v2.0 holds the rules |
| A2 (D44, D45) needs-you holds only owner calls; block line starts "NEEDS YOU" | same | carry (v2.0 text) | D44 (L2327) and D45 (L2370) carried as decisions; the NEEDS YOU prefix rule is part of v2.0 |
| A3 (D44) finished tasks without a verdict counted apart (awaitingReview) | same | carry (v2.0 text) | Already in the viewer code (`cp.mjs` `counts.awaitingReview`); text only |
| A4 (D46-D48, L2371-L2373) rules promoted to enforce: not-owner, step-order, acceptance-too-long | same | carry (decision + rule-mode) | They are rule-mode lines: B carries them with `--rule`/`--mode enforce` (without it the modes silently revert to warn: val-opus-review.md section 3 item 4). A: they stay in force |
| A5 (L2326, L2366) grep the whole ledger for decision lines before saying an owner question is open | same | carry (v2.0 text) | L2326 and L2366 are notes carrying "CORRECTION"/"INDEPENDENT REVIEW"; both are selected by the generator if they match a status word |
| A6 (D45) session start: `session_start.py`, `needs_you_audit.py`, `contract_check.py` first | same | carry (v2.0 text) | D45 carried; the scripts are tooling, not ledger lines (and the 36-40 files naming `.ledger` are the shape-B cost, see `val-opus-review.md` item 1.10) |

### 3.3 Main-ledger items (`node /workspace/tools/ledger.mjs show <id>`)

Both shapes leave the main ledger in place and cite it; nothing is copied (SERVICES.md "Keep them apart"; owner decision 5 in the captain brief is still open).

| Item | What it says | Class | Carried how |
|---|---|---|---|
| F-0020 | fact, proven, open: all-keys target under tolerance (d): pass at TPR .95 with FPR up to .0025, TPR .9 with FPR .001; TPR .8/FPR .005 fails (1.7x); evidence E-0116, E-0117 (`data/step1/jointfine-d.json`) | carry (by reference) | Cited as `main:F-0020` in the owner decision 3 text (daily-rate rule) and in K04; the v2 ledger never restates the numbers |
| C-0013 | concern, unproven, open: one model per ontology element was the intent; 328 engine questions (318 + 4 + 3 + 3); country asked separately; topic never asked | carry (by reference) + re-ask | Cited as `main:C-0013`; it is the join row for the crosswalk (K01). Re-ask only if the owner changes the one-model-per-element intent |
| S-0003 | step 3 of 12: a trusted human reference set for the 16 keys, raters, pool of 1,262 stories | drop (mine, needs the owner's confirmation) | Memory `feedback_no_human_labels` (owner 2026-10-31): human raters are off the table permanently; truth comes from public datasets. S-0003 asks for a human reference set, so it no longer applies. Left in the main ledger as history; the replacement is outside-truth sets |

## 4. The recorded negatives are carried AS negatives

A negative is carried as a verbatim copy of the v1 line behind a one-line prefix `[v1:L#### <task> <who> <ts>] ` (a NEEDS YOU block carries the same tag as a suffix). The prefix contains no status word (the string check asserts it). The void markers are separate notes with `withdraws:`/`supersedes:` fields.

| Negative | Line | Status words found (verbatim, from the generated list) | Class | Void marker |
|---|---|---|---|---|
| B2 FAIL | L3039 | SCORE, FAIL, fail, provisional, score | carry-negative | none (L3059 cites it as FAILED) |
| B3 FAIL try 1 | L3041 | SCORE, score, FAIL | carry-negative | none |
| B3 FAIL try 2, parked | L3043 | SCORE, score, FAIL, fail, PROVISIONAL | carry-negative | none |
| V2-B FAIL | L3066 | SCORE, FAIL, PASS, pass | carry-negative | none |
| L2885 outside check no better than chance (20.5% vs 20.6%) | L2885 | SCORE, FAIL, pass | carry-negative | none. Note: the plan's "at chance" phrase is not in L2885 (it says "no better than chance"); the line is caught by FAIL. "at chance" itself appears in L582, L2892, L2900 |
| L2442 withdrawn by L2446 | L2442 (text has "pass") and L2446 (WITHDRAWN, withdrawn) | L2446: WITHDRAWN, withdrawn; L2442: pass (inside "no reader can pass") | carry-negative both | `withdraws: L2442 by: L2446` (B: `v1:`-prefixed) |
| L3031, L3035 PASS superseded by L3036 | L3031 (SCORE, FAIL), L3035 (SCORE, PASS, FAIL), L3059 (the voiding line: FAIL, PASS, supersed) | as listed | carry-negative (L3036 itself is a carry-fact: SCORE only) | two markers `supersedes: L3031 by: L3059` and `supersedes: L3035 by: L3059`, each with `replaced by L3036` in its text |

Why the string check can be trusted (mine): it compares the carried text with the v1 text for exact equality (after stripping the fixed prefix), counts `PASS` and `FAIL` (case-insensitive) in both and requires the counts equal, and asserts each listed status word appears at least as often. A carried FAIL therefore cannot read as pass unless the code is wrong; the MM3 class run on the scripts asked this directly (section "MM3" of the report).

## 5. What the generated list found that the hand list (H1) missed

H1's table has 17 rows and cites 43 distinct line ids; 22 of them are in the generated list (the rest are warning lines, task lines of blocked tasks, and tasks L2380 etc.). Diff (mine, by script over `carry_list.json` and the L-numbers in H1 Part 1):

| Missed by H1 | Count | Why it matters |
|---|---|---|
| decisions H1 does not cite | 50 of 57 | H1 cites D12, D35, D38, D43, D55, D56, D57; the other 50 (D1-D11, D13-D34, D36-D37, D39-D42, D44-D54) are what a v2 ledger needs so decision ids stay unique; 20 of the 57 contain status words (`D57` carries "NOT decided" and "PROVISIONAL") |
| rule-mode decisions | 7 | D15-D18 (steps-unfinished, title-too-long, bad-steps, needs-unmet) and D46-D48 (not-owner, step-order, acceptance-too-long): without `--rule/--mode` they revert to warn in B |
| engine cards | 60 | only the LAST card is shown by the Engine tab (`cp.mjs:214`); all 60 are carried in order so the last stays last |
| measure lines | 26 | feed the Quality ratchet (gates history); carried so gate history is not reset |
| open tasks with no block line | 8 | T42, T148, T152-T155, T158, T181; H1 lists asks only |
| a seventh stepless open task | 1 | T148 (0 steps, 0 acceptance) joins T171, T173, T175-T178; T172 and T174 are stepless but closed |
| voids beyond L2442 and L3031/L3035 | 13 more confirmed | e.g. L1807 plan superseded (L1809), L2058 (L2488), L2536 (L2544), L1024 names (L1057), L2867 (L2869), L520/L567/L636/L652 (own statements withdrawn) |
| status-word lines overall | 1,445 notes | of which 529 negatives; T158 alone has 144 selected lines |
| T173 half answered | 1 | L2870 (see 3.1) |
| H1's 17-row count of NOT-carried | | the two NEEDS YOU asks "no-steps and no-acceptance enforce" have no decision line in v1 (H1 row 15); the generated list confirms: no decision line with `rule` no-acceptance or no-steps exists (the 7 rule-mode lines are others) |

H1 also lists the task lines of the blocked tasks (L2805, L2809, ...) as evidence; the generated list selects the block lines, not the task lines (the refiled task's `why` cites the task line as `v1:L2805`).

## 6. What is NOT carried

**Shape A: nothing is dropped from the record.** The file stays: 3,066 lines byte-identical (checked with `cmp` on the copy). What is not solved by staying: (a) seven stepless open tasks are stranded once no-steps is enforced (T171, T173, T175, T176, T177, T178 and T148, whose next block-and-restart is refused): `start` is refused, so they are dropped and refiled with new ids by `carry_apply.py --shape A --refile all` (T182-T187 for the six asks, T190 for T148; shown in `H-fix-report.md`); (b) the 69 warnings stay as history; (c) `amendments.json` needs `reviewed_through` moved (A7 added).

**Shape B does not carry** (each one measured or read from code; (mine) where marked):
- Original timestamps: a carried line gets the carry run's `ts`; the original `ts` and `who` are only in the text prefix. Ordering by time inside v2 is therefore carry order, not history order.
- Task association of engine cards and measures: they land on T182, not on their original task (`engine`/`measure` verbs fix the text). The v1 line id is in `<project>/carry-trace.json`, not inside the line (the verbs do not accept evidence). Kit change needed to put `v1:L####` inside: let `engine`/`measure`/`note` take `--evidence`.
- Closed work: 122 completed and 12 passed tasks, 16 dropped tasks, 135 done lines, 350 step lines, 168 start lines, 166 task lines (except open ones), 69 warnings, and ~617 notes with no status word stay in v1 only. v2 cites them as `v1:L####`.
- Open waves: none exist in v1 (zero `wave` lines), so nothing is lost.
- Ratchet: measure lines are carried, so gate history keeps its values; there are no `relax` decisions in v1 (no line has a `change` field), so no relaxation is lost (mine, from a key count of the ledger).
- Step positions: carried for in-progress tasks that keep their v1 steps (T42: 1 of 4); authored steps start at 0.
- The hash chain restarts; the viewer reads `../runs-live`, `../runs-history.jsonl`, `../projects/world-state/phases.json`, `../training/training.json` relative to the project (`cp.mjs:249-287`), so the new project folder must sit in the same place or those tabs go blank without an error (`cp.mjs:251, 258, 266` swallow missing paths).
- Bare `L####` in GO.md, SERVICES.md, playbooks, memory and MM3 logs keep meaning v1; in v2 write `v1:L####` or a v2 id explicitly. v2's own L-numbers overlap v1's until v2 passes 3,066 lines (Opus review section 2).

## 7. Mechanics used in the dry run

Shape B command order is in `carry_apply.py` `plan_B` and the module docstring. Shape A is `plan_A`. Both read only `carry_list.json` (and, for the warning citations, v1's `ledger.jsonl` read-only). The dry-run copies use a **structural stand-in** for v2.0: `contract/v1.0` copied and released as v2.0 in the copy only. Helper B is drafting the real v2.0 text in parallel; nothing here tests it. Anything in v2.0 that changes ids (stage, domain, capability, gate ids) would make the carried `focus` lines (L216 D05, L964 D02) and `measure` gate ids refuse or warn (`unknown-space`, `unknown-gate`); the dry run cannot show that.

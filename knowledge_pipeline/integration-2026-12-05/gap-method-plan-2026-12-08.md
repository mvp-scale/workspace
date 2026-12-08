# Gap method plan (2026-12-08), task T230 follow-on

Planner [O?] (Opus; `effortLevel` is not set in `/root/.claude/settings.json`, so the effort digit is unknown). Read-only planning; nothing was run except read-only counts, each shown with its command. Owner words (T230 note in the ledger tail; line id not copied here): "You can take this methodology and do it across the others because it just checks for the gaps and the missing elements and cleans it up."

Terms used below. **Gap check**: a script lists every item in an OLD source and looks for each one in its NEW place, then each miss gets a verdict that carries evidence. **Inventory**: the list of OLD items, read from a file on disk rather than from anyone's summary. **Verdict**: what happened to a missing item (MOVED, CONVERTED, RETIRED, CODE, LOST). **Receipt**: a file plus the command that made it, or a ledger line id, so that anyone can find the claim again and rerun it. **Unexplained**: an item that has no verdict, or whose verdict evidence does not check out by script.

## A. Bottom line

| | |
|---|---|
| Generalises? | **Yes**, provided the verdict rules get stricter. Today's MOVED and RETIRED verdicts were soft (`v4/gap-check-final.md`, spot check: 2 of 5 non-CODE verdicts kept only part of the content). |
| Reusable kit | One script driven by a config per target (inventory reader, new-place reader, match) + a verdict schema that a script can check + a blind second reader + a ledger receipt. |
| Order | Kit fix → viewer re-run (adds Story and the shell) → four small registers (queue, migration plan, amendments, services) → ledger (rides on T230 phases 0 and 2) → playbook to contract (largest) → one owner batch for every LOST. |
| Pass line | Per target: unexplained = 0, and the blind check agrees on at least 90 percent of decided verdicts. |
| Cost | About 1 Sonnet builder [S3], about 12 Haiku classifiers and checkers [H2], local MM3 samples, and Opus [O3] only if a blind check splits. No hosted calls, no GPU. |
| Owner gates | Restoring items into the live viewer, contract v2.1 release, commits, ledger phase 1 (`cp.mjs`/`engine.mjs`), and every LOST decision. |

## B. The method as a kit

The kit generalises `demo/mockups/viewer-redesign/v4/gap_check.py` (81 lines; it reads string literals from named functions in `.ledger/viewer.html`, labels each FOUND / CLOSE at 80 percent word coverage / MISSING, and writes `gap-check-report.md` and `gap-check.json`). Proposed home: `integration-2026-12-05/scripts/gapkit/`, with one config file per target. Output folder per target: `integration-2026-12-05/gap/<target>/`.

| # | Step | Input | Output file | Who | Receipt it leaves | What can fail |
|---|---|---|---|---|---|---|
| 1 | Define the OLD inventory | A source on disk: code literals, markdown headings and list rows, ids (T, Q, A, M, D), yaml items, ledger lines | `inventory.jsonl` (id, text, source path:line, group) + `inventory.sha` | script | the reader command, plus the sha256 and git rev of the source file | The source is itself incomplete, or the reader misses a part of it (as today with whole functions) |
| 2 | Define the NEW place | Paths and files named in the config | `newplace.txt` (normalised text) + list of files and shas | script | file list and shas | The new place is not built yet; the script must report it as ABSENT, not as a pass |
| 3 | Presence check | 1 and 2 | `presence.json`: FOUND (exact normalised substring), CLOSE (at least 90 percent of content words within one 40-word window of one file), MISSING | script | command, threshold, counts | Word-bag matching passes text that is scattered across the page; today's CLOSE used 80 percent of words anywhere on the page |
| 4 | Classify every miss (and every CLOSE) | MISSING + CLOSE rows | `verdicts.jsonl` in the schema below | Haiku [H2] classifiers, about 40 items each, with grep access | one row per item with evidence fields | Classifier gives a soft verdict; the step-4b script rejects it |
| 4b | Validate verdict evidence | `verdicts.jsonl` | `verdicts-checked.jsonl` (each row: ok, or rejected → LOST) | script | rejection reasons | The rules are too loose; see the rules below |
| 5 | Blind verification | random stratified sample of rows from 4b | `blind.jsonl`, `blind-score.md` | a different Haiku [H2] that gets only the old item + new place + evidence fields, not the classifier's reasoning; plus local MM3 on 10 rows | agreement over decided claims, the bar stated before the run | The checker agrees with itself (same model family): the script checks in 4b carry the weight, and agreement is not accuracy (CLAUDE.md) |
| 6 | Fix, restore or ask | every LOST | `lost.md`: restore patch for a mock page (no live viewer edit), or one owner yes/no line per item | Sonnet [S3] for mock restores; owner for keep/drop | ledger line per owner answer | Owner time; restoring into the live viewer is owner-only |
| 7 | Final tally | 3, 4b, 5, 6 | `final.md`: counts by verdict, unexplained count, blind score | script | command and counts | Counting a LOST with an open owner ask as "explained" hides it: final.md shows LOST apart from the rest |
| 8 | Ledger receipts | 1 to 7 | ledger PREDICTION before step 3; SCORE after step 7 citing commit, files and MM3 run ids; one line per owner answer | main session, via `cd .ledger && node cp.mjs note T<id> --who <code>` | line ids | Free-text notes: use the `rec` fields from ledger-merge-plan section 4.1 once phase 1 lands |

**Verdict schema (stricter than today; enforced by the step-4b script).**
- **MOVED**: `new_path` and `new_quote` are required. The script checks that `new_quote` is in that file after normalisation, and that it covers at least 60 percent of the old item's content words, or the row carries an explicit `meaning_kept` sentence that the blind checker must confirm. If either check fails, the row is rejected and becomes LOST.
- **CONVERTED**: `decision_line` (an L-id or D-id) is required, and the line must exist in `.ledger/ledger.jsonl` and name the item or its group. A `replacement` with `new_path` and `new_quote` is also required and is checked like MOVED. Today's fitness-test row would fail, because "the tests moved, the text did not" (`gap-check-final.md`).
- **RETIRED**: `authorised_by` is required. It must be an owner-words or decision ledger line id, or a contract id (Q-gate, P-rule, A-amendment) that exists in `.ledger/contract/v2.0/*.yaml` or `amendments.json`. A brief line or a planner's sentence is not enough: today several RETIRED rows cite `tabs-redesign-brief` only.
- **CODE**: allowed only by a listed pattern (CSS property, `aria-*`, SVG attribute, identifier, URL, format string with no words) or by a `never_rendered` proof (a code path). The step-1 noise filter removes the pattern cases before step 3, so they are never counted as old content. Today 52 of 148 misses were CODE.
- **LOST**: the default when any check fails.

**Today's weaknesses and their fixes.**
1. *Only named functions were read.* `.ledger/viewer.html` has 31 functions. The 18 the checker read hold 324 unique literals; the whole file holds 422, so 98 were never checked (count script `/tmp/claude-0/s/889875467776/scratchpad/lit_count.py`, which reuses gap_check's own filter). Unread: `story` 27, `storyOld` 22, `draw` 12, `alarms` 5, `healthLine` 4, `alarmStrip` 3, `roadmap` 2, `pulse` 2, `trainingView` 2, and others. Fix: read every literal in the file, then assign each one to a tab by walking the call graph from the dispatch table at `viewer.html:912`.
2. *Shared shell strings were missed* (alarms, health line, nav labels in `VIEWS`, line 210). Fix: a string that more than one tab reaches is filed under `shell`, and the NEW place for it is every v4/v3 page.
3. *Training wrapper missed.* The dispatch calls `trainingView` (line 497), which wraps `trainingView0`. Its two framing sentences ("Older consumer training record (reference only)") were never checked. The call-graph walk fixes this.
4. *truthStrip filed under Live.* `truthStrip()` is called only from `storyOld` (line 380) and `story` (line 425), not from `liveView`. So the LOST row "v6b-student is the challenger" is a Story string. The call-graph walk fixes this too.
5. *MOVED and RETIRED too soft.* The schema above fixes this, and today's 42 MOVED and 13 RETIRED are re-run through it.
6. *CODE noise.* Use the pattern filter at step 1, and add `aria-label`, `stroke-*`, and similar items to the pattern list.
7. *No blind check on the verdict table.* Today there was only my spot check of 10 rows. Step 5 adds a blind check with a stated bar.
8. *CLOSE was treated as present.* 83 rows passed on 80 percent of words found anywhere across all pages. Step 3 tightens CLOSE to a window match, and CLOSE rows go to step 4 too.

## C. Targets (found in files; counts from commands I ran)

| # | Target | OLD inventory source (exists?) | NEW place | Size (command) | Pass line that can fail | Who | Owner gate |
|---|---|---|---|---|---|---|---|
| V | Viewer, full re-run: 8 tabs re-checked + Story + shell | `.ledger/viewer.html` before the edit (git `ca67885`, per drop-register section 2) and HEAD. **Exists** | `demo/mockups/viewer-redesign/v4/*.html`, `v3/*.html`. No Story mock exists (drop register section 2), so Story's NEW place is HEAD `story()` | 324 covered + 98 unchecked = 422 literals before the noise filter (`lit_count.py`); today's run counted 341 with per-tab duplicates | unexplained = 0; blind at least 90 percent; and the old config reproduces 341/110/83/148 exactly (kit regression) | script, 4 Haiku [H2], 1 blind [H2], MM3 local | Restoring a LOST item into the live viewer = live change (owner) |
| Q | Work queue and needs-you → ledger tasks | `integration-2026-12-05/queue.yaml`, `needs-you.md`. **Exist** | `.ledger/ledger.jsonl` tasks; World Engine ledger for `S-`/`N-` refs (reference only) | 91 items (`grep -cE "^- \{id:" queue.yaml`): done 56, failed-stands 11, gated 20, parked 3, packet-ready 1, ready 1 (`grep -oE "state: [a-z-]+"`, which also counts one header line). needs-you: 6 asks + 4 "also open" (T173, T176, T177, T180) | every item's `ref` and `closed_by` resolve to a line, and the queue state matches the ledger state (the queue says the ledger wins); mismatches = 0 or each recorded | script + 1 Haiku [H2] for misses | none (read-only) |
| M | Fable migration plan M0 to M12 → tasks | `integration-2026-12-03/fable-migration-plan.md` (150 lines). **Exists** | ledger tasks T183 to T200 | 13 rounds (`grep -oE "\bM(1[0-2]\|[0-9])\b"`) + the config-file item (line 106) | every round maps to a task id with a state, or to a recorded drop. Known misses already: M6, M7, M11 have no task; M12 only partly (breakdown section G) | script + the same Haiku as Q | starting M6/M7/M11 work is not owner-gated; T153 to T155 stay HELD by the owner (L3699 item 3) |
| A | Contract amendments and v2.1 proposals | A1 to A6: `.ledger/contract/amendments.json` (`pending_for_v1_1`). A7: `integration-2026-12-03/plan/contract-v2.0-draft/amendments-folded.yaml`. **A8 to A13: no file on disk, only ledger note L3513 ("DRAFT ONLY, NOT WRITTEN to contract/amendments.json").** P1 to P7: ledger note L3562 only | `.ledger/contract/v2.0/*.yaml` | 13 amendments + 7 proposals = 20 | each is IN v2.0 (quote and file), PENDING with a line id, or DROPPED with an owner line; L3704 says A1 to A6 are already in v2.0, and the script must confirm that by quote | script + Haiku [H2] | applying any of them = contract release (owner) |
| S | services.md → real services | `knowledge_pipeline/services.md` (114 lines). **Exists** | `/workspace/service.yaml` + a local `curl` of each URL (localhost only) | 25 unique localhost URLs (`grep -oE "https?://localhost:[0-9]+[^ \|)]*" \| sort -u`); service.yaml declares 19 services (awk over the `services:` block) | every URL answers or is marked mock or retired with a line; every service.yaml entry appears in services.md | script only | starting or restarting a service to test it: :18770 is owner-only |
| L | Ledger → merged ledger | `.ledger/ledger.jsonl`: 3,904 lines and 218 tasks today (python count; it grows). OLD `ledger/ledger.jsonl`: 1,595 lines (merge plan section 2) | `ledger-index.jsonl` and `old-ledger-mirror.jsonl` (merge plan phases 2 and 5; **not built yet**) | baselines from merge plan phase 0 (not recounted by me): 44 of 138 tasks have an unscored last prediction; 3 stale open (T153 to T155); 152 done with no verdict; 58 owner-word lines | the merge plan's own lines: index covers every line, ledger sha unchanged, blind at least 45 of 50; plus here, every unscored prediction gets a score, an expiry or an owner-hold line | already planned under T230; the kit reads its output and does not rebuild it | phase 1 (`cp.mjs`/`engine.mjs`, v2.1 release, commit) is owner-only |
| P | Playbook 00 to 16 and 00.1 → contract v2 gates | `knowledge_pipeline/playbook/` (18 files). **Exist**. 00.1 is read-only (never edited) | `.ledger/contract/v2.0/quality.yaml` (49 gates Q01 to Q49, `grep -oE "\bQ[0-9]{2}\b" \| sort -u`), `method.yaml` (14 ids, P0 to P8 present) | 147 headings (`grep -cE "^#+ "` per file) and 708 list or table lines over `[01]*.md`. Aspect level: 28 aspects, 13 not addressed (breakdown section G, a planner's count) | every heading row is GATED (a Q-id exists, quote checked), RULE (a P-id), CONVERTED, RETIRED with an owner line, or LOST; plus the reverse direction: 12 of 20 run-time gates have no chapter (section G) and get a NEW-only list | script + 3 Haiku [H2] + 1 blind [H2]; Sonnet [S3] writes the aspect roll-up | adding gates = contract release (owner); editing 00.1 is forbidden |
| R | Known LOST items (no new inventory) | `drop-register-2026-12-08.md` section 6 + `v4/gap-check-final.md` | owner answers in the ledger | 4 from the register (T181 outside judges; traits, 51 questions; per-stage need-you counts; build-stage questions) + 41 viewer LOST + the 12 gates with no reading (register section 3) | each has an owner yes/no line id, or a restore with a quote | owner | **yes, every one** |

Checked and not a separate target: tabs-redesign-brief E-ids (25 distinct, `grep -oE "\bE[0-9]{1,2}\b"`). These are covered by V, because the brief is a plan and not an inventory. `receipts-2026-12-08.md` (74 rows, from `receipts.py`) is a model for step 8, not a target.

## D. Order, phases and cost

| Phase | Work | Agents (model) | Unattended cap | Owner yes? | Task id to open |
|---|---|---|---|---|---|
| 0 | Build the gapkit: config per target, all-literal reader + call graph, verdict schema, step-4b validator, final tally. Regression: the old config reproduces 341/110/83/148 | 1 Sonnet [S3] | 45 min | no (scratch and integration folder only; no commit) | T231 |
| 1 | Target V | 4 Haiku [H2] classifiers + 1 blind Haiku [H2] + local MM3 on 10 rows; Opus [O3] only if blind is under 90 percent | 45 min | no to run; yes to restore into the live viewer | T232 |
| 2 | Targets Q, M, A, S (script-heavy, 152 items in total) | 1 Haiku [H2] classifier + 1 blind Haiku [H2] | 40 min | no to run; A needs one to apply | T233 |
| 3 | Target L: read T230 phase 0 and 2 outputs into the kit's tally | 0 new (T230's own blind Haiku) | per T230 | phase 1 owner-only | stays under T230 |
| 4 | Target P (largest, most judgment) | 3 Haiku [H2] + 1 blind Haiku [H2] + 1 Sonnet [S3] roll-up | 2 chunks of at most 50 min | no to run; gate additions = release | T234 |
| 5 | Target R plus every new LOST: one batch of yes/no lines | main session writes; owner answers | n/a | **yes** | T235 |
| 6 | Combined tally: one "nothing lost" record | script | 10 min | publishing to a viewer tab = live change (owner) | T236 |

Totals: about 12 Haiku, 2 Sonnet runs, 0 to 2 Opus, and about 4 local MM3 sample runs. No hosted calls. The ids T231 to T236 are proposals; `cp.mjs` assigns the real ones, so check the next free id first. Never use B-ids, because the engine reads them as bugs (merge plan section 2, `engine.mjs:17`). Order rationale (mine): V first, because it proves the kit fixes on data with a known answer; then the cheap script targets; L waits on T230; P is last because it is fuzziest and needs the strict schema already proven.

**What the owner sees (recommended): one combined file**, `integration-2026-12-05/gap/nothing-lost.md`. It has one row per target (old count, found, moved, converted, retired, code, LOST, unexplained, blind score, receipt), then the LOST yes/no batch, with per-target detail one click away in `gap/<target>/final.md`. I recommend this over one page per target because the owner asked for no new pages (memory note "Services list, no new pages") and because it gives a single place to answer the LOST items. A card on an existing viewer tab can follow once the owner says yes (live change).

## E. Risks, and what would prove this plan wrong

| Risk | Check that decides it |
|---|---|
| The inventory source is itself incomplete (today: 98 strings never read) | Per target, a second reader counts the source in a different way (for example raw `grep -c` of quotes or headings) and the totals must agree within 5 percent; if they do not, fix the reader before step 3 |
| The classifier agrees with itself (Haiku checks Haiku) | The step-4b script rejects verdicts whose evidence does not resolve; the blind checker gets no reasoning; MM3 local is a second family; a split above 10 percent goes to Opus [O3] |
| The schema is too strict, so everything becomes LOST and the owner batch is too long | If LOST is over 25 percent of a target's misses, group LOST items by section and ask one question per group |
| A presence match is not the same meaning (a quote can be found while its sense changed, as with "v6b-student is the challenger") | MOVED needs `meaning_kept` confirmed by the blind checker when the quote differs |
| Targets drift (the ledger grows; pages change) | Pin the source sha and git rev in `inventory.sha`; a re-run against a new sha is a new tally, not an edit |
| Owner time | One batch per phase, yes/no only; defaults are listed but never applied without a line |
| Plan wrong overall | If the phase-1 blind score on V is under 90 percent after one retry with the strict schema, the method does not generalise as designed: stop and re-plan |

## F. Open questions for the owner (yes/no)

1. Is this correct: a RETIRED item needs your own ledger line or a contract id, and a brief or plan sentence is not enough?
2. Is this correct: you want one combined "nothing lost" file with per-target detail, and no new page?
3. Is this correct: Story's NEW place is the rebuilt live `story()`, since no Story mock exists?
4. Is this correct: A8 to A13 and P1 to P7 (ledger lines only, no file) count as inventory, and their gap check reports status without applying anything?
5. Is this correct: the playbook check compares headings and list rows against gates, and 00.1 is read, never edited?
6. Is this correct: phases 0 to 4 may run now without asking, and you are asked only for LOST items, live-viewer restores, the contract release and commits?

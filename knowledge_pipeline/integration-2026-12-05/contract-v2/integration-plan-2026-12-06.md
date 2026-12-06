# Integration plan to finish the migration, 2026-12-06

`[F2]` Fable planner, 2026-12-06 (letter from the system prompt; digit as given by the launching session, `~/.claude/settings.json` has no `effortLevel`). PLAN ONLY: this file is the only thing written. No job run, no ledger write, no hosted call, `/workspace/data` not opened.

Reading key. `L####` = line of `knowledge_pipeline/.ledger/ledger.jsonl`. `TL:n` = `integration-2026-12-03/plan/ledger-task-list.yaml` line n. `VP:n` = `integration-2026-12-03/fable-integration-validation-plan.md`. `MP:n` = `integration-2026-12-03/fable-migration-plan.md`. `RB:n` = `integration-2026-12-03/plan/cut-over-runbook.md`. `C2B` = the contract v2 draft in `integration-2026-12-05/contract-v2/draft/` (`README` = its README.md). `gaps:n` = `contract-v2/gaps.md`. `FM:n` = `integration-2026-12-05/foundation/foundation-map.md`. `(mine)` = my reading. `(guess)` = a number I made up. Older consumer = the World Engine and Clef work (`CLAUDE.md:13`): reference only.

---

## A. Result first

1. The original plan is still the right plan for the part that is left: finish the contract v2.0 draft, rehearse, release, cut over in place, verify (I1a, I2, I3d, I11a, I11b), and land the three pipeline-code rounds (I9, I7, I8). Nothing in it has to be replaced by a new idea.
2. All six breaking changes B1 to B6 in L3390 check out against the files (section B.0). They change how five rounds run (T184, T187, T191, T195/T196, T201). They do not add scope.
3. Nine rounds are already finished or closed and stay that way, including every round judged by Clef agreement or the engine tolerance (T185, T192, T193, T198, T199): their results stand as reference and are not rerun or repaired (B2).
4. Six new steps are needed, G1 to G6. Five need no owner: classify the unnamed stage code, add the confirmed gap rows and page views to the draft, give the draft a lint that can fail, and re-point the cut-over runbook. One (G6, the three replay fixes) is live pipeline code and is the owner's.
5. The owner is needed once, at the end, for three things: live pipeline code (G6, T197, T195, T196), the release words and the release itself (T182, T201), and the process stops around the release (T201, T202).

---

## B. Every original round, T182 to T202

### B.0 The six breaking changes, checked against the files

| # | Claim in L3390 | Check | Verdict |
|---|---|---|---|
| B1 | The 12-03 draft must not be released; runbook P3 and P10 still point at it | L3372 says do not release it. `RB:26`, `RB:34` and `RB:88` name `$PLAN/contract-v2.0-draft`. That draft carries K01 and K04 (`plan/contract-v2.0-draft/north-star.yaml:13-14`, `quality.yaml:1`) | holds |
| B2 | Decision 3, I1b, I4, I5, I10a judge by Clef agreement or engine tolerance | `TL:141` (one row per engine key), `TL:363-365` (inside tolerance (d)), `TL:394-395` (TPR/FPR against Clef), `TL:551-552` (agreement with Clef). `CLAUDE.md:13` forbids these as goal or bar. Rounds ran: L3216, L3275, L3304-L3305, L3288-L3289 | holds |
| B3 | Runbook shape A writes enforce rules; D63 and D64 keep them as warnings | `RB:115-124` uses `--with-enforce`; L3290 (D63) and L3291 (D64) keep both rules as warnings. `plan/cutover/dry_run_cutover.sh:72,74` hard-codes the flag. `carry_apply.py:412` already verifies without it | holds |
| B4 | C2B adds run-time stages to the journey; the plan withdrew that | `draft/README.md:8` and `draft/contract/journey.yaml` add seven stages; `VP:40` withdrew it and chose a `component` field; that field needed the kit patch, dropped at L3294 | holds |
| B5 | I7 and I8 measure on windows 101 and 102, whose replay does not reproduce | `TL:456-457`, `TL:499`. Window 102 is `complete: false` (`FM:83`); its replay gave 6 of 8 files different and a like-for-like replay did not finish (`FM:84`, `FM:136-150`); F2 failed for the same causes (`foundation/f2.md:5-8`). Windows 101 and 102 share 0 stories (L3201). Window 101 replay was not checked by anyone I can cite | holds for 102; 101 unverified |
| B6 | "Nothing downstream starts before I-pre" is out of date | `TL:54` says it. Since then D58 lifted the hold (L3092), twelve rounds ran, and the north star is asked at release (`GO.md:26`, `GO.md:29`) | holds |

### B.1 Status and disposition

Status is the last ledger line on the task. KEPT = runs as written. CHANGED = runs with the stated correction. CLOSED = finished or stopped; nothing more is done.

| Task | Round | Status today (ledger) | Disposition | Why |
|---|---|---|---|---|
| T182 | I-pre: record owner decisions 1 to 5 | blocked, waiting (L3369) | CHANGED (B6) | Decision 4 is D58 (L3092). Shape A is the team's working choice, not owner words (L3233). Decision 3's answer (L3226) is an older-consumer bar and is not carried into the contract (`README:52`). Decision 5: the World Engine ledger stays apart as reference (`CLAUDE.md:36`), MAVEN-FACT scoring only (L3235). What is left is the north-star sentence and layer names (L3234): asked once, inside the release ask (owner block O2). It no longer gates other rounds |
| T183 | I0: bridge notes | done (L3212); verdict fail (L3221): criterion 1 not met, the main-ledger note was not written (L3223) | CLOSED | The missing note belongs on the older consumer's ledger. Not written |
| T184 | I1a: draft contract v2.0 | in progress; not closed (L3162, L3225) | CHANGED (B1, B4) | Its deliverable is now C2B (L3378, L3379), not the 12-03 draft (L3372). Closes after G1 to G4, by a blind recount on C2B, criterion by criterion as worded at `TL:109-111`; a criterion not met as worded is recorded as not met (the T183 and T200 pattern, L3219). Holder is `S?`: takeover under D44 as at L3213 |
| T185 | I1b: crosswalk per engine key | done, FAILED stands: 52.0% against 50% (L3106, L3158, L3215, L3216) | CLOSED (B2) | Older-consumer frame. No successor (queue item B7 stays gated) |
| T186 | I1c: component cards | done, HIT (L3114, L3115) | KEPT (done) | Cards are in `projects/world-state/specs/component_cards.json`. G4 maps each card to a C2B capability so none is orphaned by B4 |
| T187 | I2: carry-over on a copy | blocked on T182 (L3297); four dry runs (L3186) | CHANGED (B3, B6) | No longer waits on T182. Final rehearsal is G5: shape A, no enforce decisions, no drop-and-refile (the refile existed only because enforcement strands stepless tasks, `RB:129`). What remains of the carry in shape A is the void markers (`RB:123`) |
| T188 | I3a: ledger kit patch | dropped on the owner's yes (L3294, D65) | CLOSED | Consequences accepted and stated: no `component` field (B4), no `who` rule, the viewer still shows blank tabs on a missing side file (`VP:149`); `RB:210` row V4 checks that by hand |
| T189 | I3b: scripts read either ledger | blocked until the release confirms shape A (L3314) | CLOSED at release | Shape B only (`TL:292`). Closed with one line when T201 confirms A |
| T190 | I3c: freeze guard | blocked, same (L3317) | CLOSED at release | Shape B only (`TL:323`) |
| T191 | I3d: cut-over dry run and rollback | blocked (L3320); rehearsal on C2B 16 passed, 0 failed (L3389) | CHANGED (B1, B3) | The L3389 run used `--with-enforce` and had no content lint. The final run is on the gap-closed draft, with G4's lint and G5's flags. Copies only, no owner (`TL:339`). It is repeated inside T201 on the exact folder the owner releases |
| T192 | I4: tool arm, 880 stories | done (L3275) | CLOSED (B2) | Reference only. Not a bar, not rerun |
| T193 | I5: tools against Clef per key | done, verdict fail (L3304, L3305); table descriptive (L3278); direction check 56 of 100 against 0.80 (L3283) | CLOSED (B2) | Reference only. The 56 of 100 is a mechanical check, not Clef; it stays a recorded miss for round two |
| T194 | I6: repeat census | blocked, partial: 2 of 4 windows (L3163); ranges missed (L3122, L3200) | KEPT | Close as recorded partial; the abandon rule forbids rebuilding the two windows (`TL:442`). Takeover as at L3213. No new measurement |
| T195 | I7: sighting store writer | blocked, waiting on live code (L3371); rehearsal circular (L3191, L3193) | CHANGED (B5) | Data moves from windows 101 and 102 to complete windows that replay equal after G6. See B.2 |
| T196 | I8: warm replay with cache | blocked on T195 (L3323) | CHANGED (B5) | Same data change; 101 and 102 share 0 stories (L3201), so the "known stories" half could never be tested on them. See B.2 |
| T197 | I9: one config file for flags | blocked on the live-code answer (L3326) | KEPT, after G6 | Its test replays 10 fixed stories (`TL:520`); replay reads text from the live queue, which deletes after 7 days (L3353), so it needs G6 fix 4 first. Ids are drawn from the F1 window |
| T198 | I10a: condition as atomic fields | done, verdict fail (L3288, L3289) | CLOSED (B2) | Reference only |
| T199 | I10b: tool label-checkers | dropped, FAILED 72.7% flagged (L3178, L3295) | CLOSED | A different checker would be a new task on fresh evidence (L3295). Not queued |
| T200 | I10c: world-state rule | done, verdict fail; weight grid FAIL (L3130, L3146, L3220, L3222) | CLOSED | Resources stay PROVISIONAL (L3237) |
| T201 | I11a: release v2.0 and cut over | blocked (L3329) | CHANGED (B1, B3, B4, B6) | Releases the gap-closed C2B, not the 12-03 draft; pre-conditions per G5's addendum; no enforce lines; the owner picks the B4 form at release |
| T202 | I11b: verify, resume writers | blocked on T201 (L3332) | KEPT, two expectations corrected | `RB:209` row V3 "166 tasks plus refiled" and `RB:211` row V5 "re-asked items under new ids" assume the refile, which no longer happens; G5 restates them as counts read just before the release |

Original plan rows with no T-number: M6 (story type with tool features), M11 (speed ledger), M12 (proposals) were never given tasks (L3390 "Not in plan"). They stay out (section E).

### B.2 The three changed pipeline-code rounds (fields not listed are unchanged from the task list)

| Field | T197 (I9, `TL:515-543`) | T195 (I7, `TL:451-481`) | T196 (I8, `TL:484-512`) |
|---|---|---|---|
| Order | first | second | third (`GO.md:15`) |
| Data | 10 story ids fixed from the F1 window (303 stories, `GO.md:21`), read from its saved text | three consecutive complete windows built by the existing runner after G6 (F7 shape, `foundation/f7.md:8-16`), back-filled from trace inputs | the same three windows on cumulative cuts, because disjoint windows share no article (`foundation/f7.md:8`) |
| Metric and bar | unchanged: 10 of 10 ids equal, 5 of 5 flow checks, 0 flags missing | unchanged: counters 100% equal, 0 rows on a second replay, sealed hashes unchanged, 21 of 21 checks at or better; the 60 s added time stays PROVISIONAL (F7 measured consolidation at 68, 149 and 343 s as the store grows, `foundation/f7.md:16`) | unchanged: 0 known stories shown as new, first_seen 100%, 2 of 2 piles byte-equal |
| Baseline | traces of the 10 ids saved before the change | rehearsal L3191: 8 of 8 counters, but same-code, so it shows repeatability, not correctness (L3193) | "known before" computed from the current window only (`TL:501`) |
| Known miss stated before the run | none | criterion 4 (`TL:459`): language is unknown on 31,195 of 31,195 rows (L3191) because the pipeline has no language check (`VP:113`). It is recorded NOT MET for language. No language tool is added (round two). The row guard gets a negative control for the string `unknown` (L3193) | none |
| Owner | live pipeline code: `live_trace.py`, `live_trace_v4.py` | live pipeline code: `slow_consolidate.py`; a sighting log under a git-ignored `runs/` path | live pipeline code: `developments_v0.py`, `ladder_v0.py` |
| Abandon, reversal | unchanged (`TL:537-538`) | unchanged (`TL:475-476`) | unchanged (`TL:506-507`) |

---

## C. New steps (only for a confirmed gap or a B-correction)

All: 0 USD beyond MM3 checks; CPU only (`CUDA_VISIBLE_DEVICES=`); no job over 60 minutes; prediction line before, score line after, written by the main session; MM3 sees our code and write-ups only, never article text (`CLAUDE.md:23`). Token figures are guesses against the 600k daily helper budget (`GO.md:36`).

```yaml
- id: G1
  title: "Classify every unnamed stage-code file: run path or not"
  maps_to: "gaps.md 'Whole folder' and 'Run-path closure' (gaps:8, gaps:24); T184"
  acceptance:
    - "Each of the 395 files in parts/uncovered-stage-code-files.txt has exactly one class and one evidence cell, so 395 of 395 are classified (denominator: lines of that file, 395 by wc on 2026-12-06)."
    - "Classes are fixed before the run: run path (reached from kit/live/chain_windows.py, live_trace, slow_clock, slow_consolidate, simulation/server.py or simulation/raw-units.py by import, by path string or by subprocess); builds a run-path file (writes a model or data file the run path loads); check or measurement; experiment (one-off, cites a ledger line); older consumer (reads probes/, Clef label files or the engine replay)."
    - "A blind Haiku recheck of 30 randomly drawn rows finds 0 wrong classes; rows it calls partly supported are counted and listed."
    - "A file that cannot be classed from code or docstring is written 'undecided' and counted; none is guessed."
  steps: ["Classes and evidence rule written to the ledger first", "Mechanical pass: import graph plus path-string and subprocess grep from the six runners", "Helpers read docstrings for files the mechanical pass leaves open", "Blind sample check, then the table is frozen"]
  owner_needs: "none (read-only; one new file in the draft folder)"
  model_tier: "mechanical pass inline; H2 helpers in a fan-out for docstring reading (about 120k tokens, guess); S2 only for the 'undecided' rows; check blind H2 plus MM3 class on the classifier script"
  pre_registered_test:
    data: "projects/world-state/*.py: 596 files, 395 named nowhere (gaps:8)"
    metric: "files with one class and evidence / 395; wrong classes in a blind sample of 30"
    baseline: "0 of 395 classified; the import closure from 13 entry files reaches 17 files, all already named, and is known to undercount (gaps:24)"
    bar: "395 of 395 (exact) and 0 wrong of 30. Derivation: completeness is a count; 0 wrong is the level the C2A blind sample reached (0 wrong of 20, inventory.md:11). 0 wrong of 30 only bounds the wrong-class rate under about 10% (3 divided by n); say so in the score line."
    noise_floor: "0 for the count; the sample bound above for the classes"
  cpu_minutes: 10
  usd: 0
  abandon_rule: "If more than 79 files (20%) are still 'undecided' after the helper pass, stop, record the count, and carry them as 'undecided' into G2; do not add a third pass."
  reversal: "Delete the one new file (literal path below)."
  writes: "integration-2026-12-05/contract-v2/parts/run-path-classes.tsv"
  evidence: "gaps:8, gaps:24; L3394; inventory.md:11"

- id: G2
  title: "Add the confirmed stage-code and measurement gaps to the inventory and rebuild the draft"
  maps_to: "gaps.md 'Confirmed gaps by stage' (gaps:11-15); T184 criterion 3 (TL:111)"
  acceptance:
    - "Each of the 25 gap files and the pronoun resolver (claims_units.py:40) has a row with the seven columns of the stage-code table (inventory.md:41), so 26 of 26 are named in draft/contract/toolchain.yaml after the rebuild (denominator: gaps:6)."
    - "Every file G1 classed 'run path' or 'builds a run-path file' has a row, and every other G1 file is listed with its class in the inventory, so 596 of 596 stage-code files are named in the draft or the inventory."
    - "A measure cell holds a figure only with its source file or ledger line; otherwise the words 'never measured'. 0 figures without a source (denominator: figures in the new rows)."
    - "Rows for older-consumer files (dial_engine_soft.py, dial_engine_replay.py, dial_soft_calibrate.py, t182_attribute_selective.py, and any G1 finds) carry 'old frame: yes, reference only' and are added to no capability's files list and no gate: 0 such attachments. t172_label_sentences.py is marked 'calls a hosted model; not run path'."
    - "The six citation defects named in inventory.md:12-17 are corrected or their figure removed: 6 of 6."
    - "python3 base.py --check inventory.md exits 0 and check_draft.py prints PASS on an empty scratch folder: 0 refusals, 27 of 27 v1.0 ids, 163 of 163 playbook rows, 0 old-frame word hits."
  steps: ["Rows drafted in parts/stage-code.md and parts/kit-proofs-draft.md", "merge.py then build_draft.py", "base.py --check and check_draft.py", "Blind Haiku opens the source of every figure in the new rows"]
  owner_needs: "none (draft files only; the released contract and the pipeline are untouched)"
  model_tier: "S2 builder (about 150k tokens, guess); blind H2 figure check; MM3 class on the diff of the parts files"
  pre_registered_test:
    data: "the 26 confirmed gaps; G1's table; the draft builder (build_draft.py:148-151 reads the three parts)"
    metric: "gaps named in toolchain.yaml / 26; stage-code files named / 596; wrong figures in the blind check"
    baseline: "25 of 26 named nowhere and 1 sub-method missing (gaps:6, L3394); 395 of 596 named nowhere (gaps:8); check_draft PASS at L3379"
    bar: "26 of 26, 596 of 596, 0 wrong figures, both checks pass. Derivation: each is a count or an exact check; the owner's line is 'no gaps' (L3391)."
    noise_floor: "0"
  cpu_minutes: 5
  usd: 0
  abandon_rule: "If check_draft fails after the rebuild, fix once and rerun; a second failure restores the parts files from git and records the miss."
  reversal: "git checkout of the two parts files and inventory.md, then rebuild."
  writes: "contract-v2/parts/stage-code.md, parts/kit-proofs-draft.md, inventory.md, draft/ (rebuilt)"
  evidence: "gaps:6, gaps:11-15; inventory.md:11-17, :41; README:14, :57; L3379"

- id: G3
  title: "Give every page view of the Knowledge area a draft row"
  maps_to: "gaps.md 'Page views with no draft row' (gaps:16)"
  acceptance:
    - "The view labels are listed by script from demo/mockups/knowledge-raw/index.html, not by hand: the tabs array (index.html:318; seven labels on 2026-12-06: Entities, Claims, Who said what, Negation & certainty, Numbers & time, Change signals, Events), the view switch (index.html:443: Graph, Relations, Table), every data-sec section (six on 2026-12-06, including expect, index.html:745) and the certainty word (index.html:725)."
    - "Every listed label has one row naming its page line, the data field it reads, the file that produces that field and the existing capability id that owns it, so labels with a row / labels listed is 100%."
    - "A negative control passes: with one row removed the check exits non-zero (1 of 1)."
    - "The words 'Change signals' appear in the draft (0 mentions today, gaps:16)."
    - "No page file is changed: git diff on demo/ is empty."
  steps: ["Label list script", "Rows written to a new part file", "build_draft.py reads the new part; rebuild", "Coverage check with its negative control"]
  owner_needs: "none (no page change; draft files only)"
  model_tier: "S2 builder (about 80k tokens, guess); blind H2 checks 10 rows against the page file; MM3 class on the check script"
  pre_registered_test:
    data: "index.html as on disk (status.json is dated 2026-11-26, gaps:21)"
    metric: "labels with a complete row / labels listed"
    baseline: "at least 10 labels with no row (gaps:16)"
    bar: "100% and the negative control fails as expected. Derivation: exact count."
    noise_floor: "0"
  cpu_minutes: 3
  usd: 0
  abandon_rule: "If a view's producing file cannot be found, the row says 'producer not found' and is counted; no producer is guessed."
  reversal: "Delete the new part file and restore build_draft.py from git; rebuild."
  writes: "contract-v2/parts/page-views.md, build_draft.py, draft/ (rebuilt)"
  evidence: "gaps:16, gaps:21; demo/mockups/knowledge-raw/index.html:318, :443, :725, :745"

- id: G4
  title: "A content lint for the C2B draft that can fail"
  maps_to: "B1, B4; T184 criterion 2 (TL:110); the limit stated at L3389"
  acceptance:
    - "Each of the 49 gates in draft/contract/quality.yaml carries truth_source from the plan's list without the engine-tolerance value (VP:42; CLAUDE.md:13): validator, outside-gold:<set>, agreement:<model> (a label saying where a number came from, never a pass bar; CLAUDE.md:13), replay-equality, none-PROVISIONAL. 49 of 49 (today 0 of 49 by grep). Q01 to Q29 take the value the 12-03 draft gave them where it is not engine tolerance; a gate with no basis for a value gets none-PROVISIONAL, and that count is printed."
    - "Each of the 15 run-time capabilities has status, truth_source, measured and a files list whose every path exists: 15 of 15."
    - "Three negative controls are rejected, 3 of 3: a gate without truth_source, a capability naming a missing file, an old-frame word in a gate."
    - "Each of the 15 component ids in specs/component_cards.json maps to one C2B capability id or to 'older consumer, reference only', in a table in the draft README: 0 unmapped."
    - "The draft README states the B4 choice in two lines for the owner: (a) run-time stages in the journey, as built, no kit change, stage ids disjoint from the build stages (journey.yaml:9-22); (b) a component field, which needs the kit patch closed at L3294."
    - "check_draft.py still prints PASS."
  steps: ["truth_source values written through build_draft.py", "Lint script with its three controls", "Component-to-capability table", "Rebuild and both checks"]
  owner_needs: "none (draft files only)"
  model_tier: "S3 builder (correctness-sensitive; about 100k tokens, guess); blind H2 recount of the 49 and the 15; MM3 class on the lint script"
  pre_registered_test:
    data: "the rebuilt draft after G2 and G3; plan/contract-v2.0-draft/quality.yaml for the Q01 to Q29 values; specs/component_cards.json"
    metric: "gates with truth_source / 49; capabilities complete / 15; controls rejected / 3; components mapped / 15"
    baseline: "0 of 49 gates have the field; check_draft.py stood in for the lint and was not accepted as one (L3389)"
    bar: "49 of 49, 15 of 15, 3 of 3, 15 of 15. Derivation: each is the plan's own exact requirement (TL:110, VP:164)."
    noise_floor: "0"
  cpu_minutes: 5
  usd: 0
  abandon_rule: "If the copy replay refuses a line after truth_source is added, remove the field from quality.yaml, keep the values in a side file the lint reads, and record why."
  reversal: "git checkout of build_draft.py and README; delete the lint script; rebuild."
  writes: "contract-v2/build_draft.py, contract-v2/lint_draft.py, draft/ (rebuilt)"
  evidence: "L3389; VP:40, VP:42, VP:164; TL:110; draft/contract/journey.yaml:9-22; README:52-53"

- id: G5
  title: "Re-point the cut-over runbook and rehearse the path actually chosen"
  maps_to: "B1, B3, B6; T187 (I2), T191 (I3d), T201 pre-conditions"
  acceptance:
    - "A dated addendum replaces each stale runbook item with its evidence, 11 of 11: P1 and P2 (RB:24-25: decisions and hold, now D58 and the release ask), P3 (RB:26: lint, now G4's on the C2B folder), P4 (RB:28), P8 (RB:32: counts read at run time; 3,396 lines on 2026-12-06), P9 (RB:33: process ids re-read), P10 (RB:34: draft path), P12 (RB:27: highest id read at run time, not D62), section 3 source folder (RB:88), section 4 flags (RB:115-119: no --with-enforce, no --refile), section 7 rows V3 and V5 (RB:209, RB:211). The runbook itself is not edited."
    - "On a copy outside /workspace: the draft released as v2.0 on that copy only (a rehearsal, not the real release), then carry_apply.py --shape A with neither --with-enforce nor --refile, then --verify prints 'verify A PASSED'; the copy replays with 0 refusals and the same warning count as the real ledger at that moment; 0 decision lines with mode enforce are written."
    - "The void list is regenerated from the current ledger and compared with the 15 reviewed voids (RB:123); every void recorded after L3066 (for example L3348 corrected by L3353) is listed for the main session to confirm, none is added by the script; the count is printed."
    - "The sha256 list of every file under the real .ledger is identical before and after, and the bench process id is unchanged."
  steps: ["Addendum written", "Copy of dry_run_cutover.sh with the two flags removed (original untouched)", "Rehearsal on a copy", "Output and sha lists saved"]
  owner_needs: "none (copies only, TL:339)"
  model_tier: "S2 writes the addendum and runs the rehearsal (about 80k tokens, guess); blind H2 checks the 11 items against the runbook lines; MM3 loop on the addendum"
  pre_registered_test:
    data: "copy of .ledger; the gap-closed draft; carry list regenerated at run time (1,779 rows at L3389)"
    metric: "addendum items with evidence / 11; failed checks; changed real files"
    baseline: "L3389: 16 passed, 0 failed, but with --with-enforce, a path D63 and D64 rule out"
    bar: "11 of 11, 0 failed, 0 changed. Derivation: exact checks; carry_apply.py:412 shows --verify expects no enforce lines when the flag is absent."
    noise_floor: "0"
  cpu_minutes: 5
  usd: 0
  abandon_rule: "One fix and one rerun on a failed check; a second failure stops the cut-over path and is recorded as a block on T187 (TL:349 pattern)."
  reversal: "Delete the addendum and the script copy; scratch output is outside /workspace and is left."
  writes: "contract-v2/cut-over-addendum-2026-12-06.md, contract-v2/cutover/dry_run_cutover_a.sh, a scratch folder outside /workspace"
  evidence: "RB:24-34, :88, :115-129, :209, :211; L3290, L3291, L3388, L3389; dry_run_cutover.sh:72,74; carry_apply.py:412"

- id: G6
  title: "The three replay fixes, so the pipeline-code rounds can be judged"
  maps_to: "B5; foundation step F2 (FM:117; foundation/f2.md:10); GO.md:27 'fix those three'. L3390 lists this as not in the original plan: it is here only because T197, T195 and T196 cannot be scored without it"
  acceptance:
    - "Two replays of the F1 window's consolidation in its own folder give 8 of 8 sealed files byte-equal (today 7 of 8: the snapshot writes its build time, f2.md:6)."
    - "A replay on a copy in another folder gives 8 of 8 byte-equal (today the folder path is written into the output 19,066 times, f2.md:7)."
    - "With the fact-join model made unloadable, the run exits non-zero with a message naming the model, 1 of 1 (today exit 0 after 340 silent fallbacks, FM:147)."
    - "A fast-chain replay reads the window's own saved text: 20 of 20 stories replay with networking removed and the queue pointed at an empty database (today it reads the live queue, L3353)."
    - "No knowledge content changes: knowledge.json of the F1 window is equal before and after once path and time fields are removed; the 21 simulation checks are at or better; f5_run.py reproduces 52 of 52 figures (GO.md:21)."
  steps: ["Outputs of the F1 window and the 21 checks saved first", "Four small changes, one per acceptance line", "Replays and the fault-injection run", "Regression checks"]
  owner_needs: "live pipeline code (slow_consolidate.py, the snapshot writer, live_trace.py). Not started without the owner's yes"
  model_tier: "S3 builder (about 150k tokens, guess); blind H2 reruns the hash comparison; MM3 class on the diff"
  pre_registered_test:
    data: "the F1 window (303 stories, complete) in its private folder; local only"
    metric: "byte-equal sealed files / 8, twice; fault-injection exit; stories replayed from saved text / 20"
    baseline: "foundation/f2.md:5-8"
    bar: "8 of 8, 8 of 8, non-zero exit, 20 of 20. Derivation: FM:117 states this check; equality is exact."
    noise_floor: "0"
  cpu_minutes: 45   # guess: consolidation took 68 to 343 s per cut in F7 and 630 s on window 102
  usd: 0
  abandon_rule: "If a fix changes knowledge content, revert that fix, record the miss, and score T195 to T197 on content equality with path and time fields removed, stated before their runs."
  reversal: "git revert of the change; sealed files of older windows are never rewritten."
  writes: "projects/world-state/slow_consolidate.py, live_trace.py, the snapshot writer (file named in the prediction line); a scratch replay folder"
  evidence: "foundation/f2.md:5-10; FM:83-84, FM:117, FM:136-150; L3353; GO.md:27"
```

---

## D. Order of everything

Startable now, no owner (S = can start today):

| # | Step | Depends on | Notes |
|---|---|---|---|
| 1 | Queue housekeeping (main session): correct the queue lines for T184 and T185 to match L3225 and L3216 | none | maps to L3390 (queue lines stale against the ledger: T184, T185, T188) and original I-pre (T182) bookkeeping; no new work |
| 2 | T194 close as recorded partial | none | takeover as at L3213 |
| 3 | G1 classify the 395 | none | S |
| 4 | G2 stage-code gap rows; G3 page-view rows | G1 for G2; none for G3 | G3 can run beside G1; one builder rebuilds the draft at a time |
| 5 | G4 lint, truth sources, card map | G2, G3 | |
| 6 | T184 blind recount and close as recorded | G4 | each criterion met or not met as worded |
| 7 | G5 addendum and rehearsal (this is T187's final rehearsal) | G4 | |
| 8 | T191 dry run on the gap-closed draft with G4's lint and G5's flags | G5 | copies only |
| 9 | Release brief written for the owner block | 1 to 8 | maps to T182 and T201 (the original plan's owner asks, RB:76) and the dry-run results; one page: what releases, what could break, how it is undone |

Owner block, asked once, after steps 1 to 9:

| # | Ask | Context | Releases |
|---|---|---|---|
| O1 | May live pipeline code change for four named items: the three replay fixes, one config file for flags, the sighting store, the warm replay? | All four touch the live window writer. Each has a revert and a before/after check. Without the replay fixes the other three cannot be scored (B5). The sighting store's language field will be recorded as not met (B.2) | G6, then T197, T195, T196, in that order |
| O2 | Your north-star sentence and layer names; stage names and order; which form for run-time placement, (a) stages in the journey as built or (b) a component field that reopens the closed kit patch; who confirms capabilities; whether relevance ranking, meaning and projection, and reader state stay `later`; then the release word | `README:45-49`; L3234; B4. A released version is never edited (`RB:7`); a wrong release means v2.1. Bars without a number stay provisional (`README:33-43`). The plan's lean (mine) is (a): it replays with 0 refusals (L3379) and needs no kit change | T182, T201; T189 and T190 close when A is confirmed |
| O3 | Stop the poller and switch the queue off during the release, and start them again after | `RB:41-76`. By verified process id only. The bench on :18770 is never restarted | T201 quiesce, T202 resume |
| O4 | Local commits of the plan, draft and code changes | L3391 asked for frequent check-ins; push and publish are not named and are not done | record |

Order inside the owner block (mine): O1 rounds first, the draft's "measured" lines are then updated, T191 is repeated on the exact folder, then O2 and O3, then T202. Reason: the original order put the release last because a released contract cannot be edited (`VP:88`). The release does not depend on O1 (`queue.yaml:90`), so if the owner answers O2 and not O1, T201 and T202 can go first and the three rounds stay waiting. Only if needed: a rollback of the release restores the ledger file from backup, which overwrites and needs its own yes (`RB:180`).

---

## E. Drift check

| Out of scope, stays out | Where it could have crept in | Check |
|---|---|---|
| BitMob consolidation, smarter or new models (owner: round two, L3391) | G2 could have turned gap rows into builds | G2 and G3 write rows about existing files only; no model is trained, added or wired; T195's missing language check is recorded, not built |
| M6 (story type with tool features), M11 (speed ledger), M12 (proposals) | never had T-numbers | No step in B, C or D names them. Queue items ZMS, WHO, RCP stay parked |
| World Engine or Clef work as goal or bar | T185, T192, T193, T198; decision 3; the 12-03 draft | All closed as reference (B.1). No bar in C uses Clef agreement or the engine tolerance: every bar is a count, a byte comparison or an exit code. G4 removes the engine-tolerance truth source. G2 flags older-consumer files and attaches them to nothing. The main-ledger note of T183 is not written |
| Human raters | none | No step uses a person as a judge. Checks are scripts, blind Haiku and MM3 |
| New areas, new pages, new tools | G3 | G3 changes no page (its acceptance line requires an empty diff on `demo/`). New files are draft parts, one lint, one addendum, one script copy |
| Rerunning failed rounds on the same data | T185, T193, T198, T199, T200 | None is rerun; successors B7 and I6fwd4 stay gated |
| Editing 00.1, restarting :18770, GPU, hosted calls beyond MM3 | all | No step does any of these |

One item sits on the line and is named as such: G6 is not in the original plan (L3390). It is included only as the B5 correction. If the owner declines it, T195 to T197 stay waiting and the release path is unaffected.

Things this plan deliberately does not fix, because they are quality and belong to round two: F4 (three fields never admitted, abstentions without reasons), F6 (5 of 10 cases pass), F7 (missed its line by one row; consolidation time grows with the store), developments below the headline-only score, world state at chance (`GO.md:12-13`, `GO.md:21`). They are measured and recorded; the contract carries them as weak or provisional (`README:19`).

---

## F. Known limits and what this plan did not verify

- Nothing was run. Every figure is copied from the file or ledger line cited. Ledger lines were read in full for L3372 and L3379 to L3396, and to the first 300 to 700 characters for the others; a later caveat inside a long line may be missed.
- B5 is shown for window 102 only. I found no replay record for window 101.
- Not opened: the `val-*.md` helper reports, `val-opus-review.md`, the Opus review behind L3390 (transcript only), `counter-definitions.md`, the close packets, `carry_apply.py` beyond its flags and lines 166 to 218 and 399 to 419, `/workspace/data`.
- The 25 gap files were checked for existence and for a docstring, not read. Several look like one-off experiments with no importer (my grep); G1 decides that, not this plan.
- G4 assumes the ledger kit accepts a `truth_source` field on gate rows because the 12-03 draft carried one and replayed (L3157). Not retested on C2B; G4's abandon rule covers a refusal.
- G5 assumes `carry_apply.py --shape A` without the two flags writes only void markers. Read from the code (`carry_apply.py:166`, `:412`), not run.
- The 15 void markers were reviewed against the ledger as of L3066; 330 lines have been added since. G5 lists the newer voids; it does not judge them.
- T184 may close with criteria recorded as not met as worded (no `components.yaml` in C2B; provisional thresholds). That is an honest close, not a pass.
- The bench process id 2912166 was alive when this was written (`ps`, read-only); the runbook's other process ids were not checked.
- Token, minute and "about" figures marked (guess) are guesses. The 60 s added-time bar in T195 has no derivation and stays PROVISIONAL.
- Whether the owner's "bring everything over" (L3391) means older-consumer files should be named in the contract at all is my reading: named, flagged, attached to nothing.

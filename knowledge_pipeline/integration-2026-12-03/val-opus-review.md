# Opus adversarial review of `fable-integration-validation-plan.md`

Reviewer: current session `[O?]`. The letter comes from the system prompt (Opus 5.5). There is no digit because `~/.claude/settings.json` has no `effortLevel` key, so the effort level is unknown. Read-only. No repo or ledger writes, no hosted calls. No MM3 runs (0 of the 2 allowed): every finding below comes from code or ledger lines I opened. "(mine)" marks my own reading. L#### means a line in `/workspace/knowledge_pipeline/.ledger/ledger.jsonl`.

## 0. Copy tests, re-run by me
I ran `/workspace/knowledge_pipeline/.ledger/cp.mjs` with `--project <copy>`. The copies' ledger.jsonl has the same sha as the live file (087bbe58…), and the copies' cp.mjs and engine.mjs match the live kit byte for byte.
- `ledger-copy`: `ledger replays: 3066 lines, 166 tasks, 69 warnings`; view shows `"contract": "v2.0"`. The claim holds. But `diff -r contract/v1.0 ledger-copy/contract/v2.0` shows the only changes are in `journey.yaml` (7 stages, R01-R07) and 9 stub capability files. The v1.0 north star, `quality.yaml` and `rules/ledger.yaml` are unchanged. So V1 tests none of section 2.3 items 1, 3, 4, 5 or 6 (mine).
- `ledger-copy-broken`: `refused: line 1188: unknown-space: domain "D08"`, and `view` throws a Violation. The claim holds.
- `ledger-fresh`: `6 lines, 1 tasks, 0 warnings`; `rules.enforced = [no-acceptance, no-steps]`. That holds. The claim that "a stepless task is refused" has no artefact behind it, because a refused line writes nothing. The code supports it only at `start` (engine.mjs:166), not at `add` (mine). All 6 lines have `who:"F?"`, which breaks the plan's own proposed `who` rule (2.3 item 6). The carried D57 (L4) reads "HOLD slate V1-V6; still in force", which drops D57's "NOT decided" list, V7, V8 and V9 (compare with L3037). The carried negative (L6) has no evidence array and no `v1:L####` form.

## 1. False or unsupported claims
1. §4.1: "no-only settings 99-100% inside … those numbers are in L2898 (t215), and the '~38% answered' figure was not found in either line". **False.** L2898 is a T172 timing note (p90 558.5/579.9 ms). L2566 does contain the numbers ("those are t215 results, 99.4 and 100 percent inside d"). The t215 score line is L2457: "no_only … 100% within d, 39.1% of cells answered; both-mode … 99.4% within, 39.2% answered", and L2442 has 38.2%. The "correction" is wrong, and it wrongly blames the earlier report. §6 decision 3 repeats the wrong citation ("99-100% inside (L2898)").
2. I4 baseline: "at 65.1% answered (L2566)". L2566 has no 65.1. The figure is in L2457 ("65.1% of cells answered") and L2568.
3. §4.3/§4.4/4.7 #4: "a key left out at `world_service2.py:202`" is offered as the precedent for an absent engine key. **Misread.** Line 202 drops the `story` key of the impact dict ("no key for a ruleset without So-what tables (v1) or a classifier failure: the old page text stays"). It is not about a reader-answer key, so the engine has no absent-key precedent at all.
4. §2.1 run-time record: "sealed, sha-checked, `slow_consolidate.py:16`". Line 16 is the docstring ("Deterministic: two passes … same sha256"). `seal()` (:20-23) writes a sha that nothing reads back (H2 Group B), and §4.2 of the plan itself says outputs are overwritten in place with no guard. "sha-checked" is unsupported.
5. §3.1: "`demo/server.py:11-17, 675-684`". Lines 11-17 are `import` statements. The `/mockups/` route is at :712-715 and `/docs/notes/sim` at :710. The substance is right; the citation is wrong.
6. §2.2: "`projects/.gitignore:3` ignores `*.jsonl` and `runs/`". Line 3 is `runs/` and line 4 is `*.jsonl`. Off by one; the substance holds.
7. §4.2: "24 distinct env flags". H2 counts 19 (its env-flag section) and H4 counts 24 (H4 §2, which includes OMP/MKL/OPENBLAS names that are set, not read). The plan picks one count without reconciling the two.
8. §1 line 3: "Nothing is rebuilt … what is added is three data files, one append-only store, a contract v2.0 … and a new ledger project". The plan's own rounds contradict this:
   - decider.py gains a source and a disagreement row (4.7 #5);
   - the engine gains an `absent` policy that changes `classify.py:70-71` behaviour (4.7 #4);
   - slow_consolidate gets a refuse guard (4.7 #3);
   - the env-flag refactor (I9);
   - LEDGER_PROJECT reads in the kit (I3);
   - a `who` regex rule.
   Under `rules/ledger.yaml:1` ("engine.mjs enforces exactly this list") and `.ledger/AGENTS.md` "Add a rule" (engine.mjs code plus `test/engine.test.mjs`), that rule is a kit code change, not a contract text edit.
9. §1 line 5: "five pre-registered acceptance tests". Section 5 lists eleven (V1-V11), and the plan never says which five gate the cut-over.
10. §2.4: "kit/live/*.py hard-code W/.ledger (`session_start.py:6`, `contract_check.py`, `health.py`) and need one LEDGER_PROJECT read". **Badly incomplete.** `grep -rl "\.ledger"` finds about 36 code files. Writers or readers not in I3 include:
    - run_round.py:7 (writes every prediction and score note)
    - chain_windows.py:15 (appends window notes)
    - ledger_sync.py:6, engine_history.py:68, gates_heads.py:51
    - note_guard, ledger_pairs, needs_you_audit, monitor_pages, backlog, sweep, retro, pipeline_check, backfill_live
    - build_expert*.py, score_version.py, check-alignment.py
11. §2.4 (why new, reason 1): "enforcing no-steps in place strands the six blocked stepless tasks". The cited source answers this itself: `131-ledger-rules.md:27` ("the task `drop`ped … rather than restarted") and :36 ("a stranded task has only drop and refile"). Drop and refile works in place, and it is the same thing the new ledger does.
12. §2.4: "imported: true … never warn". Weaker than the code. engine.mjs:69 shows that imported lines also bypass rules in **enforce** mode. An `import` verb would therefore be a full bypass of D1/D2, and the plan does not say so.
13. Confirmed (mine):
    - cp.mjs:7 and :298-299 are the `--project` parse;
    - cp.mjs:238 is the `engine --card` note;
    - cp.mjs:249-287 holds the viewer's relative paths (:249 runs-live, :257 history, :266 phases, :284 training);
    - DAY_ONE includes `unknown-space` (engine.mjs:24), which explains V2;
    - no cp.mjs verb sets `imported`;
    - L2566 66.7% / 0.732 / 1.501 / Clef 81.1% max 1.71;
    - L2782 sums to 2,497; 2,497 × 7 s = 4.86 h; 328 = 2×159+10; 148 = 2×69+10;
    - L2446 withdraws L2442; L3037 lists the six NOT-decided items;
    - 1,116 `"who":"S?"` lines;
    - 21 check-*.py files;
    - `decider.py:8-9` gate before source; `journal.py:47-49` with no try; `developments_v0.py:63-65` gives 1970; `live_trace.py:24` CAP_CHARS 12000;
    - loop_gate's only code caller is backlog.py:36;
    - F-0020 and C-0013 text match;
    - `PulseDone.lean:36` theorem exists;
    - SERVICES.md "Keep them apart".

## 2. Design flaws
- **The component card cannot be the join.** `cp.mjs:214` builds `engine.card` as the **last** line with an `engine` object in the whole ledger (`.at(-1)`). `viewer.html:342, :535-536` expects the BitMob engine-card shape (`layers`, `fields`, `fitness`). SERVICES.md says the Engine tab holds "BitMob Expert 1 engine cards". One component card written with `engine --card` would replace the Engine tab's record and blank it or break it. Cards are notes, so no verb (`ready`, `brief`, focus order) can list them by lifecycle step.
- **The 14-stage superset makes `stage` mean two things.** v1 tasks carry lifecycle stages. Under the plan, v2 tasks carry run-time stages, and the lifecycle step moves to a card the viewer cannot show. So "all Prove work" stops being findable: no task has stage=prove, and cards are not indexed. Default ordering is journey order (rules/ledger.yaml `value_and_focus`), which would interleave the two kinds of stage, and a wave must share one domain. Fix (mine): keep `stage` as the lifecycle and add the run-time component as an extra task field. The engine keeps extra fields ("Add a field to a line", .ledger/AGENTS.md), and a warn rule can be added later. This would replace the superset journey.
- **The crosswalk is only the engine's view.** Its rows are 328 keys plus country, and K01 counts only those. Developments, concepts, sightings, resource cells and pointers have no crosswalk rows, truth set or tool/head/teacher routing. The run-time side therefore has no join outside the consumer. H5 shows the run-time produces none of the 318 per-attribute probabilities, scope or focus, so on day one the crosswalk is mostly "none" rows.
- **Repeats are stored as depth for news only.** The sighting key (publisher, owner, day, window) is news-shaped. I7 and V8 test only windows 101/102. No round shows depth for ECB+, Wikipedia current events or a structured series. No round connects the store to World state or Decision (resource cells, pointers) or to a second target state. "Systematic across many sources and target states" is not delivered.
- **Nothing serves rapid clean consumption.** No round defines a consumer read interface; only the engine is a consumer. I8's cache is the only consumption-side work.
- **The strongest objection to a new ledger project.** The kit is built for in-place supersets ("Readers move to v1.1 at once. Lines already in the ledger stay valid", .ledger/AGENTS.md "Release a new contract version"). A new project restarts L1, so every bare `L####` already in GO.md, SERVICES.md, the playbook, memory, MM3 logs and main-ledger bridges becomes ambiguous as soon as v2 grows. It also resets the Quality ratchet history and relaxations (cp.mjs `gates`/`ratchet` read only this ledger's `measure` lines), so a re-measured gate can fall without showing as a regression. It also reuses decision ids: fresh D1/D2 collide with v1 D1/D2, and carrying a v1 D-id after a new one is refused as `settled` (engine.mjs:221-223, enforced day one). The honesty gain (stale asks retired) is available in place through drop and refile plus a superseding note.
- **The strongest objection to keeping two ledgers.** The one decision that is the join, the engine pass rule (K04 against F-0020), is split across two stores with different id formats and no collision or cross-reference check (H1 edge 2). The main ledger's last write was 2026-11-12 (SERVICES.md). A third store, `.ledger-v2`, makes three. The plan cites SERVICES.md's "Keep them apart", written before the owner's "ONE pipeline" framing, as settled, and never asks whether the owner still wants it.
- **The strongest objection to reusing `cp.mjs engine --card`.** See the first bullet: one global last-card slot, owned by the BitMob engine record.

## 3. Missing states and edges that would bite in rounds I0-I2
1. Writers keep appending to the frozen ledger: run_round.py, chain_windows.py, ledger_sync.py and others (item 1.10). The FROZEN note is only a note. Nothing in engine.mjs refuses later lines, so the freeze is unenforced.
2. L-number and D-number collisions between v1 and v2 (section 2), with no rewrite or lint for existing bare refs.
3. Carry loses meaning. The pilot D57 drops the NOT-decided clause, and carried negatives are notes with no evidence array. Nothing checks that a summary preserves "FAIL", "NOT decided", "PROVISIONAL" or "withdrawn".
4. Non-decision state goes missing:
   - BitMob engine cards and `measure` lines (Engine and Quality tabs go blank or reset);
   - open waves;
   - in-progress step positions (T158 open, T181);
   - rule-mode decisions (v1 enforce lines must be carried with `--rule`/`--mode`, or the modes silently revert to warn).
5. A wrong path fails silently. `liveRuns`, `histRead` and phases return empty when a path is missing (cp.mjs:251, :258, :266 try/catch), so a misplaced project shows blank tabs with no error.
6. No quiesce step. Poller PID 49810, tick.py and heartbeat keep writing during the switch.
7. Writes under HOLD. I0-I2 write ledger lines, while GO.md line 1 says "report NEEDS YOU, then wait".
8. `who` rule conflict. The proposed regex refuses `S?` and `F?`. The user's own CLAUDE.md requires the letter plus "(inherited, level unknown)" when the digit is unknown, so the rule would force a guessed digit, which is less honest.
9. The 4.7 #4 `absent` policy changes how the World Engine reads keys (classify.py). That is the step-5 "engine change", which needs the user (/workspace/CLAUDE.md), and it is not in §6.

## 4. Validation gaps (tests that would pass with the integration still wrong)
- **V1 cannot fail.** Any superset replays by kit design. The tested v2.0 also lacks every substantive v2 change (§0).
- **V2** controls V1 only.
- **V3 is unrecorded.** The refusal left no artefact, and its own lines break the plan's `who` and `v1:` rules.
- **V4 reads its own output.** The carry list is "written first" by the same agent that carries. Fix: generate the list by script from v1 (all decision lines; every line matching FAIL, MISS, WITHDRAWN or superseded; all blocked and open tasks; engine and measure lines), and check each carried text keeps its status words.
- **V5 passes on 328 "none" rows.** It measures completeness, not content.
- **V8 is circular** if the store is back-filled from the same journal and knowledge.json that produced the counters. It never tests independence, syndication or unknown-owner handling, which are H3's P1s.
- **V9 runs on a copy that differs from the live tree.** It covers only the four listed scripts and misses about 30. In a scratchpad copy the missing `../runs-live` reads as empty, not as an error.
- **V10** checks the env revert. It does not check what happens to v2 lines written before a rollback.
- **V11** is answered by the plan's author. The bar is set after the fact.
- **The I4 bar (≥ 69.7%) has no derivation**, does not control the reader-input mismatch (L2566: CPU reads title + teaser, Clef reads article text), and fixes a share-inside bar before owner decision 3 picks the rule.

## 5. Owner decisions
- **D1 (where the record lives).** Necessary, but it is "approve my plan" in disguise: §2.4 sets the recommendation as the default if the owner says nothing, and it omits the in-place counter-evidence (item 1.11, section 2).
- **D2 (north star words).** Genuine and necessary (.ledger/AGENTS.md rule 2).
- **D3 (pass rule).** Partly answered already, and the option set leaves out the owner's own rule. The Fable method doc, line 10, says "The downstream consumes **daily rates, not per-article labels** … the acceptance target must come from the simulation's sensitivity to rate error". That answers the "unit" half and points the rule at per-key TPR/FPR against F-0020, which none of the three offered options is. L2446 also says the question is re-asked "after the owner restates the problem with full context" and not on a partial pipeline. Asking before I4 (the tool arm) repeats what L2446 withdrew.
- **D4 (HOLD scope).** Genuine: GO.md line 1 ("then wait") conflicts with loop_permissions.json `free_to_run`.
- **D5 (spend and licence).** The spend half is moot for this plan, which uses 0 USD hosted (§3 rules). The licence half is largely answered by the standing open-source-only rule; only the MAVEN-FACT exception (L724) is new.
- **Missing questions:**
  - (a) Does "ONE pipeline" change the two-ledger rule?
  - (b) Which consumers or target states besides the World Engine should the join cover?
  - (c) Is the step-5 engine change (absent keys, consuming daily rates) allowed?

## 6. Verdict
P1 changes before the owner sees this plan:
1. Fix the false citations (items 1.1-1.5) and the "five tests" versus V1-V11 mismatch.
2. Drop `engine --card` as the component card. Use an extra task field, or a separate card kind that is not the Engine tab's last-card slot.
3. Replace the superset `stage` design with lifecycle `stage` plus a run-time `component` field, and show a query for "all Prove work".
4. Present new versus in-place fairly. Include drop and refile, the L/D collisions, the ratchet and Engine-card reset, and the ~36 hard-coded paths. Remove the "default if silent".
5. Build the carry list by script, check that status words survive, and redo the D57 carry.
6. Give I3 the full writer list, plus a code-level freeze (refuse appends to v1).
7. Drop the `[A-Z][1-5]`-only `who` rule, or allow `X?` per the user's CLAUDE.md, and say it is a kit change.
8. Re-frame D3 around the method's daily-rate and rate-error rule. Add the step-5 engine-change ask and the two missing questions.

Sound (mine):
- the copy mechanics and the V2 negative control;
- the viewer-path constraint;
- not merging the two ledgers by hand;
- the edge catalogue in H2-H5 (HOLD not enforced, sealed outputs overwritten, 1970 dates, torn journal line, missing tool arm, 328 versus 148);
- the crosswalk as a per-key record for the engine.

Probability (guess) that the cut-over as written leaves the record more honest and more usable than today: **0.35**. With the P1 list fixed: 0.65 (guess).

# How to frame the integration (one page)

Written 2026-12-03 by the captain `[F?]` (Fable 5.1; effort digit unknown, `~/.claude/settings.json` has no `effortLevel`). Draft only; HOLD D57 (research ledger L3037) stands; nothing here is applied. Evidence keys: `L####` = research ledger line (`knowledge_pipeline/.ledger/ledger.jsonl`), `F-0020` style = main ledger (`node tools/ledger.mjs show`), `file:line` = opened this run, `MM3-####` = local Clef reviewer run (baseURL 127.0.0.1:8018, cost none), `(mine)` = my reading, `(guess)` = a number I made up.

## 1. The one sentence (owner's frame, GO.md DIRECTION 2026-12-03 block)
One pipeline, two sides, one join. The **operational side** (build-time: Frame, Define, Teach, Train, Prove, Ship and watch, Learn) builds and certifies what the **run-time side** (every article: Read, Understand, Extract, Connect, Knowledge, World state, Decision) runs; run-time output feeds back to refine the teacher and the BitMob models. Tools first, a head only where tools leave a gap, teacher only for what is left. The World Engine is one consumer. Nothing is rebuilt: the join is added.

Terms. **Tool**: fixed-rule program over text, not trained. **Head**: one small trained CPU classifier (a "BitMob model"). **Teacher**: large model writing labels. **Judge**: Clef or Jev giving a verdict on our write-ups (MM3), never the first answer for a field. **Engine key**: one of the World Engine's 328 yes/no questions (`classify.py:12-23`, rules_v2: 159 attributes x 2 wordings + genre 4 + scope 3 + focus/recency 3) plus country. **Component**: one run-time piece (tool, head, lexicon, store, router, gate). **Crosswalk**: one row per engine key saying who answers it (tool / head / teacher) and against which truth. **Component card**: one data record per component saying which lifecycle step it reached, on what evidence. **Carry-over**: re-recording an old fact with its old line id as evidence.

## 2. Vocabulary crosswalk (same thing, different names)
| Owner's words (GO.md) | Contract v1.0 `journey.yaml` | Playbook 00 §8 / 00.1 | Page (knowledge-raw) | Engine (`rules_v2`) | Kit / ledger |
|---|---|---|---|---|---|
| operational side, build-time | lifecycle stages frame..learn (ids kept verbatim) | "the factory" (00 §13 training and rollout) | Training tab, Reading gates | Step 1-12 of the Fable method | `stage` field on a task |
| run-time side | not in v1.0 (new `components.yaml`) | 00 §1 operational architecture, §4 cascade, §8 knowledge model | the 7 lit steps on the Story page | reader (`classify.py read()`) | new `component` field on a task |
| semantic / knowledge-relations / evidence (owner, T179 ask 2) | - | concept / assertion / observation (00 §8) | Concepts / Developments / Evidence tabs | - | unmapped: owner decision 2 |
| repeats as depth | - | 00 §18.4 independent sources, dated, contestable | "+N" after the cut (ladder) | - | sighting store (not built; F8) |
| what changed and what it affects | - | change bundles (`analyze2.py:63-82`), World state cells | Developments; Resource ledger panel | dial / attribute / direction | K04 gate (decision 3) |
| the join | - | 15 "The Router" rules 1-4 | - | 328 keys + country | crosswalk + component cards + `component` field |
| truth | gold set, agreement (Q04, Q25) | outside truth (L192: no human raters) | PROVISIONAL label | tolerance (d), F-0020 | `truth_source` on every gate (v2.0) |

## 3. The two sides and the join, as a picture (plain text)
```
 OPERATIONAL (build-time)                                  RUN-TIME (every article)
 Frame -> Define -> Teach -> Train -> Prove -> Ship -> Learn      Read -> Understand -> Extract -> Connect -> Knowledge -> World state -> Decision
   |        |        |        |        |       |       ^           |        |            |          |          |            |             |
   |        |        |        |        |       |       |           v        v            v          v          v            v             v
   |        |        |        |        |       +--- certifies ---> component cards (lifecycle step reached, measure, truth source)
   |        |        |        |        +------------ gates ------> crosswalk row per engine key (tool / head / teacher / truth)
   |        |        |        +------- trains heads only where the crosswalk says "tool leaves a gap"
   |        |        +---------------- teacher labels only what tool and head leave
   |        +------------------------- truth source named per field (validator, outside gold, agreement, tolerance d, none-PROVISIONAL)
   +---------------------------------- the question and the bar, signed before the run
                                                   ^
   feedback: tool bundles, repeats, misses ---------+--- become head features, labelling functions, label-checkers (playbook 15 rules 1-4)
 CONSUMERS: World Engine (328 keys + country; one consumer) | Knowledge page (developments, concepts, ladder) | others: owner decision 5
 RECORD: research ledger (contract v2.0, shape A or B: owner decision 1) | main ledger (engine record; two-ledger rule: owner decision 5)
```

## 4. Reused, added, retired
| Reused unchanged (everything runs today) | Added (the join) | Retired or frozen |
|---|---|---|
| contract v1.0 lifecycle, D01-D08, 12 capabilities (ids verbatim inside v2.0); `cp.mjs`/`engine.mjs`; viewer :18766; kit/live, kit/teacher, kit/student, kit/eval; playbook 00-16; the chain (`live_trace.py`, `analyze2.py`, `claims_v1.py`, `g4_align.py` frozen, `slow_consolidate.py`, `developments_v0.py`, `ladder_v0.py`, `concepts_v0.py`, `resource_truth.py`, `decider.py`/`route.py`/Lean); bench :18770; page; 21 `check-*.py`; World Engine and `rules_v2` | contract v2.0 (new version, every v1.0 id kept); `components.yaml`; `journey-bridge.yaml`; `field_crosswalk_v0.csv` (328 + country, generated); `component_cards.json` + template; `component` task field; `truth_source` per gate; K01-K04 gates; `supersedes:`/`withdraws:` line fields; `who` rule allowing `?`; a tool arm in the replay harness (I4); sighting store (I7, needs decision 4); `chain_config.json` (I9) | the 38-kind union condition head as a field (M4, when I5 says the tool covers the dial); time/novelty heads (already NA, `live_trace.py:79-81`); the a/b/c tolerance question (withdrawn L2446); hand-written carry lists; env flags as hidden inputs (after I9 replay equality) |

Code changes the plan needs, named in full (the first draft said "four, no others"; the independent review G §1.1 showed that was false): (1) ledger kit: `component` flag in `cp.mjs` LINE_VERBS.add + `unknown-component` soft rule and the `who` regex in `engine.mjs` (I3a); (2) `LEDGER_PROJECT` reads in the 33 files that hard-code `.ledger` (I3b, shape B only); (3) a freeze guard in `cp.mjs append()` (I3c, shape B only); (4) `loop_gate.py` called from `run_round.py` and `chain_windows.py` (risk #1 mitigation); (5) `decider.py` gains a `source` field and a disagreement row, and the tool arm in the replay harness (I4); (6) an absent-key policy in `classify.py:70-71` (an engine change, step 5: owner's yes, decision 3); (7) `slow_consolidate.py` one append for the sighting store plus a refuse-without-`--force` guard (I7); (8) `developments_v0.py`/`ladder_v0.py` read known-before + per-window cache (I8); (9) `chain_config.json` replacing the env flags in `live_trace*.py` (I9); (10) label-checker script and `resource_truth.py` KEYMAP moved to data (I10b, I10c); (11) a routing agreement check script (risk #5). Everything else is a data file or a ledger line.

## 5. The decision switches (owner decisions 1-5; none is "approve the plan"; if silent, nothing moves)
| # | Switch | Option A | Option B | What flips in the deliverables |
|---|---|---|---|---|
| 1 | Ledger shape | in-place v2.0 release in `.ledger` (ids continue; drop-and-refile six stepless tasks) | new `.ledger-v2/` on v2.0, v1 frozen by a kit guard (carries by script; new ids start above D57/T181) | `ledger-task-list.yaml` tasks carry `shape_A:`/`shape_B:`; `cut-over-runbook.md` has one section per shape; `carry-over/` runs only under B (under A only void-marker notes) |
| 2 | North-star words | owner edits `contract-v2.0-draft/north-star.yaml` `statement:` | one of the two `owner_options:` drafts | release blocked until the owner's words are in; layer names in `journey-bridge.yaml` `vocabulary_crosswalk` |
| 3 | Engine consumption and pass rule. Context the owner already wrote: the Fable method line 10 says "The downstream consumes daily rates, not per-article labels ... the acceptance target must come from the simulation's sensitivity to rate error"; `world_service2.py` applies per-story readings today | daily rates: per-key TPR .95 / FPR .0025 (F-0020) | per-story readings: share inside (d) with baselines L2457/L2566; or none fits | `quality.yaml` K04 `pass_rule`; I4/I5 bars |
| 3b | Absent-key policy in the engine's reader (`classify.py:70-71` raises today): a separate yes/no, because it is an engine change (CLAUDE.md step 5) | allow a per-key absent policy (no / skip / abstain-count) | no engine change: tools as features only | I4 design; crosswalk `absent` column |
| 4 | HOLD scope and sighting-log path (same options as `decision-switches.yaml`) | hold-stays: HOLD D57 as written (no record round runs) | narrowed: HOLD narrowed to named files, so I-pre/I0-I2 record rounds may write; and/or path: the sighting log at a named git-ignored `runs/` path or a tracked `specs/` file; or none fits | `hold_status` on every task; I7 blocked or free |
| 5 | Two-ledger rule and consumers (same options as `decision-switches.yaml`) | keep-apart: SERVICES.md rule stays, one cross-check line for the engine pass rule; MAVEN-FACT L724 stays as is | merge-record: engine pass rule recorded once in the v2 record; name the consumers the join must cover from day one; or none fits | `components.yaml` consumer section; `carry-over-spec.md` main-ledger rows |
| 6 | Enforce the ledger rules no-acceptance and no-steps on day one (a hidden decision in the first draft, G §2.6): it strands 7 stepless open tasks (T148, T171, T173, T175, T176, T177, T178) until they are dropped and refiled | enforce now (D63/D64), drop-and-refile the 7 | keep warn mode; refile only when touched | I2 shape_A steps; `carry_apply.py --with-enforce` |

## 6. Definition of done (for the integration, not for any model)
1. Contract v2.0 released by the owner (`node cp.mjs release v2.0 --by <owner>`), replaying all 3,066 old lines with 0 refusals (V1) and refusing a copy missing one old id (V2).
2. Crosswalk K01: 328 keys + country, `rules=rules_v2` asserted, every column filled or `none`, the `none` share reported against a floor fixed before the run.
3. Every component has a card with a measure that names its truth source and its known negatives; every negative in the record (L3039, L3041, L3043, L3066, L2885, L2446, L3059) is carried with its status word verbatim (V4 string check).
4. The ledger's day-one rules no-acceptance and no-steps are enforced by decision lines; every open NEEDS YOU item is classified carry / moot / drop / re-ask with its line (carry-over-spec).
5. The cut-over dry run (V9) and rollback (V10) passed on copies; the bench PID is unchanged; no file under the real `.ledger` changed before the owner's release.
6. The engine's pass rule is recorded once under decision 3, and K04 is scored with the tool arm present (L2446's objection met).
What done does NOT mean: that any engine output is true (agreement with Clef only; MM3-0781 q11 asked and the plan text was unsure, so this line is now explicit); that a reader learns faster; that a cross-window store changes the first screen.

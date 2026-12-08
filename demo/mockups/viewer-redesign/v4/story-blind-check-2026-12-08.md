# Blind fact check: Story tab claims, 2026-12-08

Read-only. Sources: `curl -s localhost:18766/data` (gates, tasks, counts), `curl -s localhost:18766/ops` (window, 24 steps), `/workspace/demo/mockups/structure-live/runs-e2e-107/trace/run.json`, and the step-to-stage map `STEP_STAGE` in `/workspace/knowledge_pipeline/.ledger/viewer.html`. Counting scripts: `/tmp/claude-0/s/889875467776/scratchpad/check.py` and `check2.py`. Fetched JSON: `/tmp/claude-0/s/889875467776/scratchpad/data.json`, `ops.json`.

Gate passes use the viewer rule: `last.pass === true` and the gate is not in `UNSURE` (`UNSURE = new Set(['Q36'])`, viewer.html), so Q36 never counts as a pass. Raw `data.json` records Q36 with `pass: true`, `thin: true` (task T206, ledger L3617); the viewer overrides that to unsure (ledger L3629).

| # | Claim (short) | Verdict | Command and number found |
|---|---|---|---|
| 1 | Window 107: 54 items, median 368 ms, slowest tenth 882 ms, budget 600 | CONFIRMED | `curl localhost:18766/ops`: window.traced = 54, p50 = 368.37, p90 = 881.67, budget.p90 = 600. Note: run.json carries no item count (its `run_id` is a run-scoped id, not `runs-e2e-107`), so the 54 comes from the ops window. |
| 2 | 17 of 24 chain steps ran | CONFIRMED | ops `stages`: 24 steps, `states.ran > 0` for 17. Not ran: function_sentence, novelty, time, factuality_story, claims_v1, identity_g4, contradictions. |
| 3 | 0 of 7 stages have every measured gate passing | CONFIRMED | Gate passes per stage (data.json, Q30 to Q49): read 2/3, understand 1/3, extract 1/3, connect 1/4 (Q36 unsure), knowledge 1/2, world-state 0/2, decision 1/3. No stage is fully passing: 0 of 7. |
| 4 | Read: 0 steps running; Q30 pass, Q31 pass, Q43 fail; 2 of 3 pass | CONFIRMED | STEP_STAGE maps 0 steps to read (0 of 0 running). Gates: Q30 True, Q31 True, Q43 False, 2 of 3. |
| 5 | Understand: 6 of 9 running; Q32 fail, Q33 fail, Q44 pass; 1 of 3; not running function_sentence, time, factuality_story | CONFIRMED | STEP_STAGE + ops: 6 of 9 ran; not ran = function_sentence, time, factuality_story. Gates: Q32 False, Q33 False, Q44 True, 1 of 3. |
| 6 | Extract: 7 of 8 running; Q34 fail, Q35 fail, Q45 pass; 1 of 3; not running claims_v1 | CONFIRMED | 7 of 8 ran; not ran = claims_v1. Gates: Q34 False, Q35 False, Q45 True, 1 of 3. |
| 7 | Connect: 2 of 4 running; Q36 unsure, Q37 fail, Q38 fail, Q46 pass; 1 of 4 pass; not running identity_g4, contradictions | CONFIRMED | 2 of 4 ran; not ran = identity_g4, contradictions. Gates: Q36 unsure (viewer UNSURE set), Q37 False, Q38 False, Q46 True, 1 of 4 pass. Raw data.json shows Q36 pass: true; the viewer treats it as unsure. |
| 8 | Knowledge: 1 of 2 running; Q39 fail, Q47 pass; 1 of 2; not running novelty | CONFIRMED | 1 of 2 ran; not ran = novelty. Gates: Q39 False, Q47 True, 1 of 2. |
| 9 | World state: 0 steps running; Q40 fail, Q48 fail; 0 of 2 | CONFIRMED | STEP_STAGE maps 0 steps to world-state (0 of 0 running). Gates: Q40 False, Q48 False, 0 of 2. |
| 10 | Decision: 1 of 1 running; Q41 fail, Q42 fail, Q49 pass; 1 of 3 | CONFIRMED | 1 of 1 ran (decider). Gates: Q41 False, Q42 False, Q49 True, 1 of 3. |
| 11 | Build tasks passed/total: Frame 1/1, Define 0/19, Teach 5/6, Train 1/11, Prove 1/19, Ship and watch 0/23, Learn 1/26 | CONFIRMED | `curl localhost:18766/data`, tasks with stage in the seven build stages, status != dropped, passed/total: frame 1/1, define 0/19, teach 5/6, train 1/11, prove 1/19, ship 0/23, learn 1/26. |
| 12 | Needs you: nothing waiting in the ledger | CONFIRMED | `counts.needsYou` = 0 in `/data`. Caveat: the `attention` list still carries a "Decide" item about 4 rules, which is a separate prompt, not a ledger "needs you" item. |

Totals: CONFIRMED 12, WRONG 0, UNSURE 0.

Caveats:
- Q36 is the only gate the viewer forces to unsure. Its raw record says pass: true with thin: true, so claim 7 depends on the viewer's override (ledger L3629).
- The 0-steps readings for Read (claim 4) and World state (claim 9) are true only because STEP_STAGE maps no steps to those stages.
- Session effort level is not set in `/root/.claude/settings.json` (no `effortLevel` key found), so the session digit cannot be stated from config.

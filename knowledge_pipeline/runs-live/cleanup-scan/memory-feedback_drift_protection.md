---
name: drift-protection
description: THE decision rule for the Fable-method work (supersedes 1-3-1, plan-then-act and older plans): act inside the current step's method, record everything else as a concern, stop only for three named items
metadata:
  type: feedback
---
One rule, in this order, before every action:
1. Is it in the current step's method (docs/research/2026-10-18 Fable method.md, its row and section) or a decision recorded in advance in the ledger? Yes -> do it (`ledger add ... --authorised-by method:N|D-....`). No -> it is NOT done: record it as a concern on the step where the method puts it.
2. A reviewer flag (MM3), a weak result or a surprise is evidence, not a task: record it (evidence/concern) and route it to its step. Never invent a fix, a new tolerance or a new data source mid-step.
3. Close a step when its pass bar fixed in advance is met; record splits and limits; move on (standing approval, ledger D-0006).
4. Stop and ask the user ONLY for: human raters, the World engine code change (step 5), hosted Jev with article text. Local GPU is approved (chunks under 1 hour, D-0005).
5. Predict before each run; score after; read `ledger score` misses first.

**Why:** 2026-10-18 the user caught repeated drift: tolerances (b)->(c)->(d) set after seeing results, a reactive GPU ask, a Jev detour, and stopping to ask about closing steps. Cause found in my own guidance: a 1-3-1 memory telling me to invent solutions and act, a competing CPU-reader plan, MM3 guidance read as "drill every flag", and contradictory ask/act rules.
**How to apply:** this file wins over [[131-when-stuck]], [[plan-then-act]], [[cpu-reader-plan]] for this work. Related: [[source-as-is]], [[one-hour-cap]], [[mm3-two-reviewers]].

# How to run the round probes (local MM3 only)

Files: mm3-probes/probe-I*.yaml (one per round: Ipre, I0, I1 (I1a-c), I2, I3 (a-d), I4, I5, I6, I7, I8, I9, I10 (a-c), I11 (a-b)). Each has 9 yes/no questions (3 concerns x 3 probes with distinct roles: correctness, done, design-risk), 3 decisions (a scale, a readiness choice, a visible-scope choice, each with a "none-fits" or equivalent option), and mdl tags (uses, area, stage, risk, problem).

## Rule 1: never the hosted route
Run ONLY through the wrapper, from /workspace: `/workspace/tools/mm3local class <file> --dry-run` then `/workspace/tools/mm3local class <file>`. The wrapper pins local Clef Flash Q4 on :8018 (free). The MCP mm3 tool and the default .mm3/config.yaml route to hosted Jev and cost money: never use them for verdict, class or scan. Before writing or editing a request run `tools/mm3local agent`, `agent probe`, and for helpers `agent delegate`.

## Rule 2: re-point `where` before judging output
The pilots ran against the DRAFT plan block (ledger-task-list.yaml line range of each round), so a fail there means "the plan block does not yet show this". When the round has produced its output, edit `where` (at most 5 path[:range] entries) to the output script / result file and re-run. Name in `where` every file a question names in backticks (the dry run warns when not).

## Order
1. Dry run (free): fix every "reads as two questions joined" or "named but not in where" warning.
2. Pilot ONE round file, read the answer, fix wording that splits, then run the rest.
3. Run order follows the critical path: Ipre, I0, I1, I2, I3 (owner decisions first), then I4, I5, I6 beside them, then I9, I7, I8, I10, I11.
4. Use `tools/mm3local view <file>` for free reuse before any new call.

## Reading the result
- gate pass = every question cleared (yes >= 0.70 or no <= 0.30 per the category's pass polarity).
- gate fail = the checklist flagged a gap in what the file shows. It is normal on a plan draft (a sweep failing is normal); read the failing question numbers and the next: line, do not stop.
- unsure = probability between 0.30 and 0.70: weak wording or a partial answer; reread the question, not the code.
- consensus SPLIT = the three probes of a concern disagree: weak wording or a real gap; check by reading the cited lines yourself and say so.
- The scope decision answering partial or missing means the `where` window lacks the lines asked about.
- MM3 is agreement with local Clef, never accuracy (owner rule L192). Cite the MM3-#### id for every claim; mark your own reading as such.

## Pilot results (run 2026-12-03, draft plan blocks, local Clef)
First runs MM3-0812 to MM3-0824 (Ipre, I0, I1, I2, I3, I4, I5, I6, I7, I8, I9, I10, I11 in that order; I4 also MM3-0806 on first wording); second reads reused them (MM3-0825 to MM3-0837). Gates: Ipre fail, I0 fail, I1 unsure, I2 fail, I3 fail, I4 fail, I5 fail, I6 fail, I7 fail, I8 fail, I9 fail, I10 fail, I11 fail. Consensus STRONG only for I1, I2, I6. The readiness decision answered "blocked" for most rounds (HOLD D57, owner decisions) and scope answered "partial", which is expected for plan blocks. Risk concern (questions 7-9) passed everywhere except I0, I3 and I7 (unsure). Wording fixes made before the pilot: every question compound split, file names dropped from questions where the file is not in `where`. Questions that remained unsure after the fix (I0 q4, I1 q2, I3 q2, I5 q6, I7 q7-8, I9 q3, I10 q1) are listed as weak wording or genuine draft gap: reread them against the output once it exists.

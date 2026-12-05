# Close packet T183 (I0, bridge notes). Prepared by lane INT [S?], nothing run.

State: blocked (L3149), held S?; steps 1, 2 closed (L3097, L3098); step 3 open.

| Criterion (as filed, L3068) | Verdict now | Lines |
|---|---|---|
| 1. Notes on T148 and C-0013 record L2442 withdrawn, 2 of 2, each cites L2446 | NOT MET: 1 of 2 (T148 note written) | L3093, L3099, L3148 |
| 2. Figures match their lines, 4 of 4 | MET for the T148 note (11 of 11 strings found; Haiku passed after wording fixes; MM3-0860 gate unsure, so a split) | L3099; caveat L3145 |
| 3. Void notes name both pairs, 2 of 2 | MET (Haiku) | L3093, L3099 |

Owner must say (L3149): may the C-0013 note go on F-0020, or on C-0013 as the plan words it? C-0013 is about per-element BitMob training (L3148).
Consequence: on F-0020, criterion 1 stays unmet in its own words; the verdict records it as fail unless the task is dropped and refiled. On C-0013, criterion 1 can be met.

Command on a yes (from /workspace; T = F-0020 or C-0013; L = the main session's --who label). Not rehearsed.

    node tools/ledger.mjs add note "Bridge note: L2442 withdrawn by L2446; router figures under tolerance (d)" --body "$(cat knowledge_pipeline/integration-2026-12-03/lanes/int/c0013-note-body.txt)" --ref T \
    && cd knowledge_pipeline/.ledger && node cp.mjs start T183 --who L && node cp.mjs step T183 3 --who L \
    && node cp.mjs done T183 --who L --evidence file:knowledge_pipeline/integration-2026-12-03/lanes/int/c0013-note-body.txt

If T = C-0013, the last sentence of the body still holds; if T = F-0020, F-0020 is a proven fact and a note with --ref does not change its proof.
After done: a different agent gives the verdict. done is "completed", not "passed".

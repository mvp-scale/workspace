# Close packet T184 (I1a, draft contract v2.0). Prepared by lane INT [S?].

State: in progress, held S?; steps 1-4 closed (L3132-L3135). done by S2 refused: not-owner, enforced by D46 (L2371, L3162).

| Criterion (as filed, L3069) | Verdict now | Lines |
|---|---|---|
| 1. 27 of 27 v1.0 ids present | MET | L3131, L3147 |
| 2. First 3,066 lines replay, 0 refusals; lint 0 of 15 gates without truth_source, 0 of 15 components without card or stub | MET on the letter; weak: lint accepts none-PROVISIONAL as a truth source (Q08) and checks stubs for existence only | L3147, L3157, L3160; evidence/conversion-monitor/i1a-replay-3066.txt |
| 3. North star stays DRAFT; 0 rules claim a threshold without basis | MET on the letter: PROVISIONAL marks with an owner are not a measured basis | L3157, L3160 |

Split to carry: Haiku says criteria 1-3 met (L3160); MM3-0886 gate unsure (L3157). Under the team rule a split stays unproven; record it with the close, do not call it passed.
Not covered: capabilities/batch-labelling.yaml 5 percent cites no basis (copied verbatim from v1.0, L3160).
Re-checked today, read only: lint.py "components: 15 gates: 33, LINT PASS", check_ids.py "IDS OK". The 3,066-line replay was not re-run (needs cp.mjs release on a copy); its output file is 1 s newer than the last edit of quality.yaml.

Owner must say: "the successor session may take over T184 and close it" (asked, L3162).

Command on a yes (from /workspace/knowledge_pipeline/.ledger; L = main session label; W = the owner's words verbatim). Not rehearsed.

    node cp.mjs block T184 --who L "takeover from S? on the owner's words: W" && node cp.mjs start T184 --who L \
    && node cp.mjs done T184 --who L --evidence file:knowledge_pipeline/integration-2026-12-03/evidence/conversion-monitor/i1a-replay-3066.txt --evidence mm3:MM3-0886

Release of v2.0 is not part of this close (I11a, decision 2).

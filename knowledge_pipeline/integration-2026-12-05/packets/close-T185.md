# Close packet v2, T185: field crosswalk, one row per key
State: in progress, held S?; steps 1-3 ticked (L3103-L3105). Round FAILED (L3106, L3158).
Criteria verbatim from L3070 (condensed; plan/ledger-task-list.yaml governs).

1. "The crosswalk has one row per rules_v2 engine key plus country (329 rows), each with tool, head and truth filled or 'none': 329 of 329 rows complete."
   MET. L3106: "329 of 329 rows complete, 0 empty cells"; v1 keeps tool and head columns (L3108).
2. "The share of rows with tool, head and truth all 'none' is printed; the check fails above 50% (provisional, owner picks)."
   NOT MET (floor). The share is printed and the check does fail above 50%: L3158 "v1 itself exits 3 ... 171 of 329 = 52.0 percent against the provisional floor of at most 50". "The round stays FAILED on its floor".
3. "The check asserts rules=rules_v2 and rejects a crosswalk built from the 148-key list: 1 of 1 negative controls rejected."
   MET with caveat. L3158: "a 149-row file declaring rules=rules is rejected, exit 1" (v0: 148 rows, L3106). The control checks the self-declared rules value, not the csvs (L3106).

v1 is the working draft (L3108); 4 genre rows were fixed after the independent check and recounted by the author only (L3108). The floor is not changed.
To lift the fail the owner sets the floor, or tools or heads cover 7 more rows (L3158); neither is part of this close.
Caveat: the cp.mjs verdict verb stamps every criterion with the one result, so a FAIL verdict also marks the met ones fail; the note line above keeps the per-criterion record.
How it ends: completed, then verdict FAIL by another agent; FAILED stays failed. 2 met, 1 not met.
From /workspace/knowledge_pipeline/.ledger, only on an owner yes. L = this session's label, V = a different agent, W = owner's words verbatim. Not rehearsed.

    node cp.mjs block T185 --who L "takeover from S? on the owner's words: W" && node cp.mjs start T185 --who L
    node cp.mjs note T185 "Criteria 1 and 3 met (L3106, L3158); criterion 2 floor NOT MET: 171 of 329 = 52.0 percent against at most 50. FAILED stands." --who L
    node cp.mjs done T185 --who L --evidence file:knowledge_pipeline/projects/world-state/specs/field_crosswalk_v1.json --evidence mm3:MM3-0862
    node cp.mjs verdict T185 --who V --result fail --evidence file:knowledge_pipeline/integration-2026-12-03/evidence/conversion-monitor/i1b-v1-output.txt

ASK (one, shared by all five): T183, T184, T185, T194, T200 are held by the earlier label S? and the ledger refuses a close by another (L3162, rule not-owner, D46 L2371). May this session take them over?

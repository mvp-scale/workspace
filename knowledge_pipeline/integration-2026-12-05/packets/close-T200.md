# Close packet v2, T200: rules for world-state resources
State: in progress, held S?; steps 1-3 ticked (L3129, L3151, L3152). Weight grid FAIL.
Criteria verbatim from L3085 (condensed; plan/ledger-task-list.yaml governs).

1. "The T178 weight grid (TALK x BIG x DW) through resource_truth.py on the saved snapshot moves hits by at most 1 unit, so 'weights not load-bearing' is recorded."
   NOT MET: weight grid FAIL. L3130: "hits range 21 to 28, largest move from default 4 units, above the 1 unit bar". L3146: "the at-most-1-unit bar is FAIL"; the grid shows neither that weights matter nor that they do not.
2. "A resource is measured only if all 4 hold: named open-licence outside series, words as data with provenance, half-life backtested on held-out days, at least 5 checkable units; else PROVISIONAL."
   MET as structure only. L3153 rule file specs/resource_rule_v1.json; L3154: "Criteria 2 and 3 hold as structure only"; the registry is empty, so only the units condition is tested.
3. "The 26 seed resources stay PROVISIONAL (guess) until they meet the rule: 0 of 26 called measured without the 4 conditions."
   MET as structure only. L3153: "26 resources; 12 have at least 5 checkable units; 0 meet 4 of 4 conditions; all stay PROVISIONAL"; L3154 counts reproduce (122 units, 25 hits).

The weights-matter claim told to the owner is withdrawn (L3146). BIG changed nothing in any cell and it is not shown that the override reaches the computation (L3146). MM3-0882 gate fail (L3153).
Earlier record: L3153 and L3154 say the task "stays open" because criterion 1 failed. Closing as recorded (done + FAIL) is the new step; nothing is rerun.
Caveat: the cp.mjs verdict verb stamps every criterion with the one result, so a FAIL verdict also marks the met ones fail; the note line above keeps the per-criterion record.
How it ends: close as recorded: completed, then verdict FAIL by another agent, weight grid FAIL stated. 2 met (structure only), 1 not met.
From /workspace/knowledge_pipeline/.ledger, only on an owner yes. L = this session's label, V = a different agent, W = owner's words verbatim. Not rehearsed.

    node cp.mjs block T200 --who L "takeover from S? on the owner's words: W" && node cp.mjs start T200 --who L
    node cp.mjs note T200 "Close as recorded: weight grid FAIL (L3130, L3146); criteria 2 and 3 met as structure only (L3153, L3154)." --who L
    node cp.mjs done T200 --who L --evidence file:knowledge_pipeline/projects/world-state/specs/resource_status_v1.json --evidence mm3:MM3-0882
    node cp.mjs verdict T200 --who V --result fail --evidence file:knowledge_pipeline/projects/world-state/runs/pulse/weight_grid/weight_grid.json

ASK (one, shared by all five): T183, T184, T185, T194, T200 are held by the earlier label S? and the ledger refuses a close by another (L3162, rule not-owner, D46 L2371). May this session take them over?

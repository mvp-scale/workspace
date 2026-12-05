# Close packet v2, T194: count repeated knowledge
State: blocked (L3163), held S?; steps 1-3 ticked (L3117, L3120, L3121).
Criteria verbatim from L3079 (condensed; plan/ledger-task-list.yaml governs).

1. "Repeat rates are reported at story, anchor and fact-slot level across windows 101, 102, v7 and fwd4, each as a count over its denominator: 3 of 3 levels."
   NOT MET (2 of 4 windows). L3163: "repeat rates reported on windows 101 and 102 only". All 3 levels have rates there (L3122): story 0.86%, 2.21%; anchors 11.99%, 12.35%; fact slots 3.14%, 3.88%.
2. "Prediction written before the run: under 1% of fact slots, 10-20% of anchors, 30-60% of same-anchor stories within 3 days (all provisional); outside it is a MISS, routed, not a pass."
   MET. L3118 prediction written before the script ran, "not fully blind"; L3122 scores anchors HIT, fact slots and same-anchor MISS; misses routed to T195 (L3159, L3161).
3. "Ranking-hindsight F1 is read from check-ranking-hindsight.py unchanged and quoted with its own bar."
   NOT CONFIRMED. L3122: "script prints AUC, not the F1 the plan names". L3159 is an agent reading: F1 is the round name T158-F1 (L3025), result "no ranking signal yet". Counted as not met (R-CLOSE: unconfirmed).

Rule R-T194: searched runs/pulse again today for v7 and fwd4 knowledge.json: none. Dropped under the abandon rule (L3159, L3161, L3163); nothing rebuilt.
L3140 says building into new folders is possible later; L3163 (later) applies the abandon rule. L3163: "Independent check says record partial, not done". B2 (L3198) is a new measurement; the I6 MISS stands.
How it ends: PARTIAL, 2 of 4 windows: take over, note, stay blocked; no done, no pass. 1 met, 2 not met (one only on an agent reading).
From /workspace/knowledge_pipeline/.ledger, only on an owner yes. L = this session's label, V = a different agent, W = owner's words verbatim. Not rehearsed.

    node cp.mjs start T194 --who L
    node cp.mjs note T194 "PARTIAL: criterion 1 NOT MET (2 of 4 windows, L3163); criterion 2 met (L3118, L3122, L3159, L3161); criterion 3 not confirmed (L3122, L3159)." --who L
    node cp.mjs block T194 --who L "Partial, 2 of 4 windows; v7 and fwd4 dropped under the abandon rule (L3163). Recorded partial, not done."

ASK (one, shared by all five): T183, T184, T185, T194, T200 are held by the earlier label S? and the ledger refuses a close by another (L3162, rule not-owner, D46 L2371). May this session take them over?

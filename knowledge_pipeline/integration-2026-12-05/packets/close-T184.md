# Close packet v2, T184: draft contract v2.0 and parts list
State: in progress, held S?; steps 1-4 ticked (L3132-L3135). Close by S2 refused (L3162).
Criteria verbatim from L3069 (condensed; plan/ledger-task-list.yaml governs).

1. "The draft folder keeps all 7 lifecycle stages, 8 domains D01-D08 and 12 capabilities of v1.0 verbatim: 27 of 27 v1.0 ids present."
   MET. L3131: "27 of 27 v1.0 ids present, none extra"; L3147: "criterion 1 PASS".
2. "All 3,066 old lines replay under the draft with 0 refusals; the lint finds 0 of 15 gates without a truth_source and 0 of 15 components without a card or a stub with status none."
   MET on the letter. 3,066-line replay: L3157 "release exit 0, check exit 0, 166 tasks, 69 warnings, 0 refusals"; L3160 Haiku "meets criteria 1 to 3 as written". Lint re-run today: "components: 15 gates: 33, LINT PASS".
3. "North-star text stays DRAFT until the owner signs decision 2; 0 rules in rules/ledger.yaml claim a threshold without a basis."
   MET on the letter. L3157: ready_after 3 and window_hours 48 "marked PROVISIONAL with an owner"; L3147: "north star DRAFT mark adequate"; L3160.

Correction (L3194): the 3,066 replay is L3157 and L3160, not L3147 (3126 lines). L3147 first passed criterion 2 by the lint with caveats and found only criterion 3 not met as worded; fixes came after (L3194 overstates criterion 2).
Weak points: lint accepts none-PROVISIONAL as a truth source and checks stubs for existence only (L3147); PROVISIONAL marks are not a measured basis (L3160); capabilities/batch-labelling.yaml 5 percent has no basis, copied verbatim (L3160).
Split: Haiku met (L3160); MM3-0886 gate unsure (L3157). Yaml says "15 today"; lint now counts 33 gates, 15 components. Replay not re-run today.
How it ends: completed, then verdict by another agent. 3 met on the letter, 0 not met. R-CLOSE allows pass only if a blind Haiku recount agrees on each (L3160 records an independent Haiku check; it does not say blind). Release of v2.0 is not part of this.
From /workspace/knowledge_pipeline/.ledger, only on an owner yes. L = this session's label, V = a different agent, W = owner's words verbatim. Not rehearsed.

    node cp.mjs block T184 --who L "takeover from S? on the owner's words: W" && node cp.mjs start T184 --who L
    node cp.mjs done T184 --who L --evidence file:knowledge_pipeline/integration-2026-12-03/evidence/conversion-monitor/i1a-replay-3066.txt --evidence mm3:MM3-0886
    node cp.mjs verdict T184 --who V --result pass --evidence file:knowledge_pipeline/integration-2026-12-03/evidence/conversion-monitor/i1a-replay-3066.txt

ASK (one, shared by all five): T183, T184, T185, T194, T200 are held by the earlier label S? and the ledger refuses a close by another (L3162, rule not-owner, D46 L2371). May this session take them over?

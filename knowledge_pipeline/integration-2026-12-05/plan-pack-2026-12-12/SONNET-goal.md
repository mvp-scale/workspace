# SONNET-goal: GOAL lens (2026-12-12). Sonnet [S3], read-only, CPU, no ledger write, no hosted call, no run.
Sources: pack T*.md (ledger ids as printed there), GOALS-draft.md, foundation-map.md s2/s3/s5 (FM), t152-clean-slice/report.md (CS), judges.tsv (JT), playbook 00 s9. INFERRED = my reasoning, not read from a file.
Cross-cutting: (a) the six cover Understand, Extract, Connect, Knowledge, World state, Prove. Read and Decision have no element; FM s3 item 6 says Decision answered 0 of 5,424 (w102). Not a task here, but T152 only helps Decision once its answer is shown with its evidence. (b) Every pass line must be written before its run; two of the six cannot fail as written (see 8).

## T152 Topic answers cite evidence (Understand, feeds Decision)
1. Have: owner bar reset 0.80 right on answered, about 0.70 answered, tested once on never-used MN-DS (L4246, L4245). Clean slice 3,741 items; about 1,200 answered per half; 11 of 17 topics reach 30 per half, 6 do not (CS s2-4, L4244). Registered reader: 238 of 372 answered = 0.64, confirm half 0.750 right (L3675). Best earlier: 0.822 at 0.695 (L1209, set later used to pick lines, L2750).
2. Goal OK: every topic on a story points to the words backing it, or says don't know. Moves Understand. The pass line measures only the right half; "cites" has no test (see C below).
3. WPs: (A) Sonnet/CPU: write the scoring rule (top-2 counts), freeze the sealed id list + hash in the ledger, prediction, run the registered reader once, score. Input: CS result.json, L3675 line. Output: one score line. (C) Haiku mechanical: every answered topic resolves to a span that holds the cited words. Owner: confirms rule text.
4. Pass: right >=0.80 AND answered >=0.70 on the sealed slice, one run. INFERRED prediction: FAIL, since the reader today is 0.750 at 0.64 (L3675; scoring rule may differ). "About 0.70" must become a number before the run: use 0.70 flat, no tolerance, unless the owner says otherwise.
5. Shares: its topic score is the T181 topic judge; its abstained stories are the residuals T155 needs; its paired noise sets T153's bar.
6. Spends the sealed slice once. Seal: ids + sha256 written to the ledger before the run; no tuning of the line on it (line already fixed, L3675); if the line must move, use a different reserve. Slice is item-clean only: shares publishers with the reader's train split (CS s4) and licence/text terms are not on disk (CS s5, L2753); say this next to the score.
7. Owner-only: a verbatim yes on MN-DS scoring-only (L2597 Q1; L4224 is "read as" agreement, not a quoted yes); changing the live cut-off (L2548 moves which stories reach the teacher); commit.
8. Cannot fail: none. "cites at least one bundle" (old line) was dropped from the new bar, so citing is untested; the 0.424 vs 0.822 rules are different (MM3-0930, L4242).
9. Stop: tuning on used pools; quoting 0.90; mixing top-1 and top-2 numbers; per-topic claims for the 6 thin topics.

## T153 Inputs earn their place (Understand + Extract)
1. Have: t233 reference lookup top-1 0.695 on 300 chars, may not add 0.03 (L2549); alias audit needs Wikidata subset, "not authorised" (L2549) but `wikidata_cache` is offline in FM s2 (INFERRED: check disk before asking). Used-pool ids exist for dev (CS s1). Weak point: 0.03 has no measured basis (L4250).
2. Goal: each input the reader uses makes answers better or is cut. Stage: Understand + Extract. Draft lists only 2 inputs while goal says every tool; inventory is missing.
3. WPs: (A) Haiku: list every input analyze2.py feeds the topic reader (mechanical). (B) Sonnet/CPU: leave-one-out per input on a dev slice, equal answered share, paired bootstrap, plus a shuffled-input control. Output: cut list.
4. Pass: input stays only if removing it costs >=0.03 right at equal answered share AND more than the shuffled control's spread; the 0.03 is re-checked against T152's paired SE before the run (fixed before, never after).
5. Shares T152's reader and ids; its cut list shrinks T181's scope.
6. Spends none of the sealed slice: dev slice is carved from the already-used pool or a separate 1/3 of the clean ids (INFERRED: 3,741 split sealed ~1,800 / dev ~1,200 / reserve ~700). Final shipped config gets one confirm on the reserve.
7. Owner-only: any Wikidata download if not on disk; hosted calls; removing an input from live code.
8. Cannot fail meaningfully: 0.03 as set (no measured noise). With about 770 answered the paired SE is INFERRED near 0.015, so 0.03 is marginal.
9. Stop: waiting for a download before the inventory; adding inputs; testing on the sealed slice.

## T154 Across articles (Connect, then Knowledge)
1. Have: record built (T150 done, L2550: could start after T150); fact join ECB+ F1 0.513 vs bar 0.49 (FM L2956); developments FAILED ECB+ three times 0.636/0.636/0.705 vs headline-only 0.778 (FM L3020, L3039, L3043); replay equality not shown on window 102, 6 of 8 files differ (FM s3.5); syndication scoring missing (FM s2, Level 6/s18).
2. Goal OK: same-event stories joined so a claim shows how many independent outlets report it. Stage: Connect then Knowledge. Draft pass line has no outside truth.
3. WPs: (A) Sonnet/CPU: merges rebuilt from the stored record on two replays, hashes compared (FM step 2). (B) Same script: score the from-record merges on ECB+ against 0.513. (C) Count distinct outlets per merged cluster after syndication dedup; label provisional (no truth set on disk, INFERRED).
4. Pass: two replays give identical merge hashes AND ECB+ join F1 >= 0.513 (L2956). Prediction before run: identical hashes may fail (FM s3.5).
5. Shares the window record with T155 and T181; replay fix serves FM steps 1-2.
6. ECB+ is not sealed: used at least four times (dev, not one-shot). A sealed ECB+ topic split is INFERRED, not found on disk.
7. Owner-only: ECB+ scoring yes if not recorded (scoring-only rule); live engine change; commit.
8. Cannot fail: "stability beats a shuffled control" (a shuffled control sits near 0, almost any structure beats it; and "stability of what" is undefined). Replace by ECB+ F1.
9. Stop: the shuffled-control line; entity rungs without a measured gap; making T154 wait on T153 (data does not depend on it, L2550 says T150 only; INFERRED).

## T155 Grow the ontology (Knowledge)
1. Have: playbook s9 states and promotion checks (00 lines 279-325); 0 candidates ever promoted (FM L2881); replay 2 candidates, 2,531 clusters fail the "several windows" gate (FM s2 G5); 230 on bench vs 10,000 (L2551); "automated promotion requires a human-reviewed regime, otherwise keep provisional" (00 s9) and no human raters (CLAUDE.md). MN-DS train.jsonl has 10,917 rows with category_level_1 and _2 (CS s1, s5), about the size of the 10,000 checkpoint (INFERRED).
2. Goal OK in words: new topic shows up repeatedly, passes s9, becomes a versioned entry. Stage: Knowledge. The pass line ("entries at 10,000 articles") counts output, not correctness, and the 10,000 is unmeasured (L4252).
3. WPs: (A) Sonnet/CPU: bounded micro-cluster baseline on residuals, offline. (B) hide one MN-DS topic from the seed list, run baseline, then the s9 gates; does a candidate recover it. Output: candidates with gate numbers, state Candidate or Validated, never Promoted without the owner.
4. Pass: the hidden topic is recovered with purity above the baseline (measured in A) and above a shuffled control, bar written after A and before B. Prediction: fail (nothing ever promoted).
5. Shares residuals from T152 (abstained stories), replay record from T154. Feeds T181 (promotion precision is a missing s14 gate, FM s3.12).
6. Spends none of the sealed slice (hidden-topic test on the used pool, scoring only).
7. Owner-only: the promotion rule (L2551), any new live ontology version (all rows carry ontology_version), commit.
8. Cannot be evaluated: "entries at 10,000 articles" (no baseline, and 10,000 not reachable in a live window: 464 and 904 today, FM s2).
9. Stop: waiting for 10,000 live articles; counting promotions as success.

## T176 Resource tally rules (World state)
1. Have: R7 = the "Draft wording, owner to confirm" line on the sim page resource panel + two READINGS in ledger_split.py (simulation/index.html:325-328, L4226); both readings approved as provisional (L4246, D75); world state is guess-level: 25 of 122 = 20.5% vs chance 20.6% (FM L2885), 0 of 26 resources earn a scored row (FM L3153).
2. Goal OK: the page does not present a guess as a rule. Stage: World state. Not real world-state quality; wording only.
3. WPs: one: Haiku/CPU check that the served page shows "provisional" on every tally row and both READINGS; main session puts the real text to the owner. Output: one yes or edit.
4. Pass: 0 unlabelled tally rows on the served page and the owner confirms the line (L4253). Fails if any row lacks the label. The made-up stream is not a test (MM3-0932 0.23).
5. Shares: the "never measured / chance" words feed T181.
6. Spends no one-shot data.
7. Owner-only: the wording line (an approval); any live page or engine edit; commit.
8. Cannot fail: "readings approved" (done) and "owner confirms" (not testable).
9. Stop: stretching T176 into a world-state quality project (that gap is real, FM s2, but it is a separate element).

## T181 Outside judges (Prove)
1. Have: judges.tsv, 13 rows; 4 of 7 trained heads name an on-disk judge, none judged in full (L3205, JT); five rows licence unknown (L4223, JT); known scores to collect: topic 0.424 (FM L2724), CheckThat AUC 0.791 (FM L2795), SENTiVENT direction 0.859 (FM L2895), Few-NERD F1 0.713 (FM L2883), CaRB 0.563 (FM L2863), ECB+ 0.513 (FM L2956). Proxy never a pass bar (L3227).
2. Goal OK: each trained part graded against a public set, not itself, no humans. Stage: Prove (all stages). Serves the north star (MM3-0932 0.97, L4254).
3. WPs: one scoreboard, no new runs: (A) Haiku: fill licence and path per judges.tsv row from disk, else "unknown". (B) Sonnet: one row per head: score + source + licence, or the words "never measured". Output: scoreboard (FM step 5).
4. Pass: 0 blank cells; every head row is a number with ledger id and licence or "never measured"; proxy rows say proxy. Today five rows have unknown licence.
5. Consumer of T152, T153, T154, T155 results; produces nothing they need.
6. Spends nothing; reads scores only.
7. Owner-only: any new outside score needing hosted/GPU/paid; MAVEN-FACT, CheckThat commercial use (CC BY-NC-SA, JT).
8. Cannot pass as written: "each head has an outside-truth score" needs a public set for biodiversity direction, 51 trait heads, scope, media dials, where none exists (JT). The north star allows "never measured" instead.
9. Stop: proxy-as-pass; hunting licences for heads with no judge.

```yaml
- {element: T152, title: "Sealed one-shot topic score on clean MN-DS", stage: understand, goal: "Score the registered topic reader once on never-used MN-DS stories under a written rule", acceptance: "Right on answered <0.80 or answered share <0.70 on the sealed slice, one run = FAIL (L4246). Today 0.750 at 0.64 (L3675)", steps: ["Write top-2 rule, seal ids + hash", "Prediction, then one run", "Score, record the line"], who: "Sonnet; owner: yes on MN-DS", cpu: yes, cost: low, depends_on: [], owner_only: no, evidence: [L4246, L4245, L4244, L3675, L1209]}
- {element: T152, title: "Every answered topic resolves to its words", stage: understand, goal: "Each answered topic points to a span holding the words that back it", acceptance: "Any answered story in the sealed run whose cited span is missing or lacks the words = FAIL; 100% required (00 s14 provenance)", steps: ["Read answered rows of the run", "Resolve each span to text", "Count misses"], who: Haiku, cpu: yes, cost: low, depends_on: [T152 sealed run], owner_only: no, evidence: [L4249, L4246]}
- {element: T153, title: "Leave-one-out test of every topic input", stage: understand, goal: "Keep only inputs that measurably improve right-on-answered", acceptance: "Input kept only if dropping it costs >=0.03 right at equal answered share and beats a shuffled control; else cut. 0.03 checked vs T152 SE", steps: ["List inputs of analyze2.py", "Carve dev slice, leave one out", "Shuffled control, cut list"], who: "Haiku then Sonnet", cpu: yes, cost: med, depends_on: [T152 sealed run], owner_only: no, evidence: [L2549, L4250, L4244]}
- {element: T154, title: "Merges from stored record, scored on ECB+", stage: connect, goal: "Rebuild same-event joins from the record and prove them against outside truth", acceptance: "Two replays differ in any merge hash, or ECB+ join F1 <0.513 (L2956) = FAIL", steps: ["Replay merges twice from record", "Score on ECB+", "Count outlets per cluster, label provisional"], who: Sonnet, cpu: yes, cost: med, depends_on: [], owner_only: no, evidence: [L2550, L4251, L2956, L3020]}
- {element: T155, title: "Rediscover a hidden topic from residuals", stage: knowledge, goal: "Show the s9 gates can turn residual stories into a correct new candidate", acceptance: "Hidden MN-DS topic not recovered with purity above micro-cluster baseline and shuffled control (bar set after baseline, before test) = FAIL", steps: ["Baseline micro-cluster on residuals", "Hide one topic, run s9 gates", "Record candidates, none promoted"], who: Sonnet, cpu: yes, cost: med, depends_on: [T152 sealed run], owner_only: no, evidence: [L2551, L4252, L2881]}
- {element: T176, title: "Tally page labels provisional, owner confirms line", stage: world-state, goal: "No tally row is shown as a rule; the wording line is owner-confirmed", acceptance: "Any tally row or READING on the served page without the word provisional = FAIL; owner has not confirmed line (index.html:325-328)", steps: ["Check served page labels", "Show owner the real R7 text", "Record yes or edit"], who: "Haiku; owner", cpu: yes, cost: low, depends_on: [], owner_only: yes, evidence: [L4226, L4253, L4246, L2885]}
- {element: T181, title: "One scoreboard: score, source, licence per head", stage: prove, goal: "Every head shows an outside score with source and licence, or the words never measured", acceptance: "Any judges.tsv row with a blank score, source or licence = FAIL; proxy counted as pass = FAIL (L3227). Now 5 licences unknown (L4223)", steps: ["Fill licence and path per row from disk", "Attach known scores with ledger ids", "Mark rest never measured"], who: "Haiku then Sonnet", cpu: yes, cost: low, depends_on: [T152 sealed run, T154], owner_only: no, evidence: [L3205, L3227, L4223, L4254, L2795, L2895]}
```

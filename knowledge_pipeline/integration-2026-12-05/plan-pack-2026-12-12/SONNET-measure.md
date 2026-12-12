# SONNET-measure: measurement lens (2026-12-12). Read-only; no ledger write, no hosted call, no run.
Marks: L#### = ledger line; INFERRED = my reasoning. Pack files = T152.md etc.; CS = scripts/t152-clean-slice/report.md.
Shared rule for all six: every bar = measured baseline + noise margin, both written to the ledger BEFORE the run; every sealed set is hashed, scored once, then marked SPENT.

## Cross-cutting: sealed one-shot data (spent once)
- Clean MN-DS remainder: 3,741 items never in a scored run (CS s2 col A). Its count is INFERRED (seeded draws re-created, not saved id lists; CS s1; L4244 "NOT independently checked"). Open: does training-side use also disqualify (CS s1)?
- Split by id hash BEFORE any run into DEV (30%, cut-off and baselines), SEAL-A (35%, T152 only), SEAL-B (35%, T153 only). About 1,100 per slice, about 700 answered at 0.64 (L3675): SE of a 0.80 precision about 0.015 (INFERRED). Store sorted ids + sha256 in the ledger, file read-only, scorer rejects ids outside its slice, ledger line "SPENT" after use. A re-run on a SPENT slice is labelled dev, never a pass.
- Not sealed (already spent, dev only): T28, T28b, fresh, fresh2 (L1209, L2750), Wikipedia Current Events 122 units (L2885), ECB+ (L3020/3039/3043), CheckThat 300 items (L2795).
- Shared across elements: one scorer (paired bootstrap, top-2 rule, coverage), one chance baseline table on DEV; the T152 SEAL-A result IS the T181 topic-head score (do not run twice).

## T152 Topic answers cite evidence (Understand -> Decision)
1. On disk: 0.424 top-1 no abstain (L2724); 0.822 right at 0.695 answered, 0.808 at 0.825, 0.7955 at 0.919, two guesses (L1209); registered reader 238/372 = 0.64 answered, confirm 104 answered at 0.750 (L3675); clean slice and per-topic counts (CS s2-3); MM3-0931 reset advice (L4245); D74 (L4246).
2. Goal: each topic on a story points to its backing words or says don't know. Moves Understand, feeds Decision (L4249).
3. WP1 [Sonnet] freeze rule (answered = pm>=line, correct = gold in top 2, precision on answered), split, hashes, overlap check against the exact id files; out: manifest + ledger prediction. WP2 [Sonnet] DEV baselines (top-1, top-2 chance, majority-2, publisher section) and cut-off pick. WP3 [main session] one run on SEAL-A, score, ledger. Citation check is structural (every answer has >=1 bundle), a Haiku count.
4. Pass line (owner D74, kept): precision >=0.80 AND answered >=0.70 on SEAL-A, gold in top 2. Prediction recorded first: FAIL on coverage, since the registered reader answers 0.64 and scored 0.750 on confirm (L3675); the 0.822/0.695 point is a different system on used data (L1209). Add a margin line: 0.80 must also exceed top-2 chance by a DEV-measured gap.
5. Shares: split, scorer and baselines with T153 and T181 topic.
6. Spends SEAL-A once.
7. Owner-only: confirm MN-DS scoring yes (L4224/L4228 read as yes, INFERRED, not recorded as such); changing the live cut-off or routing (live pipeline code, L2559). Run offline copy only.
8. Cannot fail / no basis: card text still says 0.90 and "cites a bundle" (T152.md acceptance; ledger cannot edit it, L4256), so score against D74 on a new card. 0.80 has no human ceiling behind it (MM3-0931 0.19) and "two guesses" lacks a chance floor (L4242 0.13).
9. Stop: re-asking Q1/Q2 (L2597); using agreement with Sonnet labels as accuracy (L2548); MM3 on pass lines already split three times.

## T153 Inputs earn their place (Understand, Extract)
1. L2549 (t233 top-1 0.695 is vs Sonnet on 300 chars, not human truth; Wikidata download not authorised); L4250; no run exists yet.
2. Goal: each extra tool or data input improves answers or is cut. Shrinks every stage that reads it.
3. WP1 [Sonnet] list inputs now feeding the reader, with load time and memory (unmeasured, L2549). WP2 [Sonnet] paired run per input on DEV (same coverage), then ONE SEAL-B run for kept candidates. WP3 [main] cut or keep line per input.
4. Pass line: keep an input only if paired gain in precision at equal coverage >= max(0.03, 2 x paired SE measured on DEV); SEAL-B confirms. 0.03 alone has no basis (MM3-0932 0.78, L4250).
5. Reuses T152 split, scorer, cut-off.
6. Spends SEAL-B once (must not be touched by T152).
7. Owner-only: Wikidata subset download (Q3, L2597); new GPU/hosted use.
8. 0.03 unmeasured; "equal coverage" undefined (match answered share to within 1 point, INFERRED).
9. Stop: waiting for T152 to be "done" before DEV baselines exist; only the T152 split is needed.

## T154 Across articles (Connect, Knowledge)
1. L2550 (needs only T150 record, journal not built); ECB+ join F1 0.513 vs bar 0.49 (L2956, foundation-map s2); developments failed ECB+ 3x, 0.636/0.636/0.705 vs headline-only 0.778 (L3020/3039/3043); window 102 incomplete, replay equality not shown (foundation-map s3 item 4-5); id survival 97.5%, 0 collisions (L3016).
2. Goal: same-event stories joined so a claim counts independent outlets. Connect then Knowledge.
3. WP1 [Sonnet] rebuild t226 merges from the stored record, compare file hashes. WP2 [Sonnet] split-half stability vs 1,000 shuffles. WP3 [Haiku] count outlets per merged claim.
4. Pass line: rebuilt merges hash-equal the sealed ones; ECB+ F1 >=0.513 (own measured value); split-half agreement > shuffled mean + 3 SD. "Beats a shuffled control" with no margin passes on any epsilon.
5. Shares the replay-isolation fix and one fresh complete window with T155.
6. Spends nothing sealed (ECB+ is dev). A fresh ECB+ topic split would be needed to claim accuracy (INFERRED).
7. Owner-only: none beyond running a live window (foundation step 1).
8. Replay equality is not currently demonstrated (foundation-map s3 item 5), so "reproduces" is not yet measurable.
9. Stop: treating T153 as a dependency (risk voter L3985); entity rungs before a measured gap.

## T155 Grow the ontology (Knowledge)
1. 0 promotions ever, 0 candidates (L2881); 2 candidates and 2,531 clusters failing "several windows" today (foundation-map G5); section 9 checks (playbook 00 lines 279-325); windows 464/904 not 10,000; slow clock 3.1 s/story, so 10,000 = 8.6 h, over the 1 h cap; L2551.
2. Goal: a recurring topic the list lacks becomes a versioned entry only if it passes section 9. Knowledge.
3. WP1 [Sonnet] removal test: hide k MN-DS level-2 topics from the ontology, run discovery on residual stories, measure recovery. WP2 [Sonnet] control: shuffled labels, count false candidates. WP3 [Haiku] tick the six section 9 checks per candidate.
4. Pass line: recall of hidden topics > shuffled-control recall + 2 SD (100 shuffles); every candidate passes all six checks or stays provisional. The 10,000 is a schedule, not a bar.
5. Reuses MN-DS level-2 labels and the stored record.
6. Spends none of SEAL-A/B (use DEV ids, outside truth = category_level_2).
7. Owner-only: promotion rule when no human review is allowed (Q4, L2551); playbook says unreviewed promotion stays provisional, so "become entries" must read provisional.
8. 10,000 has no measured basis (MM3-0932 0.78, L4252).
9. Stop: waiting for 10,000 live articles.

## T176 Tally wording and READINGS (World state)
1. simulation/index.html:325-328 (R7 line), ledger_split.py READINGS (L4226); readings approved provisional (L4246, D75); tally is chance: 25/122 = 20.5% vs 20.6%, bar 80% (L2885), 0 of 26 resources scored (L3153).
2. Goal: page shows only owner-approved tally rules, labelled provisional.
3. WP1 [Haiku] diff page text and READINGS against the approved text, count rows labelled provisional. WP2 [owner] confirm the wording line.
4. Pass line: 26 of 26 rows labelled provisional AND page R7 text equals the confirmed text. Structural, but it can fail.
5. Nothing shared; do not reuse the Current Events set.
6. Spends nothing.
7. Owner-only: confirming the wording line.
8. Card has no acceptance and no steps (T176.md); MM3-0932 0.23: no failing test exists (L4253).
9. Stop: building a tally accuracy test inside T176 (belongs to a World state card).

## T181 Outside judges (Prove)
1. judges.tsv: 13 rows, 7 heads; 4 with an on-disk judge (condition dial, pulse kinds, story type, topic), none judged in full; 5 rows say licence unknown (L3205, L4223); direction SENTiVENT 0.859 finance only (L2895); function head CheckThat AUC 0.791 on 300 items (L2795); proxy rule (L3227).
2. Goal: each trained part gets a public-truth score or the words "never measured". Prove.
3. WP1 [Sonnet] per head: metric, n, baseline, bar, licence, registered. WP2 [Sonnet] score once per head with a judge (topic = T152). WP3 [Haiku] page shows score, "proxy" or "never measured".
4. Pass line per head: lower 95% bound > its baseline measured on the same judge; partial judge stays proxy, never a pass bar.
5. Topic head = T152 SEAL-A; scorer shared.
6. Spends each judge's unseen items once; which CheckThat/SENTiVENT items are used is unknown (INFERRED, list first).
7. Owner-only: scoring beyond what is on disk, any download, licence calls (MAVEN unknown, CheckThat NC-SA).
8. "Each head has a score" cannot pass for heads with no public set (6 rows with none; L3311 wait).
9. Stop: counting unknown-licence rows as judges.

## Ledger rows
```yaml
- {element: T152, title: "Freeze T152 slice, scoring rule and sealed splits", stage: understand, goal: "Write the scoring rule and hash the DEV/SEAL-A/SEAL-B split before any run.", acceptance: "Fails if any sealed id is in a scored-run id file (CS s1), or the rule or hashes are not in the ledger before the run.", steps: ["Overlap check vs exact id files", "Hash split, record in ledger", "DEV baselines: top-1, top-2 chance"], who: Sonnet, cpu: yes, cost: low, depends_on: [], owner_only: no, evidence: [L1209, L2724, L4244, L4246]}
- {element: T152, title: "T152 Domain answers vs MN-DS, one sealed run", stage: understand, goal: "Domain answers cite a bundle or abstain; score once on never-used MN-DS stories.", acceptance: "Fails if SEAL-A precision <0.80 (gold in top 2) or answered <0.70, or any answer lacks a bundle. Predicted FAIL on coverage (0.64, L3675).", steps: ["Pick cut-off on DEV only", "One run on SEAL-A offline", "Score and record SPENT"], who: main session, cpu: yes, cost: low, depends_on: [T152 freeze], owner_only: yes, evidence: [L3675, L1209, L4246, L4249]}
- {element: T153, title: "Inputs earn place: paired test, one sealed run", stage: understand, goal: "Keep each input only if it adds more than the measured noise at equal coverage.", acceptance: "Fails if an input's SEAL-B paired precision gain at equal coverage is <max(0.03, 2 x DEV paired SE); that input is cut.", steps: ["List inputs, load time, memory", "Paired DEV runs per input", "One SEAL-B run for survivors"], who: Sonnet, cpu: yes, cost: low, depends_on: [T152 freeze], owner_only: yes, evidence: [L2549, L4250]}
- {element: T154, title: "Join record: replay equal and ECB+ vs shuffle", stage: connect, goal: "Rebuild the t226 same-event joins from the stored record and show they are stable.", acceptance: "Fails if rebuilt merges differ from sealed hashes, ECB+ F1 <0.513 (L2956), or split-half <= shuffled mean + 3 SD (1,000 shuffles).", steps: ["Fix replay isolation, one window", "Rebuild merges, compare hashes", "Split-half vs 1,000 shuffles"], who: Sonnet, cpu: yes, cost: med, depends_on: [T150], owner_only: no, evidence: [L2550, L2956, L3016, L3020]}
- {element: T155, title: "Ontology growth: hidden-topic recovery test", stage: knowledge, goal: "Show discovery finds hidden real topics better than chance and keeps promotions provisional.", acceptance: "Fails if recall of hidden MN-DS level-2 topics <= shuffled-label mean + 2 SD (100 shuffles), or a candidate skips a section 9 check.", steps: ["Hide k topics, run discovery", "Shuffled-label control", "Tick section 9 checks per candidate"], who: Sonnet, cpu: yes, cost: med, depends_on: [T154], owner_only: yes, evidence: [L2551, L2881, L4252]}
- {element: T176, title: "Tally wording: provisional on all 26, text matches", stage: world-state, goal: "The page shows only owner-confirmed tally text, every resource labelled provisional.", acceptance: "Fails if fewer than 26 of 26 resource rows carry provisional, or page R7 text differs from the confirmed text (index.html:325-328).", steps: ["Diff page and READINGS vs approved", "Owner confirms wording line"], who: Haiku, cpu: yes, cost: low, depends_on: [], owner_only: yes, evidence: [L4226, L4246, L4253, L2885]}
- {element: T181, title: "Register per-head judge, baseline and bar", stage: prove, goal: "Before scoring, each of 7 heads has a judge, metric, n, baseline and bar written down.", acceptance: "Fails if any of 7 heads lacks metric, n, same-judge baseline or bar (baseline + 2 SE) in the ledger before its run (judges.tsv).", steps: ["Per head: metric, n, licence", "Measure baseline on judge", "Write bar, hash items"], who: Sonnet, cpu: yes, cost: low, depends_on: [T152 freeze], owner_only: no, evidence: [L3205, L3227, L4223, L4254]}
- {element: T181, title: "Score each head once; else never measured", stage: prove, goal: "Each trained head shows an outside score, or the words never measured, on the page.", acceptance: "Fails if a head's lower 95% bound <= its baseline, or a partial judge shows without proxy; no-judge heads must say never measured.", steps: ["Score heads with judges once", "Topic = T152 SEAL-A result", "Page shows score/proxy/never measured"], who: Sonnet, cpu: yes, cost: low, depends_on: [T181 register, T152 run], owner_only: yes, evidence: [L3205, L2895, L2795, L3311]}
```

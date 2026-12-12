# SONNET-risk (lens: RISK), 2026-12-12. Marks: L=ledger line, F=file; INFERRED = my reading. Read-only; nothing run.
Cross-cutting (all six):
- Chain T152>T153>T154>T155 is serial only on paper. T154 depends on T150 (L2550); T153 only changes which inputs stay (INFERRED), so T154 need not wait for it.
- Four hosted MM3 runs in two days (0929-0932) all ended SPLIT / gate fail; 0932 says pass lines are the weak part (0.23). Do not spend more MM3 on wording; spend it once numbers exist.
- One sealed pool: the 3,741 never-used MN-DS items (L4244, report.md sec 2 col A). Used items (6,689) are fine for dev/ablation, not for the one-shot.
- Cards cannot be edited after creation (L4256): new rows below are NEW cards; the old ones get closed, not fixed.

## T152 Topic answers cite evidence (Understand, feeds Decision)
1 Have: reader 238 of 372 answered = 0.64, confirm half 104 answered at 0.750 (L3675); 0.822 right at 0.695 answered, 0.808 at 0.825, 0.7955 at 0.919 (L1209); top-1 no abstain 0.424 (L2724); clean slice 3,741 / 2,949 strict (L4244, report.md sec 2); bar rationale MM3-0931 (L4245).
2 Goal: each topic cites its words or says don't know. Moves Understand.
3 WPs: (a) freeze the clean-slice id list + sha256 and the scoring rule in one file (main session, owner reads it); (b) pick cut-off on slice half A (Sonnet, CPU); (c) score half B once (Sonnet runs, main records). Haiku not needed.
4 Pass line (D74, L4246) kept: >=0.80 right on answered AND >=0.70 answered, pooled, either of two guesses. Add a guess baseline: two most common topics = 1,075 of 3,741 = 0.287 (INFERRED from report.md); result must beat it. Do NOT gate per topic: 6 of 17 topics have <30 answered by construction (L4244).
  Risk: it CAN fail. Registered reader gave 0.750 at 0.64 (L3675), under both lines; whether that 0.750 used one or two guesses is unclear (INFERRED: top-1). Write the prediction first (likely miss) and set the cut-off on half A only.
5 Share: half A is also T153's ablation set and T181's topic row; the result IS T181's topic score. Run once, cite twice.
6 Spends the one-shot (half B, ~1,870 items). Seal: id list + hash in the freeze file, scorer refuses ids outside it, one ledger line "opened once" with the run id. No retune after.
7 Owner-only: nothing new (MN-DS scoring yes L4228; bar reset L4246). Any hosted call, any GPU = ask.
8 Weak: L1209's 0.822 was measured on fresh2, which L2750 says was used to choose lines and wordings and repeats 18-25 T28 items, so it is optimistic; old 0.90 on the card is stale (card cannot change, L4256). Open: label origin "human" is only in the ledger, not on disk (report.md sec 5); licence file absent; whether training-side use disqualifies items (L4244).
9 Stop: re-arguing the bar (done, D74); citing 0.822 as the expected result; Domain vs topic naming drift (L4224 says Domain, goal says topic; pick one).

## T153 Inputs must earn their place (Understand, Extract)
1 Have: t233 reference lookup top-1 0.695 vs Sonnet on 300 chars (L2549); T152 scorer; label store 180,889 rows (L2549). Inputs list is never written down (INFERRED gap).
2 Goal: every input beats its removal by a stated margin or is cut. Moves Understand/Extract.
3 WPs: (a) list inputs (Haiku, grep, from analyze2.py); (b) ablate each on used items, same cut-off (Sonnet, CPU); (c) one confirm on half B together with T152 (no extra spend).
4 Pass line 0.03 is not from a baseline (MM3-0932 0.78, L4250). Measure the noise first: standard error at ~1,200 answered is about 0.012 per half (INFERRED), so 0.03 is about 2.5 SE; rerun with a different seed on the same inputs and set the bar as 2x the spread. It can fail only if inputs are compared at equal coverage (state how: fix coverage to T152's value).
5 Share T152's frozen slice and cut-off code. No new data.
6 Spends nothing new if confirm piggybacks on T152; testing each input on half B would burn it (K inputs = K peeks). Rule: ablate on dev, confirm only the survivors in one run.
7 Owner-only: Wikidata subset download (Q3, L2597, not authorised); touching live pipeline code.
8 Weak: 0.03 (above). Card says "precision at equal coverage", goal says "right at same share answered": same thing only if one scoring rule is fixed (T152 rule).
9 Stop: building the alias audit before the download is approved; testing inputs one at a time on the sealed half.

## T154 Across articles (Connect, then Knowledge)
1 Have: fact join ECB+ F1 0.513, bar 0.49 (L2956); developments FAIL three times, F1 0.636/0.636/0.705 vs headline-only 0.778 (L3020, L3039, L3043); seeded reorder ids survive 97.5%, 0 collisions (L3016); w102 15,450 assertions, 250 reinforced, 2 contested (foundation-map sec 2). t226/t217/t221 not read by me.
2 Goal: stories on one event are joined so a claim shows its independent outlets. Moves Connect.
3 WPs: (a) replay window 102 merges from the stored record, compare hashes (Sonnet, CPU); (b) score join against ECB+ vs headline-only (Sonnet); (c) recurrence from the record (Sonnet).
4 Current pass line is nearly unfailable: "record reproduces the merges" is a determinism check and beating a shuffled control is trivial. Replace with outside truth already on disk: join F1 on ECB+ >= max(0.513 measured L2956, headline-only baseline) and 3 of 3 replays equal hashes. Prediction first: replay of 102 is already unequal (15,676 vs 15,450 edges; foundation-map sec 3.5).
5 Share: window output and replay harness with foundation step 2; ECB+ with T181.
6 One-shot: none of MN-DS. ECB+ test split: score once; ECB+ licence not checked (INFERRED unknown).
7 Owner-only: scoring ECB+ if not yet cleared (L2549 style rule: truth sets scoring-only with owner yes); live pipeline code.
8 Weak: shuffled-control line; "journal not built" (L2550) hidden build; window 102 is incomplete (consol/align rc=3, foundation sec 3.4) and is the sealed input.
9 Stop: reading developments quality from replay rounds (I8 is not quality); entity rungs before a measured gap.

## T155 Grow the ontology (Knowledge)
1 Have: evolve.py: 0 promotions ever (L2881), 2 candidates today, 2,531 clusters fail "seen in several windows" (foundation sec 3.9); 230 articles on the bench (L2551); windows 464/904; playbook sec 9 gates (00 lines 279-325); MN-DS has category_level_2 (report.md sec 5).
2 Goal: recurring unplaced news becomes a versioned entry only if it passes sec 9. Moves Knowledge.
3 WPs: (a) seeded-recall test: hide k level-2 MN-DS topics, see whether residual clustering proposes them (Sonnet, CPU; INFERRED design); (b) apply sec 9 checks to candidates (Sonnet); (c) owner rule for promotion (owner).
4 "Entries at 10,000 articles" is a date, not a test; cannot fail and cannot run (slow clock 3.1 s/story = 8.7 h for 10,000, over the 1 h cap; foundation sec 3.13). Proposed line: of k hidden topics, at least k/2 recovered with coherent members, and 0 promoted without sec 9 gates passing. Set k and the half from a first dry run recorded as prediction.
5 Share: residual set from T152 (unanswered items); window store from T154.
6 One-shot: hidden-topic test uses used items; sealed half B stays untouched.
7 Owner-only: the promotion rule: sec 9 says automated promotion needs human-reviewed evaluation, rule 'no human raters' conflicts (Q4, L2551, L2597). Ontology version change; live code.
8 Weak: 10,000 (MM3-0932 0.78, L4252); "Confidence Low" (L2551).
9 Stop: waiting for 10,000 articles; any run over 1 h without chunking.

## T176 R7 wording and ledger_split READINGS (World state)
1 Have: wording line simulation/index.html:325-328; readings in ledger_split.py (L4226); readings approved provisional D75 (L4253); World state at chance: 25 of 122 = 20.5% vs 20.6%, 27-cell grid near chance (L3130), 0 of 26 resources scored (L3153).
2 Goal: the tally on the page uses owner-approved rules and says they are provisional. Moves World state.
3 WPs: (a) show owner the exact line at index.html:325-328 plus "unmeasured, near chance" caveat (main session, one message); (b) apply the owner's words (Sonnet, only if text changes; page change = announce first).
4 Pass line: owner confirms the exact text, verbatim in ledger. Honest limit: this is approval, not accuracy; do not claim the tally works. A failing test would need Wikipedia Current Events: current number 0.205 vs chance 0.206 already fails any 0.80 bar (L2885).
5 Share: nothing. 6 Spends no one-shot.
7 Owner-only: the wording approval (the one open item); any page change.
8 Weak: card has no steps/acceptance (L2838); only a made-up stream tests it (L4253).
9 Stop: MM3 on this item (0929 judged the wrong R7, L4226); recommending "approve" before the owner has seen the real text.

## T181 Outside judges (Prove)
1 Have: judges.tsv: 11 rows; on-disk judge with stated licence for 4 of 7 trained heads, none in full (L3205, L3309); 5 rows licence unknown (biodiversity_loss, condition presence, traits, scope, media dials; L4223); CheckThat CC BY-NC-SA; SENTiVENT scoring only, crosswalk v1 has 0 condition rows (judges.tsv).
2 Goal: each trained part gets a public-truth score with its guess baseline; partial = proxy. Moves Prove.
3 WPs: (a) per head compute the guess baseline on its judge (Haiku/Sonnet, CPU, files only); (b) topic row = T152 result; (c) mark heads with no judge "never measured" (main).
4 Current pass line "each head has a score" cannot fail (it waits, L3311) and is not numeric (L4254). Per head: beat the majority/two-guess baseline on its own set; proxy rows never pass (L3227). Honest forecast: at most topic and job_security can be scored (INFERRED), the rest stay "never measured".
5 Share: topic row from T152; ECB+ join from T154; no extra data.
6 One-shot: topic reuses T152's; other judges are scoring-only sets, score once each, ids frozen.
7 Owner-only: any new hosted scoring, GPU, license-restricted training use (MAVEN unknown, CheckThat NC).
8 Weak: "each head" vs 6 fields with no head (L3205 counts 13 rows); proxy scores can't meet it.
9 Stop: re-listing judges (done, L3309); re-parking it each cycle with a fresh block line.

```yaml
- {element: T152, title: "Freeze clean MN-DS slice and scoring rule", stage: Understand, goal: "Write the sealed id list, split halves A/B and the scoring rule before any run", acceptance: "Fails if id list differs from 3,741 (report.md) or hash not in the ledger line before the run", steps: [list ids + sha256, write rule, ledger line], who: main session, cpu: yes, cost: low, depends_on: [], owner_only: no, evidence: [L4244, L4246]}
- {element: T152, title: "Set cut-off on half A and predict", stage: Understand, goal: "Pick the per-field cut-off on half A only, record a prediction", acceptance: "Fails if answered share <0.70 or right <0.80 on half A (registered 0.64/0.750, L3675)", steps: [predict, sweep cut-off, record cut-off], who: Sonnet, cpu: yes, cost: low, depends_on: [T152 freeze], owner_only: no, evidence: [L3675, L1209]}
- {element: T152, title: "Score half B once", stage: Understand, goal: "One sealed run of the registered reader on half B", acceptance: "Fails if right <0.80 or answered <0.70 pooled, or not above 0.287 two-guess baseline (L4244 counts)", steps: [run once, score, ledger line + run id], who: Sonnet, cpu: yes, cost: med, depends_on: [T152 cut-off], owner_only: no, evidence: [L4246, L4244]}
- {element: T153, title: "Noise floor and input list", stage: Understand, goal: "Measure rerun spread and list every input before testing any", acceptance: "Fails if bar is not set to 2x measured spread, or any input unlisted in analyze2.py", steps: [list inputs, rerun 3 seeds, set bar], who: Haiku+Sonnet, cpu: yes, cost: low, depends_on: [T152 freeze], owner_only: no, evidence: [L2549, L4250]}
- {element: T153, title: "Ablate each input on dev, confirm survivors", stage: Extract, goal: "Cut inputs that do not beat their removal", acceptance: "Fails if any kept input adds < bar at fixed T152 coverage on dev, or half B is read more than once", steps: [ablate on used items, cut, one confirm], who: Sonnet, cpu: yes, cost: med, depends_on: [T153 noise floor, T152 score], owner_only: no, evidence: [L2549, L4244]}
- {element: T154, title: "Replay window 102 merges, hash compare", stage: Connect, goal: "Show merges rebuild from the stored record with equal hashes", acceptance: "Fails if any of 8 files differs on 2 replays (15,676 vs 15,450 edges seen, foundation sec 3.5)", steps: [predict, replay twice, compare hashes], who: Sonnet, cpu: yes, cost: med, depends_on: [], owner_only: no, evidence: [L2550, L2956]}
- {element: T154, title: "Join F1 on ECB+ vs headline-only", stage: Connect, goal: "Score the stored-record join against outside truth", acceptance: "Fails if F1 < max(0.513, headline-only) from L2956/L3043", steps: [freeze ECB+ test ids, score once, ledger], who: Sonnet, cpu: yes, cost: med, depends_on: [T154 replay], owner_only: yes, evidence: [L2956, L3043]}
- {element: T155, title: "Hidden-topic recall test", stage: Knowledge, goal: "Test whether residual clustering recovers hidden MN-DS level-2 topics", acceptance: "Fails if fewer than half of k hidden topics recovered, or any promoted without sec 9 gates", steps: [hide k topics, cluster residuals, apply gates], who: Sonnet, cpu: yes, cost: med, depends_on: [T152 score], owner_only: no, evidence: [L2551, L2881]}
- {element: T155, title: "Owner promotion rule", stage: Knowledge, goal: "Get the owner's rule replacing human review for promotion", acceptance: "Fails unless owner words are verbatim in the ledger before any promotion", steps: [one-message brief, record words], who: owner, cpu: no, cost: low, depends_on: [T155 recall], owner_only: yes, evidence: [L2551, L2597]}
- {element: T176, title: "Owner confirms wording line index.html:325-328", stage: World state, goal: "Owner sees the real wording and the at-chance caveat and answers", acceptance: "Fails unless owner's verbatim yes/edit is a ledger line citing index.html:325-328", steps: [show line + caveat, record words], who: owner, cpu: no, cost: low, depends_on: [], owner_only: yes, evidence: [L4226, L4253, L3130]}
- {element: T181, title: "Guess baseline per head on its judge", stage: Prove, goal: "Compute the majority/two-guess baseline per head so each bar is numeric", acceptance: "Fails if any head row lacks a baseline number or a source file in judges.tsv", steps: [read judges.tsv, compute baselines, write table], who: Haiku, cpu: yes, cost: low, depends_on: [], owner_only: no, evidence: [L3309, L4254]}
- {element: T181, title: "Outside score per head, else never measured", stage: Prove, goal: "Each head gets one proxy/full score or the words never measured", acceptance: "Fails if a head is marked passed on a proxy, or topic differs from the T152 result", steps: [topic from T152, score judged heads once, mark rest], who: Sonnet, cpu: yes, cost: med, depends_on: [T181 baselines, T152 score], owner_only: no, evidence: [L3227, L3205]}
```

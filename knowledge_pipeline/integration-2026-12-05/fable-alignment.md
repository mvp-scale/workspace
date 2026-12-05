# Fable plan alignment audit, 2026-12-05 [S2]

Verdict: PARTIAL, with real drift. Records and predictions are mostly honest; the plan order and its truth requirement are not being followed. Method steps 1-2 are closed, step 3 has been open since 10-19, steps 4-12 are not closed (several were run as stand-ins). Nothing has reached the target: 0 of 7 keys at TPR .95 / FPR .0025 (R-0243).
TPR = share of real positives caught. FPR = share of negatives wrongly flagged. "Agreement" = matches Clef, which is not accuracy. L#### = research ledger line; other ids = World Engine ledger. Read-only audit; S08d was still running (started 12:20 local, 50 min cap), so it is not judged.

## 1. The 12 method steps
The method gives each step an action and a reason, mostly no numeric bar. Ledger pass bars exist only for steps 1-3; there are no step records for 4-12.

| Step | Required (method / bar) | Actually done | Status | Evidence |
|---|---|---|---|---|
| 1 target | Noise-inject rates, record where outputs leave tolerance; bar: noise band written first, budget per key, keys ranked | Done, one-at-a-time plus Morris. Tolerance redefined to (d); (c) was set after seeing results, not used alone | Aligned, caveats | S-0001, D-0003, D-0004, F-0020; concerns C-0001/2/3/6/8 open; evidence re-written since proof (see 3.7) |
| 2 majority vote | Vote over wordings, keep every vote; bar: store complete, conflicts, agreement, drift vs (d) | Done; MV differs from engine rule by 3.7x tolerance | Aligned; question open | S-0002, MM3-0028/0029 (split on close), C-0009, C-0010 |
| 3 human reference | ~100 student positives per key, ~300-600 negatives, 2 raters + adjudicator; bar: alpha >= 0.667, Wilson intervals | Truth map (0 of 16 keys have exact public truth); sample manifest: 1 of 16 keys reaches 100; student covers 8 of 16; cut chosen after seeing counts. No labels. Raters are ruled out, no replacement recorded as an exception | Stuck | S-0003, N-0056, R-0237, s3-manifest/notes.md, C-0011 |
| 4 re-score vs reference | Score Clef and students against step 3, not Clef | 4 keys against weak public stand-ins | Drifted (proxy), labelled | R-0238, s04-proxy/ |
| 5 corrected counts | Adjusted counts, TPR/FPR from the reference | Offline correction with TPR/FPR vs Clef: fails, worst ratio 8.36 (10.14 raw). Earlier, a reader was integrated into the engine with raw counts | Partial (offline); earlier work out of order | R-0242, D-0037, q-s05off/ |
| 6 flag bad labels | Confident learning (cleanlab), send flags to re-ask or humans | Hand-rolled flags, 323 of 7,040; nothing re-asked | Partial | R-0234, N-0060 |
| 7 positive hunting | Retrieve near positives, label, then uncertainty sampling | Retrieval only (5 of 8 keys reach 100 candidates), no labels. Earlier mass labelling did not follow this recipe (C-0012) | Partial / drifted | R-0239, T-0001..T-0019 |
| 8 student body | potion static vectors, chunk + max-pool, agreement weights, ONNX export | Key student (agreement AP 0.42 to 0.52). Mixes label rules; no ONNX/latency for it. Oct fine-tunes targeted other labels | Partial; ahead of 3-7 | F-0139, N-0061, N-0063, D-0030..D-0036, C-0013 |
| 9 thresholds | Do NOT tune free per-key thresholds on 5-100 positives; smoothed F or shared; prefer max TPR-FPR | Per-key free thresholds vs shared (+0.057), smoothed F not tried; per-key FPR .095-.26 | Partial, against the row's warning | R-0235, b4_b5.py, s05off_acc_replay.py |
| 10 learning curve | >=5 sizes, fit, invert for n to reach the STEP-1 target | Fit done; inverted to AP 0.8, not the step-1 target; 0 of 7 extrapolations trustworthy | Partial | R-0240, b6_curve.py |
| 11 compare students | On reference set; paired bootstrap, Wilcoxon, Holm, Bonferroni, >=3 seeds | Protocol dry run vs Clef, 7 keys; "seeds" are fold splits | Partial (dry run) | R-0241, q-s11p/ |
| 12 drift monitor | Daily LLM slice, monthly TPR/FPR, PPI/DSL | Not done | Not started | P-0012 open |

## 2. Integration rounds (plan of 12-03)
| Round | State | Alignment note |
|---|---|---|
| I-pre T182 (5 owner decisions, first) | Blocked: north-star words | Later rounds ran without it |
| I0 T183, I10c T200 | Closed FAIL | Honest; taken over by team vote (L3229) |
| I1a T184 | Open: recount cannot confirm | Correctly not closed (L3225) |
| I1b T185 | Closed, FAIL 52.0% vs 50%; checker split | Bar kept (L3158, L3224) |
| I1c T186 | Done | - |
| I2 T187, I3b-d T189-T191, I11 T201-T202 | Waiting | Correctly gated |
| I3a T188, I10b T199 | Dropped on owner yes D65; FAILs stand | OK |
| I4 T192 | Done; outside tolerance, max 1.383 (router alone 1.501) | Pass rule was owner's to pick, picked by team (L3226). Arms read different text. No MM3, no verdict line seen (L3271) |
| I5 T193 | FAIL on all 1,736 stories; direction precision 56/100 vs 0.80 | Bar kept (L3283, L3300, L3305) |
| I6 T194 | MISS on 2 predictions; 2 of 4 windows | Stays partial (L3122) |
| I7 T195, I8 T196, I9 T197 | Waiting on owner (live code) | I7 rehearsal circular (L3193); copy rehearsal predicted (L3337), unscored |
| I10a T198 | FAIL, macro F1 0.478 vs 0.59 | Ran before its prerequisite I5 was done (L3288 before L3304); authority was a vote, not owner words (L3284) |

## 3. Departures that matter
1. Order. CLAUDE.md says "12 steps, in order". The team voted 3 of 3 to keep order and release nothing later (L3228). The same day the agent's reading of D61 released steps 4-11 as agreement-only (L3241). The owner's quoted words endorse consensus recommendations; they do not mention method order. D-0006 allows going through steps but names raters as a stop. The review sheet shows both lines side by side.
2. Step 3 has no truth and no approved substitute. D-0006 stops for raters; raters are ruled out. Every number since is agreement with Clef, so steps 4, 5, 9, 10, 11 cannot answer their own question. Later runs add volume around the blocker.
3. Owner gates turned into team defaults. Decision 3 (unit and pass rule, required by I4 and L3165) was set PROVISIONAL by votes. All voters are the same model ([S2]), so "3 of 3" is correlated; the method itself says paraphrases of one model are not independent raters (row 2).
4. No pre-registered step bars for 4-12. Runs have predictions, but no step item or pass bar; predictions are filed under unrelated holders (C-0011, a step-3 concern; T-0009, the Clef two-step screen).
5. MM3. CLAUDE.md asks for local Clef AND hosted Jev verdicts on our write-ups. The 12-05 method runs (B4-B6, S05off, S08, S11p): I found no MM3 verdict from either; the decide skill uses local only. MM3 calibration 27/27 used easy lookups written by someone who knew the answers (review.md).
6. Input scope unreconciled. D-0009/D-0017 set reader input to headline + ~250 characters. The key student and steps 1-3 use full text (880 median 4,772 characters); extras mix teaser-only with full text (N-0063, F-0138).
7. Evidence integrity. `node tools/ledger.mjs check` reports 39 changed or missing evidence files, including proofs under F-0002..F-0005 and Step 1 facts F-0009, F-0011..F-0015 (data/step1/budget.json, engine files). The facts may still hold; none is re-pinned.
8. Frozen tests. 119 of S08b's 855 extra training stories match frozen-set titles (N-0063). Today's blind check reported MISMATCH (67). My recount: 67 in test_in + 52 in testA = 119; the checker skipped testA. N-0063 stands; late-checks.md item 2 needs a correction. S08d filters extras but the 880 still overlap.
9. Checks and timing. S08d started before CHK's result was resolved (queue: depends_on CHK). R-0244 says "+0.05 from 0.491"; the S08d card scores E minus V (a new filtered reference). Score both, state which counts. I5prep, triage and the 12 unscorable predictions are unchecked (N-0057). 13 predictions wait (including R-0244); hit rate 0.52 vs stated 0.56.
10. Longer drift. From 10-19 to 12-05 most effort went to ontology-area training (D-0014 judges against the ontology, not engine tolerance) and the knowledge pipeline; step 3 got no labels.

## 4. Next 5 actions, in the order the original plans imply
| # | Action | Pass bar (quoted) | Prerequisite | Owner? |
|---|---|---|---|---|
| 1 | Settle what replaces human raters in step 3, as a written exception (or narrow the keys), before more step 4-11 runs | S-0003: "alpha >= 0.667 per key used; teacher-vs-reference per key with Wilson intervals. Needs the user: who the raters are." | One-page brief: truth_map_v2.tsv, S3M gaps, what each option cannot claim | YES |
| 2 | Complete the step-3 sample: label the remaining pool, train the student for all 16 keys, fix the cut before looking, redraw | Method row 3: "~100 student-predicted positives per atom (precision) plus a shared pool of ~300-600 predicted negatives stratified by max-over-atoms score (recall)" | Action 1 shapes it; check pool size on disk; chunks under 1 h; input scope (3.6) stated | YES for local GPU (D61) |
| 3 | Step 4 on that reference; file S-0004 with a bar before running | No numeric bar in the plan. Row 4: "Re-score the LLM and every prior student against the reference set from step 3, not against the LLM." | Actions 1-2 | No, if bar is written first |
| 4 | Step 5: corrected counts with reference TPR/FPR through the tolerance harness; then ask for the engine switch | Row 5: "p = (p_CC - FPR)/(TPR - FPR), with TPR/FPR estimated on the reference set"; S05off pass: worst of 180 outputs / tolerance (d) <= 1 | Action 3. Lead to test: exact Clef daily counts placed by student ranking pass at 0.47 (R-0242), so count estimation is a main gap | YES for engine change |
| 5 | Integration I-pre (T182), then I2, I3d, I11a in order | "Each of the 5 owner decisions ... is recorded as one D-line quoting the owner's chat words, so 5 of 5 decisions have a line" | Show the north-star wording; confirm or overturn L3226 (decision 3) in the same sitting | YES |

Free hygiene that needs no owner and can run beside action 1: score R-0244 when S08d ends; correct late-checks item 2; score L3337; re-check and re-pin the changed Step 1 evidence; create step items 6, 8, 9, 10, 11 labelled "agreement only, not closable"; add MM3 verdicts (local; hosted only with the owner's yes) to the 12-05 write-up; test smoothed-F or shared thresholds before using per-key ones.

# REVIEW-simple: the simplest path (Phase 3, charter: delete, merge, rule over model), 2026-12-12
Author `[S3]` (letter from the system prompt; digit from the task text, not live-confirmed). Read-only except this file. No ledger write, no run, no MM3. Receipts: L#### ledger, F file:line, CMD counted today (below), INFERRED = no receipt.

## 1. The main finding
STRATEGY.md builds the proof on the live feed (A1) and a new model (B1). Both are the weakest links. Public truth for the whole target is already on disk and needs no live window and no new model:
- ECB+ test: 206 documents, 20 event groups (L3020), `simulation/fixtures/knowledge/ecbplus-docs.json`. Raw size title+sentences = 81,833 bytes; titles alone 23,085 (28%) (CMD-A). So "store at most 1.0 times raw" (A4) cannot fail in a meaningful way: a titles-only list is already 0.28.
- One threshold set on ECB+ train (0.16) gave F1 0.8537, purity 0.937 against headline-only 0.7776 (L3020, L3043). STRATEGY's B1 bar is 0.828 (0.7776 + 0.05). The rule already clears it. STRATEGY section 0 fact 3 ("a learned judge is the one place a model is clearly needed") is not supported: the model is needed only if a per-source threshold cannot be set (L3043 option a). So B1 becomes a fallback, not Wave 2.
- ECB+ has no publisher field (keys: id, split, topic, sub, ents, title, sentences, CMD-A). B2's bar ("0 developments count two feeds of one domain as independent") can only be run on live windows, which hold 0 multi-publisher stories (STRATEGY CMD-2). It would pass on 0 of 0. A vacuous pass line.

## 2. Package verdicts (A1 to A6, B1 to B5, C1 to C4)
- A1 CHANGE to S5: do not build a 600-story chain window first. Count shared story keys on queue rows (tools, minutes). Run the chain only if at least 30 multi-publisher stories exist; else record "feed has no redundancy" and stop. Its own bar `multi_publisher_stories >= 1` passes on one story: too weak.
- A2 CHANGE, fold into S6: the replay pin matters only when ids must survive a rebuild (C1). Not needed to prove property 1 or 3.
- A3 CHANGE, fold into S3 (writer): the literal-quote check is the writer's own gate. Keep 100% bar (baseline 92.19%, L3596). Offset repair is a step, not a package.
- A4 CHANGE, S3: JSON file, not SQLite plus FTS5. Pull-out is exact string match over a few thousand rows; SQLite adds no property. Bar 1.0 is too lax (see 1); set the bar from the number A5 prints (proposal 0.50 of raw), written before the run.
- A5 KEEP as S1, and start today: needs no window, no owner. It is the only package every bar depends on.
- A6 CUT as a package. The pre-run prediction and bar row is step 1 of every package (CLAUDE.md already requires it). A package that only writes rows adds a gate and no property.
- B1 CHANGE: S2 = frozen train threshold 0.16 (rule). The model stays as conditional S7 if S2 fails or the live feed needs a different threshold. Needs owner decision (section 4).
- B2 CUT as a package; keep as a 15-line owner-domain lookup inside S3 (sibling feeds once), unit-checked on two hand-listed domain pairs. It cannot be scored on ECB+.
- B3 CUT from the path. The target needs "what is new per article kept"; S3 gets `n_new_claims` as set difference, a free column. The factuality tagger and its "2 SE over everything-new" score move to the parking lot: not needed for any of the five properties.
- B4 CHANGE: ladder rows are written by S3 from the existing reader, labelled "never measured" where no outside score exists. T277, T279, T283 leave the path (target needs the ladder shown, not re-trained). T275 stays held and does not block anything here.
- B5 KEEP as S4, with a fix: run it twice, with and without queue raw text present. That one test is also C3 (retention gate); C3 is cut as a package.
- C1 + C2 MERGE as S6. Test it on Wikipedia Current Events cut into 23 day-windows (737 bullets, on disk, CMD-4 of STRATEGY), not on three live windows the feed cannot fill. Same truth as STRATEGY section 4.
- C3 CUT, merged into S4. C4 CUT (G8 name typing, G12 contradictions: on neither a TARGET property nor the path).
Result: 15 packages become 6 plus 1 conditional. Missing package added: S0 below (the owner's first view), small.

## 3. Smallest end-to-end proof, in order
1. S1 harness (script, no agent). 2. S2 group ECB+ test by the frozen rule. 3. S3 write the store (developments, ladder row, claims with one quote each, independence column). 4. S4 pull-out test, with and without raw text. 5. S5 live-feed shape check, anytime, in parallel (touches nothing else). 6. S6 sagas across day-windows.
What the owner can see first, after S3 (one CLI print plus a static page later, no new page now): "206 articles in, N developments out (truth 20), store X% of raw size, ask: who, where, when for development 7, answer with its quote, source ids and provisional marks". S1 and S2 can run today in under an hour (L3020 runs took 28 to 30 s CPU, L3039, L3043).
Where a rule beats a model: grouping threshold (S2), owner lookup (S3), set-difference "new" (S3), retention drop (S4), saga link by shared resolved name plus sub-concept (S6). A model only in S7.

## 4. Pass lines that can fail, baselines, and the weak ones in STRATEGY
- A1 pass line is satisfied by one story; A2 baseline "6 of 8 files differ" is real but is not on the target path.
- A3, A5, B1 lines can fail and have baselines (L3596, L3020). B3 line has no baseline until measured on train; B4 line points to MERGED.md rows, not a number.
- B1 "one run" is not honest: ECB+ test was scored three times and 0.8537 was already seen (L3020). Say so on the result and give the owner the second test: S6 shows the rule is not tuned to ECB+ only. Owner decision 8 stays, merged with 1.
- Risk (b) in STRATEGY (store may not be smaller than text) is real for claim-per-sentence stores: 1,282 claims for 54 articles at 777 bytes mean (STRATEGY CMD-2) is bigger than the text. Fix: store only claims with `n_new_claims >= 1`, one quote each, and report what is dropped.

## 5. Owner-only decisions I would change
Keep two that block the path: (1) reopen developments with a per-source threshold set on public train data (L3043 option a), stating test wear (merges STRATEGY 1 and 8); (2) quote of one sentence per claim and dropping raw text after verify (STRATEGY 2). Drop from the path, not asked now: 3 (SEAL-A, not needed), 4 (promotion rule, T280 is off path), 5 (S1 to S4 need no live window; S5 reads the queue only), 6 (the path names its own run), 7 (world state waits by default). Decision 1 blocks most (S2 to S6).

## 6. The eight "data does not support" statements, checked
- STRATEGY says GAPS.md:33 was wrong (blind check ran): supported (GAPS.md:38, L4293).
- STATE.md:42 one figure vs L2956 two figures (0.506, 0.5133): supported by the cited ledger line, which I did not re-open.
- MERGED.md:10 wrong task (join F1 vs document grouping): plausible, INFERRED (connect.md:12 not read).
- STATE.md:51 second baseline 0.7404 not 0.778: supported, L3039 text read.
- G16/G30 "no store": agrees with L3016, L3535 per STRATEGY; I read the two tools (44 and 94 lines exist) and did not test id carry (MM3 Q5).
- G29 "no pull-out": `educate.py` exists (template answers over stored edges, F educate.py:1-30); it needs consolidated edges, which ECB+ lacks, so S4 uses a string matcher instead.
- G1 and "windows show redundancy": agree.
Missed by STRATEGY (add): (a) section 0 fact 3 model claim, above. (b) B2 bar is vacuous on 0 multi-publisher stories. (c) A4's 1.0 bar cannot fail (titles are 0.28). (d) Section 0 fact 1 compares 7,019,187 bytes of working files with text: it is not a store ratio, so "43.9" is not a baseline for S3, the ECB+ titles-only ratio (0.28) is. (e) C2's saga truth is editors' bullet parents: a topic label, not a story arc (STRATEGY risk d); I add a "shares any capitalised name" baseline first. (f) the 20 ECB+ groups are sub-topics (`sub`, 20 values, CMD-A): they may merge two events of one topic; say it on the result.

## 7. Gaps to close as "will not do" now (section 7 question)
G1, G2, G7, G8, G10, G12, G19, G20, G22, G24, G26 (not on any of the five properties); G5 and G17 parked (ladder labelled never measured); G3/G4 only as far as S3 columns.

## 8. MM3 questions I want answered (plan and code text only)
1. Does S2's pass line (F1 at least 0.828 and 16 to 24 groups, threshold frozen from train) fail on any outcome and not rest on test tuning? 2. Does `developments_v0.py` (404 lines) take a per-source threshold as a parameter without code change? 3. Does S3's writer keep any article text beyond one quote per claim? 4. Can `educate.py` run with no consolidated edges (ECB+), or must S4 use the string matcher? 5. Do `sighting_store.py` and `developments_history.py` carry an id across day-windows as written?
CMD-A: python3 over ecbplus-docs.json: test split 206 docs, sum len(title)+sum len(sentences) = 81,833 bytes, titles 23,085; 20 distinct `sub`, 10 `topic`; doc keys listed.

```yaml
- {id: S1, title: "ECB+ harness: reproduce baselines, print raw bytes", stage: Connect, acceptance: "Fails if F1 is not 0.6357 (11 groups), 0.7776 (27) and 0.8537 (thr 0.16) within 0.005 on ECB+ test (L3020), or raw bytes (81,833) are not printed", steps: ["write prediction and bars", "run existing checker", "print raw and titles bytes"], who: "script, [H1] recount", cpu: yes, cost: low, depends_on: [], owner_only: false, evidence: [L3020, L3039, L3043]}
- {id: S2, title: "Group by one train-set threshold (rule)", stage: Knowledge, acceptance: "Fails if ECB+ test F1 is under 0.828 or groups fall outside 16 to 24 (truth 20) with thr 0.16 frozen from train (L3020 bar +0.05; baselines 11 and 27 groups)", steps: ["freeze 0.16 and bar in ledger", "score once on test", "state test wear"], who: "[S2]", cpu: yes, cost: low, depends_on: [S1], owner_only: true, evidence: [L3020, L3043]}
- {id: S3, title: "Store v0: JSON, quotes, ladder, independence rule", stage: Knowledge, acceptance: "Fails if any quote is not literal at its offsets (baseline 92.19%, L3596) or store bytes exceed 0.50 of raw 81,833 on ECB+ test, or a development lacks members and first and last day", steps: ["fix offsets", "write developments, claims, quotes", "owner lookup, n_new_claims", "print what is dropped"], who: "[S2]", cpu: yes, cost: medium, depends_on: [S1, S2], owner_only: false, evidence: [L3596, L3036]}
- {id: S4, title: "Pull-out test with and without raw text (G29, G31)", stage: Decision, acceptance: "Fails if slot retention from the store is under headline-only retention plus 2 SE at equal or fewer bytes, or answers differ with the raw text removed", steps: ["make slot questions from gold mentions", "answer from store and from raw", "rerun without raw text"], who: "script, [H1] recount", cpu: yes, cost: low, depends_on: [S1, S3], owner_only: true, evidence: [L3020]}
- {id: S5, title: "Live-feed redundancy count and one real window", stage: Read, acceptance: "Fails if queue rows hold under 30 multi-publisher stories and a window is built anyway; else the window needs one development with 2 owners and bytes under the S3 bar", steps: ["count shared story keys", "build window only if 30 or more", "record finding"], who: "script, then MAIN", cpu: yes, cost: low, depends_on: [], owner_only: false, evidence: [L3122, L3971]}
- {id: S6, title: "Sagas across 23 day-windows from Current Events", stage: Knowledge, acceptance: "Fails if bullet-pair link F1 is not above the better of no-link and shared-name baselines plus 2 SE (fixed first), or any id collides, or under 90% of ids survive a rebuild (L3016: 5 of 6)", steps: ["pin versions, replay twice", "carry ids per day-window", "score links on parent stories"], who: "[S3] design, [S2] build", cpu: yes, cost: medium, depends_on: [S2, S3], owner_only: false, evidence: [L3016, L3535, L2885]}
- {id: S7, title: "Conditional: same-event pair judge", stage: Connect, acceptance: "Only if S2 fails or S5 shows the threshold does not carry; fails if ECB+ test F1 under 0.828 with groups outside 16 to 24, one run", steps: ["train on ECB+ train pairs", "freeze and score once"], who: "[S3]", cpu: yes, cost: medium, depends_on: [S2], owner_only: false, evidence: [L3020, L3043, L2956]}
```

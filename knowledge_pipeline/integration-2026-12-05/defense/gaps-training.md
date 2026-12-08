# Training page: consolidation gaps (2026-12-08)

Scope: `new.js` (new front) against `def.txt` (original E1-E17, value questions, disposition). Read-only. MM3 run MM3-0001 (local `mm3local`, 127.0.0.1:8018, no hosted call). "FRONT" = outside any `details` fold; "FOLD" = inside a closed group or the older fold.

(a) Why the page exists now: owner job decided 2026-12-08 (ledger L3848, 3 of 3 voters): "which trained models run in the chain and have they been proven" (`def.txt` L6-7). Brief section 5 says the nine live chain steps have no Training row (`def.txt` L15).

(b) Decisions a reader can make from the front (tiles L17-22, hook L70):
- Is anything training now? Tile "Training curves on record": "N curves, M running" (L19).
- Is the CPU reader ready to replace the teacher? Hook L70: "X of Y teacher heads ... say the CPU reader cannot replace the teacher yet" (answer on the front: not yet).
- Is a new encoder better than the old heads on our own labels? Tile L20 (agreement with Sonnet, not outside truth).
- How many older models have every proof step? Tile L21 (older list only).
- How much was labelled, and did results arrive in 4 days? Tiles L18 and L22 (counts only).
- Not answerable from the front: which chain model is proven (no chain model is named; gap 1).

(c) Element table (17 original elements):

| Element | Status | Evidence | Real loss? |
|---|---|---|---|
| E1 banner | MISSING (removed by design) | no such text in new.js; job line L4 replaces it | no (no question, `def.txt` L46) |
| E2 older fold | FOLD | L5 `olderFold('Older Training record (reference only)', trainingView0())`; title differs from brief wording (`def.txt` L52) | no |
| E3 "n of 11" KPI | FRONT (variant) | L21 tile "Models at v1": `${V1.ok} of ${V1.models}`, tSub "Counts the older model list" | no (no question) |
| E4 steps shown | FOLD | L64 summary of closed `grp`; MM3-0001 Q5 agrees (p(yes) 0.07) | no (no question) |
| E5 jobs running | MISSING as a job count | L19 counts curves (`nact`), not `TR.live`; Live tab per brief | no (no question) |
| E6 trust grid | FOLD | L64-66 in closed `grp`; columns not reused on front (`def.txt` L56) | no for the older list; chain rows missing (gap 1) |
| E7 "Live now" | FOLD | L48 inside `gCurves`; disposition was REMOVE (`def.txt` L55) | no (duplicate) |
| E8 next 30 steps | FOLD | L67-68 `gNext` | no (older plan) |
| E9 curves | FOLD (+ partial FRONT) | "running" count L19; curves L46-47 in fold; step-row MOVE not built (`def.txt` L58) | no strictly; MOVE not built (gap 3) |
| E10 answer when sure | FOLD | L50-51 `gSel` | no (older consumer) |
| E11 CheckThat line | FOLD | L53 | no (older consumer) |
| E12 result files | FRONT count + FOLD list | tile L22 (no click wired; `def.txt` L59 asked for one); list L69 | no (minor deviation) |
| E13 teacher scores | FRONT (inside Invite, one click) | summary L70, table L72; disposition was FOLD (`def.txt` L57) | no; hook is off-job (gap 4) |
| E14 students | FOLD | L55-58 `gStu` | no (older consumer) |
| E15 reference panels | FOLD (partial) | "Every model" L64; "How to read" L65; "Evidence per cell" tooltip L66; "What works / What doesn't" absent from new.js; MM3-0001 Q8 agrees (p(yes) 0.08) | no (no question, `def.txt` 5.2) |
| E16 entity extractors | FOLD | L55-59 `gStu`; MOVE to front not built (`def.txt` L60); MM3-0001 Q3 split | no strictly (fold answers "which best"); decision not built (gap 3) |
| E17 baseline line | FOLD | L39 foot text, L40 dashed baseline, inside `gCurves`/`gSel` | no |

Totals: FRONT 3 (E3, E12, E13), FOLD 12, MISSING 2 (E1, E5). All value questions in `def.txt` 5.2 have a place except "which chain model is proven".

(d) Subtitle: `def.txt` L3-4 has no subtitle text, only "(no subtitle in the original shell; the tab held the consumer training record)". That describes the consumer record and is not a page subtitle. Current subtitle (`new.js` L4): "This page answers: how the training data and the BitMob models were made, what each training run scored, and what has not been proven." Consistent with the page job: NO. It names method and scores, not which chain models run. I could not check the live shell render (not in this folder).

(e) REAL GAPS:
1. The front never names a chain model. Grep of `new.js` finds 0 of 9 live steps (ner_fewnerd, topic_landing, domain_rollup, claims_v1, decider, facts, independent_counter, identity_g4, windows); the brief's Q12 problem (`def.txt` L15) is unsolved. Evidence: grep in this session; MM3-0001 goal gate fail (p 0.05).
2. The only proof figure on the front counts the wrong set: L21 tSub "Counts the older model list, not the live chain." Evidence: L21; `def.txt` L15 (11 models vs 15 audit rows).
3. Decided moves not built: E6 column reuse for live steps (`def.txt` L56), E9 curves to step rows (L58), E16 to the front as the ner_fewnerd record (L60). `new.js` has no step rows; E16 sits in closed `gStu` (L55). Evidence: L46-47, L55. MM3-0001 Q3 split (see below).
4. The one front hook is off-job: L70 answers an older-consumer question (`def.txt` L42 labels E13 that way) while the page job is the chain. Evidence: L70, `def.txt` L42.
Not real losses: E1, E3, E5, E7, E15 had no question; E12 click-to-list and E2 title wording are minor deviations.

MM3-0001 (local, 9 yes/no + 2 decisions; gate fail, consensus SPLIT). Values are MM3's printed p(yes) for yes/no items.
- Q1 E6 outside fold: p 0.80 yes; my reading NO (L64 in a closed group). SPLIT.
- Q2 E9 curves: p 0.36; my reading NO. Agree.
- Q3 E16 table: p 0.67 yes; my reading NO (L55 closed). SPLIT.
- Q4 count of models with every step shown: p 0.91 yes; my reading YES (L21). Agree.
- Q5 E4 count: p 0.07; my reading NO. Agree.
- Q6 E12 list: p 0.74 yes; my reading NO (tile is a count; list at L69 closed). SPLIT.
- Q7 E13 table: p 0.19; my reading NO (L72 in closed details). Agree.
- Q8 E15 panels: p 0.08; my reading NO. Agree.
- Q9 E7 table: p 0.39; my reading NO. Agree.
- Q10 coverage: "partial" p 0.68; my reading partial. Agree.
- Q11 verdict: "consolidated" p 0.41 (gate unsure); my reading "partly". SPLIT.
Likely cause of the Q1/Q3/Q6 splits (my inference): MM3 may not treat `details` as closed by default. Relied on: my reading of `new.js`, not MM3 alone.

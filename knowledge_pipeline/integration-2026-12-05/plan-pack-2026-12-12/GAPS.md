# GAPS (Phase 1, 2026-12-12). Cards T274 to T283 = MERGED.md items 1 to 10 in order (T274 freeze, T275 sealed topic run, T276 trace to words, T277 input ablation, T278 ECB+ join rebuild, T279 hidden topics, T280 promotion rule, T281 tally labels, T282 head register, T283 head score).
Tool = fixed rule or code. Model = small BitMob head. Size = guess: low under a day, med a few days, high a wave. "Covered" yes only when a card's text names the gap.
Pass line: at least 5 gaps not covered. Result: 20 clearly not covered, 3 partly, 4 covered, of 27. PASSED.

| # | Stage | What is missing | Close with | Must learn / do | Size | Covered | Receipt |
|---|---|---|---|---|---|---|---|
| G1 | Read | 29 of 69 items read as teaser only | tool | fetch policy, second source or feed body fields; nothing to learn | med | no | F chain.jsonl; L2782 |
| G2 | Read | no language check, no Read outside-truth row, viewer shows no Read step | tool | language-id rule; score text extraction on a public boilerplate set (INFERRED) | low | no | F world-news.html:42; L3021 |
| G3 | Understand | function, factuality, time, novelty built but not attached (69/69) | tool (wiring) | nothing new; scoring then needs outside truth | med | no (T282 only registers) | F chain.jsonl; L2795 |
| G4 | Understand | change, size, traits abstain not admitted 69/69 | rule first, model only after a pilot GO | change from slow-clock key, size from counts; traits has no home | med | no | F chain.jsonl; drop-register |
| G5 | Understand | condition, area, domain roll-up never scored | tool (scoring) | pick one public set per head from IPTC and MN-DS level labels on disk | med | partly (T282/T283 register and score "7 heads") | L2795; MERGED.md:14-15 |
| G6 | Understand | topic 0.884 DEV vs 0.790 held-out, no publisher-clean sealed score; answers do not trace to words | tool | publisher-clean slice; store cited span | low | yes (T274, T275, T276) | L4289; MM3-0934; L3725 |
| G7 | Extract | claims deferred 69/69, p90 676 vs 600 budget | tool, then a small head | binary "claim-bearing sentence" so only those are parsed | med | no | L2900; F chain.jsonl |
| G8 | Extract | unseen-name entity typing 0.5957 vs bar 0.6126; art, product, event, other 0.39 to 0.46 | model | type from context, name-masked retrain on Few-NERD | med | no | L3664 |
| G9 | Extract | 382 of 4893 quoted statements misaligned (92.19%) | tool | fix placed_spans offsets | low | no | L3596 |
| G10 | Extract | facts, dates, spans, identity never scored | tool (scoring) | public set or official CaRB matcher; identity truth set | low to med | no | L3696; foundation-map |
| G11 | Connect | identity, contradictions do not run in the live chain; slow clock about 3.1 s per story | tool (speed, cache) | nothing to learn | high | no | F run.json; foundation-map section 3 item 13 |
| G12 | Connect | contradictions never scored, no truth set | tool plus public NLI-style set (INFERRED) | none | med | no | L2955 |
| G13 | Connect | same-event join F1 0.513, bar set after the score, wrong-agent joins | rule (agent-slot gate), then pair-judge model | same event vs same topic, few hundred public ECB+ pairs | med | partly (T278 rebuilds and rescores, does not improve) | L2956; L2962; L4262 |
| G14 | Connect | replay of consolidation differs by Python env without error | tool (pin and guard) | none | low | yes (T278) | foundation-map section 3 item 5; L4262 |
| G15 | Knowledge | developments fail ECB+ three times vs headline-only | rule fix, then pair-judge model | same-event yes/no on public ECB+ train pairs | med | no (T278 is the join, not developments) | L3020; L3039; L3043 |
| G16 | Knowledge | no cross-window id store; no complete slow window to re-score | tool (store, one finished slow pass under 1 h) | none | med | no | L3016; F runs-e2e-102/window.json |
| G17 | Knowledge | 0 promotions ever; hidden-topic recovery untested | rule and owner rule | topic recovery from MN-DS level-2 codes | med | yes (T279, T280) | L2881; MERGED.md:11-12 |
| G18 | Knowledge | ladder ties decide 45 of 96; concepts have no truth set | rule (mixed flag), public truth | Wikipedia or Wikidata classes (INFERRED) | low | no | L3036 |
| G19 | World state | no resource scores above chance (25 of 122, bar 80%); links are guesses | rule for event-to-resource mapping first; then a small multi-label head | article to resource touched, from 408 sourced event bullets | high | no | L2885; L3153; L2796 |
| G20 | World state | not in the live chain; no freshness or coverage per window | tool (wiring) | none | low to med | no | F live_trace.py (0 hits); INFERRED |
| G21 | World state | tally readings tested only on a made-up stream; wording | tool | provisional labels | low | yes (T281) | L4248; L4265 |
| G22 | Decision | latency p50 322 and p90 822 vs 300/600 | tool (engineering) | none | med | no | F run.json; L2898 |
| G23 | Decision | story_type pointers are not a causal trace | tool | span the head scored highest | low | partly (T276 is topic only) | L3979; L4260 |
| G24 | Decision | levels 7, 8, 10 (meaning, projection, reader state) have no code | rules over claims (INFERRED) | define level 7 first | high | no | foundation-map section 3 item 14 |
| G25 | All | health BROKEN (console :8100 not answering); no full window since 12-08 | tool (ops) | none | low | no | F runs-live/health.json; streams.md |
| G26 | All | no scheduler for the 10,000-article retrain; 20,355 stories queued | tool (scheduler within the 1 h cap) | none | med | no | engine-bitmob-breakdown B.18; foundation-map |
| G27 | All | accuracy of the Haiku and MM3 storm itself: blind check of 30 receipts not run | tool | Haiku spot check | low | no | THREE-PHASES.md:18 |

Count: covered yes G6, G14, G17, G21 (4); partly G5, G13, G23 (3, counted as not covered); no 20. Not covered or partly: 23 of 27 (20 plus 3). Pass line of 5 is met by the 20 clear "no" rows alone.
Where a BitMob model is the answer (no big lists): G8 (name-masked typing), G13 and G15 (pair-judge on public ECB+ pairs, only after the rule fails), G19 (article to resource head, only after a rule beats chance), G7 (binary claim-sentence head, optional), G4 (only after a field pilot). Everything else is a tool, a score, wiring, or a store.

## CORRECTIONS from the blind Haiku check of 30 receipts (phase1/HAIKU-sample.md): 19 supported, 5 wrong, 6 unsure
Wrong, do not rely on the row as written:
- G1: 29 of 69 is the 24 hour rate-limited count, not "teaser only". The teaser-only count is not established.
- G6 and STATE Understand: DEV 0.884 belongs to cut 551 (answered 0.700); at the default cut 633 it is 0.889 at 0.591 answered.
- STATE Decision: "w108 ANSWER_PROVISIONAL 47, abstain 22" is a window-107 figure; no such counts exist for w108.
- STATE Extract: "Few-NERD seen names 0.7126" is the full test set, not the seen-names slice.
- G15: "developments fail ECB+ three times" omits that the tuned threshold scores 0.8537 against 0.7776 for headline-only (L3043); read the row with that.
Unsure (not found in the cited line): "0 promotions ever" (one run only); G14 "replay differs by Python env" (cause not in the receipt); "158 of 162 ids"; "26 resources, 0 earn a row"; G3 "69/69 not attached" (not in L2795).
No receipt or no line id: G4, G11, G20, G26, and the "F run.json" cells with no path.

## Added after the owner's end-to-end target (TARGET.md), 2026-12-12; receipts: TARGET.md, owner words L4294
| # | Stage | What is missing | Close with | Size | Covered |
|---|---|---|---|---|---|
| G28 | Knowledge | compaction never measured: articles in to developments out, stored size, what is lost | tool (scoring) | low | no |
| G29 | Decision | no pull-out test: questions answered from the compact store versus from raw articles | tool plus public QA-style set (INFERRED) | med | no |
| G30 | Knowledge | sagas across time need the cross-window id store (G16) | tool (store) | med | no |
| G31 | Read | raw-text retention: 7 days in the news queue; the point where raw text may be dropped is not defined; owner policy | owner and tool | low | no |
| G32 | Understand | on 50 of 65 stories of window 109 the pack placed under half of the noun terms on the topic tree (gap code UNPLACED_HIGH, rule in projects/world-state/live_gaps.py); the term placement is never scored | tool (scoring) | med | no |

## Status updates (2026-12-13, card T315; rows corrected after its first blind check). Status words: closed (leaves the open list), parked (leaves the open list, deliberately), blocked (stays open, goes to the owner batch: it needs data the owner must download), measured, diagnosed, partly (stay open with a note). Each row cites ledger lines, and scripts/gap-loop/check_status_cites.py checks that each cited line holds the row's key numbers.
| Gap | Status | What the ledger answered | Ledger lines |
|---|---|---|---|
| G2 | measured | Language half: 38 of 2,000 queue stories (1.90 percent) fail a word-list English check, and about 0 to 1 in 2,000 are non-English by a second signal; a real language check is low priority. The Read score row now has truth on disk: the Scrapinghub article-extraction benchmark (181 gzipped pages, ground-truth.json with 181 entries, MIT) was downloaded under the owner's approval; scoring our text extraction on it is the next card. | L4608, L4613, L4711 |
| G3 | parked | The function and factuality heads were built and scored; the hook is default OFF; cost 669 ms per article; licence flags need an owner call. No decision to park is recorded: "parked" is this table's label for default off. | L2795 |
| G9 | closed | The 382 of 4,893 misaligned quotes were placed_spans compared as lemma against surface word; live code keeps the surface text since commit 450b31a; fresh window 109 has 2,971 of 2,971 placed spans with it. Closed for new windows only: saved windows 107 and 108 still lack the field. | L4519, L4581 |
| G18 | partly | Tie placement fixed with a mixed flag and the plurality domain. For concept truth: WordNet is on disk (18 files incl. index.noun), so a noun-class truth is possible without a download once an adapter maps ladder concepts to synsets; the Wikidata cache has no class links (0 of 614 files). Adapter tested: 834 of 836 single-word concept words (99.8 percent) in windows 108 and 109 have a WordNet noun entry and a first-sense class; the classes are word kinds (act, artifact, communication), not topics, so topic truth still needs WordNet topic-domain links (next card). Topic links tested (T323): 219 of 834 concept words (26.3 percent) carry a WordNet topic-domain link in some sense but only 64 (7.7 percent) in their first sense, and WordNet's domains (law, military, music...) are not our topic list, so WordNet cannot score placement alone: a public concept-class set is the next need (download, owner batch). | L3036, L4661, L4670, L4703 |
| G20 | measured | 1,794 independent stories in 12 saved windows all reach a resource (link table design); 55.3 percent enter at full weight; the newest saved window then (108) was 2.4 days old. Not in the live chain remains. | L4564 |
| G22 | diagnosed | Slow stories are long ones (median 5,599 characters against 337); structure_pack holds 38.7 percent and topic_landing 29.0 percent of their time. Placement step now reads the first 2,000 characters only: over 600 ms 10.2 to 6.8 percent on the same 266 stories, no other stage or decider answer changes; topic_landing is still 29 percent of slow-story time. | L4555, L4563, L4633 |
| G23 | partly | A tally change leads to its sentences: 10 resources at +0.005 each for the window-107 story, and the sentences that voted for the top-level topic are kept by an add-only live change (commit aa6498f). The answer-to-words trace for story type is not done. | L4544, L4553, L4588 |
| G25 | closed | Console started on the owner's yes, health reads ACTIVE; a fresh 45 minute window (109) ran with its chain verified, 65 lines checked, PASS. | L4571, L4581 |
| G27 | measured | The blind check of 30 Phase 1 receipts was run: 19 supported, 6 unsure, 5 wrong (63 percent supported). | L4625 |
| G10 | partly | Not "never scored": who-did-what facts F1 0.565 on CaRB with an in-house scorer (official matcher missing); unseen-name typing 0.5957 against a 0.6126 bar (fails); ECB+ developments 0.7049 against headline-only 0.7776 (fails); spans closed for new windows (surface text kept, window 109). Amounts and dates have no outside truth on disk (no TimeBank, TempEval, TimeML): a public set is needed (owner batch). Audit file G10-AUDIT.md (corrected after its blind check). | L3696, L3668, L3043, L4524, L4586 |
| G12 | measured | SNLI dev (CC BY-SA 4.0, 9,842 labelled pairs, image captions not news) scored: a three-part rule modelled on our contradiction logic finds 5.4 percent of contradictions at precision 0.571 (its negation part alone is 0.653; its numbers part is at chance); a small local NLI model (cross-encoder xsmall, CPU, 126 seconds) finds 93.9 percent at precision 0.945 but was trained on SNLI. The pipeline's own contradiction function was not scored (it works on claim edges). On our own batch (T326, counts only, no labels): the model flags 4.8 percent of 105 same-story lead-sentence pairs as contradiction, but 21 to 33 percent of unrelated pairs across two draws of 105, so it needs a same-event gate before any contradiction test. | L4722, L4726, L4736, L4741 |
| G1 | measured | All 29 teaser-only stories of window 108 (69 stories) have a recorded cause: robots refusals 17, paywall or blocked 9, short extract 3. The lever is a fetch policy or second source; not tried. | L4799 |
| G4 | partly | Size answered by a counting rule for 69 of 69 stories (coverage only, correctness unmeasured); change answered for 26 of 69 (bar 49), a miss. The slow clock proposed a change for 25 of 54 stories in window 107. Fail review written. | L4807, L4811, L4821 |
| G7 | diagnosed | A sentence picker before claim parsing failed: speed ratio 0.81 (bar 2.0), 11.4 of every 100 claims missed (bar 10). The full claim parse is cheap (about 37 ms a story), so the chain overrun is not the claim parser. | L4815, L4818 |
| G11 | measured | Slow clock on window 107 (54 stories): mean 1,269.6 ms a story; identity linking 43.2 percent, heads 42.3 percent, contradictions 0.1 percent of the time. The 3.1 s figure is from an older 761-story window. | L4821 |
| G28 | measured | Window 107: 54 articles (141,532 body characters) became 1,282 assertions, 115 concepts, 411 clusters; stored Knowledge files 5,618,371 bytes, 39.7 times the text; 1.9 percent of raw facts not kept. Not compact by size. | L4827, L4830 |
| G19 | diagnosed | The event-peak score counts (day, resource) checks, not resources: 122 checks, 25 hits; of 97 misses 41 are MISS_LOCAL_SPIKE (the peak rule picked another day), 16 MISS_RAW_PEAK, 40 MISS_OTHER. The word map alone cannot reach 80 percent. | L4835, L4838 |
| G29 | measured | Rule E at a flat cap on window 109 (65 stories): store answers 193 of 218 questions (0.885), copy 172 of 218; passes the 86 per 100 bar narrowly (2 standard errors below is about 0.84); internal, favoured by construction. | L4841, L4844 |
| G26 | diagnosed | A retrain is quick (13 seconds, saved run), so chunking is not the gap; nothing counted new labels. The counter prints 1,884 added since the last retrain against the 10,000 line: not yet (file-time proxy). Scheduling it is owner-gated. | L4849, L4852 |

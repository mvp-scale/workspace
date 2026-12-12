# World News crew (Phase 1), 2026-12-12. Read only. Receipts: CH = demo/mockups/structure-live/runs-e2e-108/trace/chain.jsonl (69 lines, counted today by script); KN = demo/mockups/knowledge-news/data.json (built 2026-12-07, window 105, stale); VD = viewer :18766/data (curl 2026-12-12).

## What "World News" is (two meanings, kept apart)
- The PAGE (viewer-redesign/world-news.html, knowledge-news/index.html:1) is a run-status page: per stage the chain steps, items ran, p50/p90 ms, window list. It shows speed and answered vs abstained, "not accuracy against outside truth" (world-news.html, Words line; L4097 T247 rebuilt it in the real viewer). It is not a news product.
- The RUN is the chain on live news from the newsreader queue: window runs-e2e-108, 69 items, 28 min, adapter=news, permission=public-news, Q43 69/69 (L4207). Total ms p50 322, p90 822 (CH, computed), over the 300/600 budget (KN budget fields).
- Feed: newsreader queue rows (runs-e2e-108/trace/queue_rows.sqlite; CH items carry source, published, text_sha1). INFERRED that :8140 is the live source; not curled (no service start allowed).
- "Working World News model" in owner words (L4291): INFERRED to mean this chain run. It is NOT tools-only: of 24 steps, the chain mixes tools, packs and small trained models (see below).

## Table by stage (tools vs BitMob model = kind field of CH stages[])
| Stage | What the run does today (window 108, 69 items) | Tools alone? | Cannot do | Receipt |
|---|---|---|---|---|
| Read | Adapter and permission recorded on 69/69; text hash, source, dates kept. No chain step in this stage (stage chain list is empty). Full text vs teaser split not in 108 trace. | Yes (journal, adapter) | no language check, one adapter only (news) | L4207; KN stages[read].chain=[]; foundation-map G0 row (L2782) |
| Understand | topic_landing answered 36, abstained 33; condition ran 63/abstain 6; place_student ran 49/abstain 20; area_function and domain_rollup ran 69; windows 69. All kind=model (v6b student, e5-small, re-ranker). Decider: topic ANSWER_PROVISIONAL 47, abstain 22; topic_node 36 answer, 33 abstain; story_type 55 answer, 14 abstain. | NO: trained small models carry it | function_sentence, factuality_story, time, novelty not attached 69/69 (heads exist or do not exist; reasons in CH why field) | CH counts; L2795, L2850 |
| Extract | scan_dates, facts, span_rules, place_linker, independent_counter, tags_bundles = tools, ran 69 / 57 / 50 / 68 / 26 (rest empty). ner_fewnerd (model) ran 64, empty 5. claims_v1 DEFERRED 69/69 to the slow clock. | Mostly yes (facts, spans, places); entity types and claims need a model/parser | claims inside the 600 ms budget (p90 676, L2898); dates resolved 0 in the sampled item | CH; L2883, L2863 |
| Connect | identity_g4, contradictions DEFERRED 69/69 (slow clock); journal_durable (tool) ran 69; capability_list ran 8, empty 61. In the window no assertion is linked at run time. | Tool-only by design (rules), but did not run in the window | no result for 108 until the slow pass runs; ECB+ join F1 0.513 (bar 0.49) is the only outside score | CH; L2956; foundation-map G4 row |
| Knowledge | structure_pack (WordNet on IPTC tree) ran 69, unplaced share 0.75 on the sampled item; novelty not attached 69/69 (no model, AUROC 0.51). Developments/ladder are built by the page on request, not in the chain. | pack = tool-like | developments beat headline-only: FAIL three times (L3020, L3039, L3043) | CH; L3020 |
| World state | No chain step and no 108 output. Event peak 25 of 122 vs chance 20.6 percent, bar 80 percent. | No | everything; at chance | KN stages[world-state].chain=[]; L2885, L3618 (Q40) |
| Decision | decider (tool, Lean-checked, rules) ran 69/69. Outcomes: change and size and traits ABSTAIN_NOT_ADMITTED 69/69 each; story_type 55 ANSWER_PROVISIONAL, 14 abstain; topic 47 provisional, 22 abstain. No outcome is a plain ANSWER. | Yes, the rule layer | answers for change, size, traits; reasons per field in 108 not re-checked | CH decider counts; foundation-map G6 row |

## Verdict on the prediction (L4292: tools alone do Read, Extract, Connect; BitMob fills Understand and Decision)
- Read: CONFIRMED (tools), thin (one adapter).
- Extract: PARTLY. Facts, spans, places by tools; entity typing is a model; claims deferred.
- Connect: DISAGREES. The step is a rule tool, but it did not run in the window (deferred 69/69), so the run shows nothing for Connect.
- Understand: AGREES. Models run it and abstain on about half of topic placements; gaps are named heads not attached.
- Decision: DISAGREES on who fills the gap. The decider is a rule tool and runs; the gap is that 3 of 6 fields are not admitted (no model exists), so a BitMob head for size/change/traits is the fill, not the decider.
- World state and Knowledge: no tools-only result; both at chance or failed (L3618, L3020).
- Caveat: the page numbers (KN) are window 105 of 2026-12-07; the 108 counts are from CH; the page itself does not show 108 (INFERRED).
- Receipt gap: whether World News "model" means something other than this chain run was not found in the ledger (grep world news 4 hits at L4292 itself); owner's term is INFERRED.

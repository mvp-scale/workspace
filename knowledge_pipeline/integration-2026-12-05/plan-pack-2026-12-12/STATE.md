# STATE: the seven-stage knowledge pipeline on 2026-12-12 (Phase 1, captain [S3])
Receipts: L#### = ledger line; F = file; MM3-#### = hosted Jev verdict on the crews' plan text (no article text sent); INFERRED = no receipt. Detail and excerpts: `phase1/<stage>.md`, `phase1/excerpts/`. Window 108 = `demo/mockups/structure-live/runs-e2e-108/trace/` (69 items, 28 min, p50 322 ms, p90 822 ms vs budget 300/600; Q43 adapter+permission 69/69, L4207). Newest slow-pass window w102 is `complete:false` (761 of 904 slow records). No full 7-stage window has run since 2026-12-08 (106 refused, 108 trace only; phase1/streams.md).
Words: tool = fixed rule, no training; BitMob model = small trained CPU head. "Outside truth" = a public set whose answers our system never saw.

## Prediction check (L4292)
Read by tools: CONFIRMED (thin). Extract by tools: PARTLY (entity typing is a model; claims deferred 69/69). Connect by tools: DISAGREES (rules exist but did not run in the window: identity, contradictions deferred 69/69, no Connect output for w108). Understand needs BitMob: AGREES. Decision: DISAGREES on who fills it (the decider is a rule tool and runs; 3 of 6 fields have no admitted head). Receipts: phase1/world-news.md; chain.jsonl counts.
Note: "the working World News run" = the chain run behind the World News tab (INFERRED, L4291 gives no run id). It is a mix of tools and models, not tools alone, and the page shows speed and answered vs abstained, not accuracy (phase1/world-news.md).

## 1 Read (MM3-0936 fail: measured 0.03, gaps 0.95+, verdict "partly" 0.43 SPLIT)
| Question | Finding | Receipt |
|---|---|---|
| Runs | Tools only: NewsAdapter and CurrentEventsAdapter, clean text, story_key, depth/reason tags; newsreader :8140 fetches with robots rules | F projects/world-state/source_adapters.py:1-40; L2782; L3021 |
| Last run | w108: 69 read, 40 full, 29 teaser only (counted from chain.jsonl); Q43 69/69 | F runs-e2e-108/trace/chain.jsonl; L4207 |
| Outside truth | Never measured (counts and structure only) | L3021; L3594 |
| World News, tools alone | Yes, but the page shows no Read step ("No chain step (C5)") | F viewer-redesign/world-news.html:42 |
| Gap | Teaser-only share ~42%; no language check; one real adapter; no Read score. All tools, no model | L2782; F chain.jsonl; INFERRED (no model needed) |

## 2 Understand (MM3-0935 pilot: measured/placed/gaps fail; verdict "met" 0.75 contradicts its own concerns, so read as not met)
| Question | Finding | Receipt |
|---|---|---|
| Runs | Tools: decider, structure_pack (IPTC/WordNet), tags_bundles. Models: topic_landing, area_function, domain_rollup, condition, windows; topic reader = re-ranker plus calibrated line (stand-in) | F chain.jsonl stages[]; L3675; L4289 |
| Built, not attached | function, factuality, time, novelty: not_attached 69/69 | F chain.jsonl; L2795; F live_trace.py:287 |
| Last run | w108: topic ANSWER_PROVISIONAL 47, abstain 22; story_type 55/14; change, size, traits ABSTAIN_NOT_ADMITTED 69/69 | F chain.jsonl decider counts; L3979 |
| Outside truth | Topic DEV 0.884 right-on-answered at 0.591 answered (optimistic: item-clean, not publisher-clean); held-out 0.790 at 0.64; no sealed run; function AUC 0.791 on 300; direction 0.859 on finance text only; condition, area, domain roll-up never measured; 0 of 98 answers traced to words | L4288; L4289; MM3-0934; L3675; L2795; L2895; L3725 |
| World News | No scored tool-only classifier found; models carry it | INFERRED; phase1/world-news.md |
| Gap | See GAPS.md G3 to G6 | |

## 3 Extract (MM3-0937 fail STRONG: verdict "not met" 0.51)
| Question | Finding | Receipt |
|---|---|---|
| Runs | Tools: scan_dates, span_rules, place_linker, facts, independent_counter. Models: ner_fewnerd (entity types), place_student. Deferred to slow clock 69/69: claims_v1, identity_g4 | F chain.jsonl; L2883; L2900 |
| Last run | w108: scan_dates 69, facts 69, span_rules 57, place_linker 50, ner 64; offsets 4511 of 4893 equal source (92.19%, FAIL) on w104 | F chain.jsonl; L3596 |
| Outside truth | Few-NERD seen names coarse 0.7126, fine 0.5657; unseen names 0.5957 vs bar 0.6126 MISS; CaRB claims 0.565 (in-house scorer); places 64 mislinks to 0 on 125 names; facts, dates, spans, identity never measured | L2883; L3664; L3696; L2852 |
| World News, tools alone | Facts, spans, places yes; entity types need a model; claims not at run time | F world-news.html:42; L3696 |
| Gap | claims over budget (p90 676), unseen-name typing, 382 bad offsets, no facts score | L2900; L3664; L3596 |

## 4 Connect (MM3-0938 fail STRONG: verdict "partly" 0.63, strength weak)
| Question | Finding | Receipt |
|---|---|---|
| Runs | Tools: consolidate (independence, slot-merge gates), g4_align, evolve (is_a acyclic). One small model: fact_join GBM. All slow clock | L2955; L2956; L2881; F phase1/connect.md |
| Last run | w107 (54 items): slow 54/54 with identity_g4 and contradictions keys; w108: no slow output, so no Connect result; w102 consol and align failed rc=3 (foundation-map, not re-read) | L3971; F run.json; INFERRED current |
| Outside truth | ECB+ fact join F1 0.5133 vs bar 0.49 (bar set after the score); contradictions never measured; identity no truth set; 0 promotions ever | L2956; L2955; L2881 |
| World News, tools alone | Only journal dedupe and keying; no cross-article join | F world-news.html |
| Gap | not in the live chain, contradictions unscored, replay differs by Python env, join weak | foundation-map section 3 item 5; L4262 |

## 5 Knowledge (MM3-0939 fail STRONG: goal 0.23, verdict "not met" 0.81)
| Question | Finding | Receipt |
|---|---|---|
| Runs | Tools only, no model named: developments_v0, developments_history, ladder_v0, concepts_v0, evolve, repeat_census; built on request by the page; nothing schedules it | L3016; L3036; L2881; L3122; INFERRED (no model id) |
| Last run | w102 only (96 and 147 developments; ids kept 158 of 162; 0 promotion candidates); w108 has no slow output | L3036; L3016; L2881; F runs-e2e-108/trace |
| Outside truth | Developments FAIL ECB+ three times (F1 0.636, 0.636, 0.705 vs headline-only 0.778); ladder ties decide 45 of 96; concepts never measured | L3020; L3039; L3043; L3036 |
| World News | Does not exercise Knowledge (0 hits for development/ladder) | F world-news.html (grep) |
| Gap | no method beating headline-only, no cross-window store, no concept truth | L3043; L3122 |

## 6 World state (MM3-0940 fail STRONG: verdict "not met" 0.84)
| Question | Finding | Receipt |
|---|---|---|
| Runs | Tools only: ledger_split.py (rule tally), resource_truth.py, resource_rule.py; offline and sim page; not in live_trace.py | F projects/world-state/ledger_split.py:1-8; L3153 |
| Last run | No w108 resource output; last scored: I10c grid, 25 of 122 hits, 26 resources, 0 earn a scored row | L3130; L3153 |
| Outside truth | Wikipedia Current Events 25 of 122 = 20.5% vs chance 20.6%, bar 80% FAIL; ranking: no rule beats recency or random | L2885; L3618; L3119 |
| World News | The page is a mock-up; no resource values shown | F world-news.html:37-39 |
| Gap | no scored resource, links are IPTC-to-condition guesses, not wired | L3153; L2796; INFERRED |

## 7 Decision (MM3-0941 fail SPLIT: verdict "partly" 0.55)
| Question | Finding | Receipt |
|---|---|---|
| Runs | Tools: decider.py rules, educate.py, src_ptr (live_trace.py:293), Lean Decide.lean (160 vectors); render pages. Reads heads from Understand | L2882; L3979; L4181 |
| Last run | w108: see Understand outcomes; 110 of 110 non-abstain answers carry a resolving pointer (w107); latency over budget | L3979; F run.json |
| Outside truth | Decider-level answers never measured; pointers structural only; levels 7, 8, 10 not built | L4289; L2882; foundation-map section 3 item 14 |
| World News | Same decider output rendered, no separate method | L4062; L4070 |
| Gap | 3 fields never answer, 2 heads not attached, pointers not causal, latency | F run.json; L3725 |

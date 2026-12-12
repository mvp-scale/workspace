# Stage Extract: current state (2026-12-12)
Window used: runs-e2e-108 (69 items, trace/chain.jsonl, counted today); newest full-pass window w102 (904). 

| Q | Answer | Receipt |
|---|---|---|
| 1 Tools running at fast clock | scan_dates (scan_gate.scan, G1), span_rules (span-rules-v0), place_linker (structure_pack.link_place, GeoNames+alias), facts (facts-v1, G2), independent_counter, tags_bundles (change-lexicon-v0 + factuality-rules-v1) | chain.jsonl e108 stages[]; excerpts/extract-evidence.md last-but-3 bullet |
| 1 BitMob models running | ner_fewnerd (names_fewnerd_v2, entity types; counted a model in the chain); place_student (place_student.pkl + e5-small, abstains) | chain.jsonl e108; L2883 |
| 1 Not running at fast clock (deferred to slow clock) | claims_v1 (claims_units + claims_v1, spaCy lg), identity_g4 (g4_align), contradictions: deferred 69 of 69 | chain.jsonl e108; L2900 (claims p90 676 over 600 budget) |
| 2 Last real run, numbers | e108: 69 items, p50 322 ms, p90 822 ms, 14 over budget; scan_dates 69, facts 69, span_rules 57 (12 empty), place_linker 50 (19 empty), ner_fewnerd 64 (5 empty), place_student 49 (20 abstain). Slow clock (claims, identity) last complete on w102: 761 of 904 slow records, complete:false | chain.jsonl e108; foundation-map.md (w102 rows); L4207 |
| 2 Last Extract-only check | Q34 offsets: 4511 of 4893 quoted statements equal source slice (92.19%, FAIL as a 100% gate); all 382 misses in structure_pack.placed_spans (window 104) | L3596 |
| 3 Entity types vs outside truth | Few-NERD test coarse F1 0.7126, fine 0.5657 (seen names). Unseen-name split coarse 0.5957 vs bar 0.6126: MISS (CI 0.5859 to 0.6069) | L2883; L3664 |
| 3 Claims/relations vs outside truth | CaRB test F1 0.565 (P 0.679, R 0.484), in-house scorer, official matcher missing; this is claims v1 offline, not the live chain (deferred) | L3696, L3697 |
| 3 Places | GeoNames name test: 64 mislinks to 0 on 125 names; place_val on 300 stories only against a reference country (not all of Extract) | L2852 |
| 3 Facts, dates, spans | never measured against outside truth (counts only; offset check is internal) | foundation-map.md Level 1 row (2026-12-05); no newer line found by grep for facts accuracy (INFERRED none) |
| 3 Identity | no identity truth set; 1/61 wrong merges is internal review; wrong-agent reinforced edges seen | L2900; L2962 |
| 4 World News run, tools alone | Extract row shows scan_dates, facts, span_rules, place_linker, ner_fewnerd ran on 78 of 78 (window 105); claims_v1 deferred 78 of 78; Connect identity and contradictions deferred. So tools plus one entity-type model deliver spans, facts, places, types with no claims | world-news.html:42 |
| 4 What tools alone cannot do | no claims (who did what) on the live path; no identity; relation extraction only offline (CaRB 0.565) | world-news.html:42; L3696 |
| 5 Gap A: claims inside budget | claims p90 676 ms vs 600 budget; needs a faster tool (rules over parse) or a small head to pick which sentences to parse; learns "is this sentence a claim-bearing clause" (a binary head, no big list) | L2900; chain.jsonl e108 deferred 69 |
| 5 Gap B: unseen-name entity typing | 0.5957 vs 0.6126 bar; weak on art 0.389, product 0.447, event 0.455, other 0.464; a BitMob model (retrain v2 with name-masking/context) or gazetteer rule for known entities; learns type from context not name | L3664 |
| 5 Gap C: placed_spans offsets | 382 of 4893 misaligned; a tool fix in structure_pack.placed_spans (rule, no model) | L3596 |
| 5 Gap D: facts accuracy never measured; identity/relation truth sets missing | needs a public set (e.g. CaRB official matcher, an identity set) not new capture; tool scoring | L3664 (relation unmeasured); foundation-map.md |
| 5 Gap E: four chain stages not attached (function, novelty, time, factuality) | trained heads exist, not attached on 69 of 69; attaching is wiring, not learning (time/novelty are Understand/Knowledge) | chain.jsonl e108 not_attached 69 |
| 5 T274 to T283 coverage | Not covered: A, B, C, D, E (none of the ten cards names claims, identity, entity typing, offsets or facts). T277 ablation (inputs, Understand and Extract) touches inputs only | L4258 to L4267; MERGED.md:9 |

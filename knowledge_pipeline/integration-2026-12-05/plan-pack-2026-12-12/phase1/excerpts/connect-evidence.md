# Connect evidence excerpts (verbatim from ledger.jsonl, trimmed; no article text)
## L2956 (fact join, ECB+)
"ECB+ test (1780 evt mentions, 10 topics, cross-doc pairs within topic) P/R/F1: exact words .545/.259/.351, same lemma .503/.391/.440 ... GBM fact-join thr .53 .486/.528/.506 (shipped: dev gap +.039 > .03 ...). Fixture ecbplus-join.json (test topics 37/43/44/45, 1009 mentions) F1 .5133 -> suggested K8 bar .49."
## L2955 (rules that run)
"consolidate.py independence() = one source per story root OR near-identical sentence (Jaccard>=0.7, >=8 tokens) ... slot_merge() = anchor groups x pair scorer (fact_join.Scorer) x hard gates (status, direction, amount/date bucket, place, disjoint object) x average linkage; slow_consolidate.py contested_pairs() ... g4_align.py neg_in_scope()"
## L2962 (agent errors)
"wrong-agent claim verified ... every source sentence says the Saudi-led coalition did it ... reinforced precision weak on mix (3/6 wrong merges read); sibling feeds counted independent"
## L2881 (evolve)
"check-evolve 19/19 PASS ... Real stores (4 files, 482 concept terms): 172 unplaced ..., 0 candidates (predicted 0-3: HIT) ... Cause of 0 candidates: no cluster reaches 2 windows"
## L3971 (window 107)
"slow.jsonl 54 records with all 7 slow keys present on 54 of 54 (claims, direction, change, function_p, factuality_p, identity_g4, contradictions) ... whole run 27.7 minutes ... The 3 chain steps shown as deferred in run.json ... were run by the slow clock"
## L3020/L3039/L3043 (developments ECB+)
"developments F1 0.6357 ... headline-only at the same threshold F1 0.7404 ... FAIL"; "Developments F1 0.7049 ... vs headline-only at thr 0.04 0.7776"
## L4262
"T278 task T154 same-event joins rebuild equal, score on ECB+"; L4264 "T280 task T155 owner rule for promoting a new topic"
## runs-e2e-108/trace/run.json
journal: records 69, independent_items 69, multi_publisher_stories 0; v4.flags: journal True, claims False, identity False, contradictions False; slow_stages [].
## world-news.html Connect row
"identity_g4 (deferred 78) contradictions (deferred 78) journal_durable 78 capability_list 17; 2 of 4; 2 deferred: identity_g4, contradictions"

# Decision-stage excerpts (no article text)
## R108 decider counts (runs-e2e-108/trace/run.json, key decider)
story_type {ABSTAIN_LOW_CONFIDENCE 14, ANSWER_PROVISIONAL 55}; topic {ANSWER_PROVISIONAL 47, ABSTAIN_LOW_CONFIDENCE 22}; change, size, traits {ABSTAIN_NOT_ADMITTED 69} each; topic_node {ANSWER_PROVISIONAL 36, ABSTAIN_LOW_CONFIDENCE 33}. counts.traced 69, skipped 0. total_p50_ms 321.55, total_p90_ms 822.15, state stopped.
## R108 not_attached_why.function_sentence (excerpt)
"source runs/pulse/function_head_v1/function_head.pkl (saved, sha a0ad99d1; AUC 0.791 on CheckThat gold, L2795, bar 0.85 not met = PROVISIONAL): ... the chain does not call it (669 ms per article, over the budget); it runs on the slow clock via raw_core.attach_heads (RAW_HEADS=1)"
## L3979 (T225 score)
"324 answers, 110 non-abstain, 110 with a pointer, 110 resolve to real window or amount ids in the item's own chain record (100.0 percent) ... CAVEAT: for story_type and topic the pointer lists the reader windows whose own vote agrees with the answer, which are supporting spans, not a strict causal trace"
## L4289 (T275 score)
"MISS. Predicted right on answered 0.70 to 0.79 at 0.70 answered; DEV gives 0.884 ... the clean slice is item-clean, not publisher-clean ... SEAL-A would measure an optimistic upper bound. I do NOT authorise the SEAL-A run until the owner decides how it is labelled."
## L4288 (T275 DEV)
"stand-in reader of L3675, decider-level figure UNMEASURED ... Default cut 633: answered 0.591, right on answered 0.889."
## L4184 (T245)
"journal.adapter = 'news' ... 5 of 5 traced lines carry adapter=news and permission=public-news"; Q43 on a whole window then recorded as L4207 "T245 measured Q43" (count not in the line).
## L2882 (G6 educate v0)
"check-educate.py ALL PASS, 16 checks ... Pointers 100% on 82 fixture + 3345 sweep statements ... deterministic; no model/network"
## L2898 timing
warm p90 all-off 558.5/579.9, +claims 675.9 -> claims FAIL (>600).

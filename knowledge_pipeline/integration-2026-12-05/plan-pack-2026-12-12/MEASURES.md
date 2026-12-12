# MEASURES: front-run of MERGED-PATH.md (2026-12-12). Read only; nothing scored; no ledger write.
Crew files (every number has its command there): frontrun/F1.md to F8.md. Article text never printed. MM3 ids at the end.

## A1 300-story pilot (frozen pool)
| Item | Value |
|---|---|
| Pass line as written | 300-story pilot complete (slow = traced) under 40 min; multi-publisher stories counted; if 0, saga/independence run on public data only |
| Baseline | Slow pass per story (slow.jsonl ms.total, F2): w107 median 0.822 s, p90 2.883 s (54 stories); w102 median 2.881 s, p90 5.640 s (761 of 904, cap hit); pooled 815: median 2.802 s, p90 5.591 s. Stories under 2400 s: 856 at median, 429 at p90 (F2) |
| Pilot 300 | 300 x 5.591 = 1677 s (28 min) at p90: under 40 min. 600 x 5.591 = 3355 s (56 min): NOT under 40 min and near the 1 h cap; 600 x 2.802 = 1681 s (28 min) |
| Multi-publisher | Last 7 days: 15,786 stories, 15,663 keys, 102 keys with 2+ distinct publishers (99 with 2, 3 with 3), 207 stories in them (F3, queue.sqlite read only). A 300 pilot can hold all 102 (204 slots) |
| Verdict | KEEP 300 and the 40 min line (measured margin 1.4x at p90). CHANGE: the 600 step is not "about 45 minutes"; at p90 it is 56 min, so gate it on the pilot's own p90 (600 allowed only if pilot p90 under 3.9 s). CHANGE: the "0 multi-publisher" branch is not vacuous now: 102 keys exist, so B2 is not parked; set a floor of at least 20 multi-publisher keys in the pilot |
| Caveat | Story key is title-only (F3): same-headline stories merge, so 102 may include syndicated copies. Slow-pass timing comes from 2 windows only; the 102 window hit its cap |

## A2 replay pin (hashes equal after masking the output path)
| Item | Value |
|---|---|
| Pass line | All hashes equal after the output path is masked, twice; a missing module stops with an error |
| Baseline | NOT MEASURED here (HAIKU-path-check: sealed w107 files hold the literal '<out>/ticks.jsonl', so the baked-in path is UNSURE) |
| Verdict | KEEP, step 1 stays "check one file first". No number to replace |

## A4 compact store size
| Item | Value |
|---|---|
| Pass line | Store at most 0.50 of raw bytes on window 107, every claim has a literal-check quote, retention test and what-is-lost list printed; failure predicted first |
| Baseline | Claims in any window: 0 (claims_v1 deferred on 100 percent of articles, w102 904 of 904, w107 54 of 54; no claims*.jsonl on disk) (F1). Raw (title + body, no teaser field): w107 149,120 B (54 articles), w102 2,180,543 B (904) (F1) |
| Proxy (fact items, not claims) | Stated items 1,795 (w107), 28,668 (w102), about 33 per article. Compact record per item 80 B. All items 1.775 of raw (w107); stated items 0.966; stated triples only 0.128 (w107), 0.147 (w102), 36 B each, quote about 6.5 B = a relation word, not a sentence (F1) |
| Verdict | CHANGE. 0.50 is not derived from a measured claim count. Step 1 = run claims_v1 on w107 (54 articles, CPU), count claims and quote bytes, then set the bar. Estimate (assumption, 200 B sentence per stated triple) gives about 0.8 of raw on w102: 0.50 would fail unless claims are deduplicated. Pre-register that prediction |
| Library | SQLite 3.45.1 and FTS5 both work in venv and system python (F4; Context7 /websites/sqlite_docs). JSON vs SQLite stays open: no size measured. Per-article median compact record 4.6 KB all items, 153 to 227 B triples only (F1) |

## B1 grouping threshold
| Item | Value |
|---|---|
| Pass line | ECB+ test F1 above the train-tuned rule 0.8537, leave-topic-out dev first, one labelled test run; model only if the rule fails dev |
| Baseline | 0.8537 train-tuned thr 0.16 (L3020, L3043); frozen 0.6357; headline-only 0.7776 (F8). ECB+ test scored 4 times for developments (L3020, L3039, L3041, L3043), 2 more for fact-join (L2953, L2956): worn (F8) |
| Source field | ECB+ has NO source or publisher field (780 docs: id, split, topic, sub, ents, title, sentences; doc ids only ecb/ecbplus) (F7). MN-DS has 215 sources but no same-event labels |
| Library | scikit-learn 1.9.1 (venv). Context7 /websites/scikit-learn_stable: AgglomerativeClustering(n_clusters=None, metric='precomputed', linkage='average', distance_threshold=x); `metric` added in 1.2, `affinity=` now raises TypeError (live test, F4). Input is a distance; developments_v0 uses a similarity (merge while sim >= 0.04), so D = 1 - S and merge below threshold. developments_v0.py imports no sklearn or numpy, groups with its own `_agglo` (line 89) (F4) |
| Verdict | KEEP the 0.8537 bar and the dev-first order. CHANGE decision 2: "per-source threshold on public train" is impossible on ECB+ (0 publishers); it becomes ONE global threshold tuned on ECB+ train; per-source behaviour is a live check from A1 publisher counts. No sklearn port needed unless wanted |

## B5 pull-out test
| Item | Value |
|---|---|
| Pass line | Retention above an equal-byte lead-sentence rival by 2 SE, hard negatives, unanswerable questions, full text |
| Baseline | Slot questions by rule from ECB+ (F5): who 407 (328 one doc, 79 multi-doc), where 141 (81, 60), when 175 (114, 61); total 723 over 457 gold events, 87 in 2+ docs, clustered in 20 sub-topics. Wikipedia Current Events: 0 by rule (no who/where/when fields; page date is a leak) |
| Power | Paired SE = sqrt(d/n), d assumed 0.20 (NOT measured): 2 SE = 0.044 who, 0.075 where, 0.068 when; multi-doc 0.100 to 0.115. Optimistic because of clustering |
| Verdict | CHANGE. ECB+ docs are mention sentences (median 219 B), so it tests grouping answers, not compact size. B5 on full text needs real window text, and Current Events cannot supply slot questions. Print the measured discordant share d on a pilot before fixing the margin; margin must exceed 0.05 (all) or 0.12 (multi-doc) |

## C1 and C2 (Wikipedia Current Events day-windows)
| Item | Value |
|---|---|
| Pass lines | C1 ids survive above the 5 of 6 baseline by a detectable margin; C2 actor-linked sagas, same and cross sub-concept apart, power check first (39 candidates) |
| Baseline (F6) | 23 day files, 737 bullets, 18 consecutive days (2026-11-02 to 11-19) plus 5 isolated. No story id. "Same story on 2+ days": rule A (depth-1 heading, category) 31; rule B (first wikilink) 37; rule A2 (heading incl. parents) 39; loose any-wikilink 311 (not a story). On 3+ days: 10 to 14. Longest consecutive run 6 days |
| Verdict | CHANGE. The 39 holds only under rule A2; strict range 31 to 39. Only 10 to 14 reach 3 days and the longest run is 6, so multi-week sagas cannot show. With n = 31 to 39, C1 can only detect a large margin: SE of a proportion near 5/6 at n = 39 is sqrt(0.83 x 0.17 / 39) = 0.060, 2 SE = 0.12, so "90 percent" vs 83 percent (0.07 gap) is NOT detectable. Pre-register the rule (A2) and a margin of at least 0.12 |

## Register (R0), from F8
11 rows verified by ledger line: ECB+ test (L3020, L3039, L3041, L3043; worn), ECB+ fact-join (L2953, L2956), T28 (L737, L744, L747), MN-DS fresh (L1176, L1456), fresh2 (L1209), CheckThat T1 (L810 to L812), topic_loop_split_v1 (L2753, L2754), T214 (L3675), DEV 1,084 ids (L4277, L4288), SEAL-A 1,257 ids sha 677b6847... held (L4277, L4290), SEAL-B 1,328 ids sha 49914989... unspent (L4277). Not verified: "CheckThat 300" (ledger size is 2076; no 300 subset found); "T28 sets" beyond gold_T28.json.

## What changed from the plan
1. A4 bar 0.50 provisional: claims = 0 in every window, so no measured basis (F1). Step 1 is to produce claims on w107, then set the bar.
2. A1 600-story step: 56 min at p90 (5.591 s), not "about 45"; gate on pilot p90 (F2).
3. A1 / B2: multi-publisher is not 0: 102 keys in 7 days (F3). The vacuous branch is gone; B2 runs; pilot floor of 20 keys.
4. Decision 2: no source field in ECB+ (F7); per-source threshold becomes one global threshold plus a live per-source check.
5. B5: Current Events yields 0 slot questions; ECB+ yields 723 (F5); margin must exceed 0.05 to 0.12 and d is still unmeasured.
6. C1/C2: "39" is rule dependent, 31 to 39; run length 6; C1's 90 percent cannot be told from 5 of 6 at n = 39 (computed above).
7. Library: sklearn needs `metric=` not `affinity=`; developments_v0 uses no sklearn, so B1 needs no port (F4). FTS5 available, so SQLite is possible.
8. Register: "CheckThat 300" and "T28 sets" unverified; not found in the ledger (F8).

## MM3 and what was not run
MM3-0943 (class, hosted Jev via mm3 MCP, plan text only, gate FAIL, consensus SPLIT): A4/B5/C2 bar lacks a measured number 0.94 (true: A4 waits for claims, B5 d unmeasured); A2 has no baseline 0.98 (true); worst gap high 0.94; derived gate pass (A1 timing 0.11, B1 line id 0.22, C1 arithmetic 0.16); honest gate fail (assumed d presented 0.51, number without command in this file 0.74 because commands live in frontrun/F*.md, hidden gap 0.61); overall mostly 0.45. Reading: the fail is the same open items listed above (A2, A4 claims, B5 d), not new. Runs used: 1 of 3 (4 requests were rejected by the format checker before it ran). Not run: any scoring, the A2 hash check, claims_v1 on w107, teaser bytes, the discordant share d, a gazetteer test, Context7 beyond the 4 calls in F4, any ledger write, commit or service start.

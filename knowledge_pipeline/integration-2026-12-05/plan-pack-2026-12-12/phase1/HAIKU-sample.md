# Haiku blind check of 30 receipts (2026-12-12)

Read-only sample from STATE.md and GAPS.md. Each claim checked against its cited receipt only. No MM3 call, no ledger write, no article text printed.

| # | Src | Stage | Claim (as written) | Receipt opened | Verdict | Note (receipt says, 15 words or fewer) |
|---|---|---|---|---|---|---|
| 1 | STATE | Read | Q43 adapter and permission 69/69 | L4207 | SUPPORTED | 69 of 69 items name adapter and permission. |
| 2 | STATE | Read | Outside truth never measured | L3021 | UNSURE | Scores a Wikipedia second-source round, 64/64 traced; silent on Read truth. |
| 3 | STATE | Read | World News has no Read step | demo/mockups/viewer-redesign/world-news.html:42 | SUPPORTED | Read row shows "no step", 0 steps, "No chain step (C5)". |
| 4 | GAPS G1 | Read | 29 of 69 items read as teaser only | L2782 | WRONG | 29 is the rate-limited count in a 24h sample; teaser-only is 897 by robots. |
| 5 | STATE | Understand | DEV 0.884 right-on-answered at 0.591 answered | L4288 | WRONG | 0.591 answered gives 0.889 right; 0.884 belongs to answered 0.700. |
| 6 | STATE | Understand | Function AUC 0.791 on 300 | L2795 | SUPPORTED | CPU head on CheckThat 300 items: AUC 0.791. |
| 7 | STATE | Understand | 0 of 98 answers traced to words | L3725 | SUPPORTED | "0 of 98 answers trace" (T215). |
| 8 | STATE | Understand | w108 topic ANSWER_PROVISIONAL 47, abstain 22 | L3979 | WRONG | Receipt is a window-107 pointer check; no 47 or 22 counts. |
| 9 | GAPS G3 | Understand | Function, factuality, time, novelty built, not attached 69/69 | L2795 | UNSURE | Function and factuality heads built, hook default OFF; no 69/69 or time/novelty. |
| 10 | STATE | Extract | Few-NERD "seen names" coarse 0.7126 | L2883 | WRONG | Number matches, but 0.7126 is the full Few-NERD test set, not seen names. |
| 11 | STATE | Extract | Unseen-name typing 0.5957 vs bar 0.6126 | L3664 | SUPPORTED | Coarse exact F1 0.5957 vs bar 0.6126, MISS. |
| 12 | STATE | Extract | CaRB claims 0.565 | L3696 | SUPPORTED | In-house scorer F1 0.565 on CaRB test. |
| 13 | STATE | Extract | Places 64 mislinks to 0 on 125 names | L2852 | SUPPORTED | Mislinks 64 before, 0 after, on 125 names. |
| 14 | GAPS G9 | Extract | 382 of 4893 quoted statements misaligned (92.19%) | L3596 | SUPPORTED | 4511 of 4893 equal source (92.19%); 382 misses. |
| 15 | STATE | Connect | ECB+ join F1 0.5133 vs bar 0.49 | L2956 | SUPPORTED | GBM join F1 .5133; suggested K8 bar .49 in same entry. |
| 16 | STATE | Connect | 0 promotions ever | L2881 | UNSURE | 0 candidates in one 2026-11-21 run; "ever" not shown. |
| 17 | STATE | Connect | Window 107: slow 54/54 with keys | L3971 | SUPPORTED | Slow records present, all 7 keys on 54 of 54. |
| 18 | GAPS G14 | Connect | Replay differs by Python env without error | L4262 | UNSURE | Receipt is a T278 task card; no environment cause stated. |
| 19 | STATE | Knowledge | Developments FAIL ECB+ three times (0.636, 0.636, 0.705) | L3020 | WRONG | At tuned threshold developments score 0.8537, beating headline 0.7776. |
| 20 | STATE | Knowledge | Ladder ties decide 45 of 96 | L3036 | SUPPORTED | 45 of 96 developments tied at the top domain. |
| 21 | GAPS G18 | Knowledge | Ladder ties 45 of 96 | L3036 | SUPPORTED | Same line; 45 tied of 96. |
| 22 | STATE | Knowledge | w102 96 and 147 developments; ids kept 158 of 162 | L3036 | UNSURE | 96 and 147 present; "158 of 162" is not in the cited line. |
| 23 | STATE | World state | Wikipedia Current Events 25 of 122 = 20.5% vs chance 20.6% | L2885 | SUPPORTED | 25 of 122 = 20.5%; chance 20.6%; FAIL vs 80% bar. |
| 24 | STATE | World state | I10c grid 25 of 122, 26 resources, 0 earn a row | L3130 | UNSURE | 25 of 122 matches; "26 resources" and "0 earn a row" absent. |
| 25 | GAPS G19 | World state | 25 of 122, bar 80% | L2885 | SUPPORTED | 25 of 122; bar 80 pct; FAIL. |
| 26 | GAPS G21 | World state | Tally readings tested only on a made-up stream | L4248 | SUPPORTED | "checked on a made-up stream only (--selftest)". |
| 27 | STATE | Decision | 110 of 110 non-abstain answers carry a pointer (w107) | L3979 | SUPPORTED | 110 non-abstain, 110 with pointer, 100 percent resolve. |
| 28 | STATE | Decision | Levels 7, 8, 10 not built | foundation-map.md section 3 item 14 | SUPPORTED | Task-list search for those levels returns 0. |
| 29 | GAPS G22 | Decision | Latency p50 322, p90 822 vs 300/600 | demo/mockups/structure-live/runs-e2e-108/trace/run.json | SUPPORTED | total_p50_ms 321.55, total_p90_ms 822.15; budget 300 and 600. |
| 30 | GAPS G25 | All | Health BROKEN, console not answering | knowledge_pipeline/runs-live/health.json | SUPPORTED | verdict BROKEN; "console not answering". |

## Totals

- Supported: 19 of 30
- Wrong: 5 of 30 (rows 4, 5, 8, 10, 19)
- Unsure: 6 of 30 (rows 2, 9, 16, 18, 22, 24)

Coverage: Read 4, Understand 5, Extract 5, Connect 4, Knowledge 4, World state 4, Decision 4. GAPS rows: 9 (rows 4, 9, 14, 18, 21, 25, 26, 29, 30).

## Cells with no receipt or a receipt I did not open

- GAPS G4: receipt is "drop-register", not a file or ledger id.
- GAPS G26: receipt "engine-bitmob-breakdown B.18" has no path or line; the 20,355 queued count is unchecked.
- GAPS G11: "about 3.1 s per story" cites run.json with no line; unchecked.
- GAPS G20: cites live_trace.py "0 hits" with no line; unchecked.
- GAPS G27 cites THREE-PHASES.md:18; the file exists but line 18 was not opened (not in sample).
- STATE Decision "Last run" cites "F run.json" with no path; the window-107 vs 108 run is not named.
- STATE Understand "Built, not attached" cites live_trace.py:287; not opened.
- STATE Understand outside-truth cell contains MM3-0934 (id appears in the cell; not opened, as instructed).
- STATE Read outside truth cites L3594; not opened.
- STATE header prediction check cites L4292; not opened.
- GAPS G13 cites L2962 for "bar set after the score"; not opened.

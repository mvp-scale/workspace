# T281 independent check: "provisional" on every tally, reading, ledger, status, legend, no-link and steps text

Source: /workspace/knowledge_pipeline/simulation/index.html (not edited). Test: does this exact text contain "provisional" (case ignored)?

| # | Text (line in index.html) | Contains "provisional"? | Note |
|---|---|---|---|
| 1 | Stream tally, `renderTally` (line 136) | YES | "Provisional, a rough guide only. So far ..." Shows nothing when the count is 0 (empty string, so no text to check). |
| 2 | Resource ledger heading (line 328) | YES | "Resource ledger (draft, provisional)" |
| 3 | Resource ledger sub-line (line 328) | YES | "Provisional wording, confirmed by the owner." The word is there, but the second half is not true: the code comment at line 292 says "Draft wording, owner to confirm (R7)", and line 324 says "owner to confirm". |
| 4 | Resource ledger description, `LGHEAD` (line 323) | YES | "Provisional, a rough guide only: ..." |
| 5 | Ledger status line (line 332) | YES | "Provisional. As of article #..." |
| 6 | Legend under the chart (line 335) | YES | "Provisional. ▲ or ▼ counts articles ..." |
| 7 | No-link topics: summary (line 337) | YES | "Provisional. Topics with no resource link (N)" |
| 8 | No-link topics: body text (line 337) | NO | The table header and the "None: every level-1 IPTC topic ..." note do not contain the word. The summary above them does. |
| 9 | Steps table: summary (line 338) | YES | "Provisional. How the steps are set (constants used on this page)" |
| 10 | Steps table: rows and headers, `LGSTEPS` (lines 324, 338) | NO | Headers "Step / Size / Where it comes from" and all seven rows lack the word. The summary in row 9 carries it. |

## Is "Provisional, a rough guide only" true, given "topic is right about 56 in 100"?

Yes, as a description. A top-level topic that is right about 56% of the time is weak, and the page's own words say the values are "a rough mix of what the news is about, not readings of the resources". "Rough guide only" describes that fairly. I did not verify the 56 figure itself: the page cites "step 1 check" and I did not open that check's score file, so the number is taken from the page text only.

## Strict reading

- Rows 1 to 7 and 9 pass.
- Row 3 contains the word but says "confirmed by the owner" where the build notes say the owner has not yet confirmed the wording. That is a wording error, not a missing word.
- Row 8 (no-link body) and row 10 (steps table rows and headers) do not contain the word. Strictly, each is a separate user-visible text, so the check fails on those two.

VERDICT: FAIL

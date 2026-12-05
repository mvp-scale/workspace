# Needs you (one batch, 2026-12-05). Open questions; nothing here is decided for you.

## 1. What must the CPU reading get right, and what makes it worth using?
Brief: ../integration-2026-12-03/decision-3-brief.md. The setting that passes the current tolerance removes 0 of 17 Clef requests per story (F-0134). On the full article it passes at about 8% of questions answered (F-0138).
Also needed before the direction check (I5): its "100 fired claims" is a sample size; 6,780 non-finance claim rows exist, so how to draw 100 must be written first (L3206).
Waiting on it: I4, I5, I10a.

## 2. Where no public dataset exists, what should count as truth?
Brief: b3-truthmap/truth_map_v2.tsv and t181-judges/judges.tsv. Of the 16 priority questions, none has exact public truth. Weak stand-ins: one reading says 6, a second accepts 3 (N-0056). 4 of 7 trained models have an on-disk judge with a stated licence; none is judged in full (L3205).
Waiting on it: method steps 3, 4, 5, 11.

## 3. May later method steps run before step 3 is closed?
The method says 12 steps in order, and step 3 as written needs human raters, which you have ruled out. Steps 6 to 11 could in part be run on a CPU as agreement with Clef only, never as accuracy. What order do you want?

## 4. What may this session do without asking?
- Finish five tasks held by the earlier session (T183, T184, T185, T194, T200): packets in packets/, recorded as they are, failures staying failed.
- Apply the ledger-tool patch and restart its viewer (T188).
- GPU: your 11-20 grant allows 5090 jobs up to 1 hour (L2752); later notes list GPU as needing a yes. Which holds?
- Is my reading of your words as D58 and D59 right, and does it reach scoring page options offline (T180)?
- What daily token limit do you want? Today's helpers used about 970,000.

## 5. The ledger and your words
Upgrade the research ledger or start a new one; your north-star sentence and layer names; keep or end the MAVEN-FACT scoring-only exception (T182).

## 6. The Knowledge page
What should you see first, where is the flow off, and what is a sub-concept (T179)?

Also open, with no work waiting on them today: T173, T176, T177, T180. Defaults kept: defaults.md.
END OF ASKS

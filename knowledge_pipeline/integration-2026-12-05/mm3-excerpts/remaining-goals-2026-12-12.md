# Remaining elements: goal, stage, value, pass line (draft 2026-12-12)

North star (page): read a stream of short content in real time on CPU through seven stages (Read, Understand, Extract, Connect, Knowledge, World state, Decision); keep what it states as claims with their evidence; every answer shows its sources and whether it is proved, provisional or left open; every part ships with a measured result against outside truth, or the words never measured.

## T152 (P3) Topic answers cite their evidence. Stage: Understand, feeds Decision.
- Goal: every topic the pipeline puts on a news story points to the words that back it, and when it has no backing it says "don't know".
- Value to the north star: answers that show their evidence or abstain.
- Pass line (owner reset 2026-12-12, D74): at least 0.80 right on the answered stories, at least about 0.70 of stories answered, either of two guesses counts, tested once on human-labelled MN-DS stories never used in a scored run.

## T153 (P4) Inputs must earn their place. Stage: Understand and Extract (every tool the reader uses).
- Goal: each tool or data source the pipeline reads must make answers better, or it is cut.
- Value: a smaller, faster CPU pipeline with no unproven parts.
- Pass line: each added input adds at least 0.03 right at the same share answered on MN-DS (scoring only), or is cut.
- Depends on: T152.

## T154 (P5) Across articles. Stage: Connect, then Knowledge.
- Goal: stories about the same event are joined, so a claim can show how many independent outlets report it.
- Value: claims backed by more than one source.
- Pass line: the stored record reproduces the earlier joins without re-reading the text, and the split-half stability beats a shuffled control.
- Depends on: T153.

## T155 (P6) Grow the ontology. Stage: Knowledge.
- Goal: when news keeps showing a topic our list lacks, and the candidate passes the playbook 00 section 9 tests, it becomes a new versioned entry.
- Value: new kinds of news are not forced into a wrong label.
- Pass line: candidates that pass the section 9 gates become versioned entries at 10,000 articles.
- Depends on: T154.

## T176 Resource tally rules. Stage: World state.
- Goal: the tally of the world's resources on the page uses rules the owner has approved.
- Value: the page does not present a guess as a rule.
- Pass line: the two readings are approved and labelled provisional (done, D75); the page wording line is confirmed by the owner.

## T181 Outside judges. Stage: Prove (every trained part).
- Goal: each trained part is graded against a public dataset, not against itself, with no human raters.
- Value: honest accuracy for each part.
- Pass line: each part has an outside-truth score from a public source; scores from partial judges stay labelled proxy.

## T179 Old page questions. Stage: none (page housekeeping).
- Goal: close three old page questions: no page change, IPTC level 2 as a provisional list, round C2 paused (done). Three of the six original questions were never written down.
- Value: none to the pipeline itself.
- Recommendation: drop it after the owner's yes, keeping the history.

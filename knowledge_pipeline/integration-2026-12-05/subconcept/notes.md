# SUBC: IPTC level 2 as provisional sub-concept, windows 101 and 102 (T179, L3236). Coverage only, not accuracy. No page change.
Command: `cd knowledge_pipeline/integration-2026-12-05/subconcept && PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= WORLD_GPU=0 timeout 900 /workspace/kev/.venv/bin/python coverage.py` (output coverage.json).
Child = article journal.ids.topic.l2. Abstention = topic_landing decision ABSTAIN. Developments = developments_v0 qualified ones; listed domain = ladder_v0.

| share with an answered level-2 child | 101 | 102 | pooled |
|---|---|---|---|
| articles (any l2 code before the gate: 464/464, 899/904) | 267/464 | 497/904 | 764/1368 (55.9%) |
| developments: at least 1 member, any domain | 83/96 | 125/147 | 208/243 (85.6%) |
| developments: at least 1 member under the listed domain | 69/96 | 103/147 | 172/243 (70.8%) |
| developments: 2+ members share one l2 under the domain | 26/96 | 37/147 | 63/243 (25.9%) |
| developments: strict majority of members share one l2 under the domain | 13/96 | 12/147 | 25/243 (10.3%) |

Prediction L3245 (fewer than 60% of developments): does not hold on the plain reading "at least one answered child" (85.6%, or 70.8% under the listed domain); it would hold only on the 2-member or majority readings, which the prediction text does not ask for.
Limits:
- The only gate is level 1. Level 2 has no abstention, line or measured accuracy of its own on these windows; "answered" means level 1 answered and the best card under it names a level-2 code.
- Of developments with a child under the domain, the top l2 is tied in 9/69 and 21/103.
- Thin groups (43 and 112) are separate in coverage.json; their majority share is inflated by single articles.
- developments_v0 is the current code rebuilt in memory, merge settings as in the file (in-sample on other windows).

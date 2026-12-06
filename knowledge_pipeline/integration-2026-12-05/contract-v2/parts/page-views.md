# Page views of the Knowledge area (G3, 2026-12-06, [S2])
Labels listed by script from demo/mockups/knowledge-raw/index.html. Producer files are those whose source holds the literal; capability ids are the session's reading, not a ceremony verdict.

### Stage: Extract

| label | page line | reads | producer file | capability |
|---|---|---|---|---|
| Entities | index.html:318 | items with spans and an entity kind | projects/world-state/fewnerd_typing.py | entity-resolution |
| Claims | index.html:318 | claims_funnel.shown | projects/world-state/raw_core.py | assertion-extraction |
| Who said what | index.html:318 | scan spots attribution and quote | projects/world-state/scan_gate.py | assertion-extraction |
| Negation & certainty | index.html:318 | scan spots negation and modal | projects/world-state/scan_gate.py | assertion-extraction |
| Numbers & time | index.html:318 | scan spots date, money, percent, quantity and items.span_rules | projects/world-state/scan_gate.py | structural-scan |
| Change signals | index.html:318 | scan spots change (scan_gate.py) and items.bundles (carried by live_trace.py) | projects/world-state/scan_gate.py | structural-scan |
| Events | index.html:318 | scan spots event | projects/world-state/scan_gate.py | structural-scan |

### Stage: Connect

| label | page line | reads | producer file | capability |
|---|---|---|---|---|
| Relations | index.html:443 | entities in rows, edges by source | projects/world-state/g4_align.py | evidence-alignment |
| Table | index.html:443 | one row per assertion | projects/world-state/slow_consolidate.py | assertion-extraction |
| section:contradictions | index.html:735 | contradiction pairs | projects/world-state/slow_consolidate.py | evidence-alignment |
| section:entities | index.html:748 | entity ids across articles | projects/world-state/g4_align.py | entity-resolution |

### Stage: Knowledge

| label | page line | reads | producer file | capability |
|---|---|---|---|---|
| Graph | index.html:443 | domain, topic, concept with assertions as edges | projects/world-state/concepts_v0.py | concept-ladder |
| certainty word | index.html:725 | certainty_word and certainty_basis on a development | projects/world-state/developments_v0.py | developments |
| section:since | index.html:731 | since: cut_seq, articles after and before the cut (developments_v0.py:279) | projects/world-state/developments_v0.py | reader-state |
| section:know | index.html:739 | assertions of the development, read from the consolidated store (not produced by the development builder) | projects/world-state/slow_consolidate.py | developments |
| section:follow | index.html:741 | follow: steps, stated_causes, connectives (developments_v0.py:296) | projects/world-state/developments_v0.py | developments |
| section:expect | index.html:745 | forward statements with the speaker when named | projects/world-state/developments_v0.py | developments |

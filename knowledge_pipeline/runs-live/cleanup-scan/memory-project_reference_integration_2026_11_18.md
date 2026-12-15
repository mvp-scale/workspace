---
name: project-reference-integration-2026-11-18
description: State of the IPTC/WordNet/Wikidata/CAMEO/SKOS integration work and the Pipeline simulation page extension (2026-11-18); plan R0-R6 lives on the plan page
metadata:
  type: project
---

The owner wants foundational resources (IPTC Media Topics, WordNet, Wikidata, CAMEO, SKOS; their discussion note is in the `_remove` folder, wip.md) integrated into the pipeline simulation as an add-only reference lookup, not a re-architecture. Lean pack only: whole thing under about 40 MB uncompressed (WordNet is 36 MB, not 18), no Wikidata dump (D50), no FrameNet (855 MB, licence unconfirmed).

State on 2026-11-18 (ledger T158, notes L2634 to L2704, decisions D50 to D54):
- Pipeline simulation page (`knowledge_pipeline/simulation/index.html`, console route /docs/notes/sim) was extended, page-only: a Stream mode (replay or live trace feed, read-only), a tally, and experiments 8 (IPTC+WordNet tree, stream mode only), 9 (name cleaning), 10 (four Domains with no Area). The owner said this page is the cleaner base and "should have been started with".
- The bench (:18770) was restarted with the owner's yes (old PID was older than server.py). Rule: restart a service only if nothing else is running, and say what you checked.
- Field tests: IPTC fits our Domains in 13 of 17 (sport, weather, lifestyle, human interest have no Area, 22 percent of MN-DS items); label router + Wikidata aliases lifted MN-DS strict Domain accuracy 47.0 to 53.9 percent (wrong re-routing 1.5 to 4.3); name junk rules cut junk 23 to 16 percent in a 60 read; WordNet verb classes group only.
- Wikidata slice for the 1,269 IPTC ids is on disk (0.85 MB fetched, 162 KB stored, data/ontology_src/wikidata/iptc_wd_slice.json). Wikimedia rate-limits (429 with Retry-After): fetch serially, 6 s gaps.
- Plan R0 to R6 is on the plan page (/mockups/target-state/index.html#ref). Waiting on the owner: yes for 150 name lookups (R3), yes for one 20 KB CAMEO file (R4), OK to restart the bench when idle so the pack runs inside it (section 8 works for any article).
- The structure-live pages and trace folders are parked work (delete when asked); the live runner finished its hour (154 articles).

**Why:** the owner's goal is accurate knowledge extraction from real news streams, built from trusted foundations.
**How to apply:** continue from the plan page; extend the simulation page, do not build new pages; score each added input against the +0.03 precision rule on the MN-DS topic layer (scoring only, never training). See [[feedback-words-first-extend-existing]] and [[project-knowledge-pipeline]].

---
name: feedback-pulse-is-targeted-classifiers
description: Pulse goal is lightweight CPU classifiers for targeted fields, each read near the sentence; not a Clef-replacement for the whole engine. Do not stall on one field.
metadata:
  type: feedback
---

The owner's ask for Pulse (2026-11-05): lightweight CPU classifiers that extract meaningful information for targeted Pulse fields (story type, topic, condition, direction, size). Each must be atomic, within the sentence, at most one degree from the source. Subjective classifiers have failed before.

**Why:** I ran engine-level replay tests (L921-L929) that measured "can a CPU reader stand in for Clef in the World engine" and reported Pulse as far from done. The owner said that was not the ask, that it sounded like quitting, and that story type, topic and four condition kinds already pass.

**How to apply:** Judge each Pulse field on its own against an atomic definition. When a field (condition union, size labels) is too subjective, redefine it closer to the text (concrete event wording; size as the stated quantity) and move on to the next field in parallel; do not stall on one. Keep the engine-replacement result as a separate phase, not the verdict on Pulse. See [[project-macro-pulse-2026-11-05]] and [[feedback-stay-on-goal]].

**Gates (2026-11-05):** G0 normalise = the source-agnostic record contract (source, title, description, 250-char snapshot, body, plus playbook provenance), not cleaning stats. Playbook 00 G2 = subject/predicate/object role extraction, not topic clustering; check the playbook before labelling a gate. No line-length caps or arbitrary wrapping in any page. See normalize.py and demo/mockups/gates.

**Pulse structure (2026-11-05, owner, from playbook 00 section 4 heads table):** the playbook "Conditions" head is a CHANGE TYPE (rising, falling, delayed, disrupted, expanded) with direction, not a topical kind. I fused WHAT (domain/area, e.g. civil_unrest) with HOW (change) into one 16 to 39 label list, which is why labellers disagreed and condition failed. Pulse = content function (story type) + domain (topic) + change type with direction + size + traits; Area, Capability, Novelty come later. The G1/G2 outputs (change words, fragment predicates and polarity, stated quantities, factuality) are the evidence for these and, per playbook section 13, the weak labelling functions that feed training. Order: extract (gates plus heads), learn (agreement becomes training data), educate (Area, Understanding). Lead with this structure, not with the F1 of a label list.

**Stated facts (2026-11-05, owner):** amounts, dates, names, size and SPO triples are atomic and stated in the text; judge them with a deterministic validator against the text itself (literal span, value reads back, binding to the right noun or verb, abstain when ambiguous), plus coverage against an independent count. Do NOT ask for outside gold for them; "stated" is not "true". Outside anchors (CheckThat, MAVEN-FACT, MN-DS) are for interpretive fields only (fact vs opinion, happened, topic). Traits that are a stated amount next to a class word are atomic (this is why deaths or injuries went GO).

**Holding focus (2026-11-05, owner):** use the ledger, Lean and MM3 to keep the goal, not just to log. T42 in the ledger is the Pulse v1 goal (`node cp.mjs brief T42`); lean/PulseDone.lean is the definition of done and lists each field's blockers (status records need a ledger line); run an MM3 verdict before any done claim. Before choosing work, read the blockers and pick the one that clears a blocker; do not redesign the page or add scores that are not a blocker. Owner asked: "are you incapable of using any one of these?" The answer is no, I had not used them for focus.

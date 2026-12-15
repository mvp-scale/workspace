---
name: project-layers-concept
description: owner's 2026-11-01 explanation of Pulse, Area and Understanding as one drill-down; Understanding is downstream and never blocks
metadata:
  type: project
---

Owner's concept (2026-11-01): Pulse = macro level. Area = drill into the Pulse, e.g. into one capability (capabilities are anchors, PRD C1). Understanding = the deepest layer and the driving force: one consolidated explanation per capability or concept regardless of who said it (not OpenAI's version vs Anthropic's), how it works and best practice, merged from many sources and traced back to them. It stops us maintaining piles of raw markdown (kept, but not the focus), shows where new information aligns, contradicts or leaves gaps, and must be quick to navigate when thousands of items arrive per hour.

Mixture of experts: one model (BitMob Expert 1) does all Pulse fields; Area is a second expert (span-finding and linking to anchors, a new head type); Understanding is built from the graph, not its own extractor. Downstream: it shapes the Engine tab wording but must not block current work.

**Why:** the owner wants the tab and plans to tell this story, and corrected me for treating the three views as three models.
**How to apply:** group the Engine tab by Pulse, Area, Understanding as one drill-down; keep capabilities under Area; mark Understanding downstream. See [[project-knowledge-pipeline-goal]].

**Flow (owner, 2026-11-01):** one read per article gives (1) fixed Pulse fields and (2) free-form Obsidian-style tags that name capabilities, concepts and entities; tags are join keys and form a structure (capabilities at layers); Understanding consolidates per capability, challenges assumptions, shows facts and strongest evidence, traces sources, and avoids loosely linking raw articles. Model selection must be judged against this whole flow (similarity/clustering, token outputs for tagging, long input, claim comparison, one shared encoder), not only classification speed. See [[project-layers-concept]] for the layer concept.

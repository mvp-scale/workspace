---
name: captain-pattern
description: "User's captain pattern - Sonnet captain loads context once, forks/Haiku crew launch jobs, Opus main session decides"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 56bd04e1-c166-41e7-b6b1-a8834c019bd6
  modified: 2026-10-20T22:09:29.277Z
---

For long iterative work the user wants the captain pattern (2026-10-20): a Sonnet captain front-loads all context, launches crew (Sonnet forks for context-needing tasks, fresh Haiku with self-contained commands for launches), and the main Opus session stays the decision maker that routes corrections back via SendMessage. Spec: `.claude/skills/captain/SKILL.md`, agent `.claude/agents/captain.md`.

**Why:** saves re-reading the starter context per task and keeps Opus tokens for decisions (weekly allowance, see [[model-shortcode]]).
**How to apply:** use it for ontology-trainer iterations and any multi-path round (e.g. knowledge pipeline 00.1 rounds); shortcode every launch; check crew/captain claims against the ledger. Related: [[drift-protection]], [[no-ceremony]].

**Bridge duty (2026-10-21):** the bridge owns knowing what is actually running. Before reporting state, check it directly (`kaggle kernels status`, PIDs, file counts), never the captain's plan text. A captain must tell the bridge before moving work between resources, and must update loop.json and the Trainer page in the same step. The user, after the page said "Kaggle: nothing running" next to a plan of "500 on Kaggle": "you either aren't aware of what's running on Kaggle, aren't managing Kaggle ... you lowered the confidence down to the lowest standard."

**Restated by the owner (2026-11-24):** the captain is a reconnaissance role: it loads the starting context ONCE, then FORKS that context into workers so no worker re-reads the starting state; workers do the work and send updates back to the captain; independent paths run in parallel. Worth it only when the work splits into at least 3-4 distinct paths; **success = the captain is used across at least 3 sub-workers.** With fewer paths, do it inline or with one cheap worker. Context: owner asked after I (Opus main session) built round E myself with no captain and no cheap workers, which broke [[cheapest-tier]].

---
name: local-gpu-needs-permission
description: "The local RTX 5090 (including local Clef for labelling) needs the user's explicit permission per job; default is Kaggle"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 56bd04e1-c166-41e7-b6b1-a8834c019bd6
  modified: 2026-10-21T22:33:53.618Z
---

Don't put our jobs on the local RTX 5090 (that includes bulk labelling through local Clef :8018) without asking the user first. Kaggle (2× T4 per session) is the default. This supersedes the older "local Clef is approved" line in CLAUDE.md for our batch jobs. The user's own services and demo (Clef serving the live engine, voice) are untouched.

**Why:** 2026-10-21 the user: "you need to ask permission to use the fifty ninety. Don't just use it, ask permission. And the permission right now is no, use Kaggle. You have two GPUs at Kaggle." I had run Clef test-set labelling locally at 100% GPU, and held the test set off Kaggle on my own caution. The user then approved the frozen test set going to a separate private Kaggle dataset.
**How to apply:** every plan with GPU work names Kaggle. Use both T4s per session. Ask before any local GPU use, saying what, how long and why. Related: [[kaggle-first]], [[no-legacy-models-no-gpu]], [[one-hour-cap]].

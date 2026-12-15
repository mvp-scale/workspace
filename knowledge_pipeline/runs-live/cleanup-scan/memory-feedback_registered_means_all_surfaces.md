---
name: registered-means-all-surfaces
description: "'Registered' a model = the add-model skill end to end: model card, registry, service, leaderboard, baseline compare, Scenario lab incl. world knowledge (MMLU), Image lab, speed/memory"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 56bd04e1-c166-41e7-b6b1-a8834c019bd6
  modified: 2026-10-22T13:42:50.010Z
---

When adding any model, run the `add-model` skill from step 0, and only call it "registered" when every surface in the skill's "Done means" table shows it on the live console. Otherwise say "registry entry only (N of 10 surfaces)" and list what's missing.

**Why:** 2026-10-22 I added Clef Flash Fast (CLF9F4) to models.json/backends.py and called it registered. The user: "registered means fully integrated into the model card, the leaderboard, the baseline compare, the scenario lab, as well as the world model ... including the image lab ... you keep not having some type of onboarding or registering process where we repeat this problem every time." The skill existed; I skipped it.
**How to apply:** any new model or variant → invoke add-model first; end with the surfaces table. Related: [[no-hardcoded-models]], [[clef-go-to-market]].

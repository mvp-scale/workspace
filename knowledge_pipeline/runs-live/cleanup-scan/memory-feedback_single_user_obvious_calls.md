---
name: single-user-obvious-calls
description: "Single-user workstation; pausing the live feed or demo console to free the GPU for our own job is an obvious call; make it, say so, don't ask"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 56bd04e1-c166-41e7-b6b1-a8834c019bd6
  modified: 2026-10-21T21:33:10.091Z
---

This is a single-user machine. When our own work needs the GPU and the World engine's live feed or the demo console (:8100) is competing for it, stop them, say so, and note how to turn them back on. Don't put it to the user as a choice.

**Why:** 2026-10-21 the user, after being asked whether to pause the live feed for Clef labelling: "we can stop the demo server and the live feed. That was an obvious call. Single user here ... let's ask and be intelligent."
**How to apply:** this is an exception to "never stop services without asking" for the demo console and the live feed only. Still never stop Clef or the GPU models without a yes. Related: [[self-answerable]], [[no-ceremony]], [[no-legacy-models-no-gpu]].

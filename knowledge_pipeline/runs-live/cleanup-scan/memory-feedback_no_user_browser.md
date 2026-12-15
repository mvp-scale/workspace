---
name: no-user-browser
description: "Agents must not drive the user's own Chrome (claude-in-chrome) to verify pages; use curl / headless only, unless the user asks"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 56bd04e1-c166-41e7-b6b1-a8834c019bd6
  modified: 2026-10-21T23:08:15.057Z
---

Never let a subagent or this session drive the user's real Chrome to check a page. Verify with curl, `node --check` and a headless browser. If a visual check needs the user's browser, ask first.

**Why:** 2026-10-21 a Trainer-page builder took over the user's active browser mid-session: "you took over my active browser. Are you done yet?" An earlier builder had also "loaded the page in Chrome".
**How to apply:** every builder brief that touches pages says "no claude-in-chrome; headless or curl only". Related: [[captain-pattern]].

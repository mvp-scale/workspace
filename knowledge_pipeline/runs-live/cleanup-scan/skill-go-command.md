---
description: Start a fresh session from the handoff file GO.md
---
1. Read `/workspace/CLAUDE.md` (goal, no legacy frame) and `/workspace/GO.md` (the only handoff). Do not read or act on `knowledge_pipeline/GO-history-*.md`, older handoffs or older memory notes that point at the World Engine or Clef.
2. Run `python3 /workspace/knowledge_pipeline/kit/live/session_start.py`. Use it for ledger position, contract state, unscored predictions and running jobs. Its older tasks, page lines and hosted-spend line are information, not work or asks.
3. Reply in at most 5 plain lines: the open thread and what you are doing now. List an owner ask only if GO.md lists it.
4. Without waiting for confirmation, take the first startable item from GO.md "Next", and arm the self-paced loop with ScheduleWakeup (prompt `/loop keep the knowledge pipeline loop going: follow /workspace/GO.md and its queue`). Stop and wait only if GO.md starts with HOLD, or the next step is on the owner-only list in CLAUDE.md.

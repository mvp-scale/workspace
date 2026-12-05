---
description: Start a fresh session from the handoff file GO.md
---
1. Run `python3 /workspace/knowledge_pipeline/kit/live/session_start.py` and keep its output.
2. Read `/workspace/GO.md` (the only handoff) and follow it. Do not read or act on `knowledge_pipeline/GO-history-*.md` or other older handoffs.
3. Reply in at most 5 plain lines: the open thread and what you are doing now. Then print the NEEDS YOU lines verbatim (one line each; say if empty), and any CONTRACT or UNSCORED line that is not clean. Never claim something is done or waiting on the owner without opening the raw ledger line.
4. Without waiting for confirmation, take the first startable item under "Next" in GO.md, and arm the self-paced loop with ScheduleWakeup (prompt `/loop keep the knowledge pipeline loop going: follow /workspace/GO.md and its queue`). Stop and wait only if GO.md starts with HOLD, or the next step needs the owner's yes (GO.md "Owner only").

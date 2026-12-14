---
description: Start a fresh session from the handoff file GO.md
---
1. Read `/workspace/CLAUDE.md` (goal and focus: knowledge pipeline contract v2.0, seven stages Read to Decision, no legacy frame) and only the top block of `/workspace/GO.md` (the only handoff; everything below it, the GO-history files and older World Engine or Clef notes are history).
2. Run `python3 /workspace/knowledge_pipeline/kit/live/session_start.py` for ledger position, unscored predictions and running jobs only. Its "next startable" line, older tasks, page lines, spend and the v1 contract line are information, not work.
3. Strategy: move contract v2.0 by closing gaps stage by stage with scored evidence. Releasing the contract, committing and pushing are owner-only.
4. Pick work from GO.md "Next" only: the improvement loop first (`next_gap.py`, one gap per stage, smallest first; read the gap's status row in GAPS.md before filing a card), then the Knowledge-hierarchy cards in the order GO.md gives. Announce any card that changes a page before starting it. T338 waits for the owner.
5. Each card: `card-intake` first, then a ledger prediction and a pass line that can fail, run on CPU (under 1 hour), score, verdict from a different agent; bars never move after results. Use Haiku agents plus MM3 for mechanical checks.
6. Reply in at most 5 plain lines: the open thread, what you start now, and owner asks as GO.md lists them, batched once.
7. Loop: arm ScheduleWakeup (prompt `/loop keep the knowledge pipeline loop going: follow the top block of /workspace/GO.md`) only while a startable card or a running job remains; wait on a job with a cheap shell check. When only owner-gated items remain, stop and say what waits. After about 10 ticks or half-full context, write a handoff line to GO.md and stop. Stop at once if GO.md starts with HOLD or the next step is on the CLAUDE.md owner-only list.

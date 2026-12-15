---
name: keep-runner-fed
description: the owner returns, looks at Story/Live, sees nothing running and is frustrated; the durable engine is the queued-card runner, not the session wake-up
metadata:
  type: feedback
---

The owner (2026-11-12) came back to "No jobs running right now" several times and was frustrated that the loop kept stopping. What actually keeps work running without the Claude window: poll_live.py -> tick.py -> backlog.py runs cards queued in knowledge_pipeline/kit/live/round_cards/queue (model-free, writes prediction and score notes). ScheduleWakeup only fires while the window is open.

**Why:** in this session I ran every card by hand, wrote records to the wrong ledger (the `ledger` CLI is the method ledger; the pipeline ledger is `node cp.mjs` in knowledge_pipeline/.ledger), and gave no heartbeat, so the pages showed nothing running; I also kept asking four owner questions in every reply.

**How to apply:** each wake-up queue free-CPU cards (loop_gate.py "free to run", run_round.py --dry-run valid), record in the pipeline ledger, run monitor_pages.py, re-arm <= 25 min. Ask the owner once, with what each option turns off, then proceed. The sandbox denies tmux send-keys into my own session, so a typing watchdog needs the owner to grant a permission rule. See [[feedback_page_is_truth]] and [[feedback_keep_loop_armed]].

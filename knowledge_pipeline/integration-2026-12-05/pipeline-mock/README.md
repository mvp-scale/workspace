# Pipeline tab mock-up (T202, 2026-12-07)
One page for the run-time side of the Knowledge pipeline, plus one compact script. NOT wired into the viewer. Counts only: no article text is read or written.
- `opkp.py report` rebuilds `data.json` from the served ledger data (localhost:18766) and every past window (read-only, 0.3 s).
- `opkp.py run --minutes 45` is a dry run. `--go` launches one bounded live window (capped at 50 min, heartbeat first), verifies the chain, rebuilds. Not yet run with `--go`.
- `index.html` renders it; view it from the console as demo/mockups/pipeline-mock (a copy) at http://localhost:8100/mockups/pipeline-mock/index.html
- Checked by MM3-0001 and MM3-0002 (this folder's own MM3 project under /workspace/_remove) and a blind Haiku claim check; ledger notes L3565 to L3572.
- Owner decision pending: build it into the viewer as the Pipeline tab (viewer.html and a data route in cp.mjs).

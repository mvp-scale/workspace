#!/usr/bin/env bash
# Show only real owner asks under "Needs you" on the ledger viewer (:18766). Tested on a copy 2026-12-05.
# Does: backup, patch cp.mjs and viewer.html, two ledger lines (D63, D64: keep two rules as warnings), restart ONLY the ledger viewer.
set -euo pipefail
D=/workspace/knowledge_pipeline/integration-2026-12-05/viewer-fix
cd /workspace/knowledge_pipeline/.ledger
cp -n cp.mjs "$D/cp.mjs.orig"; cp -n viewer.html "$D/viewer.html.orig"
python3 "$D/fix.py" cp.mjs
python3 "$D/fixv.py" viewer.html
for r in "D63 no-steps" "D64 no-acceptance"; do set -- $r
  node cp.mjs decision "$1" "[S2] Keep rule $2 as a warning, not enforced: the 3 of 3 consensus of L3237, standing under the owner's D61. Agent reading, not the owner's words." --who S2 --rule "$2" --mode warn --evidence file:knowledge_pipeline/integration-2026-12-05/review-sheet.md
done
node cp.mjs check | tail -1
pid=$(pgrep -f 'cp\.mjs serve --port 18766' | head -1)
[ -n "$pid" ] && kill "$pid" && echo "stopped viewer $pid"
cd /workspace && ./service.sh start ledger-viewer
echo "Undo: copy $D/cp.mjs.orig and viewer.html.orig back, restart the viewer."

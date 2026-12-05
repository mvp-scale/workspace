# Close packet T188 (I3a, ledger kit patch). Prepared by lane INT [S?].

State: blocked (L3184), held S2; 0 of 4 steps closed. Patch NOT applied: plan/kit-patch/i3a.patch.

| Criterion (as filed, L3073) | Verdict now (on copies) | Lines |
|---|---|---|
| 1. 1 of 1 unknown component warns; 15 of 15 listed pass | MET with v2.0 draft released on a copy; 11 stage and consumer ids also warn; inactive on live v1.0 | L3180, L3183 |
| 2. who rule: every one of 3,066 lines passes, 0 of 3,066 refused | NOT MET as worded: 524 of 3,066 carry other who values; 0 refused only because the rule warns | L3180, L3184 |
| 3. /data errors when any of 4 side files is missing | MET 4 of 4; also 500 on malformed phases.json | L3180, L3183 |
| 4. npm test passes in .ledger | MET on a copy, 6 of 6 (new test file); LedgerKit zip tests drop 21/24 to 15/24 on fixture who values | L3180, L3183 |

Checked today, read only: git apply --check exit 0; cp.mjs, engine.mjs and patch sha256 equal the values in plan/kit-patch/README.md.
Side effects after apply: live scripts writing who = ledger_sync, gates_auto, p6_pilot, agent will warn; a project without side files gets 500 from /data.

Owner must say: "apply the I3a patch to the ledger tool and restart its viewer" (L3184). Criterion 2 stays unmet whatever the answer; the verdict says fail on it.

Command on a yes (from /workspace; no writer running):

    git apply knowledge_pipeline/integration-2026-12-03/plan/kit-patch/i3a.patch && (cd knowledge_pipeline/.ledger && npm test && node cp.mjs check)

then restart the :18766 viewer (./service.sh start ledger-viewer; verify the old PID first). Undo: git apply -R with the same patch.
Close (from .ledger; L = main session label): node cp.mjs start T188 --who L; step T188 1..4; done --evidence file:knowledge_pipeline/integration-2026-12-03/plan/kit-patch/README.md. Not rehearsed.

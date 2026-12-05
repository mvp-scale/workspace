# I3a kit patch (not applied)

`i3a.patch` changes `.ledger/cp.mjs` and `.ledger/engine.mjs` and adds `.ledger/test/engine.test.mjs`. Built and tested on scratch copies only. Applying it needs the owner's yes (I3a hold_status).

Apply from `/workspace`: `git apply knowledge_pipeline/integration-2026-12-03/plan/kit-patch/i3a.patch`. Restart the :18766 viewer afterwards.

Base files (sha256): cp.mjs `6573969856f5b8dfa10d766c21fc5828eba578e23bccb6c09395ed4fe1943737`, engine.mjs `7a73bfb2162012995e2f79caf493fc6a3f7ca0a11547302c1fccddf508e09151`. Patch sha256 `91b1981352980b4553d994cd47e4d74331fb4b8584e43139d2d758d36cd66630`.

## What changes
- `who-format` (warn): `^(?:[HSOF][1-5?]|owner)$`. Only exemption: the tool's own warning lines (kind `warning`, who `cp`); without it, enforcing the rule would refuse every append that raises a warning. The draft's legacy who list is NOT implemented.
- `unknown-component` (warn): task `component` checked against `components.yaml` `stages[].components[].id` of the newest released contract; `cp.mjs add --component`. Inactive while the released contract is v1.0 (no `components.yaml`).
- Viewer: `/data` answers 500 naming any missing side file; `/history` likewise. `/data` and `/training` build the body before sending the status (see "Found").

## Printed results

Criterion 1 (copy with the v2.0 draft released as v2.0, scratch only):

    contract v2.0: component ids 15, pass 15/15
    other ids in the file (stage and consumer ids) that warn: 11/11
    unknown value: warned 1/1 -> unknown-component

Criterion 2 (ledger snapshot of 3,172 lines):

    first 3066: who matches 2542; does not match 524; tool warning lines (exempt) 69; would warn if new 455
    claude 134, agent 261, cp 69, ledger_sync 20, S3b 13, corey 7, mm3-local 5, mm3-clef 4, p6_pilot 3, gates_auto 2, V2 2, V3 2, V4 2
    all 3172: same 524 non-matching; S? lines 1116 in first 3066, 1203 in all
    replay under patched engine: 3172 lines, 187 tasks, 69 warning lines, 0 refused
    enforced, new note who=agent: refused; who=ledger_sync: refused; who=S2: accepted; warning who=cp: accepted

Criterion 3 (real server on the copy, port 18793):

    all present 200
    missing runs-live 500 / runs-history.jsonl 500 / phases.json 500 / training.json 500, each "Error: missing side file: <path>"
    restored 200; /training without its file 404, server stays up; broken ledger /data 500, then 200
    unpatched (port 18794): missing runs-live, history, phases, training.json -> 200 on all four

Criterion 4:

    unpatched .ledger: npm test -> tests 0 (there is no test/ folder)
    fresh copy + git apply: tests 6, pass 6, fail 0; fresh copy + patch -p1: tests 6, pass 6, fail 0

Extra regression run, tests from `LedgerKit-v1.0.zip` (engine + kit, 24 tests; not part of the patch):

    unpatched: pass 21, fail 3 (viewer.html tests 20, 22, 23)
    patched:   pass 15, fail 9 (the same 3, plus 6 whose fixtures write who "op" / "a")
    patched with the who regex opened to any value: pass 21, fail 3

## Found
- Unpatched `cp.mjs serve`: a ledger that does not replay, or `/training` with its file missing, kills the server (`ERR_HTTP_HEADERS_SENT`; status 200 was sent before the body was built).
- `/data` never read `training.json`; the patch adds an existence check.
- Live scripts write who values that will warn: `projects/world-state/ledger_sync.py`, `gates_auto.py`, `p6_pilot.py`; `cp.mjs` verbs without `--who` write `agent`.
- A project with no side files beside it (a fresh or example project) now gets 500 from `/data`.
- `viewer.html` prefixes any `/data` error with "The ledger does not replay:" (not changed).

# T305 cause sheet: why the world news page health says "console not answering"
Read only. Nothing was restarted or changed.

Evidence (commands run about 02:18 UTC on 2026-12-14, which is 21:18 local on 2026-12-13):
- `curl http://localhost:8100/` returned no answer (http 000). `ss -ltnp` shows no process on :8100.
- `./service.sh status`: demo :8100 is "down", with no pid. The classifier :8020 (pid 2405) and the news queue :8140 (pid 2811) show uptime 1 day 22:32, so they were started about 2026-12-12 03:45 UTC (worked out from uptime, not read from a log).
- `logs/demo.log`: the last line is the start banner "===== demo start 2026-12-11 14:06:17 =====". There is no stop line and no crash trace after it (the BrokenPipeError a few lines above the banner is from an older client disconnect). No line shows how or when it stopped, so a crash and a clean stop cannot be told apart.

Cause: the console was last started on 2026-12-11 14:06 and has not been started since; it is down now. Why it stopped is unknown (no crash line, no stop line). It was probably not started again when the other services came up about 2026-12-12 03:45 UTC, but that is an inference. The news page file (`demo/mockups/knowledge-news/data.json`, its own built field says 2026-12-07 19:59 UTC) is also stale, so even a running console would show 7-day-old numbers.

Fix proposal (for the owner's yes):
- Change (command and files exist, the command was not run): `./service.sh start demo` starts one process on :8100 (python3 demo/server.py). Then `opkp.py report` rewrites data.json and the page shows the newest window.
- Undo: `./service.sh stop demo` stops that one process; data.json is replaced, the old copy is in git.
- Not changed by this card: anything in the live pipeline, the bench :18770, GPU services.

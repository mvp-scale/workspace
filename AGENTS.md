# AGENTS.md

MM3 (the yes/no checker) is active through the `mm3` plugin, which loads its own rules: run `mm3 agent` before writing a request.
- Use it freely for verdicts on our own write-ups, plans and code, and cite the run id (MM3-####). Article text goes only to local MM3 (`tools/mm3local`); the `mm3` tool and `tools/mm3hosted` go to hosted Jev, so send them card words and our own text only. Record which one ran.
- Record each verdict in the ledger against the current pipeline item (see CLAUDE.md); do not drill or act on a flag outside that item.

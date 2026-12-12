# T286 report: Read and Extract tools on the 206 ECB+ test docs

## Exact command
    cd /workspace/knowledge_pipeline/projects/world-state && CUDA_VISIBLE_DEVICES= HF_HUB_OFFLINE=1 unshare -n \
      /workspace/models/embed-zs/.venv/bin/python -I -B /workspace/knowledge_pipeline/integration-2026-12-05/scripts/t286-tools/run_tools.py
`check_register.py T286` printed "OK: T286 row complete" first. `unshare -n` = no network interface (method of foundation-map.md section 1, check A). Run twice: identical output, 4.9 s each (spaCy 3.8.16, Python 3.12.3 venv).

## Results (counts only)
- Documents with a mentions file: **206 of 206** (206 test docs in ecbplus-docs.json, split == "test", 457 sentences). Output: /workspace/data/probe-runs-v2/t286-ecbplus-tools/<doc id>.json (git-ignored by /data/ rule; no article text in files, only type, tool, char offsets s/e, lengths, text sha256).
- Tool-made mentions: **6,272** (all tools, overlapping spans kept, each tagged with its tool) versus gold **1,780** event mentions (L2953). The two are different kinds of thing: the tools make entity/date/amount/fact spans, gold is event mentions. Not a like-for-like count.
- Per type: ner (spaCy) total, scan_gate, facts_lib, span_rules. Full per-type table is in the run output; key lines: fact:name 1142, fact:triple 818, fact:amount 434, fact:date 137, scan:entity 1142, scan:event 226, scan:date 137, ner:ORG 448, ner:PERSON 203, ner:CARDINAL 229, ner:DATE 255, span:relative 137, span:number_word 61 (re-run the command for the whole list).
- sha256 of folder listing: names only `5b0df2714f7247301b131277e442252da6340a09002f07243b572bcfc7e01522`; name + file-sha256 lines `f2083c034d9baa879e937a0096b979f18ee48c788de17092e856c422c21d2648`.
- Elapsed: 4.9 s.
- Agreement with gold (counts only, **not a score against outside truth**): the fixture's `ents` field holds gold entity strings ("kind:name", no offsets): 1,041 unique gold strings (206 docs), 1,401 unique NER strings, 308 exact lower-case string matches. This is NOT the L2953 matching rule (L2953 is cross-document pairwise event coreference P/R/F1 on 1,780 event mentions). No mention-span precision/recall was computed: span-level gold offsets are not in the fixtures (docs.json has entity strings only; ecbplus-join.json has 1,009 event mentions for 4 topics with sentence id and word, no char offsets) and the full 1,780 mention file is not on disk (NOT FOUND: search for ecb_plus_mentions).

## READ vs INFERRED
- READ: tool list and calls from projects/world-state/extract.py (init, nlp, place_country, ALIAS), live_trace.py:156-178 (scan, facts, spans calls and quarantine use), facts_lib.py:52 `facts_for`, span_rules.py:49 `spans`, scan_gate.py `scan`; fixture structure by loading it; L2953 text.
- INFERRED: that "Read" here = text build from the doc's sentences. live_trace.build_text (live_trace.py:66) is title + ". " + body with a character cap; ECB+ docs have no body field, so I joined the sentences with one space (no title, no cap). Offsets are relative to that joined text (sha256 stored per file). Anchor date 2026-01-01 is live_trace's default when no date exists (live_trace.py:156), not a real date.
- INFERRED: "places" step (`pack.link_place`, structure_pack) was not used; I used extract.py's `place_country` with empty domain for GPE/LOC/FAC (adds a `country` field).

## Library facts (Context7, /explosion/spacy, served current docs, no 3.8-specific index)
- `doc.ents` entries expose `.text .start_char .end_char .label_` (character offsets into doc.text); `nlp.select_pipes(enable=...)` is the supported way to restrict components. I did not use select_pipes; I used the full pipeline via EX.nlp. Venv spaCy is 3.8.16 (tested by running).
- Offline behaviour tested by running under `unshare -n`: exit 0, stderr empty.

## What I did not do
- No Read-stage model step (windows / v6b reader, bge, landing, decider): outside the card (mentions only).
- No mention-span precision/recall vs gold, no L2953 pairwise score (data not on disk).
- No ledger write, no commit, no mm3, no hosted call, no service start, no GPU. Did not edit existing code; deleted and re-created only the new output folder (literal path).
- Did not check that events (the gold type) are covered: scan:event 226 and fact:triple 818 are the nearest tool outputs, unmapped to gold.

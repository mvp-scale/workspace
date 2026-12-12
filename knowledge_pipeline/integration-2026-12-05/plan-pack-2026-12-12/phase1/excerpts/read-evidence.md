# Read evidence excerpts (trimmed)
- source_adapters.py:1-4: "the one place a source type is allowed to differ... a source item is {id, title, text, time, source, owner, read_depth, url, reason, words, meta}"; "No network, no model, no pipeline import at module load. CPU only."
- live_trace.py:32: READ_SQL = "select depth, reason, words from items where id = ?" (how the queue read the article)
- live_trace.py:290: "permission": "public-news", "adapter": "news"
- L2782 (O3, T158): "Read depth: the news reader respects robots.txt ... Last 24h: 1,256 full text, 897 teaser by robots, 208 paywall/blocked, 107 short extract, 29 rate-limited (about half teaser-only)."
- L3021 (T158-C1): "round C second source (Wikipedia current events): PASS ... 64 items ... 64/64 traced."
- L3594 (T203): "Q43 ... permission named 43 of 43 (public-news), adapter named 0 of 43; the trace has no adapter field."
- L4207 (T245): "window runs-e2e-108: 69 of 69 items name adapter and permission (q43_adapter_permission.py); verify_trace.py chain 69 lines PASS. One 28-minute window, one adapter (news)."
- Counted today (this crew, read-only python over runs-e2e-108/trace/chain.jsonl input.read.depth): full 40, teaser 29.
- world-news.html:42: Stage Read row: "- no step | 0 steps | No chain step (C5)"

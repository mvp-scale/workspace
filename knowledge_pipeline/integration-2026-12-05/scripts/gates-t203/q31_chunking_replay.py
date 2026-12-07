"""Q31 (T203 step 3): the Read normalisation of one saved window gives the same output sha under 3 chunkings. Prints counts, ids, shas only.
usage: CUDA_VISIBLE_DEVICES= python -B q31_chunking_replay.py <trace folder>   (read only; reads <trace>/queue_rows.sqlite, never /workspace/data)
Rows -> source items (same shape as NewsAdapter) -> source_adapters.queue_rows(), delivered as (A) one chunk, (B) chunks of 7, (C) chunks of 1 in reverse delivery order.
Normalised output = records sorted by id, canonical JSON, sha256. Also counts records whose text sha1 equals the trace's text_sha1 (info)."""
import sys, os, json, sqlite3, hashlib
sys.dont_write_bytecode = True
sys.path.insert(0, "/workspace/knowledge_pipeline/projects/world-state")
import source_adapters as SA
def items(folder):
    db = sqlite3.connect("file:%s/queue_rows.sqlite?mode=ro" % folder, uri=True); out = []
    for r in db.execute("select id,url,source,title,teaser,body,published,ready_at,depth,reason,words from items order by ready_at,id"):
        out.append(SA._item(id=r[0], title=r[3], text=r[5] or r[4] or "", time=r[6], source=r[2], owner=None, read_depth=r[8] or "teaser", url=r[1], reason=r[9], words=r[10], meta={"ready_at": r[7], "teaser": r[4]}))
    db.close(); return out
def run(its, size, rev=False):
    chunks = [its[i:i + size] for i in range(0, len(its), size)]
    if rev: chunks.reverse()
    rows = []
    for c in chunks: rows += SA.queue_rows(c)
    rows.sort(key=lambda r: r[0]); return rows, hashlib.sha256(json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
def main(folder):
    its = items(folder); n = len(its); sched = [("A_one_chunk", n, False), ("B_chunks_of_7", 7, False), ("C_chunks_of_1_reversed", 1, True)]
    res = [(nm,) + run(its, s, r) for nm, s, r in sched]; shas = [x[2] for x in res]
    for nm, rows, sh in res: print("%s records=%d sha256=%s" % (nm, len(rows), sh[:16]))
    th = {}
    for l in open(folder + "/chain.jsonl"):
        al = json.loads(json.loads(l)["line"]); th[al["id"]] = al["input"]["text_sha1"]
    m = sum(1 for r in res[0][1] if r[0] in th and hashlib.sha1((r[5] or r[4] or "").encode()).hexdigest() == th[r[0]])
    print("info: items=%d records_whose_text_sha1_matches_trace=%d" % (n, m))
    same = n > 0 and len(set(shas)) == 1 and all(len(x[1]) == n for x in res); k = len(set(shas))
    print("Q31 %s (distinct shas %d of 3 chunkings; n_pass=%d/3)" % ("PASS" if same else "FAIL", k, 3 if same else 3 - k + 1 if k < 3 else 1)); return 0 if same else 1
if __name__ == "__main__": sys.exit(main(sys.argv[1].rstrip("/")))

"""T287 step 1: freeze 300 queue stories. Read-only on the queue. Deterministic (seed 287).
python3 -I -B freeze.py   (CPU only). Writes /workspace/data/probe-runs-v2/t287-pilot/{stories.jsonl,queue_rows.sqlite,manifest.json}, all mode 444.
Rule: eligible = ready_at not null, found_at in the last 7 days (as of the run: cutoff stored in manifest), non-empty story key, source, title, and body-or-teaser of >= 40 chars.
Publisher = lower(trim(items.source)). Key = items.story (title-only normalised key, nr/store.py story_key).
Pick: ALL eligible stories of every key with >= 2 distinct publishers (capped at 300 in (ready_at,id) order), then fill to 300 with single-publisher keys' stories drawn by random.Random(287) from the id-sorted list."""
import sqlite3, json, os, time, random, hashlib, sys
Q = "file:/workspace/data/newsreader/queue.sqlite?mode=ro"; OUT = "/workspace/data/probe-runs-v2/t287-pilot"; SEED = 287; N = 300
COLS = ["id", "url", "source", "title", "teaser", "body", "published", "ready_at", "depth", "reason", "words"]
os.makedirs(OUT, exist_ok=True)
for f in ("stories.jsonl", "queue_rows.sqlite", "manifest.json"):
    if os.path.exists(OUT + "/" + f): sys.exit("refusing: %s already exists (a frozen batch is never overwritten)" % f)
cut = time.time() - 7 * 86400; c = sqlite3.connect(Q, uri=True)
rows = c.execute("select " + ",".join(COLS) + ",story from items where ready_at is not null and found_at>=? and story<>'' and source<>'' and title<>'' and length(coalesce(nullif(body,''),teaser,''))>=40 order by id", (cut,)).fetchall()
by = {}
for r in rows: by.setdefault(r[-1], []).append(r)
pub = lambda r: r[2].strip().lower()
multi = [k for k, v in by.items() if len({pub(r) for r in v}) >= 2]; mrows = sorted([r for k in multi for r in by[k]], key=lambda r: (r[7], r[0]))
pick = mrows[:N]
single = [r for k, v in sorted(by.items()) if k not in set(multi) for r in v]
rng = random.Random(SEED); fill = rng.sample(single, N - len(pick)) if len(pick) < N else []
pick = sorted(pick + fill, key=lambda r: (r[7], r[0]))
assert len(pick) == N and len({r[0] for r in pick}) == N
db = sqlite3.connect(OUT + "/queue_rows.sqlite"); db.execute("create table items (id text primary key, url text, source text, title text, teaser text, body text, published text, ready_at real, depth text, reason text, words integer)")
db.executemany("insert into items values (%s)" % ",".join("?" * 11), [r[:11] for r in pick]); db.commit(); db.execute("pragma journal_mode=delete"); db.close()
with open(OUT + "/stories.jsonl", "w", encoding="utf-8") as f:
    for r in pick: f.write(json.dumps({**dict(zip(COLS, r[:11])), "story_key": r[11]}, ensure_ascii=False, sort_keys=True) + "\n")
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
man = {"task": "T287", "seed": SEED, "n": N, "cutoff_epoch": cut, "eligible_rows": len(rows), "eligible_keys": len(by), "multi_publisher_keys_eligible": len(multi), "multi_publisher_rows_eligible": len(mrows),
       "picked_from_multi_keys": len(pick) - len(fill), "picked_singles": len(fill), "ids": [r[0] for r in pick], "files": {f: sha(OUT + "/" + f) for f in ("stories.jsonl", "queue_rows.sqlite")}, "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "rule": __doc__.split("\n")[2]}
open(OUT + "/manifest.json", "w").write(json.dumps(man, indent=1))
for f in ("stories.jsonl", "queue_rows.sqlite", "manifest.json"): os.chmod(OUT + "/" + f, 0o444)
print({k: v for k, v in man.items() if k not in ("ids", "rule")})

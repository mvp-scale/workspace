"""Lane ENG phase 1, job b: read-only count of stories with a Clef read and body text. Run: /workspace/kev/.venv/bin/python <this file>"""
import sqlite3,json
L="/workspace/data/newsreader/labels/"
db=sqlite3.connect("file:/workspace/data/newsreader/queue.sqlite?mode=ro",uri=True)
cols=[r[1] for r in db.execute("pragma table_info(items)")]; print("items columns",cols); print("items",db.execute("select count(*) from items").fetchone()[0])
rows=[json.loads(l) for l in open(L+"clef-q4km.jsonl")]; w3={json.loads(l)["id"] for l in open(L+"clef-q4km-w3.jsonl")}
print("label row keys",list(rows[0]))
for name,rs in (("clef-q4km all",rows),("with wording 3 (Step 1 set)",[r for r in rows if r["id"] in w3])):
    n=len(rs); t=[r.get("text") or "" for r in rs]; w=sorted(len(x.split()) for x in t)
    print(name,"n",n,"nonempty text in label file",sum(bool(x.strip()) for x in t),">=100 words",sum(x>=100 for x in w),"median words",w[n//2],"p10",w[n//10],"max",w[-1], "in queue",sum(db.execute("select 1 from items where id=?",(r["id"],)).fetchone() is not None for r in rs))
    for c in cols:
        if c in("text","body","content","full_text"):
            print(" queue",c,sum(bool(db.execute(f"select length({c}) from items where id=?",(r['id'],)).fetchone()[0]) for r in rs))
t8=set()
for f in ("test","r3","r5","c1","r1_local","r1b"):
    for l in open("/workspace/data/clef-labels/"+f+".jsonl"):
        try: r=json.loads(l)
        except Exception: continue
        if "P" in r and len(r["P"])==328 and r["id"] not in t8: t8.add(r["id"]); first=r if len(t8)==1 else first
print("head-training reads",len(t8),"overlap with clef-q4km",len(t8&{r['id'] for r in rows}),"row keys",list(first))
for f in ("test","r3"):
    r=json.loads(open("/workspace/data/clef-labels/"+f+".jsonl").readline()); print(f,{k:str(v)[:200] for k,v in r.items() if k!="P"})

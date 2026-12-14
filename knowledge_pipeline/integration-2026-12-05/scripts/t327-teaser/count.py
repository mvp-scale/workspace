import sqlite3,json,collections,sys
db=sys.argv[1]; out=sys.argv[2]
c=sqlite3.connect('file:'+db+'?mode=ro',uri=True)
tot=c.execute("select count(*) from items").fetchone()[0]
rows=c.execute("select id,source,depth,reason,words from items where depth='teaser'").fetchall()
sheet=[{"id":r[0],"source":r[1],"cause":r[3],"words":r[4]} for r in rows]
cnt=collections.Counter(s["cause"] for s in sheet)
res={"stories":tot,"teaser_only":len(sheet),"with_cause":sum(1 for s in sheet if s["cause"]),"counts":dict(cnt),"counts_sum":sum(cnt.values()),"rows":sheet}
json.dump(res,open(out,'w'),indent=1)
print({k:v for k,v in res.items() if k!='rows'})

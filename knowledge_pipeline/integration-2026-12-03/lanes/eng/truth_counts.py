"""Lane ENG phase 1, jobs a and c: read-only counts behind truth_map.tsv. Run: /workspace/kev/.venv/bin/python -I <this file>"""
import json, collections, pyarrow.parquet as pq
B="/workspace/data/"
b=json.load(open(B+"step1/budget.json"))
L=[b["limit_b"]["top10"],b["limit_c"]["top10"],b["limit_d"]["top10"],b["limit_c"]["morris_top10"],b["limit_d"]["morris_top10"]]
c=collections.Counter(k for v in L for k in {x[0] for x in v}); K=sorted(k for k,n in c.items() if n>=2); print("priority keys",len(K))
rows=[json.loads(l) for l in open(B+"step2/labels.jsonl")]
for k in K: print("step2",k,"rankings",c[k],"MV_pos",sum(k in r["keys"] for r in rows),"unanimous",sum(r["agreement"].get(k)=="3/3" for r in rows),"of",len(rows))
s=collections.Counter()
for sp in ("train","validation","test"):
    for r in pq.read_table(B+f"anchors/sentivent/data/sentivent_unified_document/{sp}.parquet").to_pylist():
        for a in r["annotations"]:
            if a.get("kind")=="event": s[(a.get("event_type"),a.get("event_subtype"))]+=1
for t in [("Macroeconomics",None),("Expense","Increase_Expense"),("Employment","Start"),("Employment","End"),("Employment","Compensation"),("Facility","Close"),("Legal","Proceeding"),("Legal","Conviction/Settlement"),("Rating","Credit/Debt")]: print("sentivent_events",t,s[t])
m=collections.Counter(json.loads(l)["category_level_2"] for l in open(B+"anchors/mn_ds/train.jsonl"))
for t in ["employment","unemployment","labour market","fundamental rights","discrimination","diseases and conditions","health treatment","school","political crisis"]: print("mnds_articles",t,m[t])

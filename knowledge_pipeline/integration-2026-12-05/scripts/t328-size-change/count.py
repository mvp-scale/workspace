import json,sys
src,out=sys.argv[1],sys.argv[2]; rows=[]
for l in open(src):
    r=json.loads(json.loads(l)['line']); st={s['name']:s for s in r['stages']}
    b=(st['tags_bundles'].get('out') or {}).get('bundles',0)
    s=r['decider']['size']['answer_or_proposed'].strip()
    rows.append({"id":r['id'][:12],"size_answered":s not in('','not run'),"change_answered":b>0,"change_bundles":b})
n=len(rows); sz=sum(x['size_answered'] for x in rows); ch=sum(x['change_answered'] for x in rows)
res={"stories":n,"size_answered":sz,"change_answered":ch,"bar_70_of_100":-(-70*n//100),"rows":rows}
json.dump(res,open(out,'w'),indent=1); print({k:v for k,v in res.items() if k!='rows'})

import json,sys,statistics
src,out=sys.argv[1],sys.argv[2]; rows=[json.loads(l)['ms'] for l in open(src)]
steps=['claims','build_rec','change','contradictions','direction','heads','identity_g4']
n=len(rows); mean={k:sum(r.get(k,0) for r in rows)/n for k in steps}; tot=sum(r['total'] for r in rows)/n
p90=lambda k: sorted(r[k] for r in rows)[int(.9*n)-1]
res={"stories":n,"mean_total_ms":round(tot,1),"p90_total_ms":round(p90('total'),1),
 "steps":[{"step":k,"mean_ms":round(v,1),"share_of_total_pct":round(100*v/tot,1)} for k,v in sorted(mean.items(),key=lambda x:-x[1])],
 "sum_of_steps_pct":round(100*sum(mean.values())/tot,1)}
json.dump(res,open(out,'w'),indent=1); print(json.dumps(res))

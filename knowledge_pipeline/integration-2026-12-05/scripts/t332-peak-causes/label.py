import json,sys,collections
src,out=sys.argv[1],sys.argv[2]
u=[x for x in json.load(open(src))['event_peak']['units'] if x['checkable']]
def lab(x):
    if x['hit']: return 'HIT'
    if x['local_spike']: return 'MISS_LOCAL_SPIKE'
    if x['hit_raw']: return 'MISS_RAW_PEAK'
    return 'MISS_OTHER'
rows=[{'date':x['date'],'resource':x['resource'],'n_events':x['n_events'],'label':lab(x)} for x in u]
cnt=collections.Counter(r['label'] for r in rows); per=collections.defaultdict(collections.Counter)
for r in rows: per[r['resource']][r['label']]+=1
res={'checks':len(rows),'counts':dict(cnt),'counts_sum':sum(cnt.values()),'per_resource':{k:dict(v) for k,v in sorted(per.items())},'rows':rows}
json.dump(res,open(out,'w'),indent=1); print({k:v for k,v in res.items() if k not in('rows','per_resource')}); print(len(per),'resources')

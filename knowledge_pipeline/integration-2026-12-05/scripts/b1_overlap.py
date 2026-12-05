#!/usr/bin/env python3
"""B1: story ids/urls shared between window folders (chain.jsonl 'line' inner id/url, or trace/a/*.json article_line). Read only."""
import json, glob, os, itertools
S='/workspace/demo/mockups/structure-live'; O='/workspace/knowledge_pipeline/projects/world-state/runs/pulse/q-b1-overlap/overlap.json'
W={}; src={}
for d in sorted(os.listdir(S)):
    if not d.startswith('runs-'): continue
    ids=set(); urls=set()
    for f in glob.glob(S+'/'+d+'/**/chain.jsonl',recursive=True):
        for ln in open(f):
            try: x=json.loads(ln); l=x.get('line',x); l=json.loads(l) if isinstance(l,str) else l
            except ValueError: continue
            if l.get('id'): ids.add(str(l['id']))
            if l.get('url'): urls.add(l['url'])
    for f in glob.glob(S+'/'+d+'/trace/a/*.json'):
        a=json.load(open(f)).get('article_line',{})
        if a.get('id'): ids.add(str(a['id']))
        if a.get('url'): urls.add(a['url'])
    W[d]=(ids,urls)
pairs=[{'a':a,'b':b,'shared_ids':len(W[a][0]&W[b][0]),'shared_urls':len(W[a][1]&W[b][1])} for a,b in itertools.combinations(W,2)]
pairs=sorted([p for p in pairs if p['shared_ids'] or p['shared_urls']],key=lambda p:-max(p['shared_ids'],p['shared_urls']))
res={'windows':{d:{'ids':len(i),'urls':len(u)} for d,(i,u) in W.items()},'pairs_with_overlap':len(pairs),'top':pairs[:25]}
json.dump(res,open(O,'w'),indent=1); print(json.dumps(res))

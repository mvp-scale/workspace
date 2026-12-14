import sys,json,sqlite3,time,statistics
sys.path.insert(0,'/workspace/knowledge_pipeline/projects/world-state')
import spacy, claims_v1 as V1
db,out=sys.argv[1],sys.argv[2]
lg=spacy.load('en_core_web_lg')
sm=spacy.load('en_core_web_sm',exclude=['parser','ner','lemmatizer']); sm.add_pipe('sentencizer')
c=sqlite3.connect('file:'+db+'?mode=ro',uri=True)
rows=c.execute("select id, body from items where body is not null and body!=''").fetchall()
def pick(text):
    d=sm(text); keep=[]
    for s in d.sents:
        if len(s)<5: continue
        vi=next((t.i for t in s if t.pos_ in('VERB','AUX')),None)
        if vi is None: continue
        if any(t.pos_ in('NOUN','PROPN','PRON') for t in s if t.i<vi): keep.append(s.text)
    return keep
def key(cl): return (str(cl.get('s')).lower(),str(cl.get('p')).lower(),str(cl.get('o')).lower())
res=[];a_ms=[];b_ms=[];ref_n=0;hit_n=0
for i,(id_,body) in enumerate(rows):
    ta=[];tb=[]
    for _ in range(3):
        t=time.perf_counter(); A=V1.extract(body,lg); ta.append(time.perf_counter()-t)
        t=time.perf_counter(); P=pick(body); B=V1.extract(' '.join(P),lg) if P else []; tb.append(time.perf_counter()-t)
    ka={key(x) for x in A}; kb={key(x) for x in B}
    ref_n+=len(ka); hit_n+=len(ka&kb)
    a_ms.append(statistics.median(ta)*1000); b_ms.append(statistics.median(tb)*1000)
    res.append({"id":id_[:12],"claims_full":len(ka),"claims_picked":len(ka&kb),"ms_full":round(a_ms[-1],1),"ms_picked":round(b_ms[-1],1)})
tot={"stories":len(rows),"ms_full_total":round(sum(a_ms)),"ms_picked_total":round(sum(b_ms)),"speed_ratio":round(sum(a_ms)/sum(b_ms),2),
 "p90_ms_full":round(sorted(a_ms)[int(.9*len(a_ms))-1]),"p90_ms_picked":round(sorted(b_ms)[int(.9*len(b_ms))-1]),
 "claims_full":ref_n,"claims_kept":hit_n,"missed_per_100":round(100*(ref_n-hit_n)/max(ref_n,1),1)}
json.dump({**tot,"rows":res},open(out,'w'),indent=1); print(tot)

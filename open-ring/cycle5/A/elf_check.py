
import json,csv
E='/workspace/open-ring/sources/upload1/evidence_bundle/elf/'
t=json.load(open(E+'theory_log.json'))
pd=t[6]['prediction_detail']; ids=pd['counts']; print('stated total',pd['top50_total'],'n',len(ids),'sum of listed counts',sum(ids.values()))
print('baseline text:',t[6]['baseline'][:200]); print('date',t[6].get('date'))
p7=t[7]['prediction_detail']; print('idx7 ids same set', set(p7)>=set(ids), 'sum champion idx7', sum(v['champion'] for k,v in p7.items() if k in ids))
def load(f): return {r['id']:len(json.loads(r['program'])) for r in csv.DictReader(open(E+f))}
for f in ['submission_v13.csv','submission_v14.csv']:
    L=load(f); s=sum(L[k] for k in ids); diffs=[(k,ids[k],L[k]) for k in ids if L[k]!=ids[k]]
    top=sorted([k for k in L if k.startswith('scored')],key=lambda k:-L[k])[:50]; topall=sorted(L.values(),reverse=True)[:50]
    print(f,'total',sum(L.values()),'subset sum',s,'n diffs',len(diffs),diffs[:8],'| own top50 scored sum',sum(L[k] for k in top),'overlap with subset',len(set(top)&set(ids)),'| top50 any',sum(topall))


import json, sys, statistics, math, itertools
sys.path.insert(0,'/workspace/open-ring/sources/upload1/evidence_bundle')
import importlib.util
spec=importlib.util.spec_from_file_location('ring','/workspace/open-ring/sources/upload1/evidence_bundle/ring.py')
ring=importlib.util.module_from_spec(spec)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(ring)
sp=ring.score_prediction
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
res={}
res['closures']={'c1':sp([6,0,14,7],[7,0,14,7]),'c2':sp([5,0,9,14,7,9],[6,0,9,14,7,9]),'c3':sp([5,0,9,14,7,1],[7,0,9,14,7,2]),'vl_ref':sp([6,2,0],[5,2,0])}
e1=json.load(open(B+'observer/exp1_summary.json'))['_scoring']
ks=list(e1['predicted_final_R'])
res['exp1']=sp([e1['predicted_final_R'][k] for k in ks],[e1['actual_mean_final_R'][k] for k in ks])
T=json.load(open(B+'elf/theory_log.json'))
tl=[]
for i,e in enumerate(T):
    p,a=e.get('predicted'),e.get('actual')
    r=None
    if isinstance(p,list) and isinstance(a,list) and len(p)==len(a) and p:
        r=sp(p,a)
    elif isinstance(e.get('predicted_by_id'),dict) and isinstance(e.get('actual_by_id'),dict):
        ids=[k for k in e['predicted_by_id'] if k in e['actual_by_id']]
        r=sp([e['predicted_by_id'][k] for k in ids],[e['actual_by_id'][k] for k in ids]) if ids else 'no common ids'
        if isinstance(r,dict): r['n']=len(ids)
    elif isinstance(p,list) and isinstance(a,list):
        r='len mismatch %d vs %d'%(len(p),len(a))
        if isinstance(e.get('predicted_by_id'),dict):
            pb=e['predicted_by_id']; ai=e.get('actual_ids')
            if ai and len(ai)==len(a):
                ids=[k for k in ai if k in pb]; r2=sp([pb[k] for k in ids],[a[ai.index(k)] for k in ids]); r=(r,r2,len(ids))
    tl.append((i,e.get('score'),e.get('baseline_score'),str(r)[:200], {k:(type(v).__name__) for k,v in e.items() if k in('predicted','actual','predicted_by_id','actual_by_id')}))
res['theory_log']=tl
for name in ['exp2','exp2b']:
    S=json.load(open(B+'observer/%s_summary.json'%name)); R=json.load(open(B+'observer/%s_raw.json'%name))
    res[name+'_scoring']=S.get('_scoring')
    # recompute means from raw
    bad=[]
    conds=R['design']['conditions']
    for c in conds:
        runs=[r for r in R['runs'] if r['condition']==c]
        m0=runs[0]['metrics']
        for k in S[c]:
            if not k.startswith('mean_'): continue
            base=k[5:]
            if base in m0 and isinstance(m0[base],(int,float)):
                v=statistics.mean(r['metrics'][base] for r in runs)
                if abs(v-S[c][k])>1e-9: bad.append((c,k,v,S[c][k]))
    res[name+'_summary_vs_raw_bad']=bad[:10]; res[name+'_n_checked']=sum(1 for c in conds for k in S[c] if k.startswith('mean_') and k[5:] in R['runs'][0]['metrics'])
    res[name+'_fid']={c:round(S[c]['mean_fidelity_population'],4) for c in conds}
    if '_scoring' in S and isinstance(S['_scoring'],dict) and 'predicted' in str(S['_scoring']): pass
json.dump(res,open('/workspace/open-ring/cycle4/A/out4.json','w'),indent=1,default=str)
print(json.dumps(res,default=str)[:9000])

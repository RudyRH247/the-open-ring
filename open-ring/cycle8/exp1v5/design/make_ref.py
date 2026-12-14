
import csv, json, hashlib, sys
sys.path.insert(0,'/workspace/open-ring/cycle8/exp1v5/design')
import sim5 as sim
from multiprocessing import Pool
A='/workspace/open-ring/cycle7/exp1v4/A/'; Bd='/workspace/open-ring/cycle7/exp1v4/B/'
REF='/workspace/open-ring/cycle8/exp1v5/REF/'
rows=list(csv.DictReader(open(A+'results.csv')))
cols=list(rows[0].keys())
conf=[r for r in rows if r['set']=='CONF']
assert len(conf)==1536
with open(REF+'v4_conf_rows.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,lineterminator='\n'); w.writeheader(); w.writerows(conf)
# expected v4 tests 1..10 from A and B analysis.json
aj=json.load(open(A+'analysis.json')); bj=json.load(open(Bd+'analysis.json'))
exp={}
for k,v in aj['tests'].items():
    if v['k']<=10 or v['k'] in (11,15):
        bv=[x for x in bj['tests'].values() if x['k']==v['k']][0]
        for f in ('D','ci_lo','ci_hi'): assert v[f]==bv[f], (k,f,v[f],bv[f])
        assert v['verdict']==bv['verdict']
        exp[k]={'k':v['k'],'D':v['D'],'ci_lo':v['ci_lo'],'ci_hi':v['ci_hi'],'n':v['n'],'verdict_v4':v['verdict']}
json.dump({'source':'cycle7/exp1v4/A/analysis.json (identical in B/analysis.json for these keys)','tests':exp},open(REF+'v4_expected_tests.json','w'),indent=1,sort_keys=True)
print('expected tests', sorted(exp, key=lambda s:int(s.split('_')[0])))
# rerun rows for S-REF seeds with designer sim to fill extra thresholds
seeds=[4000,4001,4002,4003,4026,4175]
tasks=[('CONF',s,300000,False,[('control',None,0),('open',None,0),('Bjob',2.2,0),('Bfjob',2.0,0)]) for s in seeds]
with Pool(4) as p: res=p.map(sim.run_cells,tasks)
mine={}
for rr,_,_ in res:
    for r in rr: mine[(r['seed'],r['condition'],'' if r['delta'] is None else repr(r['delta']))]=r
out=[]
for r in conf:
    k=(int(r['seed']),r['condition'],r['delta'])
    if k[0] in seeds:
        m=mine[k]; o={c:r[c] for c in cols if c!='set'}
        for c in ['tau_090','tau_099']:
            assert ('' if m[c] is None else str(m[c]))==r[c]
        for c in ['tau_050','tau_080','tau_095','tau_0995']:
            o['designer_'+c]='' if m[c] is None else str(m[c])
        out.append(o)
out.sort(key=lambda o:(int(o['seed']),o['condition'],o['delta']))
fn=[c for c in cols if c!='set']+['designer_tau_050','designer_tau_080','designer_tau_095','designer_tau_0995']
with open(REF+'v4_ref_rows.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fn,lineterminator='\n'); w.writeheader(); w.writerows(out)
print('ref rows',len(out))
for o in out:
    if o['seed'] in ('4175','4026') : print(o['seed'],o['condition'],o['delta'],o['tau_099'],o['cens_099'],o['R_last10'],o['designer_tau_050'],o['designer_tau_095'],o['designer_tau_0995'])

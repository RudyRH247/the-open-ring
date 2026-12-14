import csv, json, hashlib
from collections import Counter
R='/workspace/open-ring/'
def load(p):
    rows=[x for x in csv.DictReader(open(R+p)) if x['set']=='CONF']
    d={}
    for x in rows:
        k=(x['condition'],x['delta'])
        d.setdefault(k,{})
        s=int(x['seed'])
        assert s not in d[k], ('dup',k,s)
        d[k][s]=x
    return d
v5=load('cycle8/exp1v5/A/results.csv')
v4=load('cycle7/exp1v4/A/results.csv')
def tau(row,col):
    v=row[col]
    return int(v) if v!='' else int(row['steps_run'])
def cell(D,c,dl,col,seeds=None):
    rows=D[(c,dl)]
    seeds=sorted(rows) if seeds is None else seeds
    return {s:tau(rows[s],col) for s in seeds}
def med(l):
    l=sorted(l); n=len(l)
    return l[n//2] if n%2 else (l[n//2-1]+l[n//2])/2
out={}
S5=sorted(v5[('open','')]); assert len(S5)==256 and S5[0]==5000 and S5[-1]==5255
S4=sorted(v4[('open','')]); assert len(S4)==256 and S4[0]==4000 and S4[-1]==4255
for k in v5: assert len(v5[k])==256
print('steps_run CONF v5:', Counter(x['steps_run'] for k in v5 for x in v5[k].values()), 'v4:', Counter(x['steps_run'] for k in v4 for x in v4[k].values()))
print('empty tau_099 v5 by cell:', {k:sum(1 for x in v5[k].values() if x['tau_099']=='') for k in sorted(v5)})
print('empty tau_090 v5 by cell:', {k:sum(1 for x in v5[k].values() if x['tau_090']=='') for k in sorted(v5)})
print('empty tau_099 v4 open:', sum(1 for x in v4[('open','')].values() if x['tau_099']==''))
# float tau check
for k in v5:
    for x in v5[k].values():
        for c in ('tau_099','tau_090'):
            if x[c]!='' : assert '.' not in x[c]
b24=cell(v5,'B','2.4','tau_099'); op=cell(v5,'open','','tau_099')
b20=cell(v5,'B','2.0','tau_099')
out['C01']=sum(b24[s]<op[s] for s in S5)
out['C01_ties']=sum(b24[s]==op[s] for s in S5)
out['C02']=sum(b20[s]>op[s] for s in S5)
out['C02_ties']=sum(b20[s]==op[s] for s in S5)
h2=[s for s in S5 if 5128<=s<=5255]; assert len(h2)==128
h2a=S5[128:]; print('second half == last 128 in sorted order:', h2==h2a)
bf22=cell(v5,'B_fixed','2.2','tau_099')
out['C03']=med([bf22[s] for s in h2])
out['C04']=sum(int(v5[('B_fixed','2.2')][s]['n_fail'])>=1000 for s in S5)
out['C05']=med(op.values())-med(b24.values())
out['C05_medians']=(med(op.values()),med(b24.values()))
b26=cell(v5,'B','2.6','tau_099'); nb26=cell(v5,'N_B','2.6','tau_099')
out['C06']=sum(b26[s]<nb26[s] for s in S5); out['C06_ties']=sum(b26[s]==nb26[s] for s in S5)
odd=[s for s in S5 if s%2==1]; assert len(odd)==128
out['C07']=med([op[s] for s in odd])
nf=[v5[('B','2.4')][s]['n_fail'] for s in S5]; print('nfail empties', sum(x=='' for x in nf))
out['C08']=sum(int(x) for x in nf)
L=open(R+'ledger.jsonl','rb').read().splitlines()
print('ledger lines',len(L))
snap=L[:52]; print('snap sha', hashlib.sha256(b'\n'.join(snap)+b'\n').hexdigest(), 'last', json.loads(snap[-1])['id'])
recs=[json.loads(l) for l in snap]
out['C09']=sum(r.get('label')=='verified' and r.get('trust')=='L2' for r in recs)
out['C09_labels']=Counter((r.get('label'),r.get('trust')) for r in recs)
bf24=cell(v5,'B_fixed','2.4','tau_099')
out['C10']=round(med(op.values())/med(bf24.values()),4); out['C10_raw']=(med(op.values()),med(bf24.values()),med(op.values())/med(bf24.values()))
bf22_9=cell(v5,'B_fixed','2.2','tau_090')
out['C11']=med([bf22_9[s] for s in h2])
rl=[v5[('B','2.2')][s]['R_last10'] for s in S5]; print('R_last10 empties',sum(x=='' for x in rl))
out['C12']=sum(float(x)<0.999999 for x in rl)
out['C12_eq_boundary']=sum(float(x)==0.999999 for x in rl)
out['C13']=sum(op[s]<2*b24[s] for s in S5); out['C13_eq']=sum(op[s]==2*b24[s] for s in S5)
bf20=cell(v5,'B_fixed','2.0','tau_099'); op9=cell(v5,'open','','tau_090')
out['C14']=sum(bf20[s]<op9[s] for s in S5); out['C14_ties']=sum(bf20[s]==op9[s] for s in S5)
out['C15']=sum(isinstance(r.get('supersedes'),list) and len(r['supersedes'])>0 for r in recs)
out['C15_types']=Counter(type(r.get('supersedes')).__name__ for r in recs)
op4=cell(v4,'open','','tau_099')
out['C16']=med(op.values())-med(op4.values()); out['C16_medians']=(med(op.values()),med(op4.values()))
out['C17']=med([op[s]-b24[s] for s in S5])
out['C18']=sum(op9[s]>30000 for s in S5); out['C18_eq']=sum(op9[s]==30000 for s in S5)
out['C19']=med([int(x) for x in nf])
a=json.load(open(R+'cycle8/exp1v5/A/analysis.json'))
t=a['tests']; print('tests type',type(t).__name__, len(t))
vals=list(t.values()) if isinstance(t,dict) else t
out['C20']=sum(x.get('verdict')=='SUPPORTED' for x in vals)
out['C20_verdicts']=Counter(repr(x.get('verdict')) for x in vals)
for k,v in out.items(): print(k, v)

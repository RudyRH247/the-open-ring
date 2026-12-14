
import json, math, numpy as np
res=json.load(open('pilot_runs.json')); T=300000
from collections import defaultdict
by=defaultdict(dict)
for o in res: by[(o['cond'],o['delta'])][o['seed']]=o
seeds=sorted(by[('open',None)])
def tau(o,k='t099'): return o[k] if o[k] is not None else T
def L(c1,c2,k='t099'):  # ln(tau_c2/tau_c1): positive => c1 faster
    return np.array([math.log(tau(by[c2][s],k)/tau(by[c1][s],k)) for s in seeds])
print('control maxR max', max(by[('control',None)][s]['maxR'] for s in seeds))
for key in sorted(by, key=lambda k:(k[0],k[1] or 0)):
    d=by[key]; t=[tau(d[s]) for s in seeds]; cens=sum(d[s]['t099'] is None for s in seeds)
    t9=[tau(d[s],'t09') for s in seeds]
    R=[d[s].get('R_last10') for s in seeds]; R=[x for x in R if x is not None]
    nf0=sum(d[s]['nfail']==0 for s in seeds) if key[0]!='control' else None
    print(key,'cens99',cens,'med99',int(np.median(t)),'max99',max(t),'meanln99 %.3f'%np.mean(np.log(t)),'med09',int(np.median(t9)),'R %.5f min %.4f'%(np.mean(R),min(R)) if R else '', 'nf0',nf0)
print()
for dl in [1.6,1.8,2.0,2.2,2.4,2.6,2.8,3.0]:
  for v in ('B','B_fixed'):
    x=L((v,dl),('open',None)); y=L((v,dl),('control',None))
    nl=''
    if (('N_B' if v=='B' else 'N_Bf'),dl) in by:
        z=L((v,dl),(('N_B' if v=='B' else 'N_Bf'),dl)); nl='vsNull %.3f sd %.3f'%(z.mean(),z.std(ddof=1))
    lv=np.array([by[(v,dl)][s]['R_last10']-by[('open',None)][s]['R_last10'] for s in seeds])
    print(v,dl,'vsOpen L %.3f sd %.3f'%(x.mean(),x.std(ddof=1)),'vsCtrl L %.3f sd %.3f'%(y.mean(),y.std(ddof=1)),nl,'lvl-open %.5f min %.4f'%(lv.mean(),lv.min()))
# null vs open
for k in (('N_B',2.0),('N_B',2.4),('N_Bf',2.0)):
    x=L(k,('open',None)); print(k,'null vs open L %.3f sd %.3f'%(x.mean(),x.std(ddof=1)))
# gaps for V1
for v,dl,n in (('B',2.0,'N_B'),('B',2.4,'N_B'),('B_fixed',2.0,'N_Bf')):
    dg=[ (by[(v,dl)][s]['gf']-by[(v,dl)][s]['gp']) - (by[(n,dl)][s]['gf']-by[(n,dl)][s]['gp']) for s in seeds if by[(v,dl)][s]['gf'] is not None and by[(n,dl)][s]['gf'] is not None]
    print('V1',v,dl,len(dg),'%.3f sd %.3f'%(np.mean(dg),np.std(dg,ddof=1)))

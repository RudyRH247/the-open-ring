
import csv, math, json, numpy as np
R={(int(r['seed']),r['condition'],r['delta']):r for r in csv.DictReader(open('../REF/v4_conf_rows.csv'))}
E=json.load(open('../REF/v4_expected_tests.json'))['tests']
S=range(4000,4256)
def ts(r,c):
    v=r['tau_'+c]; return 300000 if v=='' else max(1,int(v))
def lr(X,Y,c='099'): return np.array([math.log(ts(R[(s,)+Y],c))-math.log(ts(R[(s,)+X],c)) for s in S])
def boot(k,x,base=404000):
    rng=np.random.default_rng(base+k); idx=rng.integers(0,len(x),size=(10000,len(x))); b=x[idx].mean(axis=1); lo,hi=np.percentile(b,[2.5,97.5]); return float(np.mean(x)),float(lo),float(hi)
B=('B','2.2'); NB=('N_B','2.2'); F=('B_fixed','2.0'); NF=('N_Bf','2.0'); O=('open',''); C=('control','')
def ni(X): return np.array([float(R[(s,)+X]['R_last10'])-float(R[(s,)+O]['R_last10']) for s in S])
def v1(X,N):
    g=lambda r: float(r['mean_absdiff_fail'])-float(r['mean_absdiff_pass'])
    ok=lambda r: r['n_pass'] not in ('','0') and r['n_fail'] not in ('','0')
    return np.array([g(R[(s,)+X])-g(R[(s,)+N]) for s in S if ok(R[(s,)+X]) and ok(R[(s,)+N])])
xs={1:lr(B,C),2:lr(B,O),3:lr(B,NB),4:ni(B),5:v1(B,NB),6:lr(F,C),7:lr(F,O),8:lr(F,NF),9:ni(F),10:v1(F,NF),11:lr(B,C,'090'),15:lr(NB,O)}
mx=0
for name,e in E.items():
    d,lo,hi=boot(e['k'],xs[e['k']]); mx=max(mx,abs(d-e['D']),abs(lo-e['ci_lo']),abs(hi-e['ci_hi']))
print('S-STAT designer check max abs diff vs REF/v4_expected_tests.json:',mx)
th=math.log(1.5)
for k in (2,3,7,8):
    d,lo,hi=boot(k,xs[k]); print(k,'v5 verdict', 'SUPPORTED' if lo>th else ('FALSIFIED' if hi<th else 'INCONCLUSIVE'))


import csv, math, numpy as np
R={(int(r['seed']),r['condition'],r['delta']):r for r in csv.DictReader(open('../REF/v4_conf_rows.csv'))}
def t(r): return 300000 if r['cens_099']=='1' else max(1,int(r['tau_099']))
x=np.array([math.log(t(R[(s,'open','')]))-math.log(t(R[(s,'B','2.2')])) for s in range(4000,4256)])
y=x.copy()
for s in (4026,4225): y[s-4000]=math.log(t(R[(s,'open','')]))-math.log(300000)
rng=np.random.default_rng(404002); idx=rng.integers(0,256,size=(10000,256)); b=np.percentile(y[idx].mean(axis=1),[2.5,97.5])
print('H2 v4',x.mean(),' with orphan seeds censored',y.mean(),'CI',b)
print('4225 B row', {k:R[(4225,'B','2.2')][k] for k in ('tau_099','R_last10')})

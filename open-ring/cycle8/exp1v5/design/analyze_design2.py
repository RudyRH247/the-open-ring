
import json, math, numpy as np
th=math.log(1.5)
r1=json.load(open('design_runs.json')); r2=json.load(open('design_runs2.json'))
k=lambda r:(r['seed'],r['condition'],r['delta'])
m1={k(r):r for r in r1}; diff=sum(1 for r in r2 for c in ('tau_099','tau_090','R_last10','n_fail') if m1[k(r)][c]!=r[c])
print('run2 vs run1 field mismatches:',diff)
D={k(r):r for r in r2}; seeds=range(900,964)
def ts(r,c): v=r['tau_'+c]; return 300000 if v is None else max(1,v)
def lr(x,y,c): return np.array([math.log(ts(D[(s,)+y],c))-math.log(ts(D[(s,)+x],c)) for s in seeds])
op=('open',None)
for kk in sorted(set((r['condition'],r['delta']) for r in r2),key=str):
    orph=sum(1 for s in seeds if D[(s,)+kk]['R_last10'] is not None and 0.985<=D[(s,)+kk]['R_last10']<0.995)
    print(' ',kk,'cens0.995',sum(D[(s,)+kk]['tau_0995'] is None for s in seeds),'cens0.99',sum(D[(s,)+kk]['tau_099'] is None for s in seeds),'orphan-signature',orph,'median tau0.995',np.median([ts(D[(s,)+kk],'0995') for s in seeds]))
nn={'B':'N_B','B_fixed':'N_Bf'}
for V,ds in {'B':[2.0,2.2,2.4,2.6],'B_fixed':[1.8,2.0,2.2,2.4,2.6]}.items():
    for d in ds:
        a=lr((V,d),op,'0995'); b=lr((V,d),(nn[V],d),'0995'); a9=lr((V,d),op,'099')
        print(f'{V}({d}) c=0.995: vs open {a.mean():+.3f} (sd {a.std(ddof=1):.3f}; at 0.99 {a9.mean():+.3f}) vs null {b.mean():+.3f} (sd {b.std(ddof=1):.3f}) corr(l99,l995 vs open) {np.corrcoef(a,a9)[0,1]:.3f}')

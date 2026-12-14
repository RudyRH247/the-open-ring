
import math, csv, itertools, statistics as st, json
D='/workspace/open-ring/cycle5/A/sparc/'
def tbl(fn):
    L=open(D+fn).read().splitlines()
    dash=[i for i,s in enumerate(L) if set(s.strip())=={'-'}]
    return [l for l in L[dash[-1]+1:] if l.strip()]
meta={}
for l in tbl('SPARC_Lelli2016c.mrt'):
    f=l.split()
    meta[f[0]]=dict(inc=float(f[5]),Q=int(f[17]))
recs=[]
for l in tbl('MassModels_Lelli2016c.mrt'):
    f=l.split()
    recs.append((f[0],)+tuple(float(x) for x in f[2:8]))
KPC=3.085677581491367e19; A0=1.2e-10
def run(qmax=2,incmin=30,cut=0.10,minr=3,ud=0.5,ub=0.7,detail=False):
    g={}
    for name,R,V,eV,Vg,Vd,Vb in recs:
        m=meta[name]
        if m['Q']>qmax or m['inc']<incmin or R<=0 or V<=0 or eV<0: continue
        if cut is not None and eV/V>cut: continue
        s=lambda x:x*abs(x)
        gb=(s(Vg)+ud*s(Vd)+ub*s(Vb))*1e6/(R*KPC)
        if gb<=0: continue
        go=V*V*1e6/(R*KPC)
        gr=gb/(-math.expm1(-math.sqrt(gb/A0)))
        g.setdefault(name,[]).append((abs(math.log10(go/gb)),abs(math.log10(go/gr))))
    per={k:(len(v),st.median(a for a,b in v),st.median(b for a,b in v)) for k,v in g.items() if len(v)>=minr}
    if detail: return per
    n=len(per); w=sum(1 for v in per.values() if v[2]<v[1])
    return dict(n=n,wins=w,radii=sum(v[0] for v in per.values()),medb=st.median(v[1] for v in per.values()) if n else None,medr=st.median(v[2] for v in per.values()) if n else None)
print('raw',len(meta),len(recs))
base=run(); print('base',base)
per=run(detail=True)
csvr={r['galaxy']:r for r in csv.DictReader(open('/workspace/open-ring/sources/upload1/evidence_bundle/open_equations/galaxies.csv'))}
print('set diff',set(per)^set(csvr))
md=max(max(abs(per[k][1]-float(csvr[k]['baryons_abs_dex'])),abs(per[k][2]-float(csvr[k]['rar_abs_dex'])),abs(int(csvr[k]['radii'])-per[k][0])) for k in per)
print('maxdiff',md)
print('fail',[k for k,v in per.items() if v[2]>=v[1]])
# naive count of Q<3 inc>=30 galaxies (no error cut, >=1 radius)
print('Q<=2&inc>=30 galaxies in table1:',sum(1 for m in meta.values() if m['Q']<=2 and m['inc']>=30))
grid=[]
for q,i,c,mr,(ud,ub) in itertools.product([2,3],[0,30,45],[0.10,0.05,None],[3,5],[(0.5,0.7),(0.4,0.56),(0.6,0.84)]):
    r=run(q,i,c,mr,ud,ub); r.update(q=q,inc=i,cut=c,minr=mr,ud=ud); grid.append(r)
json.dump(grid,open('/workspace/open-ring/cycle5/A/galaxy_grid.json','w'),indent=0)
print('cells',len(grid),'N==141',sum(r['n']==141 for r in grid),'exact141/137',sum(r['n']==141 and r['wins']==137 for r in grid),'frac<0.9',sum(r['wins']/r['n']<0.9 for r in grid),'min frac',min(r['wins']/r['n'] for r in grid),'max',max(r['wins']/r['n'] for r in grid))
print('Nrange',min(r['n'] for r in grid),max(r['n'] for r in grid))
for r in grid:
    if r['n']==141 or (r['q']==2 and r['inc']==30 and r['minr']==3): print(r)
# alt: ones that give 153/149 
print([ (r['q'],r['inc'],r['cut'],r['minr'],r['ud'],r['n'],r['wins']) for r in grid if r['n'] in (153,149,145)])

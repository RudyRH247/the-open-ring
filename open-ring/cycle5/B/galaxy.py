
import math, csv, statistics as st, json, itertools, sys
D='/tmp/oeB/open-equations/lab/data/'
def load(t1,mmf):
    props={}
    for l in open(t1).read().splitlines():
        f=l.split()
        if len(f)>=19 and f[1].lstrip('-').isdigit() and not l.startswith(' ' * 0 + 'Note'):
            try: props[f[0]]=(float(f[5]),int(f[17]))
            except: pass
    pts=[]
    for l in open(mmf).read().splitlines():
        f=l.split()
        if len(f)==10:
            try: vals=list(map(float,f[1:]))
            except: continue
            pts.append((f[0],*vals))
    return props,pts
KPC=3.085677581491367e19
def run(props,pts,qmax=2,incmin=30,cut=0.10,minr=3,disk=.5,bul=.7,stat='median',gd=1.2e-10):
    g={}
    for name,Dd,R,V,eV,Vg,Vd,Vb,_,_ in pts:
        inc,q=props[name]
        if q>qmax or inc<incmin or R<=0 or V<=0 or eV<0: continue
        if cut is not None and eV/V>cut: continue
        sq=lambda x:x*abs(x)
        bar=(sq(Vg)+disk*sq(Vd)+bul*sq(Vb))*1e6/(R*KPC)
        if bar<=0: continue
        obs=V*V*1e6/(R*KPC)
        rar=bar/(1-math.exp(-math.sqrt(bar/gd)))
        g.setdefault(name,[]).append((abs(math.log10(obs/bar)),abs(math.log10(obs/rar))))
    per=[]
    for name in sorted(g):
        p=g[name]
        if len(p)<minr: continue
        f=st.median if stat=='median' else st.mean
        a=f([x[0] for x in p]); b=f([x[1] for x in p]); per.append((name,len(p),a,b,a-b))
    return per
props,pts=load(D+'5aa0501f6b0d881fa579030e315e7b5b6ef561a5bd3a07472f9929c7e5728243',D+'9108994b12cc401b94a1768beca61c53ec354779385c9c9cc571049f3043244c')
print('galaxies',len(props),'rows',len(pts))
per=run(props,pts)
n=len(per); w=sum(x[4]>0 for x in per)
print('locked rule n,wins',n,w,'medbar %.6f medrar %.6f'%(st.median(x[2] for x in per),st.median(x[3] for x in per)),'obs',sum(x[1] for x in per))
ref=list(csv.DictReader(open('/workspace/open-ring/sources/upload1/evidence_bundle/open_equations/galaxies.csv')))
rd={r['galaxy']:r for r in ref}
mine={x[0]:x for x in per}
print('same set',set(rd)==set(mine), 'radii mismatches',sum(int(rd[k]['radii'])!=mine[k][1] for k in rd if k in mine),
 'maxdiff', max(max(abs(float(rd[k]['baryons_abs_dex'])-mine[k][2]),abs(float(rd[k]['rar_abs_dex'])-mine[k][3])) for k in rd if k in mine))
print('losers',[x[0] for x in per if x[4]<=0])
# sensitivity from field report
for d,b,c in [(.4,.56,.1),(.6,.84,.1),(.5,.7,.05)]:
    p=run(props,pts,cut=c,disk=d,bul=b); print('sens',d,b,c,len(p),sum(x[4]>0 for x in p))
# prior-cycle cut
for minr in (1,3):
  for cut in (None,0.1):
    p=run(props,pts,qmax=2,cut=cut,minr=minr); print('Q<3 inc>=30 cut',cut,'minr',minr,'->',len(p),sum(x[4]>0 for x in p))
# grid
res=[]
for qm,im,cut,mr,(d,b),s in itertools.product([1,2,3],[0,20,30,40],[0.05,0.10,0.20,None],[1,3,5],[(.5,.7),(.4,.56),(.6,.84)],['median','mean']):
    p=run(props,pts,qm,im,cut,mr,d,b,s); n=len(p); w=sum(x[4]>0 for x in p)
    res.append((qm,im,cut,mr,d,b,s,n,w))
print('cuts',len(res))
print('n==141',sum(r[7]==141 for r in res),[r for r in res if r[7]==141])
print('(141,137)',sum((r[7],r[8])==(141,137) for r in res))
print('majority holds',sum(r[8]*2>r[7] for r in res))
print('n range',min(r[7] for r in res),max(r[7] for r in res),'winfrac range %.3f %.3f'%(min(r[8]/r[7] for r in res),max(r[8]/r[7] for r in res)))
print('distinct (n,wins)',len(set((r[7],r[8]) for r in res)))
json.dump(res,open('/workspace/open-ring/cycle5/B/galaxy_grid.json','w'))

#!/usr/bin/env python3
"""Q-02 SPARC RAR test, exactly as in prereg.md."""
import math, json, statistics
import numpy as np
from load import load_table, load_rot
KPC=3.0856775814913673e19
CONV=1e6/KPC            # (km/s)^2/kpc -> m/s^2
GD=1.2e-10
UD,UB=0.5,0.7
t=load_table()
def gal(name,errcut=0.0):
    """returns (n_valid, err_rar, err_newt) with per-galaxy medians of |log10 residual|; also arrays"""
    rows=np.array(load_rot(name))
    R,V,e,Vg,Vd,Vb=[rows[:,i] for i in range(6)]
    gbar=(Vg*np.abs(Vg)+UD*Vd*np.abs(Vd)+UB*Vb*np.abs(Vb))/R*CONV
    gobs=V**2/R*CONV
    ok=(R>0)&(V>0)&(gbar>0)
    if errcut>0: ok&=(e/np.where(V>0,V,1)<errcut)
    gbar,gobs=gbar[ok],gobs[ok]
    if len(gbar)==0: return 0,np.array([]),np.array([])
    grar=gbar/(1-np.exp(-np.sqrt(gbar/GD)))
    rr=np.abs(np.log10(gobs)-np.log10(grar))
    rn=np.abs(np.log10(gobs)-np.log10(gbar))
    return len(gbar),rr,rn
CUTS={
 'PRIMARY Q<3,i>=30,>=5pts':      dict(qmax=2,imin=30,minpts=5,ec=0),
 'S1 Q<3,i>=30,>=1pt':            dict(qmax=2,imin=30,minpts=1,ec=0),
 'S2 Q<3,i>=30,errV/V<0.1,>=5pts':dict(qmax=2,imin=30,minpts=5,ec=0.1),
 'S3 all175,>=1pt':               dict(qmax=3,imin=0,minpts=1,ec=0),
 'S4 C141a allQ,errV/V<0.1,>=5pts':dict(qmax=3,imin=0,minpts=5,ec=0.1),
 'S5 C141b allQ,i>=40,errV/V<0.1,>=1pt':dict(qmax=3,imin=40,minpts=1,ec=0.1),
 'S6 Q<3,i>=40,>=1pt':            dict(qmax=2,imin=40,minpts=1,ec=0),
 'S7 Q<3,i>=45,>=1pt':            dict(qmax=2,imin=45,minpts=1,ec=0),
}
cache={}
out=[]
for cname,c in CUTS.items():
    per=[]; pooledR=[]; pooledN=[]
    for n,v in t.items():
        if v['Q']>c['qmax'] or v['Inc']<c['imin']: continue
        key=(n,c['ec'])
        if key not in cache: cache[key]=gal(n,c['ec'])
        k,rr,rn=cache[key]
        if k<c['minpts']: continue
        per.append((n,k,float(np.median(rr)),float(np.median(rn))))
        pooledR+=list(rr); pooledN+=list(rn)
    N=len(per)
    cnt=sum(1 for _,_,a,b in per if a<b)
    ties=sum(1 for _,_,a,b in per if a==b)
    mR=statistics.median(a for _,_,a,_ in per); mN=statistics.median(b for _,_,_,b in per)
    meanR=float(np.mean([a for _,_,a,_ in per])); meanN=float(np.mean([b for _,_,_,b in per]))
    pR=float(np.median(pooledR)); pN=float(np.median(pooledN))
    ok_cnt=abs(cnt-137)<=3
    ok_N=abs(N-141)<=10   # 'about 141' (my operationalisation, stated here)
    ok_R=abs(mR-0.080755)/0.080755<=0.10
    ok_N2=abs(mN-0.484675)/0.484675<=0.10
    verdict='REPRODUCED' if (ok_cnt and ok_N and ok_R and ok_N2) else 'NOT REPRODUCED'
    d=dict(cut=cname,N=N,count_rar_lower=cnt,ties=ties,median_err_rar=mR,median_err_newt=mN,mean_err_rar=meanR,mean_err_newt=meanN,
           pooled_median_rar=pR,pooled_median_newt=pN,npoints=len(pooledR),
           ok_count=ok_cnt,ok_N=ok_N,ok_medRAR=ok_R,ok_medNewt=ok_N2,verdict=verdict)
    out.append(d)
    print(json.dumps(d))
    if cname.startswith('PRIMARY'):
        json.dump(per,open('q02_primary_per_galaxy.json','w'),indent=0)
        # list galaxies where Newton wins
        print('  PRIMARY galaxies where RAR NOT lower:',[(n,round(a,4),round(b,4)) for n,k,a,b in per if not a<b])
json.dump(out,open('q02_results.json','w'),indent=1)

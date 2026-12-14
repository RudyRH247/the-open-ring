import glob, os, math, itertools, json
import numpy as np
from sparc_common import load_table
KPC=3.0856776e19
CONV=1e6/KPC   # (km/s)^2/kpc -> m/s^2
GD=1.2e-10
YD,YB=0.5,0.7
tab=load_table()
data={}
for f in glob.glob('data/rotmod/*_rotmod.dat'):
    name=os.path.basename(f)[:-11]
    arr=np.loadtxt(f,comments='#')
    data[name]=arr
assert set(data)==set(tab), (set(data)^set(tab))
def galaxy_err(arr, errcut):
    R,V,eV,Vg,Vd,Vb=[arr[:,i] for i in range(6)]
    ok=(R>0)&(V>0)
    if errcut: ok&=(eV/np.where(V>0,V,1)<errcut)
    gb=(Vg*np.abs(Vg)+YD*Vd*np.abs(Vd)+YB*Vb*np.abs(Vb))/np.where(R>0,R,1)*CONV
    ok&=gb>0
    if ok.sum()==0: return None
    gb=gb[ok]; go=(V[ok]**2/R[ok])*CONV
    grar=gb/(1-np.exp(-np.sqrt(gb/GD)))
    return float(np.median(np.abs(np.log10(go/grar)))), float(np.median(np.abs(np.log10(go/gb)))), int(ok.sum())
def run(qmax,incmin,errcut,minpts):
    rar=[];new=[];names=[]
    for n,g in tab.items():
        if g['Q']>qmax or g['inc']<incmin: continue
        r=galaxy_err(data[n],errcut)
        if r is None or r[2]<minpts: continue
        rar.append(r[0]);new.append(r[1]);names.append(n)
    rar=np.array(rar);new=np.array(new)
    return dict(qmax=qmax,incmin=incmin,errcut=errcut,minpts=minpts,n=len(names),count=int((rar<new).sum()),
        med_rar=float(np.median(rar)),med_new=float(np.median(new)),names=names,rar=rar.tolist(),new=new.tolist())
def verdict(r):
    return (abs(r['count']-137)<=3 and abs(r['med_rar']/0.080755-1)<=0.10 and abs(r['med_new']/0.484675-1)<=0.10)
if __name__=='__main__':
    p=run(2,30,0,1)
    print('PRIMARY',{k:v for k,v in p.items() if k not in('names','rar','new')},'REPRODUCED' if verdict(p) else 'NOT REPRODUCED')
    json.dump(p,open('q02_primary_per_galaxy.json','w'))
    losers=[(n,a,b) for n,a,b in zip(p['names'],p['rar'],p['new']) if a>=b]
    print('galaxies where RAR not better:',[(n,round(a,3),round(b,3)) for n,a,b in losers])
    rows=[]
    for q,inc,ec,mp in itertools.product((2,3),(30,35,40,45,50),(0,0.10),(1,5)):
        r=run(q,inc,ec,mp); r['verdict']=verdict(r)
        rows.append(r)
    print('Q<= inc>= errcut minpts |   n count  medRAR  medNewt  verdict')
    for r in rows:
        flag=' <-- n=141 (post hoc)' if r['n']==141 else ''
        print(f"{r['qmax']:>3} {r['incmin']:>5} {r['errcut']:>5} {r['minpts']:>3} | {r['n']:>4} {r['count']:>4} {r['med_rar']:.6f} {r['med_new']:.6f} {'REPRODUCED' if r['verdict'] else 'NOT'}{flag}")
    json.dump([{k:v for k,v in r.items() if k not in('names','rar','new')} for r in rows],open('q02_grid.json','w'),indent=1)

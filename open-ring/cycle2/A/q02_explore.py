# EXPLORATORY (post-hoc, not preregistered): why does the Newtonian median match exactly under Q<=3, inc>=30, errV/V<0.1 ?
import numpy as np
from q02_rar import *
r=run(3,30,0.10,1)
print('cut Q<=3 inc>=30 errV/V<0.1 minpts1: n',r['n'],'count',r['count'],'med_rar',round(r['med_rar'],6),'med_new',round(r['med_new'],6))
rar=np.array(r['rar']);new=np.array(r['new'])
print('  RAR median / claimed =',r['med_rar']/0.080755,' Newt median / claimed =',r['med_new']/0.484675)
print('  mean per-galaxy errors RAR/Newt:',rar.mean(),new.mean())
# pooled point-level
pts_r=[];pts_n=[];npts=0
for n in r['names']:
    a=data[n]; R,V,eV,Vg,Vd,Vb=[a[:,i] for i in range(6)]
    ok=(R>0)&(V>0)&(eV/np.where(V>0,V,1)<0.1)
    gb=(Vg*np.abs(Vg)+YD*Vd*np.abs(Vd)+YB*Vb*np.abs(Vb))/np.where(R>0,R,1)*CONV
    ok&=gb>0; gb=gb[ok]; go=V[ok]**2/R[ok]*CONV
    gr=gb/(1-np.exp(-np.sqrt(gb/GD)))
    pts_r+=list(np.abs(np.log10(go/gr))); pts_n+=list(np.abs(np.log10(go/gb)))
print('  pooled points',len(pts_r),'median pooled RAR',np.median(pts_r),'median pooled Newt',np.median(pts_n))
# galaxies where per-galaxy RAR err < Newt for this cut, number with tie
print('  ties:',int((rar==new).sum()))
# which galaxy-level cuts give count 137?

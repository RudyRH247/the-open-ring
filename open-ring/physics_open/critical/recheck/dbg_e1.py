import sys, numpy as np
sys.path.insert(0,'A'); sys.path.insert(0,'B')
import importlib.util
def imp(name,path):
    s=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A=imp('Amod','A/crit_recheck_A.py'); B=imp('Bmod','B/crit_recheck_B.py')
from scipy import optimize
rowsA=A.rows_for('q5hi',5); rowsB=B.load_rows('q5hi',5)
grid=np.array([1.0580,1.0584,1.0586,1.0588,1.0590,1.0594])
Lmin=24; Ls=sorted({r['L'] for r in rowsA if r['L']>=Lmin})
UA=[];EA=[];UB=[];EB=[]
for L in Ls:
    u,e=A.quad_fit(rowsA,L,'ups',grid); UA.append(u);EA.append(e)
    u,e=B.quad_on_grid(rowsB,L,'ups',grid); UB.append(u);EB.append(e)
UA,EA,UB,EB=map(np.array,(UA,EA,UB,EB))
print('max diff U',abs(UA-UB).max(),'max diff E',abs(EA-EB).max())
# brute force scipy per beta
t=2*np.log(np.array(Ls,float))
for k,b in enumerate(grid):
    f=lambda C: np.sum(((UA[:,k]-2/(np.pi*b)*(1+1/(t+C)))/EA[:,k])**2)
    res=optimize.minimize_scalar(f,bounds=(-t.min()+0.05,200),method='bounded',options={'xatol':1e-9})
    cs=np.linspace(-4,100,20001); fv=[f(c) for c in cs]; j=int(np.argmin(fv))
    c2A,CA=A.wm_chi2_min(Ls,UA[:,[k]],EA[:,[k]],np.array([b]))
    c2B,CB=B.e1_curve(Ls,UB[:,[k]],EB[:,[k]],np.array([b]))
    print(b,'brute-force grid min',round(fv[j],4),'at C',round(cs[j],3),'| bounded Brent',round(res.fun,4),round(res.x,3),'| A',round(float(c2A[0]),4),round(float(CA[0]),3),'| B',round(float(c2B[0]),4),CB[0])

print('--- B internals at beta=1.0590')
k=4; b=grid[k]; Lsl=Ls
c2,Cb=B.e1_curve(Ls,UB[:,[k]],EB[:,[k]],np.array([b]))
t=2*np.log(np.array(Ls,float))[:,None]; a=2/(np.pi*b)
for C in (-1.5,-1.265,-1.0,0.0):
    print(C, float(np.sum(((UB[:,[k]]-a*(1+1/(t+C)))/EB[:,[k]])**2)))
cg=B.CGRID; print(cg[:6], len(cg))
t3=2*np.log(np.array(Ls,float))[:,None,None]; a3=(2/(np.pi*np.array([b])))[None,:,None]
pred=a3*(1+1/(t3+cg[None,None,:])); c2f=(((UB[:,[k]][:,:,None]-pred)/EB[:,[k]][:,:,None])**2).sum(axis=0)
j=int(np.argmin(c2f[0])); print('raw scan min',c2f[0][j],cg[j],c2f[0][j-1],c2f[0][j+1])

"""Reconcile A, B(v2, corrected), B(v1, as first run) and the original for the critical folder. Runs after A and B finished."""
import json, math, sys, csv
import numpy as np
from scipy import stats
R='/workspace/physics_open_recheck/'
A=json.load(open(R+'A/out_crit_A.json')); B=json.load(open(R+'B/out_crit_B.json')); B1=json.load(open(R+'B/out_crit_B_v1.json'))
O=json.load(open('/workspace/physics_open/critical/results/analysis.json'))
def se(n): return 1/math.sqrt(2*(n-1))
NBOOT={'A':300,'B':400,'O':200,'A2':60,'B2':60,'O2':100}
out=[]; mism=[]
def row(sec,key,a,b,o,tab,tao,tbo,b1=None):
    r=dict(section=sec,key=key,A=a,B=b,orig=o,B_v1=b1,tol_AB=tab,tol_Aorig=tao,tol_Borig=tbo)
    f=lambda x,y,t: (x is None or y is None) or abs(x-y)<=t
    r['AB_ok']=f(a,b,tab); r['Aorig_ok']=f(a,o,tao); r['Borig_ok']=f(b,o,tbo)
    out.append(r)
    if not (r['AB_ok'] and r['Aorig_ok'] and r['Borig_ok']): mism.append(r)
for t in ['q5hi','xy']:
    a,b,o,b1=A[t],B[t],O[t],B1[t]
    for L in ['16','24','32','48']:
        row(t+' E1 Lmin='+L,'betac',a['E1'][L]['betac'],b['E1'][L]['betac'],o['E1'][L]['betac'],1e-4,1e-4,1e-4,b1['E1'][L]['betac'])
        row(t+' E1 Lmin='+L,'chi2_min',a['E1'][L]['chi2'],b['E1'][L]['chi2'],o['E1'][L]['chi2'],0.05,0.05,0.05,b1['E1'][L]['chi2'])
        tol=lambda n1,n2,v: 3*math.hypot(se(n1),se(n2))*abs(v)
        row(t+' E1 Lmin='+L,'stat(boot SD)',a['E1'][L]['stat'],b['E1'][L]['stat'],o['E1'][L]['stat'],tol(300,400,a['E1'][L]['stat']),tol(300,200,a['E1'][L]['stat']),tol(400,200,b['E1'][L]['stat']),b1['E1'][L]['stat'])
    for k in ['betac','stat','sys','tot']:
        v=a['E1_final'][k]
        tl={'betac':1e-4,'sys':1.5e-4,'stat':3*math.hypot(se(300),se(400))*v,'tot':3*math.hypot(se(300),se(400))*v+1.5e-4}[k]
        tla={'betac':1e-4,'sys':1.5e-4,'stat':3*math.hypot(se(300),se(200))*v,'tot':3*math.hypot(se(300),se(200))*v+1.5e-4}[k]
        tlb={'betac':1e-4,'sys':1.5e-4,'stat':3*math.hypot(se(400),se(200))*v,'tot':3*math.hypot(se(400),se(200))*v+1.5e-4}[k]
        row(t+' E1_final(Lmin=32; sys over 16,24,48)',k,a['E1_final'][k],b['E1_final'][k],o['E1_final'][k],tl,tla,tlb,b1['E1_final'][k])
    for L in ['24','32','48']:
        row(t+' E2 Lmin='+L,'betac',a['E2'][L]['betac'],b['E2'][L]['betac'],o['E2'][L]['betac'],1e-4,1e-4,1e-4,b1['E2'][L]['betac'])
        row(t+' E2 Lmin='+L,'chi2',a['E2'][L]['chi2'],b['E2'][L]['chi2'],o['E2'][L]['chi2'],0.01,0.01,0.01,b1['E2'][L]['chi2'])
    row(t+' E2 Lmin=16 (not in original)','betac',a['E2']['16']['betac'],b['E2']['16']['betac'],None,1e-4,1e-4,1e-4,b1['E2']['16']['betac'])
    for k in ['betac','stat','sys']:
        pass
# Ising
for L in A['ising']['crossings_L_2L']:
    row('ising crossing (L,2L)','L='+L,A['ising']['crossings_L_2L'][L],B['ising']['crossings_L_2L'][L],O['ising']['crossings_L_2L'][L],2e-5,2e-5,2e-5)
for L in A['ising']['chi_over_L74_at_0p4407']:
    a=A['ising']['chi_over_L74_at_0p4407'][L][0]; b=B['ising']['chi_over_L74_at_0p4407'][L][0]; o=O['ising']['chi_over_L74_at_0p4407'][L][0]
    row('ising chi/L^1.75 @0.4407','L='+L,a,b,o,1e-6,1e-6,1e-6)
json.dump(dict(rows=out,mismatches=mism),open(R+'crit_reconcile.json','w'),indent=1,default=float)
print('comparisons',len(out),'rows with any mismatch',len(mism))
for m in mism: print(' MISMATCH',m['section'],m['key'],'A=%.6g B=%.6g orig=%s B_v1=%s'%(m['A'],m['B'],m['orig'],m['B_v1']),'AB_ok',m['AB_ok'],'Ao',m['Aorig_ok'],'Bo',m['Borig_ok'])
# ---------------- verdicts (computed per implementation) ----------------
def verdicts(X,name):
    v={}
    xy=X['xy']['E1_final']; v['C0.4_xy_E1']=xy['betac']; v['C0.4_dev_from_1.11996']=xy['betac']-1.11996; v['C0.4_pass(|dev|<=0.0015)']=abs(xy['betac']-1.11996)<=0.0015
    v['C0.4_dev_in_sigma_tot']=(xy['betac']-1.11996)/xy['tot']
    cr=X['ising']['crossings_L_2L']; bc=X['ising']['betac_exact']
    v['C0.3a_crossing_devs_L>=16']={L:cr[L]-bc for L in cr if int(L)>=16}; v['C0.3a_pass(all<=0.002)']=all(abs(cr[L]-bc)<=0.002 for L in cr if int(L)>=16)
    sc=X['ising']['chi_over_L74_at_0p4407']; vals=[sc[L][0] for L in sc if 32<=int(L)<=128]; errs=[sc[L][1] for L in sc if 32<=int(L)<=128]
    v['C0.3b_chi/L1.75_L32-128']=vals; v['C0.3b_maxmin_spread']=max(vals)/min(vals)-1
    w=[1/e**2 for e in errs]; m=sum(wi*x for wi,x in zip(w,vals))/sum(w); c2=sum(wi*(x-m)**2 for wi,x in zip(w,vals)); v['C0.3b_constfit_chi2/dof']=(c2,len(vals)-1,float(stats.chi2.sf(c2,len(vals)-1)))
    v['C0.3b_pass_literal(spread<=3%)']=v['C0.3b_maxmin_spread']<=0.03
    U=X['q5hi']['upsilon']; Ls=[32,48,64,96,128,192,256]
    for b in ('1.0400','1.0450'):
        seq=[U['%d@%s'%(L,b)] for L in Ls]; v['H1a_ups(%s)'%b]=[round(s[0],4) for s in seq]
        v['H1a_strictly_decreasing(%s)'%b]=all(seq[i+1][0]<seq[i][0] for i in range(len(seq)-1))
    u32,u256=U['32@1.0400'][0],U['256@1.0400'][0]; v['H1a_L256/L32_at_1.040']=u256/u32; v['H1a_L256<0.5*L32']=u256<0.5*u32
    c2dof=X['q5hi']['E1_chi2_min_over_beta_per_dof']; v['H1b_E1_chi2/dof_Lmin32']=c2dof; v['H1b_pass(<2)']=c2dof<2
    seq=[U['%d@1.0400'%L] for L in (64,96,128,192,256)]; wv=[1/s[1]**2 for s in seq]; mm=sum(w_*s[0] for w_,s in zip(wv,seq))/sum(wv); cc=sum(w_*(s[0]-mm)**2 for w_,s in zip(wv,seq))
    v['H1_nonBKT_const_L>=64_at_1.040']=dict(mean=mm,chi2=cc,dof=4,Q=float(stats.chi2.sf(cc,4)))
    bkt=v['H1a_strictly_decreasing(1.0400)'] and v['H1a_strictly_decreasing(1.0450)'] and v['H1a_L256<0.5*L32'] and v['H1b_pass(<2)']
    nonbkt=v['H1_nonBKT_const_L>=64_at_1.040']['Q']>=0.05
    v['H1_verdict_literal']='BKT supported' if bkt else ('non-BKT supported (clause 1; Q>=0.05 is my operationalisation of "constant within errors")' if nonbkt else 'inconclusive')
    e=X['q5hi']['E1_final']; s=e['tot']; bcv=e['betac']
    v['H2_E1']=(bcv,s); v['H2_|bc-1.0556|/sig']=abs(bcv-1.0556)/s; v['H2_|bc-1.0505|/sig']=abs(bcv-1.0505)/s
    if abs(bcv-1.0556)<2*s and abs(bcv-1.0505)>3*s: h2='favours group B'
    elif abs(bcv-1.0505)<2*s and abs(bcv-1.0556)>3*s: h2='favours group A'
    else: h2='inconclusive'
    v['H2_verdict']=h2+(' (sigma_tot<=0.0015 met)' if s<=0.0015 else ' (sigma_tot>0.0015: not decisive)')
    for lab,k in (('E2_prereg_sys_16_24_48','E2_final_prereg_sys_16_24_48'),('E2_code_sys_24_48','E2_final_code_sys_24_48')):
        e2=X['q5hi'][k]; s2=math.hypot(e2['stat'],e2['sys']); v['E1_vs_E2_'+lab]=dict(E2=e2['betac'],sig=s2,diff_in_sigma=abs(bcv-e2['betac'])/math.hypot(s,s2),tension=abs(bcv-e2['betac'])/math.hypot(s,s2)>3)
    return v
print()
res={}
for nm,X in (('A',A),('B_v2',B),('B_v1',B1)):
    res[nm]=verdicts(X,nm)
json.dump(res,open(R+'crit_verdicts.json','w'),indent=1,default=float)
# original-values verdict (from original analysis.json + committed csv for upsilon)
for nm in ('A','B_v2','B_v1'):
    print('=====',nm)
    for k,v in res[nm].items(): print('  ',k,':',v)

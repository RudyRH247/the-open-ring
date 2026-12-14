"""Reconcile A, B and the original for the conjecture folder. Written after A and B finished; reads their JSON outputs only."""
import json, math
R='/workspace/physics_open_recheck/'
A=json.load(open(R+'A/out_conj_A.json')); B=json.load(open(R+'B/out_conj_B.json'))
Of=json.load(open(R+'orig_conj_full/results/summary.json')); Of128=json.load(open(R+'orig_conj_full/results/summary_Lmax128.json'))
Os=json.load(open('/workspace/physics_open/conjecture/results/summary.json')); Os128=json.load(open('/workspace/physics_open/conjecture/results/summary_Lmax128.json'))
Or=json.load(open(R+'orig_conj_interim/results/summary.json')); Or128=json.load(open(R+'orig_conj_interim/results/summary_Lmax128.json'))
ORIG={'full_all':(Of,'rerun of original analyze.py, nboot=500, on current raw'),'full_L128':(Of128,'same, L<=128'),
      'interim_all':(Os,'committed results/summary.json (nboot=100, 11-28 12:04)'),'interim_L128':(Os128,'committed summary_Lmax128.json')}
def se(n): return 1/math.sqrt(2*(n-1))
def get_o(o,k):
    m={'theta':'theta','df':'df','D':'D','Q_theta':'Q_theta','Q_df':'Q_df','lmin_theta':'lmin_theta','lmin_df':'lmin_df',
       's_theta_stat':'s_theta_stat','s_df_stat':'s_df_stat','s_D_stat':'s_D_stat','s_theta_sys':'s_theta_sys','s_df_sys':'s_df_sys','s_D_sys':'s_D_sys',
       's_theta_tot':'s_theta_tot','s_df_tot':'s_df_tot','s_D_tot':'s_D_tot','D_split':'D_split','s_D_split':'s_D_split','H1':'H1','H2':'H2','H3':'H3','H4':'H4'}
    if k=='theta_sec': return o['secondary']['theta'][0]
    if k=='df_sec': return o['secondary']['df'][0]
    return o[m[k]]
POINT=['theta','df','D','theta_sec','df_sec','Q_theta','Q_df','D_split','s_D_split','s_theta_sys','s_df_sys','s_D_sys']
EXACT=['lmin_theta','lmin_df','H1','H2','H3','H4']
BOOT=['s_theta_stat','s_df_stat','s_D_stat']; TOT=['s_theta_tot','s_df_tot','s_D_tot']
rows=[]; mism=[]
def cmp(var,key,a,b,o,kind,tol_ab,tol_ao,tol_bo):
    def ok(x,y,t): 
        if isinstance(x,str) or isinstance(y,str): return x==y
        return abs(x-y)<=t
    r=dict(variant=var,key=key,A=a,B=b,orig=o,tol_AB=tol_ab,tol_Aorig=tol_ao,AB_ok=ok(a,b,tol_ab),Aorig_ok=ok(a,o,tol_ao),Borig_ok=ok(b,o,tol_bo))
    if isinstance(a,(int,float)): r['AminusB']=a-b; r['Aminusorig']=a-o; r['Bminusorig']=b-o
    rows.append(r)
    if not (r['AB_ok'] and r['Aorig_ok'] and r['Borig_ok']): mism.append(r)
for var in ['full_all','full_L128','interim_all','interim_L128']:
    a,b=A[var],B[var]; o,_=ORIG[var]; nA,nB,nO=a['n_boot'],b['n_boot'],o['n_boot']
    for k in POINT:
        cmp(var,k,a[k],b[k],get_o(o,k),'point',1e-6,1e-6,1e-6)
    for k in EXACT: cmp(var,k,a[k],b[k],get_o(o,k),'exact',0,0,0)
    tolf=lambda n1,n2,v: 3*math.hypot(se(n1),se(n2))*abs(v)
    for k in BOOT:
        v=get_o(o,k); cmp(var,k,a[k],b[k],v,'boot',tolf(nA,nB,a[k]),tolf(nA,nO,a[k]),tolf(nB,nO,b[k]))
    for k,ks,kb in zip(TOT,['s_theta_sys','s_df_sys','s_D_sys'],BOOT):
        v=get_o(o,k); fa=a[kb]/a[k]
        cmp(var,k,a[k],b[k],v,'tot',tolf(nA,nB,a[kb])*fa,tolf(nA,nO,a[kb])*fa,tolf(nB,nO,b[kb])*fa)
    for L in a['counts']: 
        assert a['counts'][L]==b['counts'][L]==o['counts'][L],(var,L)
json.dump(dict(rows=rows,mismatches=mism),open(R+'conj_reconcile.json','w'),indent=1)
print('total comparisons',len(rows),'rows with any mismatch',len(mism))
for m in mism: print(m['variant'],m['key'],'A=%s B=%s orig=%s'%(m['A'],m['B'],m['orig']),'tolAB',m['tol_AB'],'ABok',m['AB_ok'],'Ao',m['Aorig_ok'],'Bo',m['Borig_ok'])
for var in ['full_all','full_L128','interim_all','interim_L128']:
    a,b=A[var],B[var]; o,_=ORIG[var]
    print('\n==',var,'counts',a['counts'])
    for k in ['theta','df','D','s_D_stat','s_D_sys','s_D_tot','s_theta_tot','s_df_tot','lmin_theta','lmin_df','Q_theta','Q_df','D_split','s_D_split','H1','H2','H3','H4']:
        print('  %-12s A=%-24s B=%-24s orig=%s'%(k,a[k],b[k],get_o(o,k)))
    print('  H3 stats A',a['H3_stats'],' z H1/H2/H4 A',round(a['H1_z'],3),round(a['H2_z'],3),round(a['H4_z'],3))
    print('  reselect-Lmin boot sD: A',a['s_D_stat_reselectLmin'],'B',b['s_D_stat_reselectLmin'],'frac changed A',a['frac_boot_lmin_changed'],'B',b['frac_boot_lmin_changed'],'rule met',a['lmin_rule_met'])
    print('  secondary th/df A',a['theta_sec'],a['df_sec'],'B',b['theta_sec'],b['df_sec'])

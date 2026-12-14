import json, math, numpy as np
R='/workspace/physics_open_recheck/'
A=json.load(open(R+'A/out_crit_A.json'))['TN']; B=json.load(open(R+'B/out_crit_B.json'))['TN']
O5=json.load(open('/workspace/physics_open/critical/results/tn/q5_analysis.json'))
def show(name):
    a,b=A[name],B[name]
    print('=====',name)
    for t in a['crossings']:
        ca,cb=a['crossings'][t],b['crossings'][t]
        print(' crossings',t,'A:',[(c['chi1'],c['chi2'],round(c['beta_star'],5),round(c['lnxi'],3)) for c in ca])
        print('           ',t,'B:',[(c['chi1'],c['chi2'],round(c['beta_star'],5),round(c['lnxi'],3)) for c in cb])
        if len(ca)==len(cb):
            print('   max|dbeta*| A-B =',max(abs(x['beta_star']-y['beta_star']) for x,y in zip(ca,cb)),' max|dlnxi|=',max(abs(x['lnxi']-y['lnxi']) for x,y in zip(ca,cb)))
        else: print('   !! different number of crossings A',len(ca),'B',len(cb))
    fa={(f['target'],f['form'],f['npairs']):f for f in a['fits']}; fb={(f['target'],f['form'],f['npairs']):f for f in b['fits']}
    for k in sorted(set(fa)|set(fb)):
        x,y=fa.get(k),fb.get(k)
        print('  fit',k,'A',None if not x else (round(x['betac'],5),x['err']),'B',None if not y else (round(y['betac'],5),y['err']))
def central(X):
    fs=[f for f in X['fits']]; c=[f for f in fs if f['target']=='T1' and f['form']=='X1' and f['npairs']==4]
    if not c: return None
    c=c[0]; vals=[f['betac'] for f in fs]
    sysv=max(abs(v-c['betac']) for v in vals); stat=c['err']
    return dict(betac=c['betac'],stat=stat,sys=sysv,tot=math.hypot(stat,sysv) if math.isfinite(stat) else float('nan'),n_variants=len(fs),range=(min(vals),max(vals)))
for n in ('q5','q8','ising_fine'): show(n)
print('\n=== stale committed q5_analysis.json crossings (T0):',[(c['chi1'],c['chi2'],round(c['beta_star'],4)) for c in O5['crossings']['T0']])
for nm,X in (('A',A),('B',B)):
    print('\n',nm,'q5 central/sigma:',central(X['q5']))
    print(' ',nm,'q8 central:',central(X['q8']))
    f=[f for f in X['ising_fine']['fits'] if f['form']=='P1' and f['npairs']==3]; print(' ',nm,'ising_fine P1:',f)
# V4 on q5.jsonl
rows=[json.loads(l) for l in open('/workspace/physics_open/critical/results/tn/q5.jsonl')]
d={(round(r['beta'],6),r['chi']):r for r in rows}; betas=sorted({k[0] for k in d}); chis=sorted({k[1] for k in d})
bad=[(b,c1,c2) for b in betas for c1,c2 in zip(chis,chis[1:]) if (b,c1) in d and (b,c2) in d and not d[(b,c2)]['m']<d[(b,c1)]['m']]
print('\nV4a: |m| decreasing with chi at every beta (q5):', 'PASS' if not bad else ('FAIL at %s'%bad[:5]), '| betas',len(betas),'chis',chis)
dl=[abs(d[(b,96)]['lnlam']-d[(b,64)]['lnlam']) for b in betas if (b,96) in d and (b,64) in d]
print('V4b: free energy chi-converged <1e-8? max |lnlam(96)-lnlam(64)| =',max(dl),'min',min(dl),' -> ','PASS' if max(dl)<1e-8 else 'FAIL (note: lnlam=ln of dominant eigenvalue; test uses 64->96)')
print('xi at chi=96 range:',min(d[(b,96)]['xi'] for b in betas),max(d[(b,96)]['xi'] for b in betas))

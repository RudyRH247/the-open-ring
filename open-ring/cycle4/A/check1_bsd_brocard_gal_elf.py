
import json, csv, hashlib, statistics, random, math, sys
from fractions import Fraction
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
out={}
# ---- BSD
row=[json.loads(l) for l in open(B+'bsd/bsd_v2_N1001_2000.json.jsonl') if '"1320.n1"' in l][0]
out['bsd']={k:row[k] for k in ['omega_pari','omega_lmfdb','tam_pari','tam_lmfdb','tors_pari','sha_implied','sha_lmfdb','cond_pari','rank_an_pari','c_lead_pari','reg_lmfdb','verdict']}
out['bsd']['sha_formula']=row['c_lead_pari']*row['tors_pari']**2/(row['omega_pari']*row['reg_lmfdb']*row['tam_pari'])
out['bsd']['has_rootno']= [k for k in row if 'root' in k or 'ainv' in k]
# ---- Brocard
W=json.load(open(B+'open_equations/witnesses.json'))
out['broc_rows']=len(W)
def mr(n):
    if n<2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def jac(a,n):
    a%=n; t=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): t=-t
        a,n=n,a
        if a%4==3 and n%4==3: t=-t
        a%=n
    return t if n==1 else 0
L=10**15+10000
ns=[r[0] for r in W]
out['broc_n_range']=(min(ns),max(ns),len(set(ns)), ns==list(range(10**15+1,10**15+len(W)+1)))
byp={}
for n,p in W: byp.setdefault(p,[]).append(n)
fails=[]
for p,nl in byp.items():
    if not mr(p) or p<=L: fails.append(('prime/bound',p)); continue
    # (p-1)! = -1 mod p ; n! = -1 / prod_{k=n+1}^{p-1} k
    nl_s=sorted(set(nl),reverse=True); prod=1; k=p-1; res={}
    for n in nl_s:
        while k>n: prod=prod*k%p; k-=1
        res[n]=(-pow(prod,-1,p))%p
    for n in nl:
        if jac((res[n]+1)%p,p)!=-1: fails.append(('jac',n,p))
out['broc_fails']=len(fails); out['broc_fail_sample']=fails[:5]
# independent cross-check for 20 random rows using brute product from p-1 down (same route) -- also check small sanity Wilson on tiny primes
def slice_stats(a,b):
    ps=set(p for n,p in W[a-1:b]); return (len(ps),min(ps),max(ps))
out['slices']={str(s):slice_stats(*s) for s in [(1,1000),(1001,4000),(4001,7000),(7001,10000)]}
out['distinct_all']=slice_stats(1,len(W))
# ---- galaxies
G=list(csv.DictReader(open(B+'open_equations/galaxies.csv')))
r=[float(g['rar_abs_dex']) for g in G]; b=[float(g['baryons_abs_dex']) for g in G]
out['gal']=(len(G), sum(1 for x,y in zip(r,b) if x<y), statistics.median(r), statistics.median(b), [g['galaxy'] for g in G if float(g['rar_abs_dex'])>=float(g['baryons_abs_dex'])])
# ---- elf
def load(f):
    rows=list(csv.DictReader(open(B+'elf/'+f)))
    return [(x['id'],json.loads(x['program'])) for x in rows]
for f in ['submission_v13.csv','submission_v14.csv']:
    P=load(f); lens=[len(p) for _,p in P]
    def ops(sl):
        c={'+':0,'-':0,'*':0,'/':0,'other':0}
        for _,p in sl:
            for ins in p: c[ins[0] if ins[0] in c else 'other']+=1
        return c
    o1=ops(P[:100]); o2=ops(P[100:200])
    out[f]=dict(n=len(P),total=sum(lens),mn=min(lens),mx=max(lens),ids_sorted=[i for i,_ in P]==sorted(i for i,_ in P), first_id=P[0][0], id100=P[99][0], id101=P[100][0], id200=P[199][0],
      first100=dict(o1,tot=sum(lens[:100]),add=o1['+']+o1['-'],frac=(o1['+']+o1['-'])/sum(lens[:100])),
      r101_200=dict(o2,tot=sum(lens[100:200]),add=o2['+']+o2['-'],frac=(o2['+']+o2['-'])/sum(lens[100:200])),
      opchars=sorted(set(ins[0] for _,p in P for ins in p)), arity=sorted(set(len(ins) for _,p in P for ins in p)))
json.dump(out,open('/workspace/open-ring/cycle4/A/out1.json','w'),indent=1,default=str)
print(json.dumps(out,indent=1,default=str))


import json, csv, hashlib, random, statistics, sys, math
from fractions import Fraction
from sympy import isprime, jacobi_symbol, nextprime, prime, primepi, totient, binomial, fibonacci
csv.field_size_limit(10**9)
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
out={}
# ---- Brocard
W=json.load(open(B+'open_equations/witnesses.json'))
out['brocard_rows']=len(W)
ns=[r[0] for r in W]
out['brocard_n_range']=(min(ns),max(ns)); out['brocard_n_contig']= ns==list(range(10**15+1,10**15+10001))
L=10**15+10000
fails=[]; bygroup={}
for i,(n,p) in enumerate(W): bygroup.setdefault(p,[]).append((i,n))
primes_ok={p:isprime(p) for p in bygroup}
for p,lst in bygroup.items():
    if not primes_ok[p] or p<=L: fails.extend([(i,'notprime_or_small') for i,_ in lst]); continue
    lst.sort(key=lambda t:t[1])
    n0=lst[0][1]
    # n0! mod p via Wilson: (p-1)! = -1 ; n0! = -1 / prod_{k=n0+1}^{p-1} k
    prod=1
    for k in range(n0+1,p): prod=prod*k%p
    f=(-pow(prod,-1,p))%p
    cur=n0
    for i,n in lst:
        while cur<n:
            cur+=1; f=f*cur%p
        if jacobi_symbol((f+1)%p,p)!=-1: fails.append((i,'jacobi'))
out['brocard_fail']=len(fails); out['brocard_fail_sample']=fails[:5]
out['brocard_distinct_primes']=len(bygroup)
def slice_stats(a,b):
    ps=set(W[i][1] for i in range(a-1,b)); return (len(ps),min(ps),max(ps))
for a,b in [(1,1000),(1001,4000),(4001,7000),(7001,10000)]: out['brocard_slice_%d_%d'%(a,b)]=slice_stats(a,b)
# ---- R3 covering
sysR3=[(0,3),(0,5),(1,7),(2,9),(3,11),(5,15),(6,21),(7,25)]
M=math.lcm(*[m for _,m in sysR3]); cov=[x for x in range(M) if any(x%m==r for r,m in sysR3)]
out['R3']=(M,len(cov),str(Fraction(len(cov),M)),round(len(cov)/M,6),next(x for x in range(1,M+1) if not any(x%m==r for r,m in sysR3)))
# ---- Galaxies
G=list(csv.DictReader(open(B+'open_equations/galaxies.csv')))
rar=[float(g['rar_abs_dex']) for g in G]; bar=[float(g['baryons_abs_dex']) for g in G]
out['gal']=(len(G),sum(r<b for r,b in zip(rar,bar)),statistics.median(rar),statistics.median(bar))
out['gal_losers']=[g['galaxy'] for g in G if not float(g['rar_abs_dex'])<float(g['baryons_abs_dex'])]
# ---- Elf
def puz(path):
    P={}
    for r in csv.DictReader(open(path)):
        P[r['id']]=dict(st=json.loads(r['starting_values']),tg=json.loads(r['targets']),lim=int(r['value_limit']),R=int(r['registers']))
    return P
P=puz('/workspace/uploads/z2/puzzles.csv')
def valid(p,prog):
    R=p['R']; reg=list(p['st'])+[None]*(R-len(p['st'])); seen=set(p['st'])
    if len(prog)>4096: return 'long'
    for k,(op,a,b,d) in enumerate(prog):
        if not all(isinstance(x,int) and 0<=x<R for x in (a,b,d)): return 'reg%d'%k
        x,y=reg[a],reg[b]
        if x is None or y is None: return 'undef%d'%k
        if op=='+': v=x+y
        elif op=='-': v=x-y
        elif op=='*': v=x*y
        elif op=='/':
            if y==0 or x%y: return 'div%d'%k
            v=x//y
        else: return 'op%d'%k
        if v<1 or v>p['lim']: return 'range%d'%k
        reg[d]=v; seen.add(v)
    m=[t for t in p['tg'] if t not in seen]
    return 'miss%d'%len(m) if m else 'ok'
for name in ['v13','v14']:
    rows=list(csv.reader(open(B+'elf/submission_%s.csv'%name,newline='')))
    hdr=rows[0]; rows=rows[1:]
    progs=[(i,json.loads(c)) for i,c in rows]
    lens=[len(p) for _,p in progs]
    def ops(sl):
        c={'+':0,'-':0,'*':0,'/':0}
        for _,p in sl:
            for ins in p: c[ins[0]]+=1
        return c
    c1=ops(progs[:100]); c2=ops(progs[100:200])
    v=[valid(P[i],p) if i in P else 'nopuz' for i,p in progs]
    out[name]=dict(hdr=hdr,n=len(progs),total=sum(lens),min=min(lens),max=max(lens),ids_ok=[i for i,_ in progs[:1]]+[progs[99][0],progs[100][0],progs[199][0]],
      first100=(sum(lens[:100]),c1,c1['+']+c1['-'],round((c1['+']+c1['-'])/sum(lens[:100]),6)),
      r101_200=(sum(lens[100:200]),c2,c2['+']+c2['-'],round((c2['+']+c2['-'])/sum(lens[100:200]),6)),
      valid_ok=v.count('ok'),invalid=[(progs[k][0],x) for k,x in enumerate(v) if x!='ok'][:5],
      puz_cover=len(set(i for i,_ in progs)&set(P)), npuz=len(P))
# per-program diff
a=[json.loads(c) for _,c in list(csv.reader(open(B+'elf/submission_v13.csv',newline='')))[1:]]
b=[json.loads(c) for _,c in list(csv.reader(open(B+'elf/submission_v14.csv',newline='')))[1:]]
out['v13_v14_diff']=dict(changed=sum(x!=y for x,y in zip(a,b)),shorter=sum(len(y)<len(x) for x,y in zip(a,b)),longer=sum(len(y)>len(x) for x,y in zip(a,b)),delta=sum(len(x) for x in a)-sum(len(y) for y in b))
# ---- ledger prefix hash
txt=open(B+'collective/LEDGER.md','rb').read()
idx=txt.find(b'## VL-20261213-0017')
out['ledger_prefix_hash']=hashlib.sha256(txt[:idx]).hexdigest()
out['ledger_prefix_hash_strip']=hashlib.sha256(txt[:idx].rstrip()+b'\n').hexdigest()
# ---- ledger_ab
J=json.load(open(B+'ledger_ab/results.json'))
rows=J['rows']; A={r['task']:r for r in rows if r['arm']=='A'}; Bm={r['task']:r for r in rows if r['arm']=='B'}
tasks=sorted(A)
ratios=[Bm[t]['duration_s']/A[t]['duration_s'] for t in tasks]
out['ab']=dict(ntasks=len(tasks),nrows=len(rows),A_s=sum(A[t]['duration_s'] for t in tasks),B_s=sum(Bm[t]['duration_s'] for t in tasks),
  A_steps=sum(A[t]['steps'] for t in tasks),B_steps=sum(Bm[t]['steps'] for t in tasks),
  A_correct=sum(A[t]['verdict']==A[t]['claim_true'] for t in tasks),B_correct=sum(Bm[t]['verdict']==Bm[t]['claim_true'] for t in tasks),
  ntrue=sum(A[t]['claim_true'] for t in tasks),
  false_end_A=sum(A[t]['verdict'] and not A[t]['claim_true'] for t in tasks),false_end_B=sum(Bm[t]['verdict'] and not Bm[t]['claim_true'] for t in tasks),
  B_slower=sum(Bm[t]['duration_s']>A[t]['duration_s'] for t in tasks),med_ratio=statistics.median(ratios),
  outlier=[(t,A[t]['duration_s'],Bm[t]['duration_s']) for t in tasks if abs(A[t]['duration_s']-Bm[t]['duration_s'])>500],
  med_steps_ratio=statistics.median([Bm[t]['steps']/A[t]['steps'] for t in tasks]),
  p_reg=[Bm[t].get('p_registered') for t in tasks])
o=[t for t in tasks if abs(A[t]['duration_s']-Bm[t]['duration_s'])>500]
tt=[t for t in tasks if t not in o]
out['ab']['ratio_ex_outlier']=sum(Bm[t]['duration_s'] for t in tt)/sum(A[t]['duration_s'] for t in tt)
out['ab']['med_dur']=(statistics.median([A[t]['duration_s'] for t in tasks]),statistics.median([Bm[t]['duration_s'] for t in tasks]))
json.dump(out,open('/workspace/open-ring/cycle4/B/check1_out.json','w'),indent=1,default=str)
print(json.dumps(out,indent=1,default=str))

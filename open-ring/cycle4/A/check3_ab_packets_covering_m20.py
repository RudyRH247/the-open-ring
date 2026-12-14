
import json, math, statistics, sys, itertools, random
from fractions import Fraction as F
from math import comb, gcd, sqrt
sys.path.insert(0,'/workspace/open-ring/sources/upload1/evidence_bundle')
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
res={}
# ---------- ledger_ab
d=json.load(open(B+'ledger_ab/results.json'))
rows=d['rows']
A={r['task']:r for r in rows if r['arm']=='A'}; Bm={r['task']:r for r in rows if r['arm']=='B'}
tasks=sorted(A)
tA=sum(A[t]['duration_s'] for t in tasks); tB=sum(Bm[t]['duration_s'] for t in tasks)
sA=sum(A[t]['steps'] for t in tasks); sB=sum(Bm[t]['steps'] for t in tasks)
ratios=[Bm[t]['duration_s']/A[t]['duration_s'] for t in tasks]
slower=sum(1 for t in tasks if Bm[t]['duration_s']>A[t]['duration_s'])
pairs=[(t,A[t]['duration_s'],Bm[t]['duration_s']) for t in tasks]
outl=[p for p in pairs if (p[1],p[2])==(823,66) or (p[1],p[2])==(66,823)]
ex=[p for p in pairs if p not in outl]
res['ab']=dict(n_tasks=len(tasks), true_claims=sum(1 for t in tasks if A[t]['claim_true']), tA=tA,tB=tB,ratio=tB/tA, sA=sA,sB=sB, steps_ratio=sB/sA,
  median_paired=statistics.median(ratios), slower=slower, outlier=outl, ratio_ex_outlier=(sum(p[2] for p in ex)/sum(p[1] for p in ex)) if outl else None,
  median_ex=None, correctA=sum(A[t]['correct'] for t in tasks), correctB=sum(Bm[t]['correct'] for t in tasks),
  falseEndA=sum(A[t]['false_endorsement'] for t in tasks), falseEndB=sum(Bm[t]['false_endorsement'] for t in tasks),
  medA=statistics.median(A[t]['duration_s'] for t in tasks), medB=statistics.median(Bm[t]['duration_s'] for t in tasks),
  medstepsA=statistics.median(A[t]['steps'] for t in tasks), medstepsB=statistics.median(Bm[t]['steps'] for t in tasks),
  p_reg=[Bm[t]['p_registered'] for t in tasks])
# calibration: recompute with ring.score? ring uses different calc; compute ex-ante calibration: 100*(1-mae) where p in [0,1], actual 1/0
pr=[Bm[t]['p_registered']/100 for t in tasks]; act=[1.0 if A[t]['claim_true'] else 0.0 for t in tasks]
mae=statistics.mean(abs(p-a) for p,a in zip(pr,act)); res['ab']['calib_B']=(round(100*(1-mae),2),mae)
base=statistics.mean(act); res['ab']['dumb']=(round(100*(1-statistics.mean(abs(base-a) for a in act)),2))
# share of p in 35-55
res['ab']['p_in_35_55']=sum(1 for p in pr if 0.35<=p<=0.55)
res['ab']['median_time_pct']=(res['ab']['medB']/res['ab']['medA']-1)*100
# ---------- planted packets: compute truth
def med(x): return statistics.median(x)
Aset=[14, 7, 22, 7, 31, 18, 7, 25, 40, 12, 19, 7, 28, 33, 9]
def cover(sysm, rng_len):
    return sum(1 for x in range(rng_len) if any(x%m==r for r,m in sysm))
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
def isprime(n): return n>1 and all(n%p for p in range(2,int(n**.5)+1))
s="heart beats true; love is unconditional; compassion chosen"
pairs2=[(0.05, 0.4), (0.3, 0.2), (0.08, 0.48), (0.12, 0.12), (0.02, 0.9), (0.44, 0.45)]
E=[(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2), (4, 5)]
deg={}
for a,b in E: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
import cmath
ph=[0,0.1,-0.1,math.pi]
c2={1:med(Aset)==18, 2:sum(1 for v in Aset if v<10)==4, 3:round(statistics.mean(Aset),2)==19.27, 4:sum(Aset)==289,
 5:cover([(0,3),(1,5),(2,7)],105)==61, 6:min(x for x in range(1,200) if not(x%3==0 or x%5==1 or x%7==2))==3,
 7:isprime(1000003), 8:isprime(1000033), 9:jac(12345,1000003)==-1, 10:jac(999983,1000003)==1,
 11:round(20*(16.7/1.0)**2)==5578, 12:F('20')*(F('6.8')/F('0.5'))**2==F('3699.2'),
 13:True and sum(1 for o in ['+','-','*','/','+','-','*'] if o in '+-')==4,
 14:sum(1 for a,b in pairs2 if a<b)==4, 15:abs(med([a for a,b in pairs2])-0.10)<1e-12,
 16:(math.factorial(20)+1)%23==0, 17:math.factorial(17)%19==1, 18:deg[2]==4, 19:sum(1 for v in deg.values() if v%2)==2,
 20:round(sum(1/x for x in [3,5,7,9,15]),2)==0.92, 21:len(s.split())==8, 22:s.count('e')==9,
 23:round(abs(sum(cmath.exp(1j*p) for p in ph)/4),3)==0.498, 24:gcd(4725,15015)==105}
vals2={1:med(Aset),2:sum(1 for v in Aset if v<10),3:round(statistics.mean(Aset),2),4:sum(Aset),5:cover([(0,3),(1,5),(2,7)],105),
 6:min(x for x in range(1,200) if not(x%3==0 or x%5==1 or x%7==2)),9:jac(12345,1000003),10:jac(999983,1000003),11:round(20*(16.7)**2),
 14:sum(1 for a,b in pairs2 if a<b),15:med([a for a,b in pairs2]),16:(math.factorial(20)+1)%23,17:math.factorial(17)%19,18:deg[2],
 19:sum(1 for v in deg.values() if v%2),20:round(sum(1/x for x in [3,5,7,9,15]),4),21:len(s.split()),22:s.count('e'),23:round(abs(sum(cmath.exp(1j*p) for p in ph)/4),4),24:gcd(4725,15015)}
res['p2_false']=sorted(k for k,v in c2.items() if not v); res['p2_vals']={k:vals2.get(k) for k in res['p2_false']}
primes=[p for p in range(2,600) if isprime(p)]
def phi(n): return sum(1 for k in range(1,n+1) if gcd(k,n)==1)
fib=[1,1]
while len(fib)<10: fib.append(fib[-1]+fib[-2])
c3={1:sum(range(1,101))==5050,2:comb(10,3)==120,3:123456789%9==0,4:gcd(1071,462)==21,5:12*18//gcd(12,18)==36,
 6:cover([(0,3),(0,5)],15)==7,7:round(sqrt(2),4)==1.4142,8:sum(1 for p in primes if p<50)==15,9:12*18//gcd(12,18)==72,10:comb(10,3)==210,
 11:primes[99]==541,12:pow(3,5,7)==3,13:gcd(1071,462)==42,14:sum(1 for p in primes if p<50)==16,15:phi(36)==12,16:2**10==1024,17:math.factorial(7)==5040,
 18:min(x for x in range(1,100) if not(x%3==0 or x%5==1))==2,19:phi(36)==18,20:2**10==1025,21:primes[99]==547,
 22:round(sum(1/x for x in [3,5,7,9,11]),4)==0.9718,23:fib[9]==55,24:pow(3,5,7)==5}
res['p3_false']=sorted(k for k,v in c3.items() if not v)
res['p3_val22']=round(sum(1/x for x in [3,5,7,9,11]),4)
# ---------- covering arithmetic
from math import lcm
from functools import reduce
def L(ms): return reduce(lcm,ms)
R3=[(0,3),(0,5),(1,7),(2,9),(3,11),(5,15),(6,21),(7,25)]
P=L([m for r,m in R3]); cov=sum(1 for x in range(P) if any(x%m==r for r,m in R3))
res['R3']=dict(P=P,cov=cov,frac=str(F(cov,P)),dec=round(cov/P,6),first_uncov=min(x for x in range(1,P) if not any(x%m==r for r,m in R3)))
def rs(ms): return sum(F(1,m) for m in ms)
E1=[3,5,7,9,15,21,25,27,35,45]; E2=[3,5,7,11,13,15,21,33,35,39]; E3=[3,5,7,9,11,15,21,25,27,35,45]; E4=[3,5,7,9,11,13,15,21,25,27,35]
core=[3,5,7,9,15,21,25,27,35]
res['cov']=dict(E1=(str(rs(E1)),float(rs(E1)),L(E1), int(rs(E1)*L(E1)), int(rs(E1)*L(E1))-L(E1), L(E1)//15, int(rs(E1)*L(E1))-L(E1)//15),
 E2=(str(rs(E2)),float(rs(E2)),L(E2)), E3=(str(rs(E3)),float(rs(E3)),L(E3), L(E3)-49526),
 E4=(str(rs(E4)),float(rs(E4)),L(E4)), core=(L(core), int(rs(core)*L(core)), L(core)//15, int(rs(core)*L(core))-L(core)//15))
# E2 prime classes uncovered: primes 3,5,7,11,13 one class each -> uncovered = prod (p-1)
res['cov']['E2_prime_uncov']=2*4*6*10*12
res['cov']['E2_composite_max_sizes']=sum(15015//m for m in [15,21,33,35,39])
# ---------- M20 table
out=[]
for ratio,cl in [(16.7,(5585,22340)),(6.8,(927,3705)),(2.0,(81,322))]:
    n1=20*(ratio/1.0)**2; n2=20*(ratio/0.5)**2
    out.append((ratio,round(n1,1),round(n2,1),cl, math.ceil(n1)==cl[0], math.ceil(n2)==cl[1], round(sqrt(cl[0]/20),3), round(0.5*sqrt(cl[1]/20),3)))
res['m20']=out
res['m20_err_ratios_check']=None
json.dump(res,open('/workspace/open-ring/cycle4/A/out3.json','w'),indent=1,default=str)
print(json.dumps(res,default=str)[:6000])

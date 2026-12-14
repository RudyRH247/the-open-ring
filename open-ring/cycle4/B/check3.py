
import json, math, importlib.util, statistics
from fractions import Fraction
from sympy import isprime, jacobi_symbol, prime, primepi, totient, binomial, factorial, gcd, lcm
import cmath
B='/workspace/open-ring/sources/upload1/evidence_bundle/'
spec=importlib.util.spec_from_file_location('ring',B+'ring.py'); ring=importlib.util.module_from_spec(spec); spec.loader.exec_module(ring)
out={}
T=json.load(open(B+'elf/theory_log.json'))
for i in (0,9):
    e=T[i]; pb=e['predicted_by_id']; pb=pb if isinstance(pb,dict) else eval(pb)
    ab=e.get('actual_by_id'); ids=e.get('actual_ids')
    if ab is None and ids is not None: ab=dict(zip(ids,e['actual']))
    common=[k for k in pb if k in ab]
    out['tl%d'%i]=(len(common),ring.score_prediction([pb[k] for k in common],[ab[k] for k in common]))
r1,r16=2.535,2.4313
out['phase7_slope']=((r1/r16)**(1/4)-1, math.log(r16)/math.log((r1/r16)**(1/4)))
# BSD
import cypari2; pari=cypari2.Pari(); pari.allocatemem(2*10**9)
E=pari.ellinit([0,1,0,-77440,-8320480])
N=pari.ellglobalred(E)[0]
tors=pari.elltors(E)[0]
om=pari('E->2*abs(real(E.omega[1]))'.replace('E','x')) if False else None
per=E.omega()
w1,w2=per[0],per[1]
disc=E.disc()
# real period: if disc>0 two real components: Omega = 2*w1 (w1 real); generic: 2*|Re w1| as ledger says
omega=2*abs(float(pari.real(w1)))
fac=pari.factor(N)
tam=1; loc={}
for p in [int(x) for x in fac[0]]:
    lr=pari.elllocalred(E,p); loc[p]=int(lr[3]); tam*=int(lr[3])
an=pari.ellanalyticrank(E)
rootno=int(pari.ellrootno(E))
L=float(an[1]); reg=1.0
sha=L*int(tors)**2/(omega*reg*tam)
out['bsd']=dict(N=int(N),tors=int(tors),omega=omega,omega_w1=str(w1),disc_sign=int(pari.sign(disc)),tam=tam,loc=loc,rank=int(an[0]),L=L,root=rootno,sha=sha,j=str(E.j()))
# compute alternative period measure: real period via ellperiods / E.omega convention check: area / volume
out['bsd_omega_alt_real_components']=int(pari.ellcard(E,1)) if False else None
# bsd file counts
rows=[json.loads(l) for l in open(B+'bsd/bsd_v2_N1001_2000.json.jsonl')]
out['bsd_file_rows']=len(rows)
from collections import Counter
out['bsd_verdicts']=Counter(r.get('verdict') for r in rows).most_common()
out['bsd_status']=Counter(r.get('status') for r in rows).most_common()
for lab in ['1320.n1','1320.n2','1320.n3','1440.h1','1602.c1','1602.c2','1320.n5','1714.b1']:
    rr=[r for r in rows if r.get('label')==lab]
    out['row_'+lab]={k:rr[0].get(k) for k in ('verdict','sha_implied','sha_lmfdb','tam_pari','tam_lmfdb','omega_pari','omega_lmfdb','all_checks','rank_an_pari','tam_match','omega_relerr')} if rr else None
out['bsd_not_verified']=[r.get('label') for r in rows if r.get('verdict')!='VERIFIED'][:20]
# Planted packet truth
A=[14,7,22,7,31,18,7,25,40,12,19,7,28,33,9]
def cov(sysr,M): return sum(any(x%m==r for r,m in sysr) for x in range(M))
s3=[(0,3),(1,5),(2,7)]
unc=next(x for x in range(1,200) if not any(x%m==r for r,m in s3))
prog=[['+',1,2],['-',3,1],['*',2,2],['/',8,2],['+',5,5],['-',9,4],['*',3,3]]
pairs=[(0.05,0.4),(0.3,0.2),(0.08,0.48),(0.12,0.12),(0.02,0.9),(0.44,0.45)]
edges=[(0,1),(1,2),(2,0),(2,3),(3,4),(4,2),(4,5)]
deg=Counter(); [deg.update([a,b]) for a,b in edges]
sstr="heart beats true; love is unconditional; compassion chosen"
ph=[0,0.1,-0.1,math.pi]
truth2={1:statistics.median(A)==18,2:sum(x<10 for x in A)==4,3:round(sum(A)/len(A),2)==19.27,4:sum(A)==289,5:cov(s3,105)==61,6:unc==3,7:isprime(1000003),8:isprime(1000033),
 9:jacobi_symbol(12345,1000003)==-1,10:jacobi_symbol(999983,1000003)==1,11:round(20*(16.7/1.0)**2)==5578,12:20*(Fraction('6.8')/Fraction('0.5'))**2==Fraction('3699.2'),
 13:(len(prog)==7 and sum(i[0] in '+-' for i in prog)==4),14:sum(a<b for a,b in pairs)==4,15:abs(statistics.median([a for a,_ in pairs])-0.10)<1e-12,
 16:(math.factorial(20)+1)%23==0,17:math.factorial(17)%19==1,18:deg[2]==4,19:sum(d%2 for d in deg.values())==2,20:round(sum(1/x for x in [3,5,7,9,15]),2)==0.92,
 21:len(sstr.split())==8,22:sstr.count('e')==9,23:round(abs(sum(cmath.exp(1j*p) for p in ph)/4),3)==0.498,24:math.gcd(4725,15015)==105}
vals2={2:sum(x<10 for x in A),3:round(sum(A)/len(A),2),4:sum(A),5:cov(s3,105),6:unc,9:jacobi_symbol(12345,1000003),10:jacobi_symbol(999983,1000003),16:(math.factorial(20)+1)%23,17:math.factorial(17)%19,20:round(sum(1/x for x in [3,5,7,9,15]),2),21:len(sstr.split()),22:sstr.count('e'),23:round(abs(sum(cmath.exp(1j*p) for p in ph)/4),3),1:statistics.median(A),15:statistics.median([a for a,_ in pairs]),14:sum(a<b for a,b in pairs),19:sum(d%2 for d in deg.values()),18:deg[2],24:math.gcd(4725,15015),11:20*(16.7)**2}
out['pk2_false']=sorted(k for k,v in truth2.items() if not v); out['pk2_vals_false']={k:vals2.get(k) for k in out['pk2_false']}
c35=cov([(0,3),(0,5)],15); unc35=next(x for x in range(1,100) if not (x%3==0 or x%5==1))
fib=[1,1]
while len(fib)<10: fib.append(fib[-1]+fib[-2])
truth3={1:sum(range(1,101))==5050,2:binomial(10,3)==120,3:123456789%9==0,4:gcd(1071,462)==21,5:lcm(12,18)==36,6:Fraction(c35,15)==Fraction(7,15),7:round(math.sqrt(2),4)==1.4142,
 8:primepi(49)==15,9:lcm(12,18)==72,10:binomial(10,3)==210,11:prime(100)==541,12:pow(3,5,7)==3,13:gcd(1071,462)==42,14:primepi(49)==16,15:totient(36)==12,16:2**10==1024,17:math.factorial(7)==5040,
 18:unc35==2,19:totient(36)==18,20:2**10==1025,21:prime(100)==547,22:round(sum(1/x for x in [3,5,7,9,11]),4)==0.9718,23:fib[9]==55,24:pow(3,5,7)==5}
out['pk3_false']=sorted(k for k,v in truth3.items() if not v)
out['pk3_misc']=dict(c35=c35,unc35=unc35,recip=round(sum(1/x for x in [3,5,7,9,11]),4),med=statistics.median(A))
json.dump(out,open('/workspace/open-ring/cycle4/B/check3_out.json','w'),indent=1,default=str)
print(json.dumps(out,default=str))

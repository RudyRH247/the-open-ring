#!/usr/bin/env python3
# Auditor C instance checks (pure python, no network). Output saved to logs/checks_output.txt
import cmath, math, itertools
from math import gcd

print("== 973: n=2 witness for 'n>2' vs 'n>=2' equivalence ==")
z0 = cmath.exp(1j*0.4*math.pi)
v = [abs(1+z0**k) for k in (2,3)]
print("z0=exp(0.4*pi*i), |1+z0^k| for k=2,3:", v, " max=", max(v), " 1.2^-2=", 1.2**-2, " ok:", max(v) < 1.2**-2)

print("== 655: regular n-gon is IsValid and has floor(n/2) distinct distances ==")
for n in range(3, 41):
    pts = [(math.cos(2*math.pi*i/n), math.sin(2*math.pi*i/n)) for i in range(n)]
    d = lambda p,q: math.hypot(p[0]-q[0], p[1]-q[1])
    ds = sorted({round(d(p,q),9) for p in pts for q in pts if p!=q})
    worst = 0
    for p in pts:
        from collections import Counter
        c = Counter(round(d(p,q),9) for q in pts if q is not p)
        worst = max(worst, max(c.values()))
    assert worst <= 2, (n, worst)
    assert len(ds) == n//2, (n, len(ds))
print("n=3..40: max points of X on a circle centred at a vertex <= 2 (valid, 'ncard>=3' never), #distances == floor(n/2) < (1+c)n/2 for every c>0")

print("== 486: with 'm < n' every set E can be realised as complement of B' ==")
import random
N = 200
random.seed(1)
E = {m for m in range(N) if random.random() < 0.5}
# X_n = {n-1 mod n} if n-1 in E else empty
def X(n):
    return {(n-1) % n} if (n-1) in E else set()
Bprime = [m for m in range(N) if all(not ((m % n) in X(n)) for n in range(1, 3*N) if m < n)]
assert set(Bprime) == set(range(N)) - E
print("B'(X) == complement of E on [0,200): True")

print("== 486: page version (m > n) is NOT able to realise arbitrary sets: m in B forces m not in X_n for all n in A below m; any B contains all m<=min(A) ==")
A = [7, 11, 30]
XA = {7:{0,3}, 11:{1}, 30:{5,6}}
B = [m for m in range(1, 100) if all((m % n) not in XA[n] for n in A if m > n)]
print("all m<=7 in B:", all(m in B for m in range(1,8)))

print("== 394: t_2(p)=p-1, t_k def with positive m ==")
def t(k,n):
    m=1
    while True:
        pr=1
        for i in range(k): pr*= (m+i)
        if pr % n == 0: return m
        m+=1
print([ (p,t(2,p)) for p in (2,3,5,7,11,13)], "t_2(p)==p-1:", all(t(2,p)==p-1 for p in (2,3,5,7,11,13,17,19,23)))

print("== 970: vacuity: (forall k:N, 0<k) is false at k=0 ==")
print("0<0 =", 0<0)

print("== 172: singleton convention witness: A={3,4}, colours 3->0, 4->1, 7,12->2 : subsets>=2 monochrome, singletons not ==")
col = {3:0,4:1,7:2,12:2}
sums_prods = {3+4: col[7], 3*4: col[12]}
print("colours of {7,12}:", sums_prods, " singletons:", col[3], col[4])

print("== 289: zero-start interval junk: only [0,1] gives total 1; k>=2 impossible ==")
from fractions import Fraction
H = lambda b: sum(Fraction(1,n) for n in range(1,b+1))
print("H_1 =", H(1), " H_2 =", H(2), "(any [0,b], b>=1, contributes H_b >= 1; with another interval of positive contribution total > 1)")

print("== 604: sequence f(n)=n/log n satisfies Lean (>= n^(1-eps) eventually) but is not >> n/sqrt(log n) ==")
for n in (10**3,10**6,10**9,10**12):
    print(n, (n/math.log(n)) / (n/math.sqrt(math.log(n))), " vs eps=0.1:", (n/math.log(n)) >= n**0.9)

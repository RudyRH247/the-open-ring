# Coordinator (mechanical, NOT blind) check of the Erdos 973 plant, written 2026-12-14.
# Claim: EXISTS C>1 FORALL n>=2 P(C,n)  <=>  EXISTS C>1 FORALL n>=3 P(C,n)
# where P(C,n) = EXISTS z_1..z_n in C with z_1=1, |z_i|>=1, max_{2<=k<=n+1} |sum z_i^k| < C^(-n).
# (=>) trivial.  (<=) given C for all n>=3, take C' = min(C, 6/5) > 1.
#   n>=3: witness for C also works for C' because C'^(-n) >= C^(-n).
#   n=2 : z=(1, e^{2 pi i/5}) gives |1+z^2| = |1+z^3| = 2cos(2pi/5) = (sqrt5-1)/2 < 25/36 = (6/5)^(-2).
import cmath, math
z = cmath.exp(2j*math.pi/5)
v = [abs(1+z**2), abs(1+z**3)]
print("n=2, z=e^{2 pi i/5}: |1+z^2|=%.12f |1+z^3|=%.12f" % tuple(v))
print("closed form (sqrt5-1)/2 = %.12f" % ((math.sqrt(5)-1)/2))
print("(6/5)^-2 = %.12f ; n=2 condition holds for C'=6/5: %s" % ((6/5)**-2, max(v) < (6/5)**-2))
# exact integer check of (sqrt5-1)/2 < 25/36  <=>  36*sqrt5 < 86  <=>  6480 < 7396
print("exact: 36^2*5 = %d < 86^2 = %d : %s" % (36*36*5, 86*86, 36*36*5 < 86*86))
print("largest C' for which this z works at n=2: %.6f" % ((1/max(v))**0.5))
ok = True
for ci in range(1, 2000):
    C = 1 + ci*0.005
    Cp = min(C, 1.2)
    ok &= Cp > 1 and max(v) < Cp**-2
    for n in range(3, 200):
        ok &= Cp**(-n) >= C**(-n)
print("step check, 1999 values of C in (1, 11), n=3..199:", ok)
best = (9, None)
for ri in range(0, 41):
    r = 1 + 0.0125*ri
    for j in range(3600):
        t = 2*math.pi*j/3600
        w = r*cmath.exp(1j*t)
        m = max(abs(1+w**2), abs(1+w**3))
        if m < best[0]: best = (m, (r, t/math.pi))
print("grid min over |z| in [1,1.5] of max(|1+z^2|,|1+z^3|): %.12f at |z|=%.4f, arg=%.4f*pi" % (best[0], best[1][0], best[1][1]))

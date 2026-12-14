"""Normal-approximation power for the v3 primary tests. Inputs: v2 paired-difference SDs (T=150k LONG, n=32 seeds; 30k CONF n=64) from cycle5/exp1v2/A/results.csv. NOT v3 data."""
from math import erf, sqrt
Phi=lambda x: 0.5*(1+erf(x/sqrt(2)))
z=1.96; th=0.01
def p_sup(mu,sd,n):
    se=sd/sqrt(n); c=max(th,z*se); return 1-Phi((c-mu)/se)
def p_fal(mu,sd,n):
    se=sd/sqrt(n); c=th-z*se; return Phi((c-mu)/se)
print('scenario                                  sd   n | P(SUPPORTED) P(FALSIFIED)')
for name,mu,sd in [('H1 true +0.031 (v2 LONG B-ctl)',0.031,0.026),('H1 true +0.031, sd x1.5',0.031,0.039),
                   ('H2 true -0.007 (v2 LONG B-open)',-0.007,0.061),('H2 true -0.007, sd x1.5',-0.007,0.0915),
                   ('H2 true +0.000',0.0,0.061),('H2 true +0.010 (=theta)',0.010,0.061),('H2 true +0.020',0.020,0.061),('H2 true +0.020 sd x1.5',0.020,0.0915),
                   ('H3 true +0.030 (guess sd .03)',0.030,0.03),('H4 true +0.000 (guess sd .06)',0.0,0.06)]:
    for n in (64,128,256):
        print(f'{name:40s} {sd:.3f} {n:3d} | {p_sup(mu,sd,n):6.3f}  {p_fal(mu,sd,n):6.3f}')
# minimal detectable effect (80% power, SUPPORTED) = (1.96+0.84)*se
for sd in (0.026,0.061,0.0915):
    for n in (128,256): print('MDE80 sd',sd,'n',n,round((1.96+0.84)*sd/sqrt(n),4))

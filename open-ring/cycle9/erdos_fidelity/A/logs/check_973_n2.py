# A-side check: Erdos 973, is dropping n=2 (n>2 instead of n>=2) truth-changing for the existential statement?
import cmath, math
z2 = cmath.exp(2j*math.pi/5)
m = max(abs(1+z2**2), abs(1+z2**3))
print("n=2, z=(1,e^{2pi i/5}): max_k |sum z^k| =", m)
for C in (1.1,1.2,1.3):
    print("C=",C,"C^-2=",C**-2,"works for n=2:", m < C**-2)
# monotonicity: if C works for all n>2 then min(C,1.2) works for all n>=2 (C^-n only increases as C decreases)

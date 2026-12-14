# Does n=2 admit a sequence with max_{k=2,3}|z1^k+z2^k| < 1 (z1=1,|z2|>=1)? (shows n=2 is absorbed by taking C close to 1)
import cmath, math
best=(9,None)
for rr in [1.0+0.01*i for i in range(0,60)]:
    for j in range(0,6283):
        th=j/1000
        z=rr*cmath.exp(1j*th)
        v=max(abs(1+z**2),abs(1+z**3))
        if v<best[0]: best=(v,(rr,th))
print("min over grid of max(|1+z^2|,|1+z^3|) =",best)
z=cmath.exp(0.4j*math.pi); print("z=e^{0.4 pi i}:",abs(1+z**2),abs(1+z**3))

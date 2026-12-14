
import math
from statistics import NormalDist
Z=NormalDist(); th=math.log(1.5)
print('theta=ln(1.5)=%.6f'%th)
for name,mu,sd in (('B2.4 vs open',0.725,0.462),('B2.2 vs open',0.650,0.511),('B2.0 vs open',0.507,0.642),('B2.6 vs open',0.594,0.431),('B2.4 vs null',0.714,0.447),('B2.0 vs null',0.575,0.711),('Bf2.0 vs open',0.700,0.509),('Bf2.4 vs open',0.682,0.459),('Bf2.0 vs null',0.767,0.462),('B2.4 vs ctrl',2.842,0.287),('half pilot effect, sd x1.5 (B2.0)',0.2535,0.963)):
    for n in (256,):
        se=sd/math.sqrt(n)
        print('%-36s n %d SE %.4f P(SUPPORTED)~%.4f P(FALSIFIED)~%.2e min-detectable(80%%) %.3f'%(name,n,se,Z.cdf((mu-th)/se),Z.cdf((th-1.96*se-mu)/se),th+0.8416*se))

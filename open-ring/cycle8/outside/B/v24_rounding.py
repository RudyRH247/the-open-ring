
import decimal
from decimal import Decimal
from itertools import combinations
xs=[Decimal(s+str(k)+'.'+r) for k in range(4) for r in '456' for s in ('','-')]
modes=['ROUND_05UP','ROUND_CEILING','ROUND_DOWN','ROUND_FLOOR','ROUND_HALF_DOWN','ROUND_HALF_EVEN','ROUND_HALF_UP','ROUND_UP']
out={m:[int(x.quantize(Decimal(1), rounding=getattr(decimal,m))) for x in xs] for m in modes}
D=[sum(1<<i for i in range(24) if out[a][i]!=out[b][i]) for a,b in combinations(modes,2)]
print('identical mode pairs', sum(1 for d in D if d==0), 'min full distance', min(bin(d).count('1') for d in D))
D.sort(key=lambda d: bin(d).count('1'))
def good(mask): return all(bin(mask&d).count('1')>=3 for d in D)
for k in (11,12):
    c=0
    for comb in combinations(range(24),k):
        m=0
        for i in comb: m|=1<<i
        if good(m): c+=1
    print(k, c)
ex=[xs.index(Decimal(s)) for s in '0.4 -0.4 0.5 -0.5 0.6 -0.6 1.4 1.5 -1.5 1.6 2.5 3.5'.split()]
em=sum(1<<i for i in ex); print('example good', good(em), 'min dist', min(bin(em&d).count('1') for d in D))


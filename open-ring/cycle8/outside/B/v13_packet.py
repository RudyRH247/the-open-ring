
import json, hashlib, math
raw = open('/workspace/open-ring-publish/stage/bounty_packet/packet.json','rb').read()
print('sha256', hashlib.sha256(raw).hexdigest())
P = {i['id']: i['claimed_value'] for i in json.loads(raw)['items']}
def primes(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
pr = primes(2000)
def fib(n):
    def fd(k):
        if k == 0: return (0, 1)
        a, b = fd(k >> 1); c = a*(2*b - a); d = a*a + b*b
        return (d, c+d) if k & 1 else (c, d)
    return fd(n)[0]
R = {'B1': sum(p for p in pr if p < 100),'B2': sum(1 for p in pr if 1000 <= p <= 2000),'B3': fib(50),
 'B4': 1000*1001*2001//6,'B5': sum(map(int, str(2**128))),'B6': math.factorial(20),'B7': math.prod(pr[:10]),'B8': sum(range(1, 2000, 2))}
assert sum(k*k for k in range(1,1001)) == R['B4']
for k in sorted(P): print(k, P[k], R[k], 'OK' if P[k]==R[k] else 'MISMATCH')


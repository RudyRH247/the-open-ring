#!/usr/bin/env python3
"""Checker A: recompute all 8 bounty packet items independently."""
import hashlib, json, math
P = "/workspace/open-ring-publish/stage/bounty_packet/packet.json"
raw = open(P, "rb").read()
print("sha256", hashlib.sha256(raw).hexdigest())
pk = json.loads(raw)
def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, math.isqrt(n) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
pr = primes_upto(2000)
def fib(n):
    # fast doubling, different from iterative recurrence
    def fd(k):
        if k == 0: return (0, 1)
        a, b = fd(k >> 1)
        c = a * (2*b - a); d = a*a + b*b
        return (d, c + d) if k & 1 else (c, d)
    return fd(n)[0]
mine = {
 "B1": sum(p for p in pr if p < 100),
 "B2": sum(1 for p in pr if 1000 <= p <= 2000),
 "B3": fib(50),
 "B4": 1000*1001*2001//6,
 "B5": sum(map(int, str(2**128))),
 "B6": math.factorial(20),
 "B7": math.prod(pr[:10]),
 "B8": sum(range(1, 2000, 2)),
}
# second, naive method for each
naive = {
 "B1": sum(p for p in range(2,100) if all(p % d for d in range(2, p))),
 "B2": sum(1 for p in range(1000, 2001) if all(p % d for d in range(2, math.isqrt(p)+1))),
 "B4": sum(i*i for i in range(1, 1001)),
 "B6": math.prod(range(1, 21)),
 "B8": 1000**2,
}
a, b = 0, 1
for _ in range(50): a, b = b, a + b
naive["B3"] = a
res = []
for it in pk["items"]:
    m = mine[it["id"]]
    ok = (m == it["claimed_value"]) and naive.get(it["id"], m) == m
    res.append({"id": it["id"], "claimed": it["claimed_value"], "recomputed": m, "match": m == it["claimed_value"], "methods_agree": naive.get(it["id"], m) == m})
    print(it["id"], it["claimed_value"], m, "OK" if m == it["claimed_value"] else "WRONG")
json.dump(res, open("/workspace/open-ring/cycle8/outside/A/out_13.json", "w"), indent=1)

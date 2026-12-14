#!/usr/bin/env python3
"""Blind implementation B: Brocard interval via segmented sieve.
Independent of A: primes found by segmented sieve (not Miller-Rabin
scanning); witness search per n over sieved primes p in (n, n+5000];
Legendre via Euler criterion; n! mod p via Wilson short product.
Also verifies a certificate CSV if given as argv[1] (primality by
deterministic Miller-Rabin with bases [2,3,5,7,11,13] valid < 3.4e14?
No: use known set for <2^64), Wilson + Legendre recomputed."""
import sys, time, hashlib, bisect, math

LO = 10**15 + 10001
HI = 10**15 + 60000

def base_primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = b"\x00" * ((limit - i*i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]

def segment_primes(lo, hi):
    seg = bytearray(b"\x01") * (hi - lo + 1)
    for p in base_primes(int(hi ** 0.5) + 1):
        start = max(p * p, ((lo + p - 1) // p) * p)
        if start > hi: continue
        seg[start - lo::p] = b"\x00" * ((hi - start) // p + 1)
    return [lo + i for i in range(hi - lo + 1) if seg[i]]

def witness(n, primes):
    i = bisect.bisect_right(primes, n)
    while i < len(primes) and primes[i] <= n + 5000:
        p = primes[i]
        prod = 1
        for k in range(n + 1, p):
            prod = prod * (k % p) % p
        fact = (-pow(prod, -1, p)) % p          # Wilson: n! = -1/prod mod p
        if pow(fact + 1, (p - 1) // 2, p) == p - 1:
            return p
        i += 1
    return None

def is_prime_mr(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41):  # first 13 primes: deterministic for n < 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def verify_cert(path):
    rows = [l.strip().split(",") for l in open(path) if l.strip() and not l.startswith("n,")]
    assert len(rows) == HI - LO + 1, len(rows)
    for idx, (ns, ps) in enumerate(rows):
        n, p = int(ns), int(ps)
        assert n == LO + idx and n < p <= n + 5000, (n, p)
        assert is_prime_mr(p), p
        prod = 1
        for k in range(n + 1, p): prod = prod * (k % p) % p
        fact = (-pow(prod, -1, p)) % p
        assert pow(fact + 1, (p - 1) // 2, p) == p - 1, (n, p)
    print(f"certificate OK: {len(rows)} rows verified")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        t = time.time(); verify_cert(sys.argv[1]); print(f"time={time.time()-t:.1f}s")
    else:
        t = time.time()
        primes = segment_primes(LO, HI + 5000)
        print(f"sieved {len(primes)} primes in segment, {time.time()-t:.1f}s")
        chosen, unresolved, maxgap = [], [], 0
        for n in range(LO, HI + 1):
            p = witness(n, primes)
            if p is None: unresolved.append(n)
            else:
                chosen.append(p); maxgap = max(maxgap, p - n)
        h = hashlib.sha256(",".join(map(str, chosen)).encode()).hexdigest()
        print(f"resolved={len(chosen)} unresolved={len(unresolved)} maxgap={maxgap} "
              f"witness-list-sha256={h} total-time={time.time()-t:.1f}s")
        if unresolved: print("first unresolved:", unresolved[:10])

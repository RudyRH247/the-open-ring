#!/usr/bin/env python3
"""Blind implementation A: Brocard-Ramanujan modular-witness certificate.

For each n in [10^15 + 10001, 10^15 + 60000], find the smallest prime
p with n < p <= n + 5000 such that Legendre(n! + 1 | p) = -1.
Such a p excludes n! + 1 = m^2 (a square would have Legendre symbol
0 or +1 modulo every prime).

Wilson's theorem gives n! modulo p from the short product
    Q = (n+1)(n+2)...(p-1)  (mod p),
since (p-1)! = n! * Q == -1 (mod p), hence n! == -Q^{-1} (mod p) and
    n! + 1 == 1 - Q^{-1}  (mod p).
The Legendre symbol is then a^((p-1)/2) mod p for a = n! + 1 mod p.

Primes in the union interval are found by a segmented sieve with small
primes up to 10000 followed by deterministic Miller-Rabin for < 2^64
on the survivors.  Standard library only.
"""

import bisect
import csv
import hashlib
import time
from pathlib import Path

START = 10**15 + 10001
END = 10**15 + 60000
MAX_GAP = 5000
OUT_PATH = Path(__file__).with_name("brocard_cert_a.csv")

# Deterministic Miller-Rabin bases for n < 2^64 (Jim Sinclair's set).
_MR_BASES_64 = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
_SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    """Deterministic primality test for n < 2^64."""
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _MR_BASES_64:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def small_primes_upto(limit):
    """Simple sieve of Eratosthenes; returns primes <= limit."""
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:limit + 1:step] = b"\x00" * ((limit - start) // step + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def primes_in_interval(low, high):
    """All primes p with low <= p <= high.

    Segmented sieve by primes up to 10000 removes most composites;
    deterministic Miller-Rabin decides every survivor, so the result
    is exact regardless of the sieve cutoff.
    """
    size = high - low + 1
    flags = bytearray(b"\x01") * size
    for sp in small_primes_upto(10000):
        first = max(sp * sp, ((low + sp - 1) // sp) * sp)
        if first > high:
            continue
        count = (high - first) // sp + 1
        flags[first - low::sp] = b"\x00" * count
    return [low + i for i in range(size) if flags[i] and is_prime(low + i)]


def legendre_factorial_plus_one(n, p):
    """Legendre symbol (n! + 1 | p) for prime p > n, via Wilson.

    Returns -1, 0, or +1.
    """
    q = 1
    for k in range(n + 1, p):
        q = (q * k) % p
    # q != 0 mod p: every factor is in 1..p-1 and p is prime.
    a = (1 - pow(q, -1, p)) % p
    if a == 0:
        return 0
    return -1 if pow(a, (p - 1) // 2, p) == p - 1 else 1


def main():
    t0 = time.perf_counter()
    primes = primes_in_interval(START + 1, END + MAX_GAP)

    rows = []
    unresolved = []
    max_gap = 0
    for n in range(START, END + 1):
        idx = bisect.bisect_right(primes, n)
        witness = None
        while idx < len(primes) and primes[idx] <= n + MAX_GAP:
            p = primes[idx]
            if legendre_factorial_plus_one(n, p) == -1:
                witness = p
                break
            idx += 1
        if witness is None:
            unresolved.append(n)
        else:
            rows.append((n, witness))
            if witness - n > max_gap:
                max_gap = witness - n

    with OUT_PATH.open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["n", "p"])
        writer.writerows(rows)

    sha256 = hashlib.sha256(OUT_PATH.read_bytes()).hexdigest()
    runtime = time.perf_counter() - t0

    print(f"interval: [{START}, {END}]")
    print(f"count: {len(rows)}")
    print(f"unresolved: {len(unresolved)}")
    if unresolved:
        print(f"unresolved_n: {unresolved}")
    print(f"max_p_minus_n: {max_gap}")
    print(f"runtime_seconds: {runtime:.3f}")
    print(f"certificate: {OUT_PATH}")
    print(f"sha256: {sha256}")


if __name__ == "__main__":
    main()

# Coordinator (mechanical, NOT blind) check of auditor C's 604 witness f(n) = n / log n.
# Lean statement of erdos_604 (packet lines 31-33): forall eps>0, eventually (n:R)^(1-eps) <= pinnedDistinctDistances n.
# Second page question "Or even >> n/sqrt(log n)": n/sqrt(log n) =O[atTop] f.
# Claim: f(n)=n/log n satisfies the Lean statement for every eps>0 eventually, but f(n) / (n/sqrt(log n)) = 1/sqrt(log n) -> 0.
import math
def ratio_lean(n, eps):   # f / n^(1-eps) = n^eps / log n  (natural log)
    return n**eps / math.log(n)
def ratio_q2(n):          # f / (n/sqrt(log n)) = 1/sqrt(log n)
    return 1/math.sqrt(math.log(n))
for eps in (0.5, 0.1, 0.01):
    first = None
    n = 3
    while n < 10**20:
        if ratio_lean(n, eps) >= 1 and first is None:
            first = n
        n *= 10
    print(f"eps={eps}: f(n) >= n^(1-eps) first holds (powers of ten scan) at n = {first}")
print("threshold for eps=0.1 is near 4e15:", ratio_lean(1e15, 0.1) >= 1, ratio_lean(1e16, 0.1) >= 1)
for n in (1e3, 1e6, 1e12, 1e30, 1e100):
    print(f"n=1e{int(math.log10(n))}: f/(n/sqrt(log n)) = {ratio_q2(n):.6f}  (tends to 0)")
# variants.sqrt_log in the pinned FC file states exactly the second question:
# (fun n => n / (log n).sqrt) =O[atTop] (fun n => pinnedDistinctDistances n)

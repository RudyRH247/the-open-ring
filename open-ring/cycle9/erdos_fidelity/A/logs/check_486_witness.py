# A-side check: Erdos 486, page (m>n) vs Lean (m<n) on an instance: A={2}, X_2={0}, X_n=empty otherwise.
import math
N=2_000_000
def B_page(m):   # m not in X_n mod n for all n in A with m>n
    return not (m>2 and m%2==0)
def B_lean(m):   # Lean line: for all n>0, m<n -> (m : ZMod n) not in X n
    return not (m<2 and m%2==0)   # only n=2 has X_n nonempty, requires m<2: m=0 -> 0 in X_2
for name,B in (("page (m>n)",B_page),("Lean (m<n)",B_lean)):
    s=sum(1.0/m for m in range(1,N) if B(m)); print(name,"sum_{m<N,m in B,m>=1} 1/m / log N =", s/math.log(N))
# general claim: with m<n, for any target T subset N, choose X_{m+1} = {m mod (m+1)} for m not in T -> Lean-B = T (+maybe 0)
T=lambda m: (int(math.log(m+1,4))%2==0) if m>=1 else True
def inB(m): # Lean B for X_{k}={k-1} iff (k-1) not in T
    return all(not (m==k-1 and not T(k-1)) for k in range(m+1,m+2))  # only n=m+1 can exclude m
print("Lean B equals T on 1..50:", all(inB(m)==T(m) for m in range(1,51)))

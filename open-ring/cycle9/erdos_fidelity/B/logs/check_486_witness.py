# A = {1..N}, X_n = {0} for n in A.  Compare B_page (n<m) and B_lean (n>m) for m in 0..12
N=40
def inB(m, cond):
    for n in range(1,N+1):
        if cond(m,n) and m % n == 0: return False
    return True
page=[m for m in range(0,13) if inB(m, lambda m,n: m>n)]
lean=[m for m in range(0,13) if inB(m, lambda m,n: m<n)]
print("B_page (m>n):",page); print("B_lean (m<n):",lean)

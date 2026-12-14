# Coordinator (mechanical, NOT blind) check of auditor A's 655 witness (regular polygon / heptagon).
# Valid = no circle centred at a point of X (radius>0) contains 3 other points of X (<=2 equal distances from any point).
import math
def check(n):
    pts = [(math.cos(2*math.pi*k/n), math.sin(2*math.pi*k/n)) for k in range(n)]
    d = lambda a, b: round(math.dist(a, b), 9)
    worst = 0
    for i, a in enumerate(pts):
        cnt = {}
        for j, b in enumerate(pts):
            if i != j: cnt[d(a, b)] = cnt.get(d(a, b), 0) + 1
        worst = max(worst, max(cnt.values()))
    nd = len({d(a, b) for i, a in enumerate(pts) for j, b in enumerate(pts) if i < j})
    return worst, nd
print("n=7 (heptagon): (max points on one circle about a vertex, distinct distances) =", check(7))
print("n=3..119: valid (<=2) and distinct distances == floor(n/2):", all(check(n)[0] <= 2 and check(n)[1] == n//2 for n in range(3, 120)))
print("so for every c>0 and n>=3: floor(n/2) < (1+c)*n/2, the literal page proposition (reading R1) is false, Lean's negation is true under R1.")

#!/usr/bin/env python3
"""Checker A: 8-puzzle Manhattan 'stuck' / 'deceptive' counts. Own implementation (integer-encoded states, array BFS)."""
from collections import deque
from itertools import permutations
GOAL = (1,2,3,4,5,6,7,8,0)
ADJ = [[j for j in range(9) if abs(j//3-i//3)+abs(j%3-i%3)==1] for i in range(9)]
def manh(s):
    t = 0
    for pos, v in enumerate(s):
        if v:
            h = v - 1
            t += abs(pos//3 - h//3) + abs(pos%3 - h%3)
    return t
def nbrs(s):
    z = s.index(0); l = list(s); out = []
    for j in ADJ[z]:
        m = l[:]; m[z], m[j] = m[j], m[z]; out.append(tuple(m))
    return out
dist = {GOAL: 0}; q = deque([GOAL])
while q:
    s = q.popleft()
    for t in nbrs(s):
        if t not in dist:
            dist[t] = dist[s] + 1; q.append(t)
# sanity: parity says exactly half of 9! permutations reachable
assert len(dist) == 362880 // 2
H = {s: manh(s) for s in dist}
stuck = dec = other = 0
for s, d in dist.items():
    if d == 0: continue
    imp = [t for t in nbrs(s) if H[t] < H[s]]
    if not imp: stuck += 1
    elif all(dist[t] == d + 1 for t in imp): dec += 1
    else: other += 1
print("reachable", len(dist), "nongoal", len(dist)-1, "stuck", stuck, "deceptive", dec, "remaining", other, "maxdepth", max(dist.values()))

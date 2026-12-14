
from collections import deque
G = (1,2,3,4,5,6,7,8,0)
ADJ = [[j for j in range(9) if abs(j//3-i//3)+abs(j%3-i%3)==1] for i in range(9)]
def nb(s):
    z = s.index(0)
    for j in ADJ[z]:
        l = list(s); l[z], l[j] = l[j], l[z]; yield tuple(l)
def man(s):
    return sum(abs(i//3-(v-1)//3)+abs(i%3-(v-1)%3) for i,v in enumerate(s) if v)
dist = {G:0}; q = deque([G])
while q:
    s = q.popleft()
    for t in nb(s):
        if t not in dist: dist[t] = dist[s]+1; q.append(t)
stuck = dec = 0
for s,d in dist.items():
    if d == 0: continue
    hs = man(s); imp = [t for t in nb(s) if man(t) < hs]
    if not imp: stuck += 1
    elif all(dist[t] > d for t in imp): dec += 1
print(len(dist), len(dist)-1, stuck, dec, max(dist.values()))


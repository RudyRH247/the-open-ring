import csv, math, itertools, json
from pathlib import Path

root=Path(__file__).resolve().parents[1]/"packet/items"
with open(root/"C21/data.csv",newline="") as f:
    edges=[(int(r["node_a"]),int(r["node_b"]),int(r["strength"])) for r in csv.DictReader(f)]

def run(mode, count="end", new_recover=False, reverse=False):
    z=3850
    def draw(n):
        nonlocal z
        z=(1103515245*z+12345)%2147483648
        return (z//256)%n
    state=[0]*10
    state[0]=state[5]=1
    total=0
    trace=[]
    ordering=list(reversed(edges)) if reverse else edges
    for step in range(1,15):
        prev=state[:]
        nxt=state[:]
        for a,b,strength in ordering:
            d=draw(6)
            basis=nxt if mode=="same_step" else prev
            if basis[a]==1 and basis[b]==0 and d<strength:
                nxt[b]=1
            elif basis[b]==1 and basis[a]==0 and d<strength:
                nxt[a]=1
        before=sum(x==1 for x in nxt)
        for n in range(10):
            d=draw(4)
            source=nxt if new_recover else prev
            if source[n]==1 and d==0:
                nxt[n]=2
        state=nxt
        after=sum(x==1 for x in state)
        added=before if count=="before" else (sum(x==1 for x in prev) if count=="start" else after)
        total+=added
        trace.append(added)
    return dict(infected_node_steps=total,final=state,ever_infected=sum(x!=0 for x in state),trace=trace)

results={}
results["correct: synchronous, count after recovery"]=run("correct")
results["designer: new infections transmit in same step"]=run("same_step")
results["checkers: synchronous, count before recovery"]=run("correct","before")
results["same-step transmission, count before recovery"]=run("same_step","before")
results["same-step transmission, new infections may also recover"]=run("same_step",new_recover=True)
results["correct model, count at beginning of step"]=run("correct","start")
results["edge order reversed, same-step transmission (exploratory)"]=run("same_step",reverse=True)

for k,v in results.items():
    print(k+": "+json.dumps(v))

def check(name,domain,f,g):
    vals=list(domain)
    conflicts=[x for x in vals if f(*x)!=g(*x)]
    print(name, "conflicts",len(conflicts),"of",len(vals))

check("C10",((n,k) for n in range(1,41) for k in range(n+1)),lambda n,k:4*k>=3*n,lambda n,k:4*k-3*n>=-1)
windows=[(a,b) for a in range(13) for b in range(a+1,13)]
check("C11",((a,b,c,d) for a,b in windows for c,d in windows),lambda a,b,c,d:max(a,c)<min(b,d),lambda a,b,c,d:not(b<c or d<a))
check("C17",itertools.product(range(-20,41),[2,3,4,5]),lambda x,y:(x//y)%2==0,lambda x,y:int(x/y)%2==0)
print("C17 witness x=-19,y=2:",math.floor(-19/2),int(-19/2))
print("bounds",0.05**(1/9),1-0.05**(1/15))

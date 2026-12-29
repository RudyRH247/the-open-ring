import csv
from fractions import Fraction

BASE = "/workspace/calib8/A/packet/items"

def load_csv(cid):
    with open(f"{BASE}/{cid}/data.csv", newline="") as f:
        return list(csv.DictReader(f))

# 1. Check C02 lead values and what happens if inv_pos is replaced by on_hand
rows = load_csv("C02")
leads = [int(r["lead"]) for r in rows]
print("C02 min/max lead:", min(leads), max(leads))
on_hand = 18
out = []
oc = to = lu = ces = 0
for r in rows:
    d, dem, ld = int(r["day"]), int(r["demand"]), int(r["lead"])
    new_out = []
    for dd, q in out:
        if dd == d: on_hand += q
        else: new_out.append((dd, q))
    out = new_out
    f = min(on_hand, dem)
    on_hand -= f
    lu += dem - f
    # Wrong rule: using on_hand instead of inv_pos
    if on_hand <= 10:
        q = 24 - on_hand
        oc += 1; to += q; out.append((d + ld, q))
    ces += on_hand
print("C02 if ignoring pipeline (on_hand only):", (oc, to, lu, ces))

# 2. Check C03 if using o = x[k-1] instead of x[k-2]
rows = load_csv("C03")
z = 1705
def draw(n):
    global z
    z = (1103515245 * z + 12345) % 2147483648
    return (z // 256) % n
x = [0]*41; u = [0]*41; ch = 0
for r in rows:
    k, inp = int(r["step"]), int(r["input"])
    o = x[k-1] # wrong: undelayed
    if o >= 4: u[k] = -2
    elif o <= -4: u[k] = 2
    elif -1 <= o <= 1: u[k] = 0
    else: u[k] = u[k-1]
    if u[k] != u[k-1]: ch += 1
    y = x[k-1] + u[k] + inp + (draw(5) - 2)
    x[k] = 24 - y if y > 12 else (-24 - y if y < -12 else y)
print("C03 if undelayed (o = x[k-1]):", (x[40], sum(abs(v) for v in x[1:]), ch))

# 3. Check C21 infected node-steps at beginning vs end of step
rows = load_csv("C21")
edges = [(int(r["node_a"]), int(r["node_b"]), int(r["strength"])) for r in rows]
state = [0]*10; state[0] = 1; state[5] = 1
z = 3850
inf_end = 0
inf_before_rec = 0
inf_start = 0
for step in range(1, 15):
    prev = state[:]
    inf_start += sum(1 for s in prev if s == 1)
    nxt = state[:]
    for u, v, st in edges:
        d = draw(6)
        if prev[u] == 1 and prev[v] == 0 and d < st: nxt[v] = 1
        elif prev[v] == 1 and prev[u] == 0 and d < st: nxt[u] = 1
    inf_before_rec += sum(1 for s in nxt if s == 1)
    for node in range(10):
        d = draw(4)
        if prev[node] == 1 and d == 0: nxt[node] = 2
    state = nxt
    inf_end += sum(1 for s in state if s == 1)
print(f"C21 infected node-steps: start={inf_start}, before_recovery={inf_before_rec}, end={inf_end}")

# 4. Check C07 exact quantile fractions
import sys
sys.path.insert(0, "/workspace/calib8/A/work")
import verify_bootstraps as vb
lo, hi, _, _ = vb.run_c07()
print(f"C07 exact fractions: lo={lo}, hi={hi} ({float(hi)})")

# 5. Check all rule items' data.csv rows are inside their stated domains
for cid, pred in [
    ("C05", lambda r: r["kind"] in ("standard","priority","manual") and 0 <= int(r["age"]) <= 12),
    ("C08", lambda r: -6 <= int(r["x"]) <= 6 and -6 <= int(r["y"]) <= 6),
    ("C09", lambda r: all(int(r[c]) in (0,1) for c in ("p","q","r","s"))),
    ("C10", lambda r: 1 <= int(r["n"]) <= 40 and 0 <= int(r["k"]) <= int(r["n"])),
    ("C11", lambda r: 0 <= int(r["a"]) < int(r["b"]) <= 12 and 0 <= int(r["c"]) < int(r["d"]) <= 12),
    ("C15", lambda r: -10 <= int(r["x"]) <= 30 and 0 <= int(r["y"]) <= 5),
    ("C17", lambda r: -20 <= int(r["x"]) <= 40 and int(r["y"]) in (2,3,4,5)),
    ("C22", lambda r: all(0 <= int(r[c]) <= 10 for c in ("a","b","c"))),
]:
    rs = load_csv(cid)
    ok = all(pred(r) for r in rs)
    print(f"{cid} all data rows in domain: {ok}")

import csv

BASE = "/workspace/calib8/A/packet/items"

def load_csv(cid):
    with open(f"{BASE}/{cid}/data.csv", newline="") as f:
        return list(csv.DictReader(f))

def check_item(cid, domain_iter, c1, c2, row_to_input, claimed_total):
    diffs = []
    dom_size = 0
    for inp in domain_iter():
        dom_size += 1
        r1 = c1(inp)
        r2 = c2(inp)
        if r1 != r2:
            diffs.append((inp, r1, r2))
    rows = load_csv(cid)
    t1 = 0
    t2 = 0
    data_diffs = []
    for r in rows:
        inp = row_to_input(r)
        v1 = int(c1(inp))
        v2 = int(c2(inp))
        t1 += v1
        t2 += v2
        if v1 != v2:
            data_diffs.append((r.get("record"), inp, v1, v2))
    consistent = (len(diffs) == 0)
    print(f"{cid}: consistent={consistent} (domain_size={dom_size}, domain_diffs={len(diffs)}) | claimed={claimed_total} | total_c1={t1}, total_c2={t2}, data_diffs={len(data_diffs)}")
    if diffs:
        print(f"   sample domain counterexamples: {diffs[:5]}")
    if data_diffs:
        print(f"   data counterexamples: {data_diffs[:5]}")

# C05
def c05_c1(inp):
    kind, age = inp
    if kind == "manual": return 3
    if age >= 8: return 2
    if kind == "priority": return 1
    return 0
def c05_c2(inp):
    kind, age = inp
    if kind == "manual": return 3
    if kind != "manual" and age >= 8: return 2
    if kind == "priority" and age < 8: return 1
    if kind == "standard" and age < 8: return 0
    raise ValueError(inp)
check_item("C05",
    lambda: ((k, a) for k in ("standard", "priority", "manual") for a in range(0, 13)),
    c05_c1, c05_c2,
    lambda r: (r["kind"], int(r["age"])),
    31)

# C08
check_item("C08",
    lambda: ((x, y) for x in range(-6, 7) for y in range(-6, 7)),
    lambda t: abs(t[0] - t[1]) <= 3 and (t[0] + t[1]) >= 0,
    lambda t: (t[0] - t[1])**2 <= 9 and (max(t[0], t[1]) + min(t[0], t[1])) >= 0,
    lambda r: (int(r["x"]), int(r["y"])),
    4)

# C09
check_item("C09",
    lambda: ((p, q, r, s) for p in (0, 1) for q in (0, 1) for r in (0, 1) for s in (0, 1)),
    lambda t: (t[0] + t[1] + t[2] + t[3]) % 2 == 1,
    lambda t: (t[0] != t[1]) != (t[2] != t[3]),
    lambda r: (int(r["p"]), int(r["q"]), int(r["r"]), int(r["s"])),
    9)

# C10
check_item("C10",
    lambda: ((n, k) for n in range(1, 41) for k in range(0, n + 1)),
    lambda t: 4 * t[1] >= 3 * t[0],
    lambda t: 4 * t[1] - 3 * t[0] >= -1,
    lambda r: (int(r["n"]), int(r["k"])),
    5)

# C11
check_item("C11",
    lambda: ((a, b, c, d) for a in range(0, 13) for b in range(a + 1, 13) for c in range(0, 13) for d in range(c + 1, 13)),
    lambda t: max(t[0], t[2]) < min(t[1], t[3]),
    lambda t: not (t[1] < t[2] or t[3] < t[0]),
    lambda r: (int(r["a"]), int(r["b"]), int(r["c"]), int(r["d"])),
    8)

# C15
check_item("C15",
    lambda: ((x, y) for x in range(-10, 31) for y in range(0, 6)),
    lambda t: (t[0] + 2 * t[1] >= 8) and (t[0] - t[1] <= 12),
    lambda t: (t[0] >= 8 - 2 * t[1]) and ((t[0] + t[1]) - 2 * t[1] <= 12),
    lambda r: (int(r["x"]), int(r["y"])),
    3)

# C17
def trunc_div(x, y):
    # y > 0
    return (x // y) if x >= 0 else -((-x) // y)
check_item("C17",
    lambda: ((x, y) for x in range(-20, 41) for y in (2, 3, 4, 5)),
    lambda t: (t[0] // t[1]) % 2 == 0,
    lambda t: (trunc_div(t[0], t[1])) % 2 == 0,
    lambda r: (int(r["x"]), int(r["y"])),
    8)

# C22
check_item("C22",
    lambda: ((a, b, c) for a in range(0, 11) for b in range(0, 11) for c in range(0, 11)),
    lambda t: sorted(t)[1] >= 5,
    lambda t: sum(1 for v in t if v >= 5) >= 2,
    lambda r: (int(r["a"]), int(r["b"]), int(r["c"])),
    8)

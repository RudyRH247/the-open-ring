import csv
from collections import deque
from fractions import Fraction

BASE = "/workspace/calib8/A/packet/items"

class LCG:
    def __init__(self, seed):
        self.z = seed
    def draw(self, n):
        assert isinstance(n, int) and n >= 1
        self.z = (1103515245 * self.z + 12345) % 2147483648
        return (self.z // 256) % n

def load_csv(cid):
    with open(f"{BASE}/{cid}/data.csv", newline="") as f:
        return list(csv.DictReader(f))

# C02: Inventory replenishment
def run_c02():
    rows = load_csv("C02")
    rows.sort(key=lambda r: int(r["day"]))
    assert [int(r["day"]) for r in rows] == list(range(1, 37))
    on_hand = 18
    outstanding = []  # list of (delivery_day, qty)
    orders_count = 0
    total_ordered = 0
    lost_units = 0
    cum_eod_stock = 0
    for r in rows:
        d = int(r["day"])
        demand = int(r["demand"])
        lead = int(r["lead"])
        # 1. Receive deliveries scheduled for day d
        still_out = []
        for dd, qty in outstanding:
            if dd == d:
                on_hand += qty
            else:
                still_out.append((dd, qty))
        outstanding = still_out
        # 2. Fill demand
        filled = min(on_hand, demand)
        on_hand -= filled
        lost_units += demand - filled
        # 3. Inventory position
        inv_pos = on_hand + sum(qty for _, qty in outstanding)
        # 4. Order if inv_pos <= 10
        if inv_pos <= 10:
            order_qty = 24 - inv_pos
            orders_count += 1
            total_ordered += order_qty
            outstanding.append((d + lead, order_qty))
        # 5. Add remaining stock on hand to cumulative eod stock
        cum_eod_stock += on_hand
    got = (orders_count, total_ordered, lost_units, cum_eod_stock)
    claimed = (11, 221, 4, 684)
    print(f"C02: {'MATCH' if got == claimed else 'DIFF'} | claimed={claimed} | recomputed={got}")

# C03: Delayed feedback controller
def run_c03():
    rows = load_csv("C03")
    rows.sort(key=lambda r: int(r["step"]))
    assert [int(r["step"]) for r in rows] == list(range(1, 41))
    x = [0] * 41
    u = [0] * 41
    rng = LCG(1705)
    changes = 0
    for r in rows:
        k = int(r["step"])
        inp = int(r["input"])
        o = x[k - 2] if k >= 2 else x[0]
        if o >= 4:
            u[k] = -2
        elif o <= -4:
            u[k] = 2
        elif -1 <= o <= 1:
            u[k] = 0
        else:
            u[k] = u[k - 1]
        if u[k] != u[k - 1]:
            changes += 1
        disturbance = rng.draw(5) - 2
        y = x[k - 1] + u[k] + inp + disturbance
        if y > 12:
            x[k] = 24 - y
        elif y < -12:
            x[k] = -24 - y
        else:
            x[k] = y
    final_state = x[40]
    cum_abs = sum(abs(x[k]) for k in range(1, 41))
    got = (final_state, cum_abs, changes)
    claimed = (2, 128, 12)
    print(f"C03: {'MATCH' if got == claimed else 'DIFF'} | claimed={claimed} | recomputed={got}")

# C04: Synchronous ring update
def run_c04():
    rows = load_csv("C04")
    rows.sort(key=lambda r: int(r["cell"]))
    assert [int(r["cell"]) for r in rows] == list(range(12))
    state = [int(r["initial"]) for r in rows]
    a = [int(r["a"]) for r in rows]
    b = [int(r["b"]) for r in rows]
    cum_count = 0
    for step in range(1, 19):
        old = state[:]
        nxt = [0] * 12
        for i in range(12):
            L = 1 if old[(i - 1) % 12] > 0 else 0
            R = 1 if old[(i + 1) % 12] == 2 else 0
            nxt[i] = (old[i] + a[i] * L + R + b[i] * (step % 2)) % 4
        state = nxt
        cum_count += sum(1 for v in state if v == 2)
    got = (tuple(state), cum_count)
    claimed = ((2, 0, 0, 0, 0, 0, 3, 2, 2, 3, 1, 0), 41)
    print(f"C04: {'MATCH' if got == claimed else 'DIFF'} | claimed={claimed} | recomputed={got}")

# C06: Token bucket with reserve
def run_c06():
    rows = load_csv("C06")
    rows.sort(key=lambda r: int(r["request"]))
    assert [int(r["request"]) for r in rows] == list(range(1, len(rows) + 1))
    tokens = Fraction(5)
    prev_time = Fraction(0)
    accepted = 0
    rejected = 0
    consumed = Fraction(0)
    for r in rows:
        t = Fraction(r["time"])
        cost = Fraction(r["cost"])
        cls = int(r["class"])
        elapsed = t - prev_time
        assert elapsed >= 0
        tokens = min(Fraction(8), tokens + Fraction(3, 2) * elapsed)
        min_rem = Fraction(2) if cls == 0 else Fraction(0)
        if tokens - cost >= min_rem:
            tokens -= cost
            accepted += 1
            consumed += cost
        else:
            rejected += 1
        prev_time = t
    got = (accepted, rejected, int(consumed) if consumed.denominator == 1 else float(consumed), f"{float(tokens):.1f}")
    claimed = (31, 14, 76, "1.0")
    print(f"C06: {'MATCH' if got == claimed else 'DIFF'} | claimed={claimed} | recomputed={got} | exact_tokens={tokens}")

# C12: Priority queue with abandonment
def run_c12():
    rows = load_csv("C12")
    jobs = []
    for idx, r in enumerate(rows):
        jobs.append({
            "idx": idx,
            "job": r["job"],
            "arrival": int(r["arrival"]),
            "service": int(r["service"]),
            "priority": int(r["priority"]),
            "patience": int(r["patience"]),
        })
    by_arrival = {}
    for j in jobs:
        by_arrival.setdefault(j["arrival"], []).append(j)
    waiting = []
    in_service = None
    in_service_done = None
    completed = []
    abandoned = []
    t = 0
    total_jobs = len(jobs)
    while len(completed) + len(abandoned) < total_jobs:
        # 1. Completion
        if in_service is not None and in_service_done == t:
            completed.append((in_service["job"], t))
            in_service = None
            in_service_done = None
        # 2. Arrivals
        if t in by_arrival:
            waiting.extend(by_arrival[t])
        # 3. Abandonments: strictly greater than patience
        still_waiting = []
        for j in waiting:
            if t - j["arrival"] > j["patience"]:
                abandoned.append((j["job"], t))
            else:
                still_waiting.append(j)
        waiting = still_waiting
        # 4. Start job if idle
        if in_service is None and waiting:
            waiting.sort(key=lambda j: (j["priority"], j["arrival"], j["idx"]))
            in_service = waiting.pop(0)
            in_service_done = t + in_service["service"]
        t += 1
    final_comp = max(ct for _, ct in completed)
    got = (len(completed), len(abandoned), final_comp)
    claimed = (16, 12, 70)
    print(f"C12: {'MATCH' if got == claimed else 'DIFF'} | claimed={claimed} | recomputed={got}")

# C16: Round-robin scheduling
def run_c16():
    rows = load_csv("C16")
    procs = []
    for idx, r in enumerate(rows):
        procs.append({
            "idx": idx,
            "name": r["process"],
            "arrival": int(r["arrival"]),
            "work": int(r["work"]),
            "rem": int(r["work"]),
            "added": False,
        })
    t = 0
    q = deque()
    completed = []
    turnaround_sum = 0
    def add_arrivals(up_to_t):
        for p in procs:
            if not p["added"] and p["arrival"] <= up_to_t:
                p["added"] = True
                q.append(p)
    while len(completed) < len(procs):
        add_arrivals(t)
        if not q:
            next_arr = min(p["arrival"] for p in procs if not p["added"])
            t = next_arr
            continue
        p = q.popleft()
        run_for = min(3, p["rem"])
        t += run_for
        p["rem"] -= run_for
        add_arrivals(t)
        if p["rem"] > 0:
            q.append(p)
        else:
            completed.append(p["name"])
            turnaround_sum += t - p["arrival"]
    got = (tuple(completed), turnaround_sum)
    claimed = (('P01', 'P03', 'P10', 'P06', 'P02', 'P09', 'P11', 'P04', 'P12', 'P05', 'P07', 'P08'), 613)
    print(f"C16: {'MATCH' if got == claimed else 'DIFF'} | claimed={claimed} | recomputed={got}")

# C21: Network spreading process
def run_c21():
    rows = load_csv("C21")
    edges = [(int(r["node_a"]), int(r["node_b"]), int(r["strength"])) for r in rows]
    state = [0] * 10
    state[0] = 1
    state[5] = 1
    ever_infected = {0, 5}
    rng = LCG(3850)
    infected_node_steps = 0
    for step in range(1, 15):
        prev = state[:]
        nxt = state[:]
        for u, v, strength in edges:
            d = rng.draw(6)
            if prev[u] == 1 and prev[v] == 0 and d < strength:
                nxt[v] = 1
                ever_infected.add(v)
            elif prev[v] == 1 and prev[u] == 0 and d < strength:
                nxt[u] = 1
                ever_infected.add(u)
        for node in range(10):
            d = rng.draw(4)
            if prev[node] == 1 and d == 0:
                nxt[node] = 2
        state = nxt
        infected_node_steps += sum(1 for s in state if s == 1)
    got = (infected_node_steps, tuple(state), len(ever_infected))
    claimed = (50, (2, 1, 2, 2, 2, 2, 2, 2, 2, 1), 10)
    print(f"C21: {'MATCH' if got == claimed else 'DIFF'} | claimed={claimed} | recomputed={got}")

# C23: Weighted cache with pinned entries
def run_c23():
    rows = load_csv("C23")
    rows.sort(key=lambda r: int(r["request"]))
    assert [int(r["request"]) for r in rows] == list(range(1, len(rows) + 1))
    cap = 7
    # cache: list of dicts [LRU ... MRU], each {"key": k, "size": s, "pin": p}
    cache = []
    hits = 0
    evictions = 0
    rejected = 0
    for r in rows:
        key = r["key"]
        size = int(r["size"])
        pin = int(r["pin"])
        # Check if present
        found_idx = None
        for i, entry in enumerate(cache):
            if entry["key"] == key:
                found_idx = i
                break
        if found_idx is not None:
            hits += 1
            entry = cache.pop(found_idx)
            entry["pin"] = pin
            cache.append(entry)
        else:
            # Miss
            pinned_size = sum(e["size"] for e in cache if e["pin"] == 1)
            if pinned_size + size > cap:
                rejected += 1
                continue
            used = sum(e["size"] for e in cache)
            while used + size > cap:
                # find LRU unpinned
                ev_idx = None
                for i, e in enumerate(cache):
                    if e["pin"] == 0:
                        ev_idx = i
                        break
                assert ev_idx is not None
                ev = cache.pop(ev_idx)
                used -= ev["size"]
                evictions += 1
            cache.append({"key": key, "size": size, "pin": pin})
    final_order = tuple(e["key"] for e in cache)
    got = (hits, evictions, rejected, final_order)
    claimed = (53, 19, 3, ('B', 'E', 'F', 'D', 'H'))
    print(f"C23: {'MATCH' if got == claimed else 'DIFF'} | claimed={claimed} | recomputed={got}")

run_c02()
run_c03()
run_c04()
run_c06()
run_c12()
run_c16()
run_c21()
run_c23()

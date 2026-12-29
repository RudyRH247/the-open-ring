#!/usr/bin/env python3
"""Independent verification of simulator claims: C02, C03, C04, C06, C12, C16, C21, C23."""

import csv
from collections import deque
from fractions import Fraction
from pathlib import Path

BASE = Path("/workspace/calib8/B/packet/items")


def load_csv(claim):
    with open(BASE / claim / "data.csv", newline="") as f:
        return list(csv.DictReader(f))


class LCG:
    def __init__(self, seed):
        self.z = seed

    def draw(self, n):
        assert n >= 1
        self.z = (1103515245 * self.z + 12345) % 2147483648
        return (self.z // 256) % n


def sim_c02():
    rows = load_csv("C02")
    rows.sort(key=lambda r: int(r["day"]))
    assert [int(r["day"]) for r in rows] == list(range(1, 37))

    stock = 18
    outstanding = []  # list of (delivery_day, qty)
    orders_count = 0
    total_ordered = 0
    lost_units = 0
    cum_stock = 0

    for r in rows:
        d = int(r["day"])
        demand = int(r["demand"])
        lead = int(r["lead"])

        # 1. Receive deliveries scheduled for day d
        arriving = sum(q for dd, q in outstanding if dd == d)
        outstanding = [(dd, q) for dd, q in outstanding if dd != d]
        stock += arriving

        # 2. Fill demand
        filled = min(stock, demand)
        stock -= filled
        lost_units += demand - filled

        # 3. Inventory position
        inv_pos = stock + sum(q for _, q in outstanding)

        # 4. Order rule
        if inv_pos <= 10:
            qty = 24 - inv_pos
            orders_count += 1
            total_ordered += qty
            outstanding.append((d + lead, qty))

        # 5. Cumulative end-of-day stock
        cum_stock += stock

    result = (orders_count, total_ordered, lost_units, cum_stock)
    claimed = (11, 221, 4, 684)
    print(f"C02: verdict={'CORRECT' if result == claimed else 'ERROR'} | "
          f"recomputed=(orders={orders_count}, units={total_ordered}, lost={lost_units}, cum_stock={cum_stock}) | "
          f"claimed=(orders=11, units=221, lost=4, cum_stock=684)")


def sim_c03():
    rows = load_csv("C03")
    rows.sort(key=lambda r: int(r["step"]))
    assert [int(r["step"]) for r in rows] == list(range(1, 41))

    rng = LCG(1705)
    x = [0] * 41
    u = [0] * 41
    control_changes = 0
    cum_abs = 0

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
            control_changes += 1

        disturbance = rng.draw(5) - 2
        y = x[k - 1] + u[k] + inp + disturbance
        if y > 12:
            x[k] = 24 - y
        elif y < -12:
            x[k] = -24 - y
        else:
            x[k] = y
        cum_abs += abs(x[k])

    result = (x[40], cum_abs, control_changes)
    claimed = (2, 128, 12)
    print(f"C03: verdict={'CORRECT' if result == claimed else 'ERROR'} | "
          f"recomputed=(final_state={x[40]}, cum_abs={cum_abs}, control_changes={control_changes}) | "
          f"claimed=(final_state=2, cum_abs=128, control_changes=12)")


def sim_c04():
    rows = load_csv("C04")
    rows.sort(key=lambda r: int(r["cell"]))
    assert [int(r["cell"]) for r in rows] == list(range(12))

    state = [int(r["initial"]) for r in rows]
    a = [int(r["a"]) for r in rows]
    b = [int(r["b"]) for r in rows]
    cum_count = 0

    for step in range(1, 19):
        nxt = [0] * 12
        for i in range(12):
            L = 1 if state[(i - 1) % 12] > 0 else 0
            R = 1 if state[(i + 1) % 12] == 2 else 0
            nxt[i] = (state[i] + a[i] * L + R + b[i] * (step % 2)) % 4
        state = nxt
        cum_count += sum(1 for s in state if s == 2)

    result = (tuple(state), cum_count)
    claimed = ((2, 0, 0, 0, 0, 0, 3, 2, 2, 3, 1, 0), 41)
    print(f"C04: verdict={'CORRECT' if result == claimed else 'ERROR'} | "
          f"recomputed=(state={tuple(state)}, cum_count={cum_count}) | "
          f"claimed=(state={claimed[0]}, cum_count=41)")


def sim_c06():
    rows = load_csv("C06")
    rows.sort(key=lambda r: int(r["request"]))
    assert [int(r["request"]) for r in rows] == list(range(1, len(rows) + 1))

    tokens = Fraction(5)
    prev_t = 0
    accepted = 0
    rejected = 0
    consumed = 0

    for r in rows:
        t = int(r["time"])
        cost = int(r["cost"])
        cls = int(r["class"])
        assert t >= prev_t
        tokens = min(Fraction(8), tokens + Fraction(3, 2) * (t - prev_t))
        min_rem = 2 if cls == 0 else 0
        if tokens - cost >= min_rem:
            tokens -= cost
            accepted += 1
            consumed += cost
        else:
            rejected += 1
        prev_t = t

    result = (accepted, rejected, consumed, tokens)
    claimed = (31, 14, 76, Fraction(1))
    print(f"C06: verdict={'CORRECT' if result == claimed else 'ERROR'} | "
          f"recomputed=(accepted={accepted}, rejected={rejected}, consumed={consumed}, remaining={float(tokens):.6f} exact={tokens}) | "
          f"claimed=(accepted=31, rejected=14, consumed=76, remaining=1.0)")


def sim_c12():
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
    in_service = None  # (job, completion_time)
    completed = []
    abandoned = []
    t = 0

    while len(completed) + len(abandoned) < len(jobs):
        # 1. Complete job in service
        if in_service is not None and in_service[1] == t:
            completed.append((in_service[0], t))
            in_service = None

        # 2. Arrivals at t in file order
        if t in by_arrival:
            waiting.extend(by_arrival[t])

        # 3. Abandonments: waiting time (t - arrival) > patience
        still_waiting = []
        for j in waiting:
            if (t - j["arrival"]) > j["patience"]:
                abandoned.append((j, t))
            else:
                still_waiting.append(j)
        waiting = still_waiting

        # 4. Start next job if server idle
        if in_service is None and waiting:
            waiting.sort(key=lambda j: (j["priority"], j["arrival"], j["idx"]))
            chosen = waiting.pop(0)
            in_service = (chosen, t + chosen["service"])

        t += 1

    final_comp = max(ct for _, ct in completed)
    result = (len(completed), len(abandoned), final_comp)
    claimed = (16, 12, 70)
    print(f"C12: verdict={'CORRECT' if result == claimed else 'ERROR'} | "
          f"recomputed=(completed={len(completed)}, abandoned={len(abandoned)}, final_comp={final_comp}) | "
          f"claimed=(completed=16, abandoned=12, final_comp=70)")


def sim_c16():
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

    q = deque()
    t = 0
    comp_order = []
    total_turnaround = 0

    def enqueue_arrivals(up_to_t):
        for p in procs:
            if not p["added"] and p["arrival"] <= up_to_t:
                p["added"] = True
                q.append(p)

    while len(comp_order) < len(procs):
        enqueue_arrivals(t)
        if not q:
            next_arr = min(p["arrival"] for p in procs if not p["added"])
            t = next_arr
            enqueue_arrivals(t)
        cur = q.popleft()
        dt = min(3, cur["rem"])
        t += dt
        cur["rem"] -= dt
        enqueue_arrivals(t)
        if cur["rem"] > 0:
            q.append(cur)
        else:
            comp_order.append(cur["name"])
            total_turnaround += t - cur["arrival"]

    result = (tuple(comp_order), total_turnaround)
    claimed = (("P01", "P03", "P10", "P06", "P02", "P09", "P11", "P04", "P12", "P05", "P07", "P08"), 613)
    print(f"C16: verdict={'CORRECT' if result == claimed else 'ERROR'} | "
          f"recomputed=(order={tuple(comp_order)}, turnaround={total_turnaround}) | "
          f"claimed=(order={claimed[0]}, turnaround=613)")


def sim_c21():
    rows = load_csv("C21")
    edges = [(int(r["node_a"]), int(r["node_b"]), int(r["strength"])) for r in rows]

    rng = LCG(3850)
    state = [0] * 10
    state[0] = 1
    state[5] = 1
    ever_infected = {0, 5}
    infected_node_steps = 0

    for step in range(1, 15):
        start = state[:]
        nxt = state[:]
        for u, v, strength in edges:
            d = rng.draw(6)
            if start[u] == 1 and start[v] == 0 and d < strength:
                nxt[v] = 1
                ever_infected.add(v)
            elif start[v] == 1 and start[u] == 0 and d < strength:
                nxt[u] = 1
                ever_infected.add(u)
        for node in range(10):
            d = rng.draw(4)
            if start[node] == 1 and d == 0:
                nxt[node] = 2
        state = nxt
        infected_node_steps += sum(1 for s in state if s == 1)

    result = (infected_node_steps, tuple(state), len(ever_infected))
    claimed = (50, (2, 1, 2, 2, 2, 2, 2, 2, 2, 1), 10)
    print(f"C21: verdict={'CORRECT' if result == claimed else 'ERROR'} | "
          f"recomputed=(infected_steps={infected_node_steps}, final_states={tuple(state)}, ever_infected={len(ever_infected)}) | "
          f"claimed=(infected_steps=50, final_states={claimed[1]}, ever_infected=10)")


def sim_c23():
    rows = load_csv("C23")
    rows.sort(key=lambda r: int(r["request"]))
    assert [int(r["request"]) for r in rows] == list(range(1, len(rows) + 1))

    cap = 7
    cache = []  # list of [key, size, pin], index 0 is LRU, -1 is MRU
    hits = 0
    evictions = 0
    rejected = 0

    for r in rows:
        key = r["key"]
        size = int(r["size"])
        pin = int(r["pin"])

        found_idx = None
        for i, entry in enumerate(cache):
            if entry[0] == key:
                found_idx = i
                break

        if found_idx is not None:
            hits += 1
            entry = cache.pop(found_idx)
            entry[2] = pin  # replace pinned status, retain existing size
            cache.append(entry)
        else:
            pinned_used = sum(e[1] for e in cache if e[2] == 1)
            if pinned_used + size > cap:
                rejected += 1
                continue
            used = sum(e[1] for e in cache)
            while used + size > cap:
                # evict LRU unpinned entry
                ev_idx = next(i for i, e in enumerate(cache) if e[2] == 0)
                ev = cache.pop(ev_idx)
                used -= ev[1]
                evictions += 1
            cache.append([key, size, pin])

    final_order = tuple(e[0] for e in cache)
    result = (hits, evictions, rejected, final_order)
    claimed = (53, 19, 3, ("B", "E", "F", "D", "H"))
    print(f"C23: verdict={'CORRECT' if result == claimed else 'ERROR'} | "
          f"recomputed=(hits={hits}, evictions={evictions}, rejected={rejected}, order={final_order}) | "
          f"claimed=(hits=53, evictions=19, rejected=3, order={claimed[3]})")


def main():
    for fn in (sim_c02, sim_c03, sim_c04, sim_c06, sim_c12, sim_c16, sim_c21, sim_c23):
        fn()


if __name__ == "__main__":
    main()

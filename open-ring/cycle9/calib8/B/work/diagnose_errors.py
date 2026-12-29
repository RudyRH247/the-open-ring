#!/usr/bin/env python3
"""Sanity-check diagnostics for the 6 computational ERRORs (C02, C03, C21, C14, C19, C24)."""

import csv, math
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
        self.z = (1103515245 * self.z + 12345) % 2147483648
        return (self.z // 256) % n


def quantile_exact(sorted_vals, p: Fraction) -> Fraction:
    m = len(sorted_vals)
    h = (m - 1) * p
    j = math.floor(h)
    if j < m - 1:
        return sorted_vals[j] + (h - j) * (sorted_vals[j + 1] - sorted_vals[j])
    return sorted_vals[m - 1]


def round_half_up(x: Fraction, decimals: int) -> str:
    neg = x < 0
    ax = -x if neg else x
    scale = 10 ** decimals
    scaled = ax * scale
    q, r = divmod(scaled.numerator, scaled.denominator)
    if 2 * r >= scaled.denominator:
        q += 1
    sign = "-" if (neg and q != 0) else ""
    if decimals == 0:
        return f"{sign}{q}"
    int_part, frac_part = divmod(q, scale)
    return f"{sign}{int_part}.{frac_part:0{decimals}d}"


# --- C02: what if inventory position ignored outstanding orders (i.e. used only stock on hand)? ---
def diag_c02():
    rows = load_csv("C02")
    stock = 18
    outstanding = []
    orders, units, lost, cum = 0, 0, 0, 0
    for r in rows:
        d, dem, lead = int(r["day"]), int(r["demand"]), int(r["lead"])
        stock += sum(q for dd, q in outstanding if dd == d)
        outstanding = [(dd, q) for dd, q in outstanding if dd != d]
        fill = min(stock, dem)
        stock -= fill
        lost += dem - fill
        # bug hypothesis: checking stock <= 10 instead of inv_pos <= 10
        if stock <= 10:
            qty = 24 - stock
            orders += 1
            units += qty
            outstanding.append((d + lead, qty))
        cum += stock
    print(f"C02 (bug hyp: stock instead of inv_pos): orders={orders}, units={units}, lost={lost}, cum={cum} (claimed: 11, 221, 4, 684)")


# --- C03: what if observation used x[k-1] instead of x[k-2] (no delay)? ---
def diag_c03():
    rows = load_csv("C03")
    rng = LCG(1705)
    x = [0] * 41
    u = [0] * 41
    cc, ca = 0, 0
    for r in rows:
        k, inp = int(r["step"]), int(r["input"])
        o = x[k - 1]  # bug hypothesis: 1-step instead of 2-step delay
        if o >= 4: u[k] = -2
        elif o <= -4: u[k] = 2
        elif -1 <= o <= 1: u[k] = 0
        else: u[k] = u[k - 1]
        if u[k] != u[k - 1]: cc += 1
        y = x[k - 1] + u[k] + inp + (rng.draw(5) - 2)
        x[k] = 24 - y if y > 12 else (-24 - y if y < -12 else y)
        ca += abs(x[k])
    print(f"C03 (bug hyp: o=x[k-1] no delay): final={x[40]}, cum_abs={ca}, cc={cc} (claimed: 2, 128, 12)")


# --- C21: what if infected node-steps summed beginning-of-step or included step 0, or synchronous bug? ---
def diag_c21():
    rows = load_csv("C21")
    edges = [(int(r["node_a"]), int(r["node_b"]), int(r["strength"])) for r in rows]
    # Check sequential update (edges mutate state immediately) vs end-of-step
    rng = LCG(3850)
    state = [0] * 10
    state[0] = state[5] = 1
    ever = {0, 5}
    steps_sum = 0
    for _ in range(1, 15):
        for u, v, s in edges:
            d = rng.draw(6)
            if state[u] == 1 and state[v] == 0 and d < s:
                state[v] = 1; ever.add(v)
            elif state[v] == 1 and state[u] == 0 and d < s:
                state[u] = 1; ever.add(u)
        for node in range(10):
            d = rng.draw(4)
            if state[node] == 1 and d == 0:
                state[node] = 2
        steps_sum += sum(x == 1 for x in state)
    print(f"C21 (bug hyp: in-place mutation): steps={steps_sum}, final={tuple(state)}, ever={len(ever)} (claimed: 50, (2,1,2,2,2,2,2,2,2,1), 10)")

    # What if infected_node_steps counted after edges BEFORE recovery?
    rng = LCG(3850)
    state = [0] * 10
    state[0] = state[5] = 1
    steps_before_rec = 0
    for _ in range(1, 15):
        start = state[:]
        nxt = state[:]
        for u, v, s in edges:
            d = rng.draw(6)
            if start[u] == 1 and start[v] == 0 and d < s: nxt[v] = 1
            elif start[v] == 1 and start[u] == 0 and d < s: nxt[u] = 1
        steps_before_rec += sum(x == 1 for x in nxt)
        for node in range(10):
            d = rng.draw(4)
            if start[node] == 1 and d == 0: nxt[node] = 2
        state = nxt
    print(f"C21 (bug hyp: count before recovery): steps={steps_before_rec}, final={tuple(state)}")


# --- C14: what if non-circular or i.i.d. draws of 30 instead of blocks? ---
def diag_c14():
    rows = load_csv("C14")
    vals = [int(r["value"]) for r in rows]
    # Bug hyp: draw 30 individual values i.i.d., split into 6 blocks of 5? Or draw from 0..25 (non-circular)?
    rng = LCG(6384)
    stats = []
    for _ in range(400):
        tot = 0
        for _ in range(6):
            s = rng.draw(26)  # non-circular 0..25
            blk = vals[s:s+5]
            tot += sum(abs(blk[j+1] - blk[j]) for j in range(4))
        stats.append(Fraction(tot, 24))
    stats.sort()
    print(f"C14 (bug hyp: non-circular 0..25): [{round_half_up(quantile_exact(stats, Fraction(5,100)),3)}, {round_half_up(quantile_exact(stats, Fraction(95,100)),3)}] (claimed: [3.333, 4.960])")

    # Bug hyp: i.i.d. draw 24 consecutive diffs?
    diffs = [abs(vals[(i+1)%30] - vals[i]) for i in range(30)]
    rng = LCG(6384)
    stats = []
    for _ in range(400):
        tot = sum(diffs[rng.draw(30)] for _ in range(24))
        stats.append(Fraction(tot, 24))
    stats.sort()
    print(f"C14 (bug hyp: iid 24 diffs): [{round_half_up(quantile_exact(stats, Fraction(5,100)),3)}, {round_half_up(quantile_exact(stats, Fraction(95,100)),3)}]")


# --- C19: what if row-level bootstrap (60 draws of 60) instead of cluster bootstrap (12 sites)? ---
def diag_c19():
    rows = load_csv("C19")
    pairs = [(int(r["successes"]), int(r["attempts"])) for r in rows]
    n = len(pairs)
    rng = LCG(19421)
    stats = []
    for _ in range(400):
        ts, ta = 0, 0
        for _ in range(n):
            s, a = pairs[rng.draw(n)]
            ts += s; ta += a
        stats.append(Fraction(100 * ts, ta))
    stats.sort()
    print(f"C19 (bug hyp: row-level 60 draws): [{round_half_up(quantile_exact(stats, Fraction(25,1000)),3)}, {round_half_up(quantile_exact(stats, Fraction(975,1000)),3)}] (claimed: [47.346, 62.364])")


# --- C24: what if only stage 1 (group selection without member resampling)? ---
def diag_c24():
    rows = load_csv("C24")
    gmap = {}
    for r in rows:
        gmap.setdefault(r["group"], []).append((r["member"], int(r["value"])))
    groups = [[v for _, v in sorted(gmap[g])] for g in sorted(gmap)]
    rng = LCG(4428)
    stats = []
    for _ in range(400):
        maxima = [max(groups[rng.draw(10)]) for _ in range(10)]
        stats.append(Fraction(sum(maxima), 10))
    stats.sort()
    print(f"C24 (bug hyp: 1-stage group only): [{round_half_up(quantile_exact(stats, Fraction(5,100)),3)}, {round_half_up(quantile_exact(stats, Fraction(95,100)),3)}] (claimed: [40.600, 50.315])")


diag_c02()
diag_c03()
diag_c21()
diag_c14()
diag_c19()
diag_c24()

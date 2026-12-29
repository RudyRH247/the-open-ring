#!/usr/bin/env python3
"""Independent exact-rational verification of bootstrap claims: C01, C07, C13, C14, C18, C19, C20, C24."""

import csv
import math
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


def quantile_exact(sorted_vals, p: Fraction) -> Fraction:
    """Linear-interpolation quantile q(p) per definitions.md."""
    m = len(sorted_vals)
    h = (m - 1) * p
    j = math.floor(h)
    if j < m - 1:
        return sorted_vals[j] + (h - j) * (sorted_vals[j + 1] - sorted_vals[j])
    return sorted_vals[m - 1]


def round_half_up(x: Fraction, decimals: int) -> str:
    """Exact half-up rounding (ties away from zero) of a Fraction to `decimals` places."""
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


def check_c01():
    rows = load_csv("C01")
    strata = {"north": [], "central": [], "south": []}
    for r in rows:
        strata[r["stratum"]].append(int(r["value"]))
    rng = LCG(7719)
    stats = []
    weights = {"north": Fraction(2, 10), "central": Fraction(5, 10), "south": Fraction(3, 10)}
    for _ in range(400):
        stat = Fraction(0)
        for name in ("north", "central", "south"):
            vals = strata[name]
            m = len(vals)
            s = sum(vals[rng.draw(m)] for _ in range(m))
            stat += weights[name] * Fraction(s, m)
        stats.append(stat)
    stats.sort()
    lo = quantile_exact(stats, Fraction(5, 100))
    hi = quantile_exact(stats, Fraction(95, 100))
    rlo, rhi = round_half_up(lo, 3), round_half_up(hi, 3)
    claimed = ("60.817", "67.367")
    verdict = "CORRECT" if (rlo, rhi) == claimed else "ERROR"
    print(f"C01: verdict={verdict} | recomputed=[{rlo}, {rhi}] (exact={float(lo):.8f}, {float(hi):.8f}) | claimed=[{claimed[0]}, {claimed[1]}]")


def check_c07():
    rows = load_csv("C07")
    assert len(rows) == 24
    changes = [int(r["after"]) - int(r["before"]) for r in rows]
    rng = LCG(8317)
    stats = []
    for _ in range(400):
        sample = sorted(changes[rng.draw(24)] for _ in range(24))
        trimmed = sample[2:22]
        stats.append(Fraction(sum(trimmed), 20))
    stats.sort()
    lo = quantile_exact(stats, Fraction(5, 100))
    hi = quantile_exact(stats, Fraction(95, 100))
    rlo, rhi = round_half_up(lo, 3), round_half_up(hi, 3)
    claimed = ("0.050", "5.603")
    verdict = "CORRECT" if (rlo, rhi) == claimed else "ERROR"
    print(f"C07: verdict={verdict} | recomputed=[{rlo}, {rhi}] (exact={float(lo):.8f}, {float(hi):.8f}) | claimed=[{claimed[0]}, {claimed[1]}]")


def check_c13():
    rows = load_csv("C13")
    n = len(rows)
    xs = [int(r["x"]) for r in rows]
    ys = [int(r["y"]) for r in rows]
    rng = LCG(2903)
    stats = []
    discarded = 0
    while len(stats) < 400:
        idxs = [rng.draw(n) for _ in range(n)]
        sx = [xs[i] for i in idxs]
        sy = [ys[i] for i in idxs]
        # Exact integer arithmetic:
        # sum((x - mx)^2) = (n * sum(x^2) - (sum x)^2) / n
        # sum((x - mx)(y - my)) = (n * sum(x*y) - sum(x)*sum(y)) / n
        sum_x = sum(sx)
        sum_y = sum(sy)
        denom = n * sum(v * v for v in sx) - sum_x * sum_x
        if denom == 0:
            discarded += 1
            continue
        numer = n * sum(vx * vy for vx, vy in zip(sx, sy)) - sum_x * sum_y
        stats.append(Fraction(numer, denom))
    stats.sort()
    lo = quantile_exact(stats, Fraction(25, 1000))
    hi = quantile_exact(stats, Fraction(975, 1000))
    rlo, rhi = round_half_up(lo, 3), round_half_up(hi, 3)
    claimed = ("1.478", "3.037")
    verdict = "CORRECT" if (rlo, rhi) == claimed else "ERROR"
    print(f"C13: verdict={verdict} | recomputed=[{rlo}, {rhi}] (exact={float(lo):.8f}, {float(hi):.8f}, discarded={discarded}) | claimed=[{claimed[0]}, {claimed[1]}]")


def check_c14():
    rows = load_csv("C14")
    assert len(rows) == 30
    vals = [int(r["value"]) for r in rows]
    rng = LCG(6384)
    stats = []
    for _ in range(400):
        total_diff = 0
        for _ in range(6):
            s = rng.draw(30)
            blk = [vals[(s + j) % 30] for j in range(5)]
            total_diff += sum(abs(blk[j + 1] - blk[j]) for j in range(4))
        stats.append(Fraction(total_diff, 24))
    stats.sort()
    lo = quantile_exact(stats, Fraction(5, 100))
    hi = quantile_exact(stats, Fraction(95, 100))
    rlo, rhi = round_half_up(lo, 3), round_half_up(hi, 3)
    claimed = ("3.333", "4.960")
    verdict = "CORRECT" if (rlo, rhi) == claimed else "ERROR"
    print(f"C14: verdict={verdict} | recomputed=[{rlo}, {rhi}] (exact={float(lo):.8f}, {float(hi):.8f}) | claimed=[{claimed[0]}, {claimed[1]}]")


def check_c18():
    rows = load_csv("C18")
    n = len(rows)
    items = [(int(r["value"]), int(r["weight"])) for r in rows]
    rng = LCG(9166)
    stats = []
    for _ in range(400):
        sample = [items[rng.draw(n)] for _ in range(n)]
        sample.sort(key=lambda vw: vw[0])
        total_w = sum(w for _, w in sample)
        cum = 0
        med = None
        for v, w in sample:
            cum += w
            if 2 * cum >= total_w:
                med = Fraction(v)
                break
        stats.append(med)
    stats.sort()
    # 1-indexed b[k], k = max(1, ceil(400 * p))
    k_lo = max(1, math.ceil(400 * Fraction(5, 100)))
    k_hi = max(1, math.ceil(400 * Fraction(95, 100)))
    lo = stats[k_lo - 1]
    hi = stats[k_hi - 1]
    rlo, rhi = round_half_up(lo, 3), round_half_up(hi, 3)
    claimed = ("8.000", "20.000")
    verdict = "CORRECT" if (rlo, rhi) == claimed else "ERROR"
    print(f"C18: verdict={verdict} | recomputed=[{rlo}, {rhi}] (k={k_lo},{k_hi}; exact={float(lo):.8f}, {float(hi):.8f}) | claimed=[{claimed[0]}, {claimed[1]}]")


def check_c19():
    rows = load_csv("C19")
    sites_map = {}
    for r in rows:
        sites_map.setdefault(r["site"], []).append((int(r["successes"]), int(r["attempts"])))
    site_ids = sorted(sites_map.keys())
    assert len(site_ids) == 12
    site_totals = [(sum(s for s, _ in sites_map[sid]), sum(a for _, a in sites_map[sid])) for sid in site_ids]
    rng = LCG(19421)
    stats = []
    for _ in range(400):
        tot_s = 0
        tot_a = 0
        for _ in range(12):
            idx = rng.draw(12)
            tot_s += site_totals[idx][0]
            tot_a += site_totals[idx][1]
        stats.append(Fraction(100 * tot_s, tot_a))
    stats.sort()
    lo = quantile_exact(stats, Fraction(25, 1000))
    hi = quantile_exact(stats, Fraction(975, 1000))
    rlo, rhi = round_half_up(lo, 3), round_half_up(hi, 3)
    claimed = ("47.346", "62.364")
    verdict = "CORRECT" if (rlo, rhi) == claimed else "ERROR"
    print(f"C19: verdict={verdict} | recomputed=[{rlo}, {rhi}] (exact={float(lo):.8f}, {float(hi):.8f}) | claimed=[{claimed[0]}, {claimed[1]}]")


def check_c20():
    rows = load_csv("C20")
    n = len(rows)
    vals = [int(r["value"]) for r in rows]

    def sample_var(xs):
        m = len(xs)
        s = sum(xs)
        # sum((x - mean)^2) = sum(x^2) - s^2 / m = (m * sum(x^2) - s^2) / m
        num = m * sum(x * x for x in xs) - s * s
        return Fraction(num, m * (m - 1))

    theta = sample_var(vals)
    rng = LCG(5520)
    stats = []
    for _ in range(400):
        sample = [vals[rng.draw(n)] for _ in range(n)]
        stats.append(sample_var(sample))
    stats.sort()
    L = quantile_exact(stats, Fraction(5, 100))
    U = quantile_exact(stats, Fraction(95, 100))
    lo = 2 * theta - U
    hi = 2 * theta - L
    rlo, rhi = round_half_up(lo, 2), round_half_up(hi, 2)
    claimed = ("69.86", "709.16")
    verdict = "CORRECT" if (rlo, rhi) == claimed else "ERROR"
    print(f"C20: verdict={verdict} | recomputed=[{rlo}, {rhi}] (theta={float(theta):.6f}, L={float(L):.6f}, U={float(U):.6f}) | claimed=[{claimed[0]}, {claimed[1]}]")


def check_c24():
    rows = load_csv("C24")
    groups_map = {}
    for r in rows:
        groups_map.setdefault(r["group"], []).append((r["member"], int(r["value"])))
    group_ids = sorted(groups_map.keys())
    assert len(group_ids) == 10
    groups = []
    for gid in group_ids:
        members = sorted(groups_map[gid], key=lambda mv: mv[0])
        groups.append([v for _, v in members])
    rng = LCG(4428)
    stats = []
    for _ in range(400):
        maxima = []
        for _ in range(10):
            g_idx = rng.draw(10)
            g = groups[g_idx]
            m = len(g)
            chosen = [g[rng.draw(m)] for _ in range(m)]
            maxima.append(max(chosen))
        stats.append(Fraction(sum(maxima), 10))
    stats.sort()
    lo = quantile_exact(stats, Fraction(5, 100))
    hi = quantile_exact(stats, Fraction(95, 100))
    rlo, rhi = round_half_up(lo, 3), round_half_up(hi, 3)
    claimed = ("40.600", "50.315")
    verdict = "CORRECT" if (rlo, rhi) == claimed else "ERROR"
    print(f"C24: verdict={verdict} | recomputed=[{rlo}, {rhi}] (exact={float(lo):.8f}, {float(hi):.8f}) | claimed=[{claimed[0]}, {claimed[1]}]")


def main():
    for fn in (check_c01, check_c07, check_c13, check_c14, check_c18, check_c19, check_c20, check_c24):
        fn()


if __name__ == "__main__":
    main()

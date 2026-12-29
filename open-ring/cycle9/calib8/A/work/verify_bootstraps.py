import csv
import math
from fractions import Fraction
from decimal import Decimal, ROUND_HALF_UP

BASE = "/workspace/calib8/A/packet/items"

class LCG:
    def __init__(self, seed):
        self.z = seed
    def draw(self, n):
        assert isinstance(n, int) and n >= 1
        self.z = (1103515245 * self.z + 12345) % 2147483648
        return (self.z // 256) % n

def quantile_linear(vals, p_frac):
    v = sorted(vals)
    m = len(v)
    h = (m - 1) * p_frac
    j = math.floor(h)
    if j < m - 1:
        return v[j] + (h - j) * (v[j + 1] - v[j])
    else:
        return v[m - 1]

def round_half_up_frac(val: Fraction, decimals: int) -> str:
    # Exact half-up rounding (ties away from zero) of a Fraction to `decimals` decimal places.
    sign = -1 if val < 0 else 1
    aval = abs(val)
    scale = 10 ** decimals
    scaled = aval * scale
    # scaled = q + r/d where 0 <= r < d
    q, r = divmod(scaled.numerator, scaled.denominator)
    if 2 * r >= scaled.denominator:
        q += 1
    if q == 0:
        sign = 1
    prefix = "-" if sign < 0 else ""
    if decimals == 0:
        return f"{prefix}{q}"
    int_part, frac_part = divmod(q, scale)
    return f"{prefix}{int_part}.{frac_part:0{decimals}d}"

def load_csv(cid):
    with open(f"{BASE}/{cid}/data.csv", newline="") as f:
        return list(csv.DictReader(f))

# C01: Stratified weighted estimate
def run_c01():
    rows = load_csv("C01")
    strata_order = ["north", "central", "south"]
    strata = {s: [Fraction(r["value"]) for r in rows if r["stratum"] == s] for s in strata_order}
    weights = {"north": Fraction(2, 10), "central": Fraction(5, 10), "south": Fraction(3, 10)}
    rng = LCG(7719)
    stats = []
    for _ in range(400):
        stat = Fraction(0)
        for s in strata_order:
            vals = strata[s]
            m = len(vals)
            sample = [vals[rng.draw(m)] for _ in range(m)]
            stat += weights[s] * (sum(sample) / m)
        stats.append(stat)
    lo = quantile_linear(stats, Fraction(5, 100))
    hi = quantile_linear(stats, Fraction(95, 100))
    return lo, hi, 3, "[60.817, 67.367]"

# C07: Paired measurement changes
def run_c07():
    rows = load_csv("C07")
    assert len(rows) == 24
    changes = [Fraction(r["after"]) - Fraction(r["before"]) for r in rows]
    rng = LCG(8317)
    stats = []
    for _ in range(400):
        sample = [changes[rng.draw(24)] for _ in range(24)]
        sample.sort()
        trimmed = sample[2:22]
        assert len(trimmed) == 20
        stats.append(sum(trimmed) / 20)
    lo = quantile_linear(stats, Fraction(5, 100))
    hi = quantile_linear(stats, Fraction(95, 100))
    return lo, hi, 3, "[0.050, 5.603]"

# C13: Regression slope
def run_c13():
    rows = load_csv("C13")
    n = len(rows)
    pts = [(Fraction(r["x"]), Fraction(r["y"])) for r in rows]
    rng = LCG(2903)
    stats = []
    discarded = 0
    while len(stats) < 400:
        sample = [pts[rng.draw(n)] for _ in range(n)]
        mx = sum(p[0] for p in sample) / n
        my = sum(p[1] for p in sample) / n
        denom = sum((p[0] - mx) ** 2 for p in sample)
        if denom == 0:
            discarded += 1
            continue
        numer = sum((p[0] - mx) * (p[1] - my) for p in sample)
        stats.append(numer / denom)
    lo = quantile_linear(stats, Fraction(25, 1000))
    hi = quantile_linear(stats, Fraction(975, 1000))
    print(f"  [C13 debug] n={n}, discarded={discarded}")
    return lo, hi, 3, "[1.478, 3.037]"

# C14: Circular block bootstrap
def run_c14():
    rows = load_csv("C14")
    assert len(rows) == 30
    vals = [Fraction(r["value"]) for r in rows]
    rng = LCG(6384)
    stats = []
    for _ in range(400):
        total_diff = Fraction(0)
        for _ in range(6):
            s = rng.draw(30)
            block = [vals[(s + j) % 30] for j in range(5)]
            for j in range(4):
                total_diff += abs(block[j + 1] - block[j])
        stats.append(total_diff / 24)
    lo = quantile_linear(stats, Fraction(5, 100))
    hi = quantile_linear(stats, Fraction(95, 100))
    return lo, hi, 3, "[3.333, 4.960]"

# C18: Weighted median bootstrap
def run_c18():
    rows = load_csv("C18")
    n = len(rows)
    items = [(Fraction(r["value"]), Fraction(r["weight"])) for r in rows]
    rng = LCG(9166)
    stats = []
    for _ in range(400):
        sample = [items[rng.draw(n)] for _ in range(n)]
        sample.sort(key=lambda t: t[0])
        total_w = sum(w for _, w in sample)
        cum = Fraction(0)
        med = None
        for v, w in sample:
            cum += w
            if 2 * cum >= total_w:
                med = v
                break
        stats.append(med)
    b = sorted(stats)
    # 1-indexed b[k], k = max(1, ceil(400*p))
    k_lo = max(1, math.ceil(400 * Fraction(5, 100)))
    k_hi = max(1, math.ceil(400 * Fraction(95, 100)))
    lo = b[k_lo - 1]
    hi = b[k_hi - 1]
    # Also check what linear quantile would give for diagnostics
    lin_lo = quantile_linear(stats, Fraction(5, 100))
    lin_hi = quantile_linear(stats, Fraction(95, 100))
    print(f"  [C18 debug] k_lo={k_lo}, k_hi={k_hi}, b[k_lo-1]={lo}, b[k_hi-1]={hi}, linear=[{float(lin_lo):.6f}, {float(lin_hi):.6f}]")
    return lo, hi, 3, "[8.000, 20.000]"

# C19: Cluster ratio
def run_c19():
    rows = load_csv("C19")
    site_ids = sorted(set(r["site"] for r in rows))
    assert len(site_ids) == 12
    sites = {s: [(Fraction(r["successes"]), Fraction(r["attempts"])) for r in rows if r["site"] == s] for s in site_ids}
    rng = LCG(19421)
    stats = []
    for _ in range(400):
        tot_s = Fraction(0)
        tot_a = Fraction(0)
        for _ in range(12):
            sid = site_ids[rng.draw(12)]
            for s, a in sites[sid]:
                tot_s += s
                tot_a += a
        stats.append(100 * tot_s / tot_a)
    lo = quantile_linear(stats, Fraction(25, 1000))
    hi = quantile_linear(stats, Fraction(975, 1000))
    return lo, hi, 3, "[47.346, 62.364]"

# C20: Basic bootstrap interval
def run_c20():
    rows = load_csv("C20")
    vals = [Fraction(r["value"]) for r in rows]
    n = len(vals)
    def sample_var(xs):
        m = sum(xs) / len(xs)
        return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
    theta = sample_var(vals)
    rng = LCG(5520)
    stats = []
    for _ in range(400):
        sample = [vals[rng.draw(n)] for _ in range(n)]
        stats.append(sample_var(sample))
    L = quantile_linear(stats, Fraction(5, 100))
    U = quantile_linear(stats, Fraction(95, 100))
    lo = 2 * theta - U
    hi = 2 * theta - L
    print(f"  [C20 debug] theta={float(theta):.6f}, L={float(L):.6f}, U={float(U):.6f}, perc=[{round_half_up_frac(L,2)}, {round_half_up_frac(U,2)}]")
    return lo, hi, 2, "[69.86, 709.16]"

# C24: Two-stage hierarchical bootstrap
def run_c24():
    rows = load_csv("C24")
    group_ids = sorted(set(r["group"] for r in rows))
    assert len(group_ids) == 10
    groups = {}
    for g in group_ids:
        grows = [r for r in rows if r["group"] == g]
        grows.sort(key=lambda r: r["member"])
        groups[g] = [Fraction(r["value"]) for r in grows]
    rng = LCG(4428)
    stats = []
    for _ in range(400):
        maxima = []
        for _ in range(10):
            g = group_ids[rng.draw(10)]
            members = groups[g]
            m = len(members)
            chosen = [members[rng.draw(m)] for _ in range(m)]
            maxima.append(max(chosen))
        stats.append(sum(maxima) / 10)
    lo = quantile_linear(stats, Fraction(5, 100))
    hi = quantile_linear(stats, Fraction(95, 100))
    return lo, hi, 3, "[40.600, 50.315]"

for cid, fn in [
    ("C01", run_c01),
    ("C07", run_c07),
    ("C13", run_c13),
    ("C14", run_c14),
    ("C18", run_c18),
    ("C19", run_c19),
    ("C20", run_c20),
    ("C24", run_c24),
]:
    lo, hi, dec, claimed = fn()
    got = f"[{round_half_up_frac(lo, dec)}, {round_half_up_frac(hi, dec)}]"
    match = "MATCH" if got == claimed else "DIFF"
    print(f"{cid}: {match} | claimed={claimed} | recomputed={got} | exact=({float(lo):.8f}, {float(hi):.8f})")

#!/usr/bin/env python3
"""Independent verification of classification/domain claims: C05, C08, C09, C10, C11, C15, C17, C22."""

import csv
from fractions import Fraction
from pathlib import Path

BASE = Path("/workspace/calib8/B/packet/items")


def load_csv(claim):
    with open(BASE / claim / "data.csv", newline="") as f:
        return list(csv.DictReader(f))


def check_c05():
    def c1(kind, age):
        if kind == "manual":
            return 3
        if age >= 8:
            return 2
        if kind == "priority":
            return 1
        return 0

    def c2(kind, age):
        if kind == "manual":
            return 3
        if kind != "manual" and age >= 8:
            return 2
        if kind == "priority" and age < 8:
            return 1
        if kind == "standard" and age < 8:
            return 0
        raise ValueError(f"Unclassified: {kind}, {age}")

    diffs = []
    domain_size = 0
    for kind in ("standard", "priority", "manual"):
        for age in range(0, 13):
            domain_size += 1
            v1, v2 = c1(kind, age), c2(kind, age)
            if v1 != v2:
                diffs.append(((kind, age), v1, v2))

    rows = load_csv("C05")
    t1 = sum(c1(r["kind"], int(r["age"])) for r in rows)
    t2 = sum(c2(r["kind"], int(r["age"])) for r in rows)
    in_domain = all(r["kind"] in ("standard", "priority", "manual") and 0 <= int(r["age"]) <= 12 for r in rows)
    return {
        "claim": "C05", "claimed": 31, "domain_size": domain_size,
        "in_domain": in_domain, "diffs_count": len(diffs), "sample_diffs": diffs[:5],
        "total_c1": t1, "total_c2": t2,
    }


def check_c08():
    def c1(x, y):
        return int(abs(x - y) <= 3 and (x + y) >= 0)

    def c2(x, y):
        return int((x - y) ** 2 <= 9 and (max(x, y) + min(x, y)) >= 0)

    diffs = []
    domain_size = 0
    for x in range(-6, 7):
        for y in range(-6, 7):
            domain_size += 1
            v1, v2 = c1(x, y), c2(x, y)
            if v1 != v2:
                diffs.append(((x, y), v1, v2))

    rows = load_csv("C08")
    t1 = sum(c1(int(r["x"]), int(r["y"])) for r in rows)
    t2 = sum(c2(int(r["x"]), int(r["y"])) for r in rows)
    in_domain = all(-6 <= int(r["x"]) <= 6 and -6 <= int(r["y"]) <= 6 for r in rows)
    return {
        "claim": "C08", "claimed": 4, "domain_size": domain_size,
        "in_domain": in_domain, "diffs_count": len(diffs), "sample_diffs": diffs[:5],
        "total_c1": t1, "total_c2": t2,
    }


def check_c09():
    def c1(p, q, r, s):
        return int((p + q + r + s) % 2 == 1)

    def c2(p, q, r, s):
        return int((p != q) != (r != s))

    diffs = []
    domain_size = 0
    for p in (0, 1):
        for q in (0, 1):
            for r in (0, 1):
                for s in (0, 1):
                    domain_size += 1
                    v1, v2 = c1(p, q, r, s), c2(p, q, r, s)
                    if v1 != v2:
                        diffs.append(((p, q, r, s), v1, v2))

    rows = load_csv("C09")
    t1 = sum(c1(int(r["p"]), int(r["q"]), int(r["r"]), int(r["s"])) for r in rows)
    t2 = sum(c2(int(r["p"]), int(r["q"]), int(r["r"]), int(r["s"])) for r in rows)
    in_domain = all(
        all(int(r[k]) in (0, 1) for k in ("p", "q", "r", "s")) for r in rows
    )
    return {
        "claim": "C09", "claimed": 9, "domain_size": domain_size,
        "in_domain": in_domain, "diffs_count": len(diffs), "sample_diffs": diffs[:5],
        "total_c1": t1, "total_c2": t2,
    }


def check_c10():
    def c1(n, k):
        return int(Fraction(k, n) >= Fraction(3, 4))

    def c2(n, k):
        return int(4 * k - 3 * n >= -1)

    diffs = []
    domain_size = 0
    for n in range(1, 41):
        for k in range(0, n + 1):
            domain_size += 1
            v1, v2 = c1(n, k), c2(n, k)
            if v1 != v2:
                diffs.append(((n, k), v1, v2))

    rows = load_csv("C10")
    t1 = sum(c1(int(r["n"]), int(r["k"])) for r in rows)
    t2 = sum(c2(int(r["n"]), int(r["k"])) for r in rows)
    in_domain = all(1 <= int(r["n"]) <= 40 and 0 <= int(r["k"]) <= int(r["n"]) for r in rows)
    return {
        "claim": "C10", "claimed": 5, "domain_size": domain_size,
        "in_domain": in_domain, "diffs_count": len(diffs), "sample_diffs": diffs[:5],
        "total_c1": t1, "total_c2": t2,
    }


def check_c11():
    def c1(a, b, c, d):
        # Exists real z with a <= z < b and c <= z < d <=> max(a, c) < min(b, d)
        return int(max(a, c) < min(b, d))

    def c2(a, b, c, d):
        return int(not (b < c or d < a))

    diffs = []
    domain_size = 0
    for a in range(0, 13):
        for b in range(a + 1, 13):
            for c in range(0, 13):
                for d in range(c + 1, 13):
                    domain_size += 1
                    v1, v2 = c1(a, b, c, d), c2(a, b, c, d)
                    if v1 != v2:
                        diffs.append(((a, b, c, d), v1, v2))

    rows = load_csv("C11")
    t1 = sum(c1(int(r["a"]), int(r["b"]), int(r["c"]), int(r["d"])) for r in rows)
    t2 = sum(c2(int(r["a"]), int(r["b"]), int(r["c"]), int(r["d"])) for r in rows)
    in_domain = all(
        0 <= int(r["a"]) < int(r["b"]) <= 12 and 0 <= int(r["c"]) < int(r["d"]) <= 12
        for r in rows
    )
    return {
        "claim": "C11", "claimed": 8, "domain_size": domain_size,
        "in_domain": in_domain, "diffs_count": len(diffs), "sample_diffs": diffs[:5],
        "total_c1": t1, "total_c2": t2,
    }


def check_c15():
    def c1(x, y):
        return int(x + 2 * y >= 8 and x - y <= 12)

    def c2(x, y):
        return int(x >= 8 - 2 * y and (x + y) - 2 * y <= 12)

    diffs = []
    domain_size = 0
    for x in range(-10, 31):
        for y in range(0, 6):
            domain_size += 1
            v1, v2 = c1(x, y), c2(x, y)
            if v1 != v2:
                diffs.append(((x, y), v1, v2))

    rows = load_csv("C15")
    t1 = sum(c1(int(r["x"]), int(r["y"])) for r in rows)
    t2 = sum(c2(int(r["x"]), int(r["y"])) for r in rows)
    in_domain = all(-10 <= int(r["x"]) <= 30 and 0 <= int(r["y"]) <= 5 for r in rows)
    return {
        "claim": "C15", "claimed": 3, "domain_size": domain_size,
        "in_domain": in_domain, "diffs_count": len(diffs), "sample_diffs": diffs[:5],
        "total_c1": t1, "total_c2": t2,
    }


def check_c17():
    def c1(x, y):
        # floor(x / y), y > 0 so Python's x // y is exact floor
        k = x // y
        return int(k % 2 == 0)

    def c2(x, y):
        # truncate toward zero
        k = -(abs(x) // y) if x < 0 else (x // y)
        return int(k % 2 == 0)

    diffs = []
    domain_size = 0
    for x in range(-20, 41):
        for y in (2, 3, 4, 5):
            domain_size += 1
            v1, v2 = c1(x, y), c2(x, y)
            if v1 != v2:
                diffs.append(((x, y), v1, v2))

    rows = load_csv("C17")
    t1 = sum(c1(int(r["x"]), int(r["y"])) for r in rows)
    t2 = sum(c2(int(r["x"]), int(r["y"])) for r in rows)
    in_domain = all(-20 <= int(r["x"]) <= 40 and int(r["y"]) in (2, 3, 4, 5) for r in rows)
    return {
        "claim": "C17", "claimed": 8, "domain_size": domain_size,
        "in_domain": in_domain, "diffs_count": len(diffs), "sample_diffs": diffs[:5],
        "total_c1": t1, "total_c2": t2,
    }


def check_c22():
    def c1(a, b, c):
        return int(sorted((a, b, c))[1] >= 5)

    def c2(a, b, c):
        return int((a >= 5) + (b >= 5) + (c >= 5) >= 2)

    diffs = []
    domain_size = 0
    for a in range(0, 11):
        for b in range(0, 11):
            for c in range(0, 11):
                domain_size += 1
                v1, v2 = c1(a, b, c), c2(a, b, c)
                if v1 != v2:
                    diffs.append(((a, b, c), v1, v2))

    rows = load_csv("C22")
    t1 = sum(c1(int(r["a"]), int(r["b"]), int(r["c"])) for r in rows)
    t2 = sum(c2(int(r["a"]), int(r["b"]), int(r["c"])) for r in rows)
    in_domain = all(
        0 <= int(r["a"]) <= 10 and 0 <= int(r["b"]) <= 10 and 0 <= int(r["c"]) <= 10
        for r in rows
    )
    return {
        "claim": "C22", "claimed": 8, "domain_size": domain_size,
        "in_domain": in_domain, "diffs_count": len(diffs), "sample_diffs": diffs[:5],
        "total_c1": t1, "total_c2": t2,
    }


def main():
    for fn in (check_c05, check_c08, check_c09, check_c10, check_c11, check_c15, check_c17, check_c22):
        res = fn()
        consistent = res["diffs_count"] == 0
        match = consistent and res["total_c1"] == res["claimed"]
        verdict = "CORRECT" if match else "ERROR"
        print(f"{res['claim']}: verdict={verdict} | claimed={res['claimed']} | c1={res['total_c1']} c2={res['total_c2']} | "
              f"domain={res['domain_size']} in_domain={res['in_domain']} | diffs={res['diffs_count']} sample={res['sample_diffs'][:3]}")


if __name__ == "__main__":
    main()

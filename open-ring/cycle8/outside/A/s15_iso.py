#!/usr/bin/env python3
"""Checker A: ISO 53-week years 2000-2399, cyclic shift mismatch minimum. Uses datetime ISO calendar (independent of the claim's Thursday formula)."""
import datetime
w = [datetime.date(y, 12, 28).isocalendar()[1] for y in range(2000, 2400)]
n = len(w)
d = {k: sum(w[i] != w[(i + k) % n] for i in range(n)) for k in range(1, n)}
best = min(d.values())
print("n", n, "long years", w.count(53), "min", best, "argmins", [k for k, v in d.items() if v == best])
print("second best", sorted(set(d.values()))[:4])

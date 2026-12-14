#!/usr/bin/env python3
"""Stranger verification for Public Proof Board wave 1. Stdlib only.
Run from repo root:  python3 proof_board/verify_all.py
Checks: (1) Brocard certificate 50,000 rows; (2) W(2,4)=35 colouring +
exhaustive UNSAT rerun; (3) Schur S(4)=44 colouring + exhaustive UNSAT
rerun. Expected total runtime: under ~2 minutes."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brocard_b, vdw_b, schur_b

VDW34 = "RRBRRRBBBRBRRBRRRBBBRBRRBRRRBBBRBB"
SCHUR44_A = "ABACACBBDDDDCDADABACBCCBCABADCDCBDDDBBCACABA"
SCHUR44_B = "01102232011030112320333302321203011020220110"

def check_vdw_colouring(s):
    assert len(s) == 34
    for a in range(1, 35):
        for d in range(1, 35):
            if a + 3 * d > 34: break
            cols = {s[a - 1], s[a + d - 1], s[a + 2 * d - 1], s[a + 3 * d - 1]}
            assert len(cols) == 2, (a, d)
    print("W(2,4): 34-colouring valid, no monochromatic 4-term AP")

def check_schur_colouring(s, label):
    assert len(s) == 44, (label, len(s))
    for x in range(1, 45):
        for y in range(x, 45):
            if x + y <= 44:
                assert not (s[x - 1] == s[y - 1] == s[x + y - 1]), (label, x, y)
    print(f"S(4): 44-colouring {label} valid, no monochromatic x+y=z")

if __name__ == "__main__":
    t = time.time()
    cert = os.path.join(os.path.dirname(os.path.abspath(__file__)), "brocard_cert_a.csv")
    brocard_b.verify_cert(cert)
    print("Brocard: no solution n in [10^15+10001, 10^15+60000], all 50,000 excluded by prime witnesses")
    check_vdw_colouring(VDW34)
    r, nodes, dt = vdw_b.solve(35)
    assert r is None
    print(f"W(2,4): exhaustive search confirms 35 impossible (DPLL nodes={nodes}, {dt:.1f}s)")
    check_schur_colouring(SCHUR44_A, "A")
    check_schur_colouring(SCHUR44_B, "B")
    r, nodes, dt = schur_b.solve(45, time_limit=600)
    assert r is False
    print(f"S(4): exhaustive search confirms 45 impossible (nodes={nodes}, {dt:.1f}s)")
    print(f"ALL CHECKS PASS in {time.time()-t:.1f}s")

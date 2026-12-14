# Exp 1 v4 reconciliation (2026-12-13 ~22:43 CT)
Frozen prereg: PREREG.md 532dc38bf829…, SPEC.md 49ae8f045567… (published in commit 8709000 before any confirmation run).
S5 agreement: STRONG.
- results.csv: 3,992 rows each, identical keys, every field value identical (max difference 0; files differ only in formatting bytes).
- delta*: both B=2.2 (J 9.826400; runner-up 2.4 at 9.843037, gap 0.0166), B_fixed=2.0 (J 9.782520; runner-up 2.2, gap 0.0077). No J within 1e-9 of the minimum other than the pick.
- Tests 1-10: identical D, CI and verdicts (max numeric difference 0).
- Claims: both implementations Claim_B ADOPTED, Claim_B_fixed ADOPTED.
Results (CONF n=256, theta=ln 1.5): H1 +2.7988 [2.7609, 2.8366]; H2 +0.7107 [0.6508, 0.7710] (2.04x faster than open); H3 +0.7956 [0.7313, 0.8608] (2.22x faster than timing-matched null); NI_B +0.00097 [-0.00016, +0.00313]; V1_B +1.7667 [1.7475, 1.7867]; H4 +2.7939; H5 +0.7058 [0.6464, 0.7675]; H6 +0.7960 [0.7391, 0.8543]; NI_Bf +0.00104; V1_Bf +1.2515.
Negatives and caveats (equal prominence):
- H1/H4 are lower bounds: control never reaches 0.99 (censored 256/256), so "faster than control" mostly means control never gets there.
- At R>=0.9 control is faster than both gates (X1 -0.7931 [-0.8411, -0.7440]; medians 6,122.5 control vs 13,818 B* vs 28,926.5 open).
- Selection robustness failed for both variants: best delta on CONF64 is 2.4 for B and 2.2 for B_fixed.
- delta*_B missed the designer's 75% prediction (2.4); inside the 95% band.
- PREREG statement that open reaches 0.99 on every seed is wrong: seed 4175 censored (R_last10 0.733). N_B(2.2) censored on 3 seeds. G-CENS (>25) not triggered.
- NI_B worst seed (4026) at -0.0099999, at the -0.01 margin.
- The designer ran a 64-seed pilot on design-only seeds before freezing (PREREG s0); v4 is a replication of a pilot effect on fresh seeds, not a blind discovery.

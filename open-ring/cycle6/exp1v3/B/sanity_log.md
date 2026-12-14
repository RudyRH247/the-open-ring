
## Stage 0 attempt at 2026-12-13 21:59:36 CST
- S-DISJ: sets disjoint=True, RNG seed values collision-free=True (3753 values) -> PASS
- S-ORIG: graphs+phi0 exact for seeds 0..23 = True; runs=168; max |final_R - orig| = 0.0 (bar 1e-12) -> PASS
- S-REP: rows=352 of 352; max |final_R diff| = 0.0; max |R_last10 diff| = 2.9698465908722937e-13 (bar 1e-9) -> PASS
- S-PI: seeds 0..7, max |X - OPEN| over B(pi), B_fixed(pi), N_B(ones), N_Bf(ones) x (final_R, R_last10) = 0.0 (bar 1e-12); B(pi) pass_rate exactly 1 on all seeds = True; B_fixed(pi) pass_rate 1 = True; B/B_fixed(pi) block p all ones = True -> PASS
- S-DET: control seed 2000 T=30000 twice: R_last10 0.9528364893187454 vs 0.9528364893187454; final_R 0.9363628878787134 vs 0.9363628878787134 -> PASS
- **Stage 0 overall: PASS**

Budget projection after Stage 0: S-REP measured 20.6 s CPU for 22.08M steps = 0.93 us/step. Remaining planned steps (TUNE 460.8M, CONF 614.4M incl. nulls in-job, CURVE ~384M, S30 ~200M, S600 153.6M) ~ 1.81G steps -> ~1690 s ~ 28 min single-core projected; total < 2 h. Proceed.

# Exp 1 v3 — implementer B — RESULTS

Status: all stages complete (Stage 0 → 1 → 2 → 3 in order), analysis run once. Labels: every number below is [VERIFIED] from my own runs (results.csv, analysis.json); interpretations are marked [SPECULATION]. Implementer-level only: A/B agreement (S5) and final outcomes belong to the reconciler.

## Headline (negatives first)
- **Claim_B: NOT ADOPTED** — reasons ATTRIBUTION FAILURE + FALSIFIED. H1 SUPPORTED (+0.04985), **H2 FALSIFIED** (B(2.4) − open = −3.8e-05, CI upper 2.1e-15 < 0.01). V1_B PASS, V2 PASS.
- **Claim_B_fixed: NOT ADOPTED** — reasons ATTRIBUTION FAILURE + FALSIFIED + VALIDITY NOT ESTABLISHED. δ*_Bf = π (**edge pick: "no gate is best"**), so B_fixed(δ*) is identically OPEN: H4 D = 0 exactly → FALSIFIED; V1_Bf NOT EVALUABLE (0 of 256 seeds have a failed attempt).
- **Ceiling: headroom 1 − mean(open R_last10) at T_P = 2.2e-16, below θ = 0.01.** open reaches R = 1 (to float precision) on all 256 CONF seeds. H2/H4 could not be SUPPORTED by construction.
- **Selection rule is degenerate at T_P (major caveat for the reconciler).** On TUNE, B for δ ≥ 2.4 and B_fixed for δ ≥ 1.4 all have m_δ = 1 within ~4e-15, and SE of the best cell is ~1.9e-15. δ* was therefore decided by floating-point rounding noise: δ*_B = 2.4 clears the threshold by +6.7e-16 (2.8 misses by −1.4e-15); δ*_Bf = π because 1.4…2.8 miss by −2e-16…−4e-15. Many m_δ are within 1e-9 of the selection boundary, so PREREG s5's tie-break flag applies. A different but equally valid summation order (e.g. np.mean vs python sum) could give different δ* values in A. I applied the rule exactly as frozen and did not change it.

## Sanity gates (Stage 0) — all PASS
| gate | result | numbers |
|---|---|---|
| S-DISJ | PASS | seed sets disjoint; 3,753 RNG seed values (graph, dyn ci 0..6, null) collision-free |
| S-ORIG | PASS | graphs + phi0 exact for seeds 0..23; 168 runs; max |final_R − exp1_raw| = 0 (bar 1e-12) |
| S-REP | PASS | 352/352 rows; max |final_R diff| = 0; max |R_last10 diff| = 2.970e-13 (bar 1e-9) |
| S-PI | PASS | seeds 0..7: B(π), B_fixed(π), N_B(ones), N_Bf(ones) vs OPEN, max diff = 0 (bar 1e-12); B(π) pass_rate exactly 1 on all 8; B/B_fixed(π) block pass rates all 1 |
| S-DET | PASS | control seed 2000 T=30000 twice: R_last10 0.9528364893187454 both; final_R 0.9363628878787134 both |
No gate failed; one Stage-0 attempt only (sanity_log.md).

## δ* per variant (Stage 1, TUNE 1000..1063, T=300000)
- **δ*_B = 2.4 — interior** (not 0.8, not π). Argmax was 2.6.
- **δ*_B_fixed = π — EDGE pick** (top of grid = no-gate limit).
Both chosen by a float-noise-level margin (see headline).

### B
| δ | TUNE m_δ (64 seeds, T_P) | m_δ − (m_best − SE) | CONF64 mean (T_P) |
|---|---|---|---|
| 0.8000 | 0.27258986339882646 | -7.27e-1 | 0.260933 |
| 1.0000 | 0.34593136193248658 | -6.54e-1 | 0.371356 |
| 1.2000 | 0.61881174460588939 | -3.81e-1 | 0.565497 |
| 1.4000 | 0.79362043633139778 | -2.06e-1 | 0.841122 |
| 1.6000 | 0.95203575451121947 | -4.80e-2 | 0.944840 |
| 1.8000 | 0.99263775028214019 | -7.36e-3 | 0.986723 |
| 2.0000 | 0.99813887742943375 | -1.86e-3 | 0.997120 |
| 2.2000 | 0.99938634826604356 | -6.14e-4 | 0.999844 |
| 2.4000 | 1.0000000000000018 | 6.66e-16 | 0.999847 |
| 2.6000 | 1.0000000000000031 | 2.00e-15 | 1.000000 |
| 2.8000 | 0.99999999999999967 | -1.44e-15 | 1.000000 |
| 3.1416 | 1.0000000000000029 | 1.78e-15 | 1.000000 |

best = 2.6000, m_best = 1.0000000000000031, SE = 1.930e-15; δ* = 2.4000; CONF64-best = 2.8000 (equals δ*: false)

### B_fixed
| δ | TUNE m_δ (64 seeds, T_P) | m_δ − (m_best − SE) | CONF64 mean (T_P) |
|---|---|---|---|
| 0.8000 | 0.92371193923353823 | -7.63e-2 | 0.834202 |
| 1.0000 | 0.98934129471988941 | -1.07e-2 | 0.985809 |
| 1.2000 | 0.99999999973513842 | -2.65e-10 | 1.000000 |
| 1.4000 | 0.99999999999999745 | -3.66e-15 | 1.000000 |
| 1.6000 | 0.99999999999999745 | -3.66e-15 | 1.000000 |
| 1.8000 | 1.0000000000000009 | -2.22e-16 | 1.000000 |
| 2.0000 | 0.99999999999999711 | -4.00e-15 | 1.000000 |
| 2.2000 | 1.0000000000000002 | -8.88e-16 | 1.000000 |
| 2.4000 | 0.99999999999999933 | -1.78e-15 | 1.000000 |
| 2.6000 | 0.99999999999999867 | -2.44e-15 | 1.000000 |
| 2.8000 | 1.0000000000000002 | -8.88e-16 | 1.000000 |
| 3.1416 | 1.0000000000000029 | 1.78e-15 | 1.000000 |

best = 3.1416, m_best = 1.0000000000000029, SE = 1.824e-15; δ* = 3.1416; CONF64-best = 2.2000 (equals δ*: false)

S-7: CONF64-best ≠ δ* for both variants (B: 2.8 vs 2.4; B_fixed: 2.2 vs π) — again differences of order 1e-15 among R≈1 cells.

## Primary hypotheses (CONF 2000..2255, T_P=300000, R_last10, n=256, θ=0.01)
| test | D | 95% CI | verdict |
|---|---|---|---|
| H1 B(2.4) − control | 0.04985 | [0.04968, 0.05002] | **SUPPORTED** |
| H2 B(2.4) − open | -3.817e-5 | [-1.145e-4, 2.099e-15] | **FALSIFIED** |
| H3 B_fixed(π) − control | 0.04989 | [0.04974, 0.05004] | **SUPPORTED** |
| H4 B_fixed(π) − open | 0 (exact) | [0, 0] | **FALSIFIED** |
Means at T_P (CONF256): control 0.95010, open 1.00000, B(2.4) 0.999962 (one seed of 256 below 0.9999: min 0.99023; all others R=1 to float precision), B_fixed(π) 1.00000 (identical to open run-by-run).

## Validity V1 (gate g minus time-matched null g; PASS iff evaluable and CI lo > 0.5 rad)
- **V1_B: PASS.** mean(dg) = 1.81527 rad, CI [1.79835, 1.83225], 256/256 seeds evaluable. mean g: B(2.4) 2.60828, N_B 0.79302, original noise_gate(2.4) 1.46227 (descriptive; only 19/256 seeds had any failed attempt). Pass rates: B 0.99773, N_B 0.99773, noise_gate 1.00000.
- **V1_Bf: NOT EVALUABLE.** B_fixed(π) and N_Bf never fail (pass_rate 1.0), 0/256 seeds have g defined (need ≥ 205). No bootstrap draw was possible (n=0; see ambiguity 9 — this changes the rng sequence for all later tests relative to an implementation that handles n=0 differently; H1–H4 and V1_B come earlier and are unaffected).

## Convergence V2 (|mean(R_prev10 − R_last10)| ≤ 0.005)
| condition | mean | CI | |
|---|---|---|---|
| control | 8.533e-5 | [-1.188e-4, 2.909e-4] | PASS |
| open | -3.980e-14 | [-1.194e-13, 9.541e-18] | PASS |
| B(2.4) | 0 | [0, 0] | PASS |
| B_fixed(π) | -3.980e-14 | (= open) | PASS |

## Claim verdicts (SPEC s7 / PREREG s6, implementer level)
- **Claim_B: NOT ADOPTED — ATTRIBUTION FAILURE, FALSIFIED** (H1 SUPPORTED, H2 FALSIFIED, V1_B PASS, V2 PASS).
- **Claim_B_fixed: NOT ADOPTED — ATTRIBUTION FAILURE, FALSIFIED, VALIDITY NOT ESTABLISHED** (H3 SUPPORTED, H4 FALSIFIED, V1_Bf NOT EVALUABLE, V2 PASS).
- Ceiling headroom = 2.2e-16 < θ: stated as required.

## Secondary horizons and exploratory tests (EXPLORATORY, no adoption weight)
| test | D | CI | n | label |
|---|---|---|---|---|
| X11_open-control_TP | 0.04989 | [0.04974, 0.05004] | 256 | SUPPORTED |
| X12_S600_B-control | 0.04979 | [0.04961, 0.04998] | 64 | SUPPORTED |
| X13_S600_B-open | 9.94e-16 | [-4.10e-15, 6.21e-15] | 64 | FALSIFIED |
| X14_S600_Bf-control | 0.04979 | [0.04961, 0.04997] | 64 | SUPPORTED |
| X15_S600_Bf-open | 0.00000 | [0.00000, 0.00000] | 64 | FALSIFIED |
| X16_S30_B-control | 0.02026 | [0.00554, 0.03299] | 256 | SUPPORTED |
| X17_S30_B-open | 0.21354 | [0.18203, 0.24540] | 256 | SUPPORTED |
| X18_S30_Bf-control | -0.19328 | [-0.22334, -0.16304] | 256 | FALSIFIED |
| X19_S30_Bf-open | 0.00000 | [0.00000, 0.00000] | 256 | FALSIFIED |
| X20_w150k_B-control | 0.04976 | [0.04954, 0.04999] | 256 | SUPPORTED |
| X21_w150k_B-open | 0.00475 | [-1.44e-5, 0.01186] | 256 | INCONCLUSIVE |
| X22_w150k_Bf-control | 0.04501 | [0.03805, 0.04979] | 256 | SUPPORTED |
| X23_w150k_Bf-open | 0.00000 | [0.00000, 0.00000] | 256 | FALSIFIED |
| X24_B1.6-control_TP_CONF64 | -0.00539 | [-0.03071, 0.01513] | 64 | INCONCLUSIVE |
| X25_B1.6-open_TP_CONF64 | -0.05516 | [-0.08002, -0.03474] | 64 | FALSIFIED |

Notes: at T=30000 (v2 horizon, same δ*) B(2.4) beats open by +0.2135 and control by +0.0203, but B_fixed(π)=open loses to control by −0.1933; open is only 0.757 at 30k (137/256 seeds below control−0.1) and 1.000 at 300k. **The sign of H2 differs between T_30 (+0.21) and T_P (−3.8e-05)**; per PREREG s6 the primary verdict stays the T_P one. At the 150k window B − open is +0.00475 [−1.4e-05, +0.0119] (INCONCLUSIVE). v2's δ=1.6 at T_P: B(1.6) − open = −0.0552 [−0.0800, −0.0347] (8/64 seeds stuck below control−0.1). S600 (64 seeds, T=600000): control 0.9502, open 1.0000, B(2.4) 1.0000, B_fixed(π) 1.0000. [SPECULATION] At long horizon the gate's only measurable effect in this model is convergence speed (median time_to_09: B(2.4) 14,819 vs open 31,860 steps, T_P CONF256), not the plateau.

### Curves — T_P, CONF64
| cell | mean R_last10 | frac ≥0.9 | pass_rate | median t09 (reached) | n reached / n | n < control−0.1 |
|---|---|---|---|---|---|---|
| control | 0.95023 | 1.0000 | — | 6001.0 | 64/64 | 0 |
| open | 1.00000 | 1.0000 | 1.00000 | 33453.0 | 64/64 | 0 |
| B(0.8) | 0.26093 | 0.0156 | 0.58003 | 220997.0 | 1/64 | 63 |
| B(1) | 0.37136 | 0.0469 | 0.68309 | 89132.0 | 3/64 | 61 |
| B(1.2) | 0.56550 | 0.2500 | 0.79270 | 57522.5 | 16/64 | 46 |
| B(1.4) | 0.84112 | 0.5781 | 0.91150 | 35928.0 | 37/64 | 21 |
| B(1.6) | 0.94484 | 0.8125 | 0.95739 | 25866.0 | 52/64 | 8 |
| B(1.8) | 0.98672 | 0.9844 | 0.98391 | 16551.0 | 63/64 | 1 |
| B(2) | 0.99712 | 1.0000 | 0.99288 | 14505.0 | 64/64 | 0 |
| B(2.2) | 0.99984 | 1.0000 | 0.99659 | 13124.0 | 64/64 | 0 |
| B(2.4) | 0.99985 | 1.0000 | 0.99756 | 15386.5 | 64/64 | 0 |
| B(2.6) | 1.00000 | 1.0000 | 0.99869 | 15765.0 | 64/64 | 0 |
| B(2.8) | 1.00000 | 1.0000 | 0.99926 | 21971.5 | 64/64 | 0 |
| B(3.142) | 1.00000 | 1.0000 | 1.00000 | 33453.0 | 64/64 | 0 |
| B_fixed(0.8) | 0.83420 | 0.7500 | 0.72055 | 57016.0 | 48/64 | 16 |
| B_fixed(1) | 0.98581 | 0.9531 | 0.85732 | 46060.0 | 62/64 | 3 |
| B_fixed(1.2) | 1.00000 | 1.0000 | 0.92961 | 28201.5 | 64/64 | 0 |
| B_fixed(1.4) | 1.00000 | 1.0000 | 0.96460 | 21960.5 | 64/64 | 0 |
| B_fixed(1.6) | 1.00000 | 1.0000 | 0.98184 | 17468.0 | 64/64 | 0 |
| B_fixed(1.8) | 1.00000 | 1.0000 | 0.99055 | 14134.0 | 64/64 | 0 |
| B_fixed(2) | 1.00000 | 1.0000 | 0.99450 | 13968.5 | 64/64 | 0 |
| B_fixed(2.2) | 1.00000 | 1.0000 | 0.99655 | 12904.0 | 64/64 | 0 |
| B_fixed(2.4) | 1.00000 | 1.0000 | 0.99768 | 14367.5 | 64/64 | 0 |
| B_fixed(2.6) | 1.00000 | 1.0000 | 0.99852 | 14790.5 | 64/64 | 0 |
| B_fixed(2.8) | 1.00000 | 1.0000 | 0.99905 | 23403.5 | 64/64 | 0 |
| B_fixed(3.142) | 1.00000 | 1.0000 | 1.00000 | 33453.0 | 64/64 | 0 |

### Curves — T=30000, CONF256
| cell | mean R_last10 | frac ≥0.9 | pass_rate | median t09 (reached) | n reached / n | n < control−0.1 |
|---|---|---|---|---|---|---|
| control | 0.95024 | 1.0000 | — | 6406.0 | 256/256 | 0 |
| open | 0.75696 | 0.4102 | 1.00000 | 20176.0 | 115/256 | 137 |
| B(0.8) | 0.15048 | 0.0000 | 0.49718 | — | 0/256 | 256 |
| B(1) | 0.24484 | 0.0000 | 0.58726 | — | 0/256 | 256 |
| B(1.2) | 0.40853 | 0.0156 | 0.67651 | 27757.0 | 6/256 | 247 |
| B(1.4) | 0.65015 | 0.2266 | 0.77195 | 24148.0 | 67/256 | 179 |
| B(1.6) | 0.86003 | 0.6211 | 0.85960 | 19892.5 | 166/256 | 77 |
| B(1.8) | 0.95179 | 0.8945 | 0.91582 | 17389.5 | 234/256 | 19 |
| B(2) | 0.97034 | 0.9375 | 0.94705 | 14741.0 | 243/256 | 13 |
| B(2.2) | 0.96837 | 0.9375 | 0.96636 | 13402.0 | 243/256 | 13 |
| B(2.4) | 0.97050 | 0.9219 | 0.97847 | 13619.0 | 241/256 | 15 |
| B(2.6) | 0.94522 | 0.8672 | 0.98657 | 15318.0 | 227/256 | 29 |
| B(2.8) | 0.90016 | 0.7500 | 0.99283 | 18180.0 | 204/256 | 49 |
| B(3.142) | 0.75696 | 0.4102 | 1.00000 | 20176.0 | 115/256 | 137 |
| B_fixed(0.8) | 0.37329 | 0.0000 | 0.49209 | 29144.0 | 2/256 | 254 |
| B_fixed(1) | 0.60559 | 0.0977 | 0.62007 | 26507.0 | 39/256 | 211 |
| B_fixed(1.2) | 0.80845 | 0.4180 | 0.73525 | 24656.0 | 128/256 | 116 |
| B_fixed(1.4) | 0.93491 | 0.8086 | 0.82891 | 20806.5 | 218/256 | 32 |
| B_fixed(1.6) | 0.97754 | 0.9453 | 0.88995 | 17493.5 | 244/256 | 13 |
| B_fixed(1.8) | 0.98918 | 0.9727 | 0.92879 | 14998.0 | 250/256 | 7 |
| B_fixed(2) | 0.98980 | 0.9688 | 0.95181 | 13465.5 | 250/256 | 6 |
| B_fixed(2.2) | 0.98378 | 0.9648 | 0.96683 | 13524.0 | 249/256 | 7 |
| B_fixed(2.4) | 0.97355 | 0.9336 | 0.97754 | 13913.0 | 241/256 | 16 |
| B_fixed(2.6) | 0.93902 | 0.8242 | 0.98499 | 15479.0 | 222/256 | 33 |
| B_fixed(2.8) | 0.90177 | 0.7500 | 0.99110 | 18984.0 | 203/256 | 50 |
| B_fixed(3.142) | 0.75696 | 0.4102 | 1.00000 | 20176.0 | 115/256 | 137 |

### Primary runs — T_P, CONF256
| cell | mean R_last10 | frac ≥0.9 | pass_rate | median t09 (reached) | n reached / n | n < control−0.1 |
|---|---|---|---|---|---|---|
| control | 0.95011 | 1.0000 | — | 6171.5 | 256/256 | 0 |
| open | 1.00000 | 1.0000 | 1.00000 | 31860.0 | 256/256 | 0 |
| B(2.4) | 0.99996 | 1.0000 | 0.99773 | 14819.0 | 256/256 | 0 |
| B_fixed(3.142) | 1.00000 | 1.0000 | 1.00000 | 31860.0 | 256/256 | 0 |
| noise_gate(2.4) | 1.00000 | 1.0000 | 1.00000 | 32389.0 | 256/256 | 0 |
| N_B(2.4) | 0.99806 | 0.9961 | 0.99773 | 30235.0 | 255/256 | 1 |
| N_Bf(3.142) | 1.00000 | 1.0000 | 1.00000 | 31860.0 | 256/256 | 0 |

### S600 — T=600000, CONF64
| cell | mean R_last10 | frac ≥0.9 | pass_rate | median t09 (reached) | n reached / n | n < control−0.1 |
|---|---|---|---|---|---|---|
| control | 0.95021 | 1.0000 | — | 6653.5 | 64/64 | 0 |
| open | 1.00000 | 1.0000 | 1.00000 | 33453.0 | 64/64 | 0 |
| B(2.4) | 1.00000 | 1.0000 | 0.99893 | 13468.5 | 64/64 | 0 |
| B_fixed(3.142) | 1.00000 | 1.0000 | 1.00000 | 33453.0 | 64/64 | 0 |

### Full-curve paired tests (26+)
| test | D | CI | n | label |
|---|---|---|---|---|
| X26_curve_B(0.8)-control_TP_CONF64 | -0.68930 | [-0.73093, -0.64295] | 64 | FALSIFIED |
| X27_curve_B(0.8)-control_T30_CONF | -0.79976 | [-0.80958, -0.78973] | 256 | FALSIFIED |
| X28_curve_B(0.8)-open_TP_CONF64 | -0.73907 | [-0.78079, -0.69281] | 64 | FALSIFIED |
| X29_curve_B(0.8)-open_T30_CONF | -0.60648 | [-0.63440, -0.57716] | 256 | FALSIFIED |
| X30_curve_B(1)-control_TP_CONF64 | -0.57887 | [-0.63941, -0.51516] | 64 | FALSIFIED |
| X31_curve_B(1)-control_T30_CONF | -0.70539 | [-0.72121, -0.68913] | 256 | FALSIFIED |
| X32_curve_B(1)-open_TP_CONF64 | -0.62864 | [-0.68816, -0.56642] | 64 | FALSIFIED |
| X33_curve_B(1)-open_T30_CONF | -0.51212 | [-0.54183, -0.48244] | 256 | FALSIFIED |
| X34_curve_B(1.2)-control_TP_CONF64 | -0.38473 | [-0.46253, -0.30335] | 64 | FALSIFIED |
| X35_curve_B(1.2)-control_T30_CONF | -0.54171 | [-0.56842, -0.51578] | 256 | FALSIFIED |
| X36_curve_B(1.2)-open_TP_CONF64 | -0.43450 | [-0.51414, -0.35676] | 64 | FALSIFIED |
| X37_curve_B(1.2)-open_T30_CONF | -0.34843 | [-0.38360, -0.31102] | 256 | FALSIFIED |
| X38_curve_B(1.4)-control_TP_CONF64 | -0.10911 | [-0.16673, -0.05776] | 64 | FALSIFIED |
| X39_curve_B(1.4)-control_T30_CONF | -0.30009 | [-0.33227, -0.26900] | 256 | FALSIFIED |
| X40_curve_B(1.4)-open_TP_CONF64 | -0.15888 | [-0.21744, -0.10684] | 64 | FALSIFIED |
| X41_curve_B(1.4)-open_T30_CONF | -0.10681 | [-0.14862, -0.06460] | 256 | FALSIFIED |
| X42_curve_B(1.6)-control_TP_CONF64 | -0.00539 | [-0.03026, 0.01529] | 64 | INCONCLUSIVE |
| X43_curve_B(1.6)-control_T30_CONF | -0.09021 | [-0.11349, -0.06791] | 256 | FALSIFIED |
| X44_curve_B(1.6)-open_TP_CONF64 | -0.05516 | [-0.07924, -0.03503] | 64 | FALSIFIED |
| X45_curve_B(1.6)-open_T30_CONF | 0.10307 | [0.06870, 0.13816] | 256 | SUPPORTED |
| X46_curve_B(1.8)-control_TP_CONF64 | 0.03649 | [0.02915, 0.04260] | 64 | SUPPORTED |
| X47_curve_B(1.8)-control_T30_CONF | 0.00155 | [-0.01430, 0.01511] | 256 | INCONCLUSIVE |
| X48_curve_B(1.8)-open_TP_CONF64 | -0.01328 | [-0.02066, -0.00721] | 64 | FALSIFIED |
| X49_curve_B(1.8)-open_T30_CONF | 0.19483 | [0.16220, 0.22727] | 256 | SUPPORTED |
| X50_curve_B(2)-control_TP_CONF64 | 0.04689 | [0.04405, 0.04898] | 64 | SUPPORTED |
| X51_curve_B(2)-control_T30_CONF | 0.02010 | [0.00560, 0.03242] | 256 | SUPPORTED |
| X52_curve_B(2)-open_TP_CONF64 | -0.00288 | [-0.00575, -0.00076] | 64 | FALSIFIED |
| X53_curve_B(2)-open_T30_CONF | 0.21338 | [0.18118, 0.24633] | 256 | SUPPORTED |
| X54_curve_B(2.2)-control_TP_CONF64 | 0.04961 | [0.04918, 0.05000] | 64 | SUPPORTED |
| X55_curve_B(2.2)-control_T30_CONF | 0.01813 | [0.00104, 0.03318] | 256 | SUPPORTED |
| X56_curve_B(2.2)-open_TP_CONF64 | -0.00016 | [-0.00047, 4.84e-15] | 64 | FALSIFIED |
| X57_curve_B(2.2)-open_T30_CONF | 0.21141 | [0.18000, 0.24475] | 256 | SUPPORTED |
| X58_curve_B(2.4)-control_TP_CONF64 | 0.04962 | [0.04917, 0.05001] | 64 | SUPPORTED |
| X59_curve_B(2.4)-control_T30_CONF | 0.02026 | [0.00604, 0.03285] | 256 | SUPPORTED |
| X60_curve_B(2.4)-open_TP_CONF64 | -0.00015 | [-0.00046, 4.47e-15] | 64 | FALSIFIED |
| X61_curve_B(2.4)-open_T30_CONF | 0.21354 | [0.18166, 0.24506] | 256 | SUPPORTED |
| X62_curve_B(2.6)-control_TP_CONF64 | 0.04977 | [0.04946, 0.05007] | 64 | SUPPORTED |
| X63_curve_B(2.6)-control_T30_CONF | -0.00502 | [-0.02414, 0.01222] | 256 | INCONCLUSIVE |
| X64_curve_B(2.6)-open_TP_CONF64 | -1.89e-15 | [-6.57e-15, 2.95e-15] | 64 | FALSIFIED |
| X65_curve_B(2.6)-open_T30_CONF | 0.18826 | [0.15810, 0.21885] | 256 | SUPPORTED |
| X66_curve_B(2.8)-control_TP_CONF64 | 0.04977 | [0.04947, 0.05008] | 64 | SUPPORTED |
| X67_curve_B(2.8)-control_T30_CONF | -0.05007 | [-0.07552, -0.02671] | 256 | FALSIFIED |
| X68_curve_B(2.8)-open_TP_CONF64 | 5.95e-16 | [-4.10e-15, 5.17e-15] | 64 | FALSIFIED |
| X69_curve_B(2.8)-open_T30_CONF | 0.14320 | [0.11002, 0.17510] | 256 | SUPPORTED |
| X70_curve_B(3.142)-control_TP_CONF64 | 0.04977 | [0.04946, 0.05007] | 64 | SUPPORTED |
| X71_curve_B(3.142)-control_T30_CONF | -0.19328 | [-0.22346, -0.16340] | 256 | FALSIFIED |
| X72_curve_B(3.142)-open_TP_CONF64 | 0.00000 | [0.00000, 0.00000] | 64 | FALSIFIED |
| X73_curve_B(3.142)-open_T30_CONF | 0.00000 | [0.00000, 0.00000] | 256 | FALSIFIED |
| X74_curve_B_fixed(0.8)-control_TP_CONF64 | -0.11603 | [-0.19200, -0.04578] | 64 | FALSIFIED |
| X75_curve_B_fixed(0.8)-control_T30_CONF | -0.57694 | [-0.59944, -0.55389] | 256 | FALSIFIED |
| X76_curve_B_fixed(0.8)-open_TP_CONF64 | -0.16580 | [-0.24135, -0.09543] | 64 | FALSIFIED |
| X77_curve_B_fixed(0.8)-open_T30_CONF | -0.38367 | [-0.41614, -0.35051] | 256 | FALSIFIED |
| X78_curve_B_fixed(1)-control_TP_CONF64 | 0.03558 | [0.01715, 0.04934] | 64 | SUPPORTED |
| X79_curve_B_fixed(1)-control_T30_CONF | -0.34465 | [-0.37326, -0.31555] | 256 | FALSIFIED |
| X80_curve_B_fixed(1)-open_TP_CONF64 | -0.01419 | [-0.03235, -0.00047] | 64 | FALSIFIED |
| X81_curve_B_fixed(1)-open_T30_CONF | -0.15137 | [-0.18787, -0.11381] | 256 | FALSIFIED |
| X82_curve_B_fixed(1.2)-control_TP_CONF64 | 0.04977 | [0.04947, 0.05007] | 64 | SUPPORTED |
| X83_curve_B_fixed(1.2)-control_T30_CONF | -0.14178 | [-0.16698, -0.11782] | 256 | FALSIFIED |
| X84_curve_B_fixed(1.2)-open_TP_CONF64 | 2.26e-16 | [-4.84e-15, 5.12e-15] | 64 | FALSIFIED |
| X85_curve_B_fixed(1.2)-open_T30_CONF | 0.05149 | [0.01495, 0.08735] | 256 | SUPPORTED |
| X86_curve_B_fixed(1.4)-control_TP_CONF64 | 0.04977 | [0.04947, 0.05007] | 64 | SUPPORTED |
| X87_curve_B_fixed(1.4)-control_T30_CONF | -0.01533 | [-0.03247, 3.78e-5] | 256 | FALSIFIED |
| X88_curve_B_fixed(1.4)-open_TP_CONF64 | 3.50e-16 | [-5.11e-15, 6.00e-15] | 64 | FALSIFIED |
| X89_curve_B_fixed(1.4)-open_T30_CONF | 0.17795 | [0.14419, 0.21123] | 256 | SUPPORTED |
| X90_curve_B_fixed(1.6)-control_TP_CONF64 | 0.04977 | [0.04947, 0.05008] | 64 | SUPPORTED |
| X91_curve_B_fixed(1.6)-control_T30_CONF | 0.02731 | [0.01691, 0.03607] | 256 | SUPPORTED |
| X92_curve_B_fixed(1.6)-open_TP_CONF64 | -1.19e-15 | [-5.97e-15, 3.53e-15] | 64 | FALSIFIED |
| X93_curve_B_fixed(1.6)-open_T30_CONF | 0.22058 | [0.18870, 0.25165] | 256 | SUPPORTED |
| X94_curve_B_fixed(1.8)-control_TP_CONF64 | 0.04977 | [0.04947, 0.05008] | 64 | SUPPORTED |
| X95_curve_B_fixed(1.8)-control_T30_CONF | 0.03895 | [0.03215, 0.04465] | 256 | SUPPORTED |
| X96_curve_B_fixed(1.8)-open_TP_CONF64 | 2.83e-15 | [-2.09e-15, 8.01e-15] | 64 | FALSIFIED |
| X97_curve_B_fixed(1.8)-open_T30_CONF | 0.23222 | [0.20255, 0.26203] | 256 | SUPPORTED |
| X98_curve_B_fixed(2)-control_TP_CONF64 | 0.04977 | [0.04947, 0.05007] | 64 | SUPPORTED |
| X99_curve_B_fixed(2)-control_T30_CONF | 0.03957 | [0.03351, 0.04454] | 256 | SUPPORTED |
| X100_curve_B_fixed(2)-open_TP_CONF64 | 2.70e-15 | [-1.53e-15, 7.11e-15] | 64 | FALSIFIED |
| X101_curve_B_fixed(2)-open_T30_CONF | 0.23284 | [0.20295, 0.26282] | 256 | SUPPORTED |
| X102_curve_B_fixed(2.2)-control_TP_CONF64 | 0.04977 | [0.04946, 0.05008] | 64 | SUPPORTED |
| X103_curve_B_fixed(2.2)-control_T30_CONF | 0.03354 | [0.02275, 0.04192] | 256 | SUPPORTED |
| X104_curve_B_fixed(2.2)-open_TP_CONF64 | 6.65e-15 | [2.07e-15, 1.10e-14] | 64 | FALSIFIED |
| X105_curve_B_fixed(2.2)-open_T30_CONF | 0.22682 | [0.19592, 0.25764] | 256 | SUPPORTED |
| X106_curve_B_fixed(2.4)-control_TP_CONF64 | 0.04977 | [0.04947, 0.05008] | 64 | SUPPORTED |
| X107_curve_B_fixed(2.4)-control_T30_CONF | 0.02331 | [0.01054, 0.03442] | 256 | SUPPORTED |
| X108_curve_B_fixed(2.4)-open_TP_CONF64 | -2.71e-15 | [-7.66e-15, 2.12e-15] | 64 | FALSIFIED |
| X109_curve_B_fixed(2.4)-open_T30_CONF | 0.21659 | [0.18522, 0.24800] | 256 | SUPPORTED |
| X110_curve_B_fixed(2.6)-control_TP_CONF64 | 0.04977 | [0.04947, 0.05007] | 64 | SUPPORTED |
| X111_curve_B_fixed(2.6)-control_T30_CONF | -0.01122 | [-0.03024, 0.00628] | 256 | FALSIFIED |
| X112_curve_B_fixed(2.6)-open_TP_CONF64 | 9.87e-16 | [-3.52e-15, 5.43e-15] | 64 | FALSIFIED |
| X113_curve_B_fixed(2.6)-open_T30_CONF | 0.18206 | [0.15158, 0.21298] | 256 | SUPPORTED |
| X114_curve_B_fixed(2.8)-control_TP_CONF64 | 0.04977 | [0.04946, 0.05007] | 64 | SUPPORTED |
| X115_curve_B_fixed(2.8)-control_T30_CONF | -0.04847 | [-0.07170, -0.02711] | 256 | FALSIFIED |
| X116_curve_B_fixed(2.8)-open_TP_CONF64 | -1.57e-15 | [-5.95e-15, 2.54e-15] | 64 | FALSIFIED |
| X117_curve_B_fixed(2.8)-open_T30_CONF | 0.14481 | [0.11504, 0.17442] | 256 | SUPPORTED |
| X118_curve_B_fixed(3.142)-control_TP_CONF64 | 0.04977 | [0.04947, 0.05007] | 64 | SUPPORTED |
| X119_curve_B_fixed(3.142)-control_T30_CONF | -0.19328 | [-0.22354, -0.16333] | 256 | FALSIFIED |
| X120_curve_B_fixed(3.142)-open_TP_CONF64 | 0.00000 | [0.00000, 0.00000] | 64 | FALSIFIED |
| X121_curve_B_fixed(3.142)-open_T30_CONF | 0.00000 | [0.00000, 0.00000] | 256 | FALSIFIED |

## Runtime
| stage | runs | wall s | single-core CPU s |
|---|---|---|---|
| S_ORIG | 168 | 1.4 | 5.4 |
| S_REP | 352 | 5.2 | 20.6 |
| S_PI | 40 | 0.3 | 1.3 |
| TUNE | 1536 | 125.6 | 495.0 |
| CONF | 1792 | 137.2 | 538.8 |
| STAGE3 | 8319 | 203.5 | 795.9 |
| **total** | 12208 rows | **473 s (7.9 min)** | **1857 s (30.9 min)** |
4 worker processes. Projected after Stage 0: ~28 min single-core; actual 30.9 min. Well under the 2-hour stop rule. Rows by set: {"SANITY":209,"REPV2":352,"TUNE":1536,"CONF":1792,"CONF64":1408,"S30":6655,"S600":256}; duplicate keys 0.

## Deviations
None. Code (sim.py, analyze.py) unchanged since code.sha256 was written before Stage 1 (re-verified OK before analysis). Process note: SPEC s0.6 forbids inspecting non-sanity aggregates before Stage 3 finishes; the only non-sanity output I saw before Stage 3 was delta_star.json (allowed) and counts/timings. Stage 0's S-DET line prints a control R_last10 for seed 2000 at T=30000 (a sanity run by SPEC definition; also the S30 control row for that seed).

## Ambiguities (full text in ambiguities.md, written before any non-sanity run)
1. Window means = python sum over stored R_t / window length. 2. time_to_09 computed post-run from stored R_t. 3. open: n_fail and mean_absdiff_fail blank. 4. Gate + its null computed in the same job (identical deterministic gate run; gate row written once). 5. S-PI nulls use literal all-ones p, rows labelled N_B/N_Bf with δ=π. 6. S-DET row (SANITY) doubles as S30 control seed 2000 (written once). 7. CURVE δ* cells reuse Stage-2 CONF rows. 8. Curve-test order: variant → δ → comparator → horizon (T_P then T_30). 9. **V1 with n=0: recorded NOT EVALUABLE, no rng draw — this occurred for V1_Bf and shifts the bootstrap rng for every test after it (V2 onward) relative to any other handling.** 10. V2 tests bootstrap-consuming, verdict by |mean| ≤ 0.005. 11. "INCONCLUSIVE" reason = neither test SUPPORTED nor FALSIFIED. 12. ADOPTED is implementer-level only. 13–16: job ordering, budget accounting, set labels, operand order as ORIG.
New ambiguity found at report time (not resolvable by me, flagged for designer/reconciler): **the one-SE selection rule on R_last10 at T_P compares cells that differ only by floating-point drift (~1e-15) of the incremental cos/sin sums (some m_δ exceed 1.0 by 3e-15). δ* is thus implementation-sensitive at the float level; the PREREG s5 tie-break flag (m_δ within 1e-9 of the boundary) is triggered for B (2.4, 2.6, 2.8, π) and B_fixed (1.2 at −2.6e-10, and 1.4…π).**

## Files
results.csv (12,208 runs), results_sanity_compare.csv, analysis.json, REPORT.md (= this file), ambiguities.md, sanity_log.md, code.sha256, env.txt, deviations.md, delta_star.json (+ .sha256), tune_means.json, timing.json, run_log.txt, sim.py, analyze.py.

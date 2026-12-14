# Exp 1 v4 -- implementer B REPORT

Generated mechanically by analyze.py (single run). No interpretation beyond the frozen rules.

## 1. Sanity (Stage 0)

| gate | pass | max differences |
|---|---|---|
| S_DISJ | True | {"set_overlap": false, "n_seed_values": 2547, "n_duplicates": 0} |
| S_ORIG | True | {"graphs_phi0_equal": true, "final_R_max_abs": 0.0, "info_tau090_equal": "168/168"} |
| S_REF | True | {"final_R_max_abs": 0.0, "R_last10_max_abs": 4.440892098500626e-16, "R_prev10_max_abs": 4.440892098500626e-16, "R_w30k_max_abs": 2.220446049250313e-16, "mean_absdiff_pass_max_abs": 0.0, "mean_absdiff_fail_max_abs": 0.0, "mismatch_counts": {"final_R": 0, "R_last10": 0, "R_prev10": 0, "R_w30k": 0, "mean_absdiff_pass": 0, "mean_absdiff_fail": 0, "tau_090": 0, "n_pass": 0, "n_fail": 0, "tau_099": 0}, "n_rows": 96} |
| S_PI | True | {"max_abs_R": 0.0, "notes": []} |
| S_STOP | True | {"rows": ["seed 2000 B: early tau09=10959 tau099=16459 steps=16459 | full tau09=10959 tau099=16459 -> True", "seed 2000 open: early tau09=42757 tau099=45818 steps=45818 | full tau09=42757 tau099=45818 -> True", "seed 2001 B: early tau09=16894 tau099=21653 steps=21653 | full tau09=16894 tau099=21653 -> True", "seed 2001 open: early tau09=23718 tau099=28473 steps=28473 | full tau09=23718 tau099=28473 -> True", "seed 2002 B: early tau09=19061 tau099=30460 steps=30460 | full tau09=19061 tau099=30460 -> True", "seed 2002 open: early tau09=14635 tau099=19948 steps=19948 | full tau09=14635 tau099=199 |
| S_DET | True | {"final_R": [0.9363628878787134, 0.9363628878787134], "R_last10": [0.9528364893187454, 0.9528364893187454]} |

Overall: PASS

## 2. delta* and J tables (TUNE seeds 3000..3063)

**B**: delta* = 2.2 (edge = False), m = 9.826400320227444, tie set = ['2.2']

| delta | J | J - m | n censored (0.99) |
|---|---|---|---|
| 1.4 | 11.943805 | 2.117405 | 41 |
| 1.6 | 11.554966 | 1.728565 | 34 |
| 1.8 | 10.717245 | 0.890844 | 16 |
| 2.0 | 10.175846 | 0.349446 | 7 |
| 2.2 | 9.826400 | 0.000000 | 0 |
| 2.4 | 9.843037 | 0.016637 | 0 |
| 2.6 | 9.970235 | 0.143835 | 0 |
| 2.8 | 10.177132 | 0.350732 | 0 |
| 3.0 | 10.411311 | 0.584910 | 0 |

**B_fixed**: delta* = 2.0 (edge = False), m = 9.782520364517477, tie set = ['2.0']

| delta | J | J - m | n censored (0.99) |
|---|---|---|---|
| 1.4 | 10.292530 | 0.510009 | 0 |
| 1.6 | 10.049046 | 0.266526 | 0 |
| 1.8 | 9.926405 | 0.143885 | 0 |
| 2.0 | 9.782520 | 0.000000 | 0 |
| 2.2 | 9.790214 | 0.007694 | 0 |
| 2.4 | 9.856683 | 0.074163 | 0 |
| 2.6 | 10.000742 | 0.218222 | 0 |
| 2.8 | 10.164763 | 0.382243 | 0 |
| 3.0 | 10.402680 | 0.620160 | 0 |

## 3. Primary tests (CONF 4000..4255, n = 256; theta = ln 1.5 = 0.405465)

| k | test | D | 95% CI | n | speed-up exp(D) | verdict | G-CENS |
|---|---|---|---|---|---|---|---|
| 1 | 1_H1 | +2.7988 | [+2.7609, +2.8366] | 256 | 16.425x | SUPPORTED | - |
| 2 | 2_H2 | +0.7107 | [+0.6508, +0.7710] | 256 | 2.035x | SUPPORTED | {"comparator_censored": 1, "triggered": false} |
| 3 | 3_H3 | +0.7956 | [+0.7313, +0.8608] | 256 | 2.216x | SUPPORTED | {"comparator_censored": 3, "triggered": false} |
| 4 | 4_NI_B | +0.0010 | [-0.0002, +0.0031] | 256 | - | PASS | - |
| 5 | 5_V1_B | +1.7667 | [+1.7475, +1.7867] | 256 | - | PASS | - |
| 6 | 6_H4 | +2.7939 | [+2.7594, +2.8284] | 256 | 16.344x | SUPPORTED | - |
| 7 | 7_H5 | +0.7058 | [+0.6464, +0.7675] | 256 | 2.025x | SUPPORTED | {"comparator_censored": 1, "triggered": false} |
| 8 | 8_H6 | +0.7960 | [+0.7391, +0.8543] | 256 | 2.217x | SUPPORTED | {"comparator_censored": 0, "triggered": false} |
| 9 | 9_NI_Bf | +0.0010 | [-0.0000, +0.0031] | 256 | - | PASS | - |
| 10 | 10_V1_Bf | +1.2515 | [+1.2399, +1.2635] | 256 | - | PASS | - |

## 4. V1 details

- B: a (seeds with n_fail = 0) = 0; |E| = 256; mean g gate = +2.5568; mean g null = +0.7901; D = +1.7667 [+1.7475, +1.7867]; verdict PASS (bar: CI lo > 0.5 rad)
- B_fixed: a (seeds with n_fail = 0) = 0; |E| = 256; mean g gate = +1.9200; mean g null = +0.6685; D = +1.2515 [+1.2399, +1.2635]; verdict PASS (bar: CI lo > 0.5 rad)

## 5. Claim outcomes

- Claim_B: **ADOPTED**; reasons: none; edge-selected: False
- Claim_B_fixed: **ADOPTED**; reasons: none; edge-selected: False

## 6. Exploratory (EXPLORATORY, no adoption weight)

| k | test | D | 95% CI | n | exp(D) | mechanical verdict |
|---|---|---|---|---|---|---|
| 11 | 11_X1_tau09_Bstar_vs_control | -0.7931 | [-0.8411, -0.7440] | 256 | 0.452x | FALSIFIED |
| 12 | 12_X2_tau09_Bstar_vs_open | +0.7876 | [+0.7210, +0.8558] | 256 | 2.198x | SUPPORTED |
| 13 | 13_X3_tau09_Bfstar_vs_control | -0.8164 | [-0.8639, -0.7684] | 256 | 0.442x | FALSIFIED |
| 14 | 14_X4_tau09_Bfstar_vs_open | +0.7643 | [+0.6945, +0.8351] | 256 | 2.148x | SUPPORTED |
| 15 | 15_X5_NBstar_vs_open | -0.0849 | [-0.1533, -0.0141] | 256 | 0.919x | FALSIFIED |
| 16 | 16_X6_NBfstar_vs_open | -0.0902 | [-0.1565, -0.0239] | 256 | 0.914x | FALSIFIED |
| 17 | 17_X7_level_Bstar_minus_control | +0.0498 | [+0.0496, +0.0500] | 256 | - | None |
| 18 | 18_X8_level_Bfstar_minus_control | +0.0499 | [+0.0497, +0.0500] | 256 | - | None |
| 19 | 19_X9_B2.4_vs_open_CONF64 | +0.6566 | [+0.5458, +0.7756] | 64 | 1.928x | SUPPORTED |
| 20 | 20_X10_Bfixed2.0_vs_open_CONF64 | +0.5921 | [+0.4762, +0.7158] | 64 | 1.808x | SUPPORTED |
| 21 | 21_curve_B(1.4)_vs_open_CONF64 | -1.4600 | [-1.7396, -1.1822] | 64 | 0.232x | FALSIFIED |
| 22 | 22_curve_B(1.6)_vs_open_CONF64 | -0.8613 | [-1.2021, -0.5222] | 64 | 0.423x | FALSIFIED |
| 23 | 23_curve_B(1.8)_vs_open_CONF64 | -0.4917 | [-0.8114, -0.1872] | 64 | 0.612x | FALSIFIED |
| 24 | 24_curve_B(2.0)_vs_open_CONF64 | +0.3520 | [+0.1506, +0.5333] | 64 | 1.422x | INCONCLUSIVE |
| 25 | 25_curve_B(2.2)_vs_open_CONF64 | +0.6240 | [+0.5069, +0.7543] | 64 | 1.866x | SUPPORTED |
| 26 | 26_curve_B(2.4)_vs_open_CONF64 | +0.6566 | [+0.5446, +0.7761] | 64 | 1.928x | SUPPORTED |
| 27 | 27_curve_B(2.6)_vs_open_CONF64 | +0.5133 | [+0.3907, +0.6391] | 64 | 1.671x | SUPPORTED |
| 28 | 28_curve_B(2.8)_vs_open_CONF64 | +0.3241 | [+0.2123, +0.4426] | 64 | 1.383x | INCONCLUSIVE |
| 29 | 29_curve_B(3.0)_vs_open_CONF64 | +0.0784 | [-0.0403, +0.2016] | 64 | 1.082x | FALSIFIED |
| 30 | 30_curve_B_fixed(1.4)_vs_open_CONF64 | +0.0527 | [-0.1092, +0.2127] | 64 | 1.054x | FALSIFIED |
| 31 | 31_curve_B_fixed(1.6)_vs_open_CONF64 | +0.3653 | [+0.2424, +0.4928] | 64 | 1.441x | INCONCLUSIVE |
| 32 | 32_curve_B_fixed(1.8)_vs_open_CONF64 | +0.5102 | [+0.3937, +0.6322] | 64 | 1.666x | SUPPORTED |
| 33 | 33_curve_B_fixed(2.0)_vs_open_CONF64 | +0.5921 | [+0.4720, +0.7163] | 64 | 1.808x | SUPPORTED |
| 34 | 34_curve_B_fixed(2.2)_vs_open_CONF64 | +0.6466 | [+0.5304, +0.7698] | 64 | 1.909x | SUPPORTED |
| 35 | 35_curve_B_fixed(2.4)_vs_open_CONF64 | +0.6232 | [+0.5085, +0.7440] | 64 | 1.865x | SUPPORTED |
| 36 | 36_curve_B_fixed(2.6)_vs_open_CONF64 | +0.4717 | [+0.3510, +0.5909] | 64 | 1.603x | SUPPORTED |
| 37 | 37_curve_B_fixed(2.8)_vs_open_CONF64 | +0.3257 | [+0.2048, +0.4504] | 64 | 1.385x | INCONCLUSIVE |
| 38 | 38_curve_B_fixed(3.0)_vs_open_CONF64 | +0.0813 | [-0.0317, +0.1988] | 64 | 1.085x | FALSIFIED |

X1/X3 stated with equal prominence: at threshold 0.9, D(B* vs control) = -0.7931 and D(Bf* vs control) = -0.8164; negative D means control reaches R >= 0.9 sooner. Control faster at 0.9: B* True, Bf* True.

Selection robustness (CONF64 argmin vs delta*): {"B": {"conf64_argmin": 2.4, "delta_star": 2.2, "agree": false}, "B_fixed": {"conf64_argmin": 2.2, "delta_star": 2.0, "agree": false}}

## 7. Censoring and descriptives

| set | cell | n | cens 0.99 | cens 0.9 | median tau0.99 (cens=300000) | median tau0.9 | mean ln tau* |
|---|---|---|---|---|---|---|---|
| CONF | control | 256 | 256 | 0 | 300000.0 | 6122.5 | 12.6115 |
| CONF | open | 256 | 1 | 0 | 34248.5 | 28926.5 | 10.5234 |
| CONF | B(2.2) | 256 | 0 | 0 | 18026.0 | 13818.0 | 9.8127 |
| CONF | N_B(2.2) | 256 | 3 | 3 | 35665.0 | 30213.0 | 10.6084 |
| CONF | B_fixed(2.0) | 256 | 0 | 0 | 17681.0 | 13579.5 | 9.8176 |
| CONF | N_Bf(2.0) | 256 | 0 | 0 | 37492.5 | 32342.5 | 10.6136 |
| TUNE | B(1.4) | 64 | 41 | 23 | 300000.0 | 42701.0 | 11.9438 |
| TUNE | B(1.6) | 64 | 34 | 13 | 300000.0 | 26755.0 | 11.5550 |
| TUNE | B(1.8) | 64 | 16 | 1 | 25893.5 | 17571.0 | 10.7172 |
| TUNE | B(2.0) | 64 | 7 | 0 | 19636.0 | 14553.0 | 10.1758 |
| TUNE | B(2.2) | 64 | 0 | 0 | 17481.0 | 13054.0 | 9.8264 |
| TUNE | B(2.4) | 64 | 0 | 0 | 17776.0 | 14169.5 | 9.8430 |
| TUNE | B(2.6) | 64 | 0 | 0 | 20369.0 | 16745.5 | 9.9702 |
| TUNE | B(2.8) | 64 | 0 | 0 | 24256.5 | 19674.0 | 10.1771 |
| TUNE | B(3.0) | 64 | 0 | 0 | 30599.0 | 25166.0 | 10.4113 |
| TUNE | B_fixed(1.4) | 64 | 0 | 0 | 29713.5 | 21732.0 | 10.2925 |
| TUNE | B_fixed(1.6) | 64 | 0 | 0 | 22213.0 | 16333.0 | 10.0490 |
| TUNE | B_fixed(1.8) | 64 | 0 | 0 | 19981.5 | 15490.5 | 9.9264 |
| TUNE | B_fixed(2.0) | 64 | 0 | 0 | 17248.5 | 13081.0 | 9.7825 |
| TUNE | B_fixed(2.2) | 64 | 0 | 0 | 16803.0 | 12746.0 | 9.7902 |
| TUNE | B_fixed(2.4) | 64 | 0 | 0 | 17924.0 | 14251.5 | 9.8567 |
| TUNE | B_fixed(2.6) | 64 | 0 | 0 | 21154.0 | 16306.5 | 10.0007 |
| TUNE | B_fixed(2.8) | 64 | 0 | 0 | 23479.0 | 19130.5 | 10.1648 |
| TUNE | B_fixed(3.0) | 64 | 0 | 0 | 31942.0 | 26983.5 | 10.4027 |
| CONF64 | B(1.4) | 64 | 41 | 31 | 300000.0 | 88780.0 | 11.9166 |
| CONF64 | B(1.6) | 64 | 27 | 10 | 52419.5 | 28331.0 | 11.3179 |
| CONF64 | B(1.8) | 64 | 19 | 0 | 34582.5 | 20478.5 | 10.9483 |
| CONF64 | B(2.0) | 64 | 3 | 0 | 20739.5 | 15799.5 | 10.1046 |
| CONF64 | B(2.2) | 64 | 0 | 0 | 18238.5 | 13968.5 | 9.8326 |
| CONF64 | B(2.4) | 64 | 0 | 0 | 17864.0 | 14108.5 | 9.8000 |
| CONF64 | B(2.6) | 64 | 0 | 0 | 20052.0 | 15640.0 | 9.9433 |
| CONF64 | B(2.8) | 64 | 0 | 0 | 23660.0 | 19022.0 | 10.1325 |
| CONF64 | B(3.0) | 64 | 0 | 0 | 29366.5 | 23830.0 | 10.3782 |
| CONF64 | B_fixed(1.4) | 64 | 0 | 0 | 31545.0 | 24870.0 | 10.4039 |
| CONF64 | B_fixed(1.6) | 64 | 0 | 0 | 22659.5 | 18032.5 | 10.0912 |
| CONF64 | B_fixed(1.8) | 64 | 0 | 0 | 20351.5 | 15795.0 | 9.9463 |
| CONF64 | B_fixed(2.0) | 64 | 0 | 0 | 19101.5 | 14792.0 | 9.8645 |
| CONF64 | B_fixed(2.2) | 64 | 0 | 0 | 17073.0 | 13666.5 | 9.8099 |
| CONF64 | B_fixed(2.4) | 64 | 0 | 0 | 18044.5 | 14022.5 | 9.8334 |
| CONF64 | B_fixed(2.6) | 64 | 0 | 0 | 20312.0 | 15774.0 | 9.9849 |
| CONF64 | B_fixed(2.8) | 64 | 0 | 0 | 24097.0 | 19455.5 | 10.1309 |
| CONF64 | B_fixed(3.0) | 64 | 0 | 0 | 29963.5 | 24266.5 | 10.3753 |
| CONF64 | open | 64 | 0 | 0 | 33231.5 | 27185.5 | 10.4566 |

## 8. Timing (single-core CPU = sum of per-job process time; 4 workers)

~~~
{
 "stage0": {
  "cpu_s": 39.84362035299999,
  "wall_s": 10.232745885848999,
  "steps": 34656733,
  "us_per_step": 1.1496646366811318,
  "projected_total_single_core_s": 703.8899145000217,
  "projected_total_worst_case_s": 1320.1101597611084,
  "budget_ok": true
 },
 "stage1": {
  "cpu_s": 100.95369867100001,
  "wall_s": 28.191241979599,
  "steps": 56640842,
  "us_per_step": 1.7823481273636437,
  "projected_total_single_core_s": 939.3382637383278,
  "budget_ok": true
 },
 "stage2": {
  "cpu_s": 504.36134994599973,
  "wall_s": 131.6047728061676,
  "steps": 460800000,
  "us_per_step": 1.0945341795703118,
  "projected_total_single_core_s": 711.7665401081587,
  "budget_ok": true
 },
 "stage3": {
  "cpu_s": 92.52570951899997,
  "wall_s": 25.89483642578125,
  "steps": 52281480,
  "us_per_step": 1.769760716777719,
  "projected_total_single_core_s": 737.6843784889998,
  "budget_ok": true
 }
}
~~~

Rows by set: {'SANITY': 184, 'REF': 96, 'TUNE': 1152, 'CONF': 1536, 'CURVE': 1024}

## 9. Ambiguities and deviations

See ambiguities.md and deviations.md (reproduced below).

# ambiguities.md -- implementer B (written before any non-sanity run)

Forbidden-file statement: I have not read any forbidden file. A directory listing of cycle7/exp1v4/ showed that design/ exists; its contents were not listed or read. I did not open cycle5/, cycle6/ (not even the allowed v3 SPEC/PREREG), A/, the ledger, or open-ring-publish.

Choices where SPEC/PREREG are silent or conflict with the task brief (most literal reading chosen):
1. Task brief says "REPORT.md and RESULTS.md as SPEC says". SPEC s8 and s10 (A14) say REPORT.md only. I write REPORT.md only (SPEC governs).
2. S-PI needs an open baseline (seeds 0..3, L=30000). SPEC s6 says "Rows from S-ORIG and S-PI are SANITY", so these open rows are written with set SANITY.
3. Sort order "set, seed, condition, delta": condition compared as a plain string (lexicographic); delta compared numerically, blank first.
4. Exploratory tau_0.9 tests (X1-X4): "same formula with tau_0.9 and censoring at 300000" is read as tau* = 300000 if censored else max(1, tau_0.9). (max(1, .) only matters if R_init >= 0.9, which does not occur.)
5. Descriptive medians: median tau_0.99 and median tau_0.9 over all seeds with censored = 300000 (raw tau otherwise, without max(1, .)); mean ln tau* uses tau*_0.99 with math.fsum / n.
6. Early-stop run with tau_0.99 = 0 at R_init (not expected): steps_run = 0, no step executed. Never triggered in practice is not checked separately.
7. Budget projection (SPEC s0.7): measured us/step (cumulative CPU/steps) x remaining steps, where remaining steps for future stages are PREREG s8 estimates (Stage 1 59.8M, Stage 2 460.8M, Stage 3 57M). A worst-case projection (no early stopping) is logged in timing.json for information only. Step totals are stored in timing.json but not printed during runs (they are an aggregate of tau, SPEC s0.6).
8. Null block rates are computed as p[b] = (1000 - number of failed gate attempts in block b)/1000, which equals passes/1000 exactly (integer numerator).
9. Within a gate+null job the ci=0 dynamics arrays are drawn once and reused for the null run (identical values to drawing again).
10. noise_gate (S-ORIG only) rows get pass statistics like every gated run (n_pass, n_fail, pass_rate, mean_absdiff_*).
11. S-ORIG additionally compares tau_090 with exp1_raw time_to_09 (information only, not part of the PASS rule). results_sanity_compare.csv also carries edges/phi0 equality rows and these info rows.
12. Early-stopped (non-censored) rows leave final_R blank together with R_last10/R_prev10/R_w30k, since SPEC s2 lists final_R among the window metrics. pass_rate = n_pass/steps_run for early-stopped runs.
13. G-CENS uses the comparator's cens_099 count on the 256 CONF seeds.
14. V1: E requires n_pass > 0 and n_fail > 0 for both gate and null; "plain means of g" computed with np.mean. V1 tests appear in tests{} as k=5/10 with n = |E|.
15. Level tests (NI, X7, X8) additionally report descriptive min and number of seeds with diff < -0.01 (no effect on any verdict).
16. Stage 0 was run once with the code later hashed in code.sha256; no code changed between that Stage 0 run and the freeze. code.sha256 covers sim.py, stage0.py, stages.py, make_results.py, analyze.py.
17. analyze.py marks claims STOPPED if sanity.json ALL_PASS is false or any stage's budget_ok is false.
18. results.csv is assembled by make_results.py from per-stage JSON row files after Stage 3; analyze.py is then run once.


# deviations.md -- implementer B

none


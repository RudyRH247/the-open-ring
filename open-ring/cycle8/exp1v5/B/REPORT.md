# Exp 1 v5 — implementer B report

Generated 2026-12-14T08:49:40 (America/Chicago) by analysis.py. No interpretation beyond the SPEC rules. Full precision values are in analysis.json.

## Headline (rules-only)
- Claim_B5: **ADOPTED**; passing cells: ['B_2.2', 'B_2.4', 'B_2.6']; reasons: none
- Claim_Bf5: **ADOPTED**; passing cells: ['B_fixed_1.8', 'B_fixed_2.0', 'B_fixed_2.2', 'B_fixed_2.4']; reasons: none
- EXPLORATORY proposed band B {2.0, 2.2, 2.4, 2.6}: PARTIAL; reasons: ['NO SPEED GAIN OVER OPEN: B_2.0', 'ORPHAN/THRESHOLD SENSITIVE: B_2.0', 'INCONCLUSIVE: B_2.0']
- EXPLORATORY proposed band B_fixed {2.0, 2.2, 2.4, 2.6}: ADOPTED; reasons: none

## 1. Stage 0
- S_DISJ: PASS
- S_REF: PASS
- S_ORPH: PASS
- S_STAT: PASS
- S_PI: PASS
- S_DET: PASS
- S_REF max abs diff per float column: {"final_R": 0.0, "R_last10": 0.0, "R_prev10": 0.0, "R_w30k": 0.0, "pass_rate": 0.0, "mean_absdiff_pass": 0.0, "mean_absdiff_fail": 0.0}
- S_REF integer / designer-tau mismatches: {"steps_run": 0, "tau_090": 0, "tau_099": 0, "cens_099": 0, "n_pass": 0, "n_fail": 0, "designer_tau_050": 0, "designer_tau_080": 0, "designer_tau_095": 0, "designer_tau_0995": 0}
- S_ORPH: {"4026_B2.2_tau_099": 34153, "4026_B2.2_tau_0995": "", "4026_B2.2_R_last10": 0.9900000924238738, "4175_open_cens_099": 1, "checks": [true, true, true, true]}
- S_STAT (v4 rows, base 404000): 1_H1 D=2.798815535754989 maxdiff=0.0 v4=SUPPORTED v5=SUPPORTED; 2_H2 D=0.7107134629479107 maxdiff=0.0 v4=SUPPORTED v5=SUPPORTED; 3_H3 D=0.795628616859913 maxdiff=0.0 v4=SUPPORTED v5=SUPPORTED; 4_NI_B D=0.0009661538958527765 maxdiff=0.0 v4=PASS v5=PASS; 5_V1_B D=1.7667073829130477 maxdiff=0.0 v4=PASS v5=PASS; 6_H4 D=2.7938892620320837 maxdiff=0.0 v4=SUPPORTED v5=SUPPORTED; 7_H5 D=0.7057871892250052 maxdiff=0.0 v4=SUPPORTED v5=SUPPORTED; 8_H6 D=0.7959576528461845 maxdiff=0.0 v4=SUPPORTED v5=SUPPORTED; 9_NI_Bf D=0.0010434881385652382 maxdiff=0.0 v4=PASS v5=PASS; 10_V1_Bf D=1.2515005733842972 maxdiff=0.0 v4=PASS v5=PASS; 11_X1 D=-0.7931362129038719 maxdiff=0.0 v4=FALSIFIED v5=FALSIFIED; 15_X5 D=-0.08491515391200229 maxdiff=0.0 v4=FALSIFIED v5=FALSIFIED
- S_DISJ: {"conf_used_intersection": [], "n_integers": 3507, "n_duplicates": 0, "n_used_seeds": 865, "n_conf_seeds": 256}

## 2. Primary tests k = 1..42 (theta = ln 1.5 = 0.405465)

| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both cens | guard |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1_HO99_B_2.2 | 0.675003 | [0.606314, 0.745804] | 256 | 1.964 | SUPPORTED | 2 | 0 | 0 | none |
| 2 | 2_HN99_B_2.2 | 0.685181 | [0.617970, 0.751521] | 256 | 1.984 | SUPPORTED | 2 | 0 | 0 | none |
| 3 | 3_HO995_B_2.2 | 0.590708 | [0.501847, 0.674732] | 256 | 1.805 | SUPPORTED | 8 | 0 | 0 | none |
| 4 | 4_HN995_B_2.2 | 0.600078 | [0.521493, 0.676637] | 256 | 1.822 | SUPPORTED | 8 | 0 | 0 | none |
| 5 | 5_NI_B_2.2 | -0.000414 | [-0.000838, -0.000082] | 256 |  | PASS (min x_s -0.038786; seeds < -0.01: 2) | null | null | null | none |
| 6 | 6_V1_B_2.2 | 1.790888 | [1.767115, 1.817354] | 256 |  | PASS | null | null | null | none |
| 7 | 7_HO99_B_2.4 | 0.699689 | [0.635286, 0.765517] | 256 | 2.013 | SUPPORTED | 0 | 0 | 0 | none |
| 8 | 8_HN99_B_2.4 | 0.713560 | [0.650431, 0.778481] | 256 | 2.041 | SUPPORTED | 0 | 0 | 0 | none |
| 9 | 9_HO995_B_2.4 | 0.667220 | [0.604132, 0.731246] | 256 | 1.949 | SUPPORTED | 0 | 0 | 0 | none |
| 10 | 10_HN995_B_2.4 | 0.680629 | [0.618192, 0.745509] | 256 | 1.975 | SUPPORTED | 0 | 0 | 0 | none |
| 11 | 11_NI_B_2.4 | 0.000046 | [-0.000000, 0.000137] | 256 |  | PASS (min x_s -0.000000; seeds < -0.01: 0) | null | null | null | none |
| 12 | 12_V1_B_2.4 | 1.807530 | [1.791759, 1.823631] | 256 |  | PASS | null | null | null | none |
| 13 | 13_HO99_B_2.6 | 0.612965 | [0.549125, 0.678248] | 256 | 1.846 | SUPPORTED | 0 | 0 | 0 | none |
| 14 | 14_HN99_B_2.6 | 0.615276 | [0.553438, 0.676726] | 256 | 1.850 | SUPPORTED | 0 | 0 | 0 | none |
| 15 | 15_HO995_B_2.6 | 0.585313 | [0.524301, 0.647740] | 256 | 1.796 | SUPPORTED | 0 | 0 | 0 | none |
| 16 | 16_HN995_B_2.6 | 0.587121 | [0.528009, 0.648048] | 256 | 1.799 | SUPPORTED | 0 | 0 | 0 | none |
| 17 | 17_NI_B_2.6 | 0.000046 | [-0.000000, 0.000137] | 256 |  | PASS (min x_s -0.000000; seeds < -0.01: 0) | null | null | null | none |
| 18 | 18_V1_B_2.6 | 1.855662 | [1.839011, 1.872847] | 256 |  | PASS | null | null | null | none |
| 19 | 19_HO99_B_fixed_1.8 | 0.642838 | [0.578650, 0.708298] | 256 | 1.902 | SUPPORTED | 0 | 0 | 0 | none |
| 20 | 20_HN99_B_fixed_1.8 | 0.704980 | [0.644837, 0.767851] | 256 | 2.024 | SUPPORTED | 0 | 1 | 0 | none |
| 21 | 21_HO995_B_fixed_1.8 | 0.616184 | [0.554149, 0.682505] | 256 | 1.852 | SUPPORTED | 0 | 0 | 0 | none |
| 22 | 22_HN995_B_fixed_1.8 | 0.676002 | [0.617679, 0.736997] | 256 | 1.966 | SUPPORTED | 0 | 1 | 0 | none |
| 23 | 23_NI_B_fixed_1.8 | 0.000046 | [-0.000000, 0.000127] | 256 |  | PASS (min x_s -0.000000; seeds < -0.01: 0) | null | null | null | none |
| 24 | 24_V1_B_fixed_1.8 | 1.046882 | [1.034766, 1.059122] | 256 |  | PASS | null | null | null | none |
| 25 | 25_HO99_B_fixed_2.0 | 0.713792 | [0.650459, 0.778907] | 256 | 2.042 | SUPPORTED | 0 | 0 | 0 | none |
| 26 | 26_HN99_B_fixed_2.0 | 0.778035 | [0.716316, 0.842661] | 256 | 2.177 | SUPPORTED | 0 | 1 | 0 | none |
| 27 | 27_HO995_B_fixed_2.0 | 0.682493 | [0.621714, 0.744909] | 256 | 1.979 | SUPPORTED | 0 | 0 | 0 | none |
| 28 | 28_HN995_B_fixed_2.0 | 0.744021 | [0.682481, 0.808857] | 256 | 2.104 | SUPPORTED | 0 | 1 | 0 | none |
| 29 | 29_NI_B_fixed_2.0 | 0.000046 | [-0.000000, 0.000127] | 256 |  | PASS (min x_s -0.000000; seeds < -0.01: 0) | null | null | null | none |
| 30 | 30_V1_B_fixed_2.0 | 1.261874 | [1.250471, 1.273656] | 256 |  | PASS | null | null | null | none |
| 31 | 31_HO99_B_fixed_2.2 | 0.727306 | [0.665172, 0.791519] | 256 | 2.069 | SUPPORTED | 0 | 0 | 0 | none |
| 32 | 32_HN99_B_fixed_2.2 | 0.747109 | [0.683552, 0.812596] | 256 | 2.111 | SUPPORTED | 0 | 2 | 0 | none |
| 33 | 33_HO995_B_fixed_2.2 | 0.695347 | [0.634935, 0.758436] | 256 | 2.004 | SUPPORTED | 0 | 0 | 0 | none |
| 34 | 34_HN995_B_fixed_2.2 | 0.714105 | [0.652922, 0.777077] | 256 | 2.042 | SUPPORTED | 0 | 2 | 0 | none |
| 35 | 35_NI_B_fixed_2.2 | 0.000046 | [0.000000, 0.000127] | 256 |  | PASS (min x_s -0.000000; seeds < -0.01: 0) | null | null | null | none |
| 36 | 36_V1_B_fixed_2.2 | 1.423401 | [1.412531, 1.435114] | 256 |  | PASS | null | null | null | none |
| 37 | 37_HO99_B_fixed_2.4 | 0.696281 | [0.634403, 0.760764] | 256 | 2.006 | SUPPORTED | 0 | 0 | 0 | none |
| 38 | 38_HN99_B_fixed_2.4 | 0.705635 | [0.646288, 0.765170] | 256 | 2.025 | SUPPORTED | 0 | 0 | 0 | none |
| 39 | 39_HO995_B_fixed_2.4 | 0.664896 | [0.605639, 0.725479] | 256 | 1.944 | SUPPORTED | 0 | 0 | 0 | none |
| 40 | 40_HN995_B_fixed_2.4 | 0.673068 | [0.616038, 0.729876] | 256 | 1.960 | SUPPORTED | 0 | 0 | 0 | none |
| 41 | 41_NI_B_fixed_2.4 | 0.000046 | [-0.000000, 0.000127] | 256 |  | PASS (min x_s -0.000000; seeds < -0.01: 0) | null | null | null | none |
| 42 | 42_V1_B_fixed_2.4 | 1.527191 | [1.518312, 1.536291] | 256 |  | PASS | null | null | null | none |

## 3. V1 (validity)

| cell | a | n_eval | D | 95% CI | mean g gate | mean g null | verdict |
|---|---|---|---|---|---|---|---|
| B_2.2 | 0 | 256 | 1.7909 | [1.7671, 1.8174] | 2.5653 | 0.7744 | PASS |
| B_2.4 | 0 | 256 | 1.8075 | [1.7918, 1.8236] | 2.6027 | 0.7952 | PASS |
| B_2.6 | 0 | 256 | 1.8557 | [1.8390, 1.8728] | 2.6433 | 0.7877 | PASS |
| B_fixed_1.8 | 0 | 256 | 1.0469 | [1.0348, 1.0591] | 1.6037 | 0.5568 | PASS |
| B_fixed_2.0 | 0 | 256 | 1.2619 | [1.2505, 1.2737] | 1.9272 | 0.6653 | PASS |
| B_fixed_2.2 | 0 | 256 | 1.4234 | [1.4125, 1.4351] | 2.1593 | 0.7359 | PASS |
| B_fixed_2.4 | 0 | 256 | 1.5272 | [1.5183, 1.5363] | 2.2983 | 0.7711 | PASS |
| B_2.0 | 0 | 256 | 1.8000 | [1.7723, 1.8306] | 2.5226 | 0.7227 | PASS |
| B_fixed_2.6 | 0 | 256 | 1.6006 | [1.5909, 1.6103] | 2.3619 | 0.7613 | PASS |

## 4. Cells and claims

- B_2.2: PASS; failed tests: none
- B_2.4: PASS; failed tests: none
- B_2.6: PASS; failed tests: none
- B_fixed_1.8: PASS; failed tests: none
- B_fixed_2.0: PASS; failed tests: none
- B_fixed_2.2: PASS; failed tests: none
- B_fixed_2.4: PASS; failed tests: none
- B_2.0 (EXPLORATORY): FAIL; failed tests: ['101_HO99_B_2.0', '103_HO995_B_2.0', '104_HN995_B_2.0']
- B_fixed_2.6 (EXPLORATORY): PASS; failed tests: none
- **Claim_B5: ADOPTED**; passing cells ['B_2.2', 'B_2.4', 'B_2.6']; reasons []
- **Claim_Bf5: ADOPTED**; passing cells ['B_fixed_1.8', 'B_fixed_2.0', 'B_fixed_2.2', 'B_fixed_2.4']; reasons []

## 5. Exploratory (no adoption weight; log-ratio verdicts mechanical, no guards except X-PROP)

X-PROP cells B(2.0) k 101-106 and B_fixed(2.6) k 107-112 (guards applied):

| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | guard |
|---|---|---|---|---|---|---|---|---|---|
| 101 | 101_HO99_B_2.0 | 0.466252 | [0.363569, 0.563027] | 256 | 1.594 | INCONCLUSIVE | 15 | 0 | none |
| 102 | 102_HN99_B_2.0 | 0.536011 | [0.434000, 0.632668] | 256 | 1.709 | SUPPORTED | 15 | 0 | none |
| 103 | 103_HO995_B_2.0 | 0.397918 | [0.286264, 0.501479] | 256 | 1.489 | INCONCLUSIVE | 20 | 0 | none |
| 104 | 104_HN995_B_2.0 | 0.464836 | [0.353667, 0.572876] | 256 | 1.592 | INCONCLUSIVE | 20 | 0 | none |
| 105 | 105_NI_B_2.0 | -0.001495 | [-0.002262, -0.000823] | 256 |  | PASS | null | null | none |
| 106 | 106_V1_B_2.0 | 1.799980 | [1.772284, 1.830614] | 256 |  | PASS | null | null | none |
| 107 | 107_HO99_B_fixed_2.6 | 0.583186 | [0.516976, 0.650425] | 256 | 1.792 | SUPPORTED | 0 | 0 | none |
| 108 | 108_HN99_B_fixed_2.6 | 0.576642 | [0.512437, 0.639938] | 256 | 1.780 | SUPPORTED | 0 | 0 | none |
| 109 | 109_HO995_B_fixed_2.6 | 0.558772 | [0.493935, 0.624792] | 256 | 1.749 | SUPPORTED | 0 | 0 | none |
| 110 | 110_HN995_B_fixed_2.6 | 0.552027 | [0.489531, 0.614425] | 256 | 1.737 | SUPPORTED | 0 | 0 | none |
| 111 | 111_NI_B_fixed_2.6 | 0.000046 | [0.000000, 0.000127] | 256 |  | PASS | null | null | none |
| 112 | 112_V1_B_fixed_2.6 | 1.600575 | [1.590873, 1.610293] | 256 |  | PASS | null | null | none |

- Proposed-band mechanical outcome B: PARTIAL; passing ['B_2.2', 'B_2.4', 'B_2.6']; reasons ['NO SPEED GAIN OVER OPEN: B_2.0', 'ORPHAN/THRESHOLD SENSITIVE: B_2.0', 'INCONCLUSIVE: B_2.0']
- Proposed-band mechanical outcome B_fixed: ADOPTED; passing ['B_fixed_2.0', 'B_fixed_2.2', 'B_fixed_2.4', 'B_fixed_2.6']; reasons []

### X-0.9 gate vs control at c = 0.9 (negative D = control faster) (k 141-149)

| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both |
|---|---|---|---|---|---|---|---|---|---|
| 141 | 141_XCTRL09_B_2.0 | -0.934633 | [-0.985497, -0.885330] | 256 | 0.393 | FALSIFIED | 0 | 0 | 0 |
| 142 | 142_XCTRL09_B_2.2 | -0.855017 | [-0.907175, -0.801956] | 256 | 0.425 | FALSIFIED | 0 | 0 | 0 |
| 143 | 143_XCTRL09_B_2.4 | -0.866777 | [-0.921209, -0.810620] | 256 | 0.420 | FALSIFIED | 0 | 0 | 0 |
| 144 | 144_XCTRL09_B_2.6 | -0.968455 | [-1.032590, -0.905516] | 256 | 0.380 | FALSIFIED | 0 | 0 | 0 |
| 145 | 145_XCTRL09_B_fixed_1.8 | -0.922317 | [-0.966780, -0.877707] | 256 | 0.398 | FALSIFIED | 0 | 0 | 0 |
| 146 | 146_XCTRL09_B_fixed_2.0 | -0.849629 | [-0.896459, -0.802743] | 256 | 0.428 | FALSIFIED | 0 | 0 | 0 |
| 147 | 147_XCTRL09_B_fixed_2.2 | -0.834497 | [-0.883998, -0.785491] | 256 | 0.434 | FALSIFIED | 0 | 0 | 0 |
| 148 | 148_XCTRL09_B_fixed_2.4 | -0.871472 | [-0.924882, -0.818264] | 256 | 0.418 | FALSIFIED | 0 | 0 | 0 |
| 149 | 149_XCTRL09_B_fixed_2.6 | -0.997728 | [-1.056356, -0.938653] | 256 | 0.369 | FALSIFIED | 0 | 0 | 0 |

### X-0.9 gate vs open at c = 0.9 (k 151-159)

| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both |
|---|---|---|---|---|---|---|---|---|---|
| 151 | 151_XOPEN09_B_2.0 | 0.709853 | [0.639059, 0.781511] | 256 | 2.034 | SUPPORTED | 0 | 0 | 0 |
| 152 | 152_XOPEN09_B_2.2 | 0.789469 | [0.716214, 0.865075] | 256 | 2.202 | SUPPORTED | 0 | 0 | 0 |
| 153 | 153_XOPEN09_B_2.4 | 0.777709 | [0.706042, 0.849107] | 256 | 2.176 | SUPPORTED | 0 | 0 | 0 |
| 154 | 154_XOPEN09_B_2.6 | 0.676031 | [0.605772, 0.748299] | 256 | 1.966 | SUPPORTED | 0 | 0 | 0 |
| 155 | 155_XOPEN09_B_fixed_1.8 | 0.722169 | [0.650996, 0.795505] | 256 | 2.059 | SUPPORTED | 0 | 0 | 0 |
| 156 | 156_XOPEN09_B_fixed_2.0 | 0.794857 | [0.724541, 0.867900] | 256 | 2.214 | SUPPORTED | 0 | 0 | 0 |
| 157 | 157_XOPEN09_B_fixed_2.2 | 0.809989 | [0.740184, 0.881808] | 256 | 2.248 | SUPPORTED | 0 | 0 | 0 |
| 158 | 158_XOPEN09_B_fixed_2.4 | 0.773014 | [0.703604, 0.843502] | 256 | 2.166 | SUPPORTED | 0 | 0 | 0 |
| 159 | 159_XOPEN09_B_fixed_2.6 | 0.646759 | [0.573933, 0.720657] | 256 | 1.909 | SUPPORTED | 0 | 0 | 0 |

### X-CTRL gate vs control at c = 0.99 (control censoring makes D a lower bound) (k 121-129)

| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both |
|---|---|---|---|---|---|---|---|---|---|
| 121 | 121_XCTRL99_B_2.0 | 2.520036 | [2.431560, 2.603348] | 256 | 12.429 | SUPPORTED | 15 | 256 | 15 |
| 122 | 122_XCTRL99_B_2.2 | 2.728788 | [2.677395, 2.779005] | 256 | 15.314 | SUPPORTED | 2 | 256 | 2 |
| 123 | 123_XCTRL99_B_2.4 | 2.753474 | [2.706730, 2.797712] | 256 | 15.697 | SUPPORTED | 0 | 256 | 0 |
| 124 | 124_XCTRL99_B_2.6 | 2.666750 | [2.615492, 2.717425] | 256 | 14.393 | SUPPORTED | 0 | 256 | 0 |
| 125 | 125_XCTRL99_B_fixed_1.8 | 2.696622 | [2.664013, 2.728986] | 256 | 14.830 | SUPPORTED | 0 | 256 | 0 |
| 126 | 126_XCTRL99_B_fixed_2.0 | 2.767577 | [2.732992, 2.803100] | 256 | 15.920 | SUPPORTED | 0 | 256 | 0 |
| 127 | 127_XCTRL99_B_fixed_2.2 | 2.781091 | [2.741655, 2.818597] | 256 | 16.137 | SUPPORTED | 0 | 256 | 0 |
| 128 | 128_XCTRL99_B_fixed_2.4 | 2.750066 | [2.707351, 2.792102] | 256 | 15.644 | SUPPORTED | 0 | 256 | 0 |
| 129 | 129_XCTRL99_B_fixed_2.6 | 2.636971 | [2.587917, 2.683338] | 256 | 13.971 | SUPPORTED | 0 | 256 | 0 |

### X-CTRL gate vs control at c = 0.995 (k 131-139)

| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both |
|---|---|---|---|---|---|---|---|---|---|
| 131 | 131_XCTRL995_B_2.0 | 2.421392 | [2.322247, 2.512734] | 256 | 11.262 | SUPPORTED | 20 | 256 | 20 |
| 132 | 132_XCTRL995_B_2.2 | 2.614183 | [2.541901, 2.681344] | 256 | 13.656 | SUPPORTED | 8 | 256 | 8 |
| 133 | 133_XCTRL995_B_2.4 | 2.690695 | [2.645867, 2.733578] | 256 | 14.742 | SUPPORTED | 0 | 256 | 0 |
| 134 | 134_XCTRL995_B_2.6 | 2.608788 | [2.561324, 2.655310] | 256 | 13.583 | SUPPORTED | 0 | 256 | 0 |
| 135 | 135_XCTRL995_B_fixed_1.8 | 2.639658 | [2.608225, 2.670795] | 256 | 14.008 | SUPPORTED | 0 | 256 | 0 |
| 136 | 136_XCTRL995_B_fixed_2.0 | 2.705968 | [2.672475, 2.738801] | 256 | 14.969 | SUPPORTED | 0 | 256 | 0 |
| 137 | 137_XCTRL995_B_fixed_2.2 | 2.718821 | [2.683085, 2.754630] | 256 | 15.162 | SUPPORTED | 0 | 256 | 0 |
| 138 | 138_XCTRL995_B_fixed_2.4 | 2.688371 | [2.647740, 2.727184] | 256 | 14.708 | SUPPORTED | 0 | 256 | 0 |
| 139 | 139_XCTRL995_B_fixed_2.6 | 2.582247 | [2.535850, 2.627704] | 256 | 13.227 | SUPPORTED | 0 | 256 | 0 |

### X-THROT null vs open at c = 0.99 (k 161-169)

| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both |
|---|---|---|---|---|---|---|---|---|---|
| 161 | 161_XTHROT_N_B_2.0 | -0.069759 | [-0.134672, -0.004521] | 256 | 0.933 | FALSIFIED | 0 | 0 | 0 |
| 162 | 162_XTHROT_N_B_2.2 | -0.010178 | [-0.074930, 0.052203] | 256 | 0.990 | FALSIFIED | 0 | 0 | 0 |
| 163 | 163_XTHROT_N_B_2.4 | -0.013871 | [-0.074076, 0.044764] | 256 | 0.986 | FALSIFIED | 0 | 0 | 0 |
| 164 | 164_XTHROT_N_B_2.6 | -0.002311 | [-0.060720, 0.054467] | 256 | 0.998 | FALSIFIED | 0 | 0 | 0 |
| 165 | 165_XTHROT_N_Bf_1.8 | -0.062143 | [-0.129740, 0.006562] | 256 | 0.940 | FALSIFIED | 1 | 0 | 0 |
| 166 | 166_XTHROT_N_Bf_2.0 | -0.064243 | [-0.133106, 0.003464] | 256 | 0.938 | FALSIFIED | 1 | 0 | 0 |
| 167 | 167_XTHROT_N_Bf_2.2 | -0.019803 | [-0.086912, 0.046343] | 256 | 0.980 | FALSIFIED | 2 | 0 | 0 |
| 168 | 168_XTHROT_N_Bf_2.4 | -0.009354 | [-0.069364, 0.050651] | 256 | 0.991 | FALSIFIED | 0 | 0 | 0 |
| 169 | 169_XTHROT_N_Bf_2.6 | 0.006544 | [-0.051007, 0.064942] | 256 | 1.007 | FALSIFIED | 0 | 0 | 0 |

### X-LEVEL R_last10 gate - control (D, CI only) (k 171-179)

| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both |
|---|---|---|---|---|---|---|---|---|---|
| 171 | 171_XLEVEL_B_2.0 | 0.048223 | [0.047428, 0.048905] | 256 |  | None | null | null | null |
| 172 | 172_XLEVEL_B_2.2 | 0.049303 | [0.048838, 0.049670] | 256 |  | None | null | null | null |
| 173 | 173_XLEVEL_B_2.4 | 0.049763 | [0.049620, 0.049911] | 256 |  | None | null | null | null |
| 174 | 174_XLEVEL_B_2.6 | 0.049763 | [0.049618, 0.049910] | 256 |  | None | null | null | null |
| 175 | 175_XLEVEL_B_fixed_1.8 | 0.049763 | [0.049620, 0.049911] | 256 |  | None | null | null | null |
| 176 | 176_XLEVEL_B_fixed_2.0 | 0.049763 | [0.049616, 0.049911] | 256 |  | None | null | null | null |
| 177 | 177_XLEVEL_B_fixed_2.2 | 0.049763 | [0.049618, 0.049907] | 256 |  | None | null | null | null |
| 178 | 178_XLEVEL_B_fixed_2.4 | 0.049763 | [0.049618, 0.049910] | 256 |  | None | null | null | null |
| 179 | 179_XLEVEL_B_fixed_2.6 | 0.049763 | [0.049616, 0.049909] | 256 |  | None | null | null | null |

### X-SENS gate vs open at 0.99, seeds where neither censored (k 181-189)

| k | test | D | 95% CI | n | exp(D) | verdict | gate cens | comp cens | both |
|---|---|---|---|---|---|---|---|---|---|
| 181 | 181_XSENS_B_2.0 | 0.618111 | [0.549855, 0.685797] | 241 | 1.855 | SUPPORTED | 15 | 0 | 0 |
| 182 | 182_XSENS_B_2.2 | 0.691199 | [0.625019, 0.758760] | 254 | 1.996 | SUPPORTED | 2 | 0 | 0 |
| 183 | 183_XSENS_B_2.4 | 0.699689 | [0.636311, 0.764816] | 256 | 2.013 | SUPPORTED | 0 | 0 | 0 |
| 184 | 184_XSENS_B_2.6 | 0.612965 | [0.550457, 0.678154] | 256 | 1.846 | SUPPORTED | 0 | 0 | 0 |
| 185 | 185_XSENS_B_fixed_1.8 | 0.642838 | [0.579250, 0.709662] | 256 | 1.902 | SUPPORTED | 0 | 0 | 0 |
| 186 | 186_XSENS_B_fixed_2.0 | 0.713792 | [0.650620, 0.779698] | 256 | 2.042 | SUPPORTED | 0 | 0 | 0 |
| 187 | 187_XSENS_B_fixed_2.2 | 0.727306 | [0.666227, 0.791792] | 256 | 2.069 | SUPPORTED | 0 | 0 | 0 |
| 188 | 188_XSENS_B_fixed_2.4 | 0.696281 | [0.635548, 0.759856] | 256 | 2.006 | SUPPORTED | 0 | 0 | 0 |
| 189 | 189_XSENS_B_fixed_2.6 | 0.583186 | [0.518819, 0.648722] | 256 | 1.792 | SUPPORTED | 0 | 0 | 0 |

## 6. Descriptives (CONF, n = 256 per cell)

Censored count / median tau* / mean ln tau* per cell and threshold; orphan-signature count (0.985 <= R_last10 < 0.995).

| cell | orphans | c=0.5 | c=0.8 | c=0.9 | c=0.95 | c=0.99 | c=0.995 |
|---|---|---|---|---|---|---|---|
| control | 0 | 0 / 3136.0 / 8.0664 | 0 / 5134.0 / 8.5532 | 0 / 6252.0 / 8.7461 | 0 / 8190.0 / 9.0079 | 256 / 300000.0 / 12.6115 | 256 / 300000.0 / 12.6115 |
| open | 1 | 0 / 15459.0 / 9.6094 | 0 / 28105.5 / 10.2410 | 0 / 31602.5 / 10.3906 | 0 / 34750.0 / 10.4730 | 0 / 37884.5 / 10.5578 | 0 / 38781.5 / 10.5881 |
| B_2.0 | 5 | 0 / 8223.0 / 9.0594 | 0 / 13405.0 / 9.5260 | 0 / 15543.5 / 9.6807 | 0 / 16970.5 / 9.7880 | 15 / 20367.5 / 10.0915 | 20 / 21567.5 / 10.1901 |
| B_2.2 | 6 | 0 / 7622.0 / 8.9689 | 0 / 12317.0 / 9.4487 | 0 / 14498.0 / 9.6011 | 0 / 15926.5 / 9.6988 | 2 / 18844.0 / 9.8828 | 8 / 20087.5 / 9.9974 |
| B_2.4 | 0 | 0 / 7346.5 / 8.9440 | 0 / 12245.0 / 9.4554 | 0 / 14200.0 / 9.6129 | 0 / 15725.0 / 9.7094 | 0 / 18245.5 / 9.8581 | 0 / 19481.0 / 9.9208 |
| B_2.6 | 0 | 0 / 7852.5 / 9.0188 | 0 / 13416.0 / 9.5576 | 0 / 15598.5 / 9.7145 | 0 / 17122.5 / 9.8080 | 0 / 19878.0 / 9.9448 | 0 / 21100.0 / 10.0027 |
| B_fixed_1.8 | 0 | 0 / 8777.0 / 9.1075 | 0 / 13277.0 / 9.5261 | 0 / 15441.0 / 9.6684 | 0 / 16869.5 / 9.7631 | 0 / 19759.5 / 9.9149 | 0 / 20949.5 / 9.9719 |
| B_fixed_2.0 | 0 | 0 / 7910.0 / 9.0126 | 0 / 12780.0 / 9.4565 | 0 / 14771.5 / 9.5957 | 0 / 16126.5 / 9.6893 | 0 / 18638.5 / 9.8440 | 0 / 19813.0 / 9.9056 |
| B_fixed_2.2 | 0 | 0 / 7723.0 / 8.9509 | 0 / 12082.5 / 9.4285 | 0 / 14168.5 / 9.5806 | 0 / 15630.5 / 9.6775 | 0 / 18503.0 / 9.8304 | 0 / 19728.5 / 9.8927 |
| B_fixed_2.4 | 0 | 0 / 7202.5 / 8.9518 | 0 / 12179.0 / 9.4634 | 0 / 14068.5 / 9.6176 | 0 / 15493.5 / 9.7131 | 0 / 18189.0 / 9.8615 | 0 / 19262.0 / 9.9232 |
| B_fixed_2.6 | 0 | 0 / 7953.5 / 9.0328 | 0 / 13768.5 / 9.5842 | 0 / 16011.5 / 9.7438 | 0 / 17634.5 / 9.8416 | 0 / 20188.5 / 9.9746 | 0 / 21227.0 / 10.0293 |
| N_B_2.0 | 0 | 0 / 15312.5 / 9.7064 | 0 / 29487.0 / 10.3085 | 0 / 33711.0 / 10.4579 | 0 / 37064.0 / 10.5423 | 0 / 39781.0 / 10.6275 | 0 / 40844.0 / 10.6550 |
| N_B_2.2 | 0 | 0 / 14206.0 / 9.6157 | 0 / 25867.0 / 10.2494 | 0 / 30204.5 / 10.3986 | 0 / 32952.0 / 10.4783 | 0 / 36274.0 / 10.5679 | 0 / 37310.0 / 10.5974 |
| N_B_2.4 | 0 | 0 / 13220.5 / 9.6076 | 0 / 26489.5 / 10.2477 | 0 / 30017.5 / 10.4023 | 0 / 32329.5 / 10.4826 | 0 / 35740.5 / 10.5716 | 0 / 36741.5 / 10.6015 |
| N_B_2.6 | 0 | 0 / 14063.5 / 9.6017 | 0 / 26748.0 / 10.2337 | 0 / 30763.0 / 10.3844 | 0 / 33269.0 / 10.4697 | 0 / 36764.5 / 10.5601 | 0 / 37834.5 / 10.5899 |
| N_Bf_1.8 | 0 | 1 / 15434.0 / 9.7128 | 1 / 28266.5 / 10.3019 | 1 / 32441.0 / 10.4503 | 1 / 35596.5 / 10.5314 | 1 / 38928.0 / 10.6199 | 1 / 40077.0 / 10.6479 |
| N_Bf_2.0 | 0 | 1 / 15294.0 / 9.6916 | 1 / 28745.0 / 10.3002 | 1 / 32907.5 / 10.4513 | 1 / 36154.5 / 10.5346 | 1 / 38759.0 / 10.6220 | 1 / 39794.0 / 10.6496 |
| N_Bf_2.2 | 0 | 1 / 13469.0 / 9.6354 | 2 / 27070.0 / 10.2606 | 2 / 30941.0 / 10.4056 | 2 / 33536.5 / 10.4859 | 2 / 36587.0 / 10.5776 | 2 / 37664.0 / 10.6068 |
| N_Bf_2.4 | 0 | 0 / 14095.0 / 9.5952 | 0 / 26367.5 / 10.2310 | 0 / 30617.5 / 10.3875 | 0 / 33692.5 / 10.4761 | 0 / 36353.5 / 10.5671 | 0 / 37360.0 / 10.5962 |
| N_Bf_2.6 | 0 | 0 / 13885.0 / 9.5866 | 0 / 26392.0 / 10.2241 | 0 / 30663.0 / 10.3726 | 0 / 33252.0 / 10.4571 | 0 / 36560.0 / 10.5512 | 0 / 37668.0 / 10.5813 |

Fraction of seeds where control reaches c strictly before the gate (tau* control < tau* gate):

| gate | c=0.5 | c=0.8 | c=0.9 | c=0.95 | c=0.99 | c=0.995 |
|---|---|---|---|---|---|---|
| B_2.0 | 0.9805 | 0.9883 | 0.9883 | 0.9883 | 0.0000 | 0.0000 |
| B_2.2 | 0.9688 | 0.9922 | 0.9922 | 0.9766 | 0.0000 | 0.0000 |
| B_2.4 | 0.9414 | 0.9805 | 0.9844 | 0.9570 | 0.0000 | 0.0000 |
| B_2.6 | 0.9453 | 0.9766 | 0.9844 | 0.9648 | 0.0000 | 0.0000 |
| B_fixed_1.8 | 0.9883 | 0.9961 | 0.9961 | 0.9961 | 0.0000 | 0.0000 |
| B_fixed_2.0 | 0.9805 | 0.9883 | 0.9883 | 0.9805 | 0.0000 | 0.0000 |
| B_fixed_2.2 | 0.9688 | 0.9883 | 0.9922 | 0.9727 | 0.0000 | 0.0000 |
| B_fixed_2.4 | 0.9570 | 0.9844 | 0.9922 | 0.9688 | 0.0000 | 0.0000 |
| B_fixed_2.6 | 0.9453 | 0.9844 | 0.9883 | 0.9766 | 0.0000 | 0.0000 |

- argmin over gate deltas of mean ln tau* (B_0.99): [2.4] (descriptive only)
- argmin over gate deltas of mean ln tau* (B_0.995): [2.4] (descriptive only)
- argmin over gate deltas of mean ln tau* (B_fixed_0.99): [2.2] (descriptive only)
- argmin over gate deltas of mean ln tau* (B_fixed_0.995): [2.2] (descriptive only)

## 7. Timing

- stage0: {"cpu_jobs_s": 11.266211317999998, "cpu_main_s": 0.35808382200000005, "cpu_total_s": 11.624295139999997, "steps": 11340000, "us_per_step": 0.9934930615520281, "wall_s": 3.244434118270874, "projection_single_core_total_s": 1537.6296376839152, "projection_limit_s": 5400, "projection_ok": true, "nproc": 4, "finished_local": "2026-12-14T08:40:08"}
- stage1: {"cpu_jobs_s": 1377.8918480549983, "steps": 1536000000, "us_per_step": 0.8970650052441396, "wall_s": 363.0649836063385, "n_jobs": 2816, "n_rows": 5120, "nproc": 4, "projection_after_stage1_single_core_total_s": 1389.5161431949982, "finished_local": "2026-12-14T08:48:58"}
- analysis: cpu 2.3 s, wall 2.0 s

## 8. Ambiguities and deviations

### ambiguities.md

# Ambiguities resolved by implementer B (written BEFORE the first CONF run)

Forbidden-file disclosure: I did not open any forbidden file. While orienting I ran `ls` on cycle8/exp1v5/ and cycle7/exp1v4/, which printed the directory NAMES design/, A/, B/ (names only, no contents). I grepped cycle7/exp1v4/SPEC.md (allowed) and cycle7/exp1v4/B/REPORT.md and RECONCILE.md (allowed) for words such as "ambigu"; nothing else under cycle7/exp1v4/A|B|design was read. ORIG lines 1-60 and 140-155 were read for the verbatim helpers.

1. **guard field** (analysis.json tests): reports which guard CONDITIONS are met (G-CENS: comparator censored at c on > 25 seeds; G-GATE: gate censored at c on > 25 seeds; "both" if both), for tests where guards apply (primary log-ratio tests and X-PROP). The verdict changes only as SPEC s7 says (FALSIFIED -> INCONCLUSIVE-CENSORED under G-CENS; SUPPORTED -> INCONCLUSIVE-CENSORED under G-GATE). Reason: PREREG s2.5 says "if both guards fire", which can only be meaningful if "fire" means "condition met" (one verdict cannot be both SUPPORTED and FALSIFIED). Unguarded tests report "none".
2. An INCONCLUSIVE verdict stays INCONCLUSIVE even if a guard condition is met (SPEC s7 literal: guards transform only FALSIFIED / SUPPORTED).
3. **Exploratory test key names** (SPEC gives the pattern only for primaries): X-PROP uses the primary names (e.g. 101_HO99_B_2.0 ... 112_V1_B_fixed_2.6). Gate-cell tests: 121+g "XCTRL99", 131+g "XCTRL995", 141+g "XCTRL09", 151+g "XOPEN09", 161+g "XTHROT" with the null's name (e.g. 162_XTHROT_N_B_2.2), 171+g "XLEVEL", 181+g "XSENS"; variant and repr(delta) appended. g order as SPEC s7 (B 2.0, 2.2, 2.4, 2.6, B_fixed 1.8 ... 2.6).
4. **threshold field**: numeric c for log-ratio tests; "level" for NI, V1 and X-LEVEL; censoring counts are null for those.
5. **X-SENS**: D/CI over the subset of seeds where neither gate nor open is censored at 0.99 (n = subset size, generator 505000 + k with that n); n_gate_cens / n_comp_cens / n_both_cens are reported over all 256 seeds (so the reader sees why seeds were dropped). Verdict mechanical, no guards; n = 0 -> NOT EVALUABLE (SPEC s12.5).
6. **X-LEVEL** (171+g): D and CI only; verdict null.
7. **V1 plain means of g**: float(numpy.mean) over E for gate and null. V1 bootstrap uses the V1 test's k (6p+6, or 106 / 112 for X-PROP). D/CI reported whenever |E| > 0 (SPEC s12.2).
8. **Claim reasons** are reported as "REASON: cell1, cell2" in the s8 order, collected over all cells of the claim (passing cells contribute none), only when the outcome is not ADOPTED. For VOID an extra field v1_fail_cells lists the V1-FAIL cells. PARTIAL lists passing_cells.
9. **Proposed-band outcome** uses the same decision function over {2.0, 2.2, 2.4, 2.6} of each variant; B's 2.2/2.4/2.6 and B_fixed's 2.0/2.2/2.4 reuse the primary tests, B(2.0) and B_fixed(2.6) use X-PROP tests 101-112.
10. **Descriptives**: per-cell tables over all 20 CONF cells (control, open, 9 gates, 9 nulls); control-faster fraction for the 9 gate cells only (SPEC: "for each gate cell"); orphan-signature counts over all 20 cells; argmin over the 9 gate cells per variant (ties listed).
11. **Numerically identical implementation choices** (no effect on values): cos/sin of each stored (wrapped) phase are cached (v4 A4: allowed); when new % 2pi == new the cos/sin of new are reused for the cache; R_t on a no-move step is the unchanged hypot(sx, sy)/N; sigma update written as `x if x > 0.02 else 0.02` (same value as max); the null's pass decision is vectorised as u < repeat(p, 1000) in float64 (same comparison as u[t] < p[t // 1000]); tau_c found with numpy argmax over R >= c (same float comparison).
12. **S-PI**: B(math.pi) and B_fixed(math.pi) run as gate-only jobs (no null), N_B(math.pi) is a separate job with p = 1.0 in all 30 blocks (no gate run), as SPEC says. S-DET runs (control, seed 2000, twice) are not written.
13. **Budget projection**: us/step = Stage-0 per-job CPU (including per-job graph construction and RNG draws, so conservative) / Stage-0 steps; projection = Stage-0 CPU (jobs + main process) + us/step x 1,536,000,000.
14. **CPU accounting**: per-job time.process_time() inside each worker, summed; Stage 0 also adds the main process (S-STAT etc.).
15. **Extra fields** in analysis.json tests (exp_D, mechanical, min_x, n_below_margin, a) are additions; all SPEC-required keys are present.
16. **fixture_test/**: before Stage 1, analysis.py was smoke-tested on FAKE CONF files built only from public v4 CONF rows (REF/v4_conf_rows.csv, seeds renamed 4000+i -> 5000+i; plus a perturbed copy to exercise guards and GATE-INACTIVE). The fake outputs in fixture_test/ are not results. On the fake file D values equalled REF/v4_expected_tests.json D values for the mapped tests (e.g. 1_HO99_B_2.2 D = 0.7107134629479107 = v4 H2).
17. Stage-0 rows are written to stage0_rows.csv (internal) and merged into results.csv after Stage 1 (sorted per SPEC s6). Extra internal files: sanity.json, stage0_rows.csv, stage1_progress.log, fixture_test/.
18. results.csv stores floats as repr and integer fields as integers; analysis reads results.csv (not in-memory values), so the analysis input is exactly the published file.


### deviations.md

# Deviations (implementer B)

none



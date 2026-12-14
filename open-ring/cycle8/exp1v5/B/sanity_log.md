# Sanity log (implementer B)

## Stage 0 attempt at 2026-12-14T08:40:08 (America/Chicago)

- S_DISJ: PASS
- S_REF: PASS
- S_ORPH: PASS
- S_STAT: PASS
- S_PI: PASS
- S_DET: PASS
- S_REF max abs diffs: {"final_R": 0.0, "R_last10": 0.0, "R_prev10": 0.0, "R_w30k": 0.0, "pass_rate": 0.0, "mean_absdiff_pass": 0.0, "mean_absdiff_fail": 0.0}
- S_REF integer/designer mismatches: {"steps_run": 0, "tau_090": 0, "tau_099": 0, "cens_099": 0, "n_pass": 0, "n_fail": 0, "designer_tau_050": 0, "designer_tau_080": 0, "designer_tau_095": 0, "designer_tau_0995": 0}
- S_ORPH: {"4026_B2.2_tau_099": 34153, "4026_B2.2_tau_0995": "", "4026_B2.2_R_last10": 0.9900000924238738, "4175_open_cens_099": 1, "checks": [true, true, true, true]}
- S_STAT max abs diff per test: {"1_H1": 0.0, "2_H2": 0.0, "3_H3": 0.0, "4_NI_B": 0.0, "5_V1_B": 0.0, "6_H4": 0.0, "7_H5": 0.0, "8_H6": 0.0, "9_NI_Bf": 0.0, "10_V1_Bf": 0.0, "11_X1": 0.0, "15_X5": 0.0}
- S_STAT verdicts (v4 / expected / v5): {"1_H1": ["SUPPORTED", "SUPPORTED", "SUPPORTED"], "2_H2": ["SUPPORTED", "SUPPORTED", "SUPPORTED"], "3_H3": ["SUPPORTED", "SUPPORTED", "SUPPORTED"], "4_NI_B": ["PASS", "PASS", "PASS"], "5_V1_B": ["PASS", "PASS", "PASS"], "6_H4": ["SUPPORTED", "SUPPORTED", "SUPPORTED"], "7_H5": ["SUPPORTED", "SUPPORTED", "SUPPORTED"], "8_H6": ["SUPPORTED", "SUPPORTED", "SUPPORTED"], "9_NI_Bf": ["PASS", "PASS", "PASS"], "10_V1_Bf": ["PASS", "PASS", "PASS"], "11_X1": ["FALSIFIED", "FALSIFIED", "FALSIFIED"], "15_X5": ["FALSIFIED", "FALSIFIED", "FALSIFIED"]}
- S_PI max |d final_R| 0.0, max |d R_last10| 0.0
- S_DISJ: {"conf_used_intersection": [], "n_integers": 3507, "n_duplicates": 0, "n_used_seeds": 865, "n_conf_seeds": 256}
- CPU 11.6 s, 0.993 us/step, projection 1538 s (limit 5400), wall 3.2 s
- OVERALL: PASS

# Sanity log (implementer A)

## Stage 0 attempt 2026-12-13 21:58:49 CST
S-DISJ: {'pass': False, 'sets_disjoint': False, 'rng_value_collision': False}
[stage0] jobs 13/130 runs 39 wall 2s
[stage0] jobs 26/130 runs 78 wall 3s
[stage0] jobs 39/130 runs 145 wall 4s
[stage0] jobs 52/130 runs 236 wall 5s
[stage0] jobs 65/130 runs 308 wall 5s
[stage0] jobs 78/130 runs 360 wall 6s
[stage0] jobs 91/130 runs 412 wall 6s
[stage0] jobs 104/130 runs 464 wall 7s
[stage0] jobs 117/130 runs 516 wall 7s
[stage0] jobs 130/130 runs 562 wall 7s
S-ORIG: {'pass': True, 'graphs_match': True, 'n_runs': 168, 'max_abs_diff_final_R': 0.0}
S-REP: {'pass': True, 'n_rows': 352, 'missing': 0, 'max_abs_diff': 2.9698465908722937e-13}
S-PI: {'pass': True, 'max_abs_diff_vs_open': 0.0, 'B_pi_pass_rate_exactly_1': True, 'null_p_all_ones': True}
S-DET: {'pass': True, 'values': [['0.9363628878787134', '0.9528364893187454'], ['0.9363628878787134', '0.9528364893187454']]}
ALL_PASS: False; wall 7.4s
Attempt 1 result: S-ORIG PASS (max |dfinal_R| 0.0, graphs match), S-REP PASS (max 2.97e-13 over 352 rows), S-PI PASS (0.0), S-DET PASS, S-DISJ FAIL.
Diagnosis: implementation bug in my S-DISJ check, not in the seed sets. I tested SANITY (0..23) against v2 SEL (0..31) and REPV2 against v2 CONF, which overlap by design (both are reproduction-only sets that reuse v2/original seeds). SPEC s4 requires the s4 sets (SANITY, REPV2, TUNE, CONF) to be disjoint, and the designer's verified list is TUNE, CONF, v2 SEL, v2 CONF, timing seed 9001. Fix: check exactly those two groups pairwise. The RNG-seed-value collision check (graph, dynamics ci 0..6, null) over all seeds was unchanged and passed. Gate not weakened: both stated disjointness conditions are checked. Re-running the full Stage 0.

## Stage 0 attempt 2026-12-13 21:59:17 CST
S-DISJ: {'pass': True, 'sets_disjoint': True, 'rng_value_collision': False}
[stage0] jobs 13/130 runs 39 wall 2s
[stage0] jobs 26/130 runs 78 wall 3s
[stage0] jobs 39/130 runs 145 wall 4s
[stage0] jobs 52/130 runs 236 wall 5s
[stage0] jobs 65/130 runs 307 wall 5s
[stage0] jobs 78/130 runs 360 wall 6s
[stage0] jobs 91/130 runs 412 wall 6s
[stage0] jobs 104/130 runs 464 wall 7s
[stage0] jobs 117/130 runs 516 wall 7s
[stage0] jobs 130/130 runs 562 wall 7s
S-ORIG: {'pass': True, 'graphs_match': True, 'n_runs': 168, 'max_abs_diff_final_R': 0.0}
S-REP: {'pass': True, 'n_rows': 352, 'missing': 0, 'max_abs_diff': 2.9698465908722937e-13}
S-PI: {'pass': True, 'max_abs_diff_vs_open': 0.0, 'B_pi_pass_rate_exactly_1': True, 'null_p_all_ones': True}
S-DET: {'pass': True, 'values': [['0.9363628878787134', '0.9528364893187454'], ['0.9363628878787134', '0.9528364893187454']]}
ALL_PASS: True; wall 7.3s

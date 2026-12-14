# Exp 1 v5 — censoring sensitivity check, ANALYST A (blind)

**EXPLORATORY, POST HOC.** No adoption weight. Written by blind analyst A; the other analyst's folder was not read. Nothing pushed; GitHub untouched.
Input: ../../A/results.csv, CONF rows only. sha256 1d0d696ddbcd576dd0cc572f685473955cd1b216f8bf3bd91cf3e3d2035808e5 (verified; equals the hash recorded for A/results.csv). PREREG.md and SPEC.md hashes match FROZEN.sha256 (verified).
Code: sensitivity.py. Outputs: results_sensitivity.csv (full precision), sensitivity.json, ambiguities.md.

## Censoring counts (verified from results.csv; blank tau and cens_* flag agree)
| cell | censored at 0.99 | censored at 0.995 |
|---|---|---|
| B(2.0) | 15 | 20 |
| B(2.2) | 2 | 8 |
| B(2.4), B(2.6), B_fixed(1.8..2.6) | 0 | 0 |
| open | 0 | 0 |

The brief's counts (B 2.0: 15/20; B 2.2: 2/8; open never censored) are confirmed.
Sanity check: primary D, ci_lo, ci_hi recomputed with SPEC s7 (censored = 300000, rng 505000+k) for all 18 gate-vs-open tests; max abs difference from A/analysis.json = 0.0 (verified).

## Results (theta = ln 1.5 = 0.405465)
| cell | thr | gate cens | W [95% CI] | M [95% CI] | worst-case D [95% CI] | primary D [95% CI] (verdict) | verdict |
|---|---|---|---|---|---|---|---|
| B(2.0) | 0.99 | 15 | 0.839844 [0.792969, 0.882812] | 0.620602 [0.504407, 0.723390] | 0.331334 [0.168358, 0.480762] | 0.466252 [0.363569, 0.563027] (INCONCLUSIVE) | MIXED |
| B(2.0) | 0.995 | 20 | 0.835938 [0.789062, 0.878906] | 0.586756 [0.481968, 0.691580] | 0.218028 [0.037232, 0.385979] | 0.397918 [0.286264, 0.501479] (INCONCLUSIVE) | MIXED |
| B(2.2) | 0.99 | 2 | 0.937500 [0.906250, 0.964844] | 0.698347 [0.600373, 0.788280] | 0.657014 [0.574293, 0.737360] | 0.675003 [0.606314, 0.745804] (SUPPORTED) | ROBUST |
| B(2.2) | 0.995 | 8 | 0.921875 [0.886719, 0.953125] | 0.657846 [0.565613, 0.749022] | 0.518752 [0.386754, 0.637829] | 0.590708 [0.501847, 0.674732] (SUPPORTED) | MIXED |
| B(2.4) | 0.99 | 0 | 0.937500 [0.906250, 0.964844] | 0.730624 [0.633609, 0.816044] | 0.699689 [0.635286, 0.765517] | 0.699689 [0.635286, 0.765517] (SUPPORTED) | ROBUST |
| B(2.4) | 0.995 | 0 | 0.933594 [0.902344, 0.960938] | 0.688504 [0.595016, 0.773960] | 0.667220 [0.604132, 0.731246] | 0.667220 [0.604132, 0.731246] (SUPPORTED) | ROBUST |
| B(2.6) | 0.99 | 0 | 0.902344 [0.863281, 0.937500] | 0.644928 [0.553963, 0.741641] | 0.612965 [0.549125, 0.678248] | 0.612965 [0.549125, 0.678248] (SUPPORTED) | ROBUST |
| B(2.6) | 0.995 | 0 | 0.902344 [0.863281, 0.937500] | 0.608670 [0.524329, 0.709120] | 0.585313 [0.524301, 0.647740] | 0.585313 [0.524301, 0.647740] (SUPPORTED) | ROBUST |
| B_fixed(1.8) | 0.99 | 0 | 0.925781 [0.890625, 0.957031] | 0.650908 [0.553814, 0.735018] | 0.642838 [0.578650, 0.708298] | 0.642838 [0.578650, 0.708298] (SUPPORTED) | ROBUST |
| B_fixed(1.8) | 0.995 | 0 | 0.921875 [0.886719, 0.953125] | 0.615829 [0.522802, 0.701473] | 0.616184 [0.554149, 0.682505] | 0.616184 [0.554149, 0.682505] (SUPPORTED) | ROBUST |
| B_fixed(2.0) | 0.99 | 0 | 0.953125 [0.925781, 0.976562] | 0.709313 [0.611467, 0.786685] | 0.713792 [0.650459, 0.778907] | 0.713792 [0.650459, 0.778907] (SUPPORTED) | ROBUST |
| B_fixed(2.0) | 0.995 | 0 | 0.949219 [0.921875, 0.972656] | 0.671605 [0.576344, 0.748365] | 0.682493 [0.621714, 0.744909] | 0.682493 [0.621714, 0.744909] (SUPPORTED) | ROBUST |
| B_fixed(2.2) | 0.99 | 0 | 0.976562 [0.957031, 0.992188] | 0.716609 [0.625444, 0.813709] | 0.727306 [0.665172, 0.791519] | 0.727306 [0.665172, 0.791519] (SUPPORTED) | ROBUST |
| B_fixed(2.2) | 0.995 | 0 | 0.972656 [0.953027, 0.992188] | 0.675879 [0.587940, 0.774335] | 0.695347 [0.634935, 0.758436] | 0.695347 [0.634935, 0.758436] (SUPPORTED) | ROBUST |
| B_fixed(2.4) | 0.99 | 0 | 0.949219 [0.921875, 0.972656] | 0.733725 [0.640026, 0.820868] | 0.696281 [0.634403, 0.760764] | 0.696281 [0.634403, 0.760764] (SUPPORTED) | ROBUST |
| B_fixed(2.4) | 0.995 | 0 | 0.949219 [0.921875, 0.972656] | 0.699809 [0.605542, 0.778225] | 0.664896 [0.605639, 0.725479] | 0.664896 [0.605639, 0.725479] (SUPPORTED) | ROBUST |
| B_fixed(2.6) | 0.99 | 0 | 0.878906 [0.835938, 0.917969] | 0.629429 [0.526637, 0.712718] | 0.583186 [0.516976, 0.650425] | 0.583186 [0.516976, 0.650425] (SUPPORTED) | ROBUST |
| B_fixed(2.6) | 0.995 | 0 | 0.878906 [0.835938, 0.917969] | 0.602669 [0.500449, 0.680750] | 0.558772 [0.493935, 0.624792] | 0.558772 [0.493935, 0.624792] (SUPPORTED) | ROBUST |

W = paired win fraction (censored gate = loss, tie = 1/2); no ties occurred in any cell. M = ln median tau_open − ln median tau_gate, censored gate = +inf; 0 bootstrap resamples had an infinite median in any cell. Worst-case D = SPEC D with censored gate tau = 3,000,000, CI by SPEC s7 bootstrap with the primary test's seed 505000+k. W and M CIs: paired percentile bootstrap, 10,000 resamples, fresh np.random.default_rng(20261214) per statistic and cell/threshold.

## Findings
- ROBUST: 15 of 18 cell/threshold rows (verified from the table).
- MIXED: B(2.0) at 0.99 and at 0.995, and B(2.2) at 0.995 (verified). In all three, M's lower bound is above theta but the worst-case D lower bound is not: B(2.0) 0.99 → 0.168358; B(2.0) 0.995 → 0.037232; B(2.2) 0.995 → 0.386754 (theta 0.405465).
- NOT ROBUST: none.
- B(2.2) at 0.99 stays ROBUST: worst-case D 0.657014 [0.574293, 0.737360].
- Relevance to primary adoption: B(2.0) is not in a primary band. The primary B(2.2) 0.995 test was SUPPORTED (lower bound 0.501847); under the 10×-horizon worst case its lower bound falls to 0.386754, below theta. This is a post-hoc stress test, not a change to the preregistered verdict.
- Cells with no gate censoring: worst-case D equals primary D exactly (expected).
- W is high in every cell (lowest 0.835938, B(2.0) at 0.995); W is reported only, it does not enter the verdict.

## Limits
Single blind analyst's output; reconcile against analyst B before reporting. Exploratory and post hoc: the 3,000,000 penalty and the M/W statistics were chosen after the v5 results were known.

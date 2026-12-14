# Exp 1 v5 — censoring sensitivity check, analyst B (blind)

**EXPLORATORY, POST HOC.** Not preregistered; carries no adoption weight and changes no v5 verdict.
Input: `../../B/results.csv`, CONF rows only (5,120 rows, seeds 5000..5255, n = 256). Primary D for comparison: `../../B/analysis.json`.
Code: `sensitivity_B.py` (run with `PYTHONDONTWRITEBYTECODE=1 python3 sensitivity_B.py`). Outputs: `results_sensitivity.csv` (full precision, repr), `results_sensitivity.json`.
Python 3.13.5, numpy 2.5.5. theta = ln 1.5 = 0.405465.

## Censoring counts (verified from B/results.csv)
Blank tau and cens flag agree on every row (0 mismatches). Gate censored: B 2.0: 15 at 0.99, 20 at 0.995; B 2.2: 2 at 0.99, 8 at 0.995; all other 7 gate cells: 0 at both thresholds. Open: 0 at both. These match the counts given in the task and the n_gate_cens values in B/analysis.json.

## Check of the primary
Recomputing primary D and its CI from B/results.csv with SPEC s7 (tau* = 300000 if censored, rng 505000+k) reproduces B/analysis.json D, ci_lo, ci_hi for all 18 HO99/HO995 tests with max abs difference 0.0.

## Results (exploratory, post hoc)
| cell | thr | gate cens | W [95% CI] | M [95% CI] | worst-case D [95% CI] | primary D | verdict |
|---|---|---|---|---|---|---|---|
| B 2.0 | 0.99 | 15 | 0.839844 [0.792969, 0.882812] | 0.620602 [0.504407, 0.723390] | 0.331334 [0.168358, 0.480762] | 0.466252 | MIXED |
| B 2.0 | 0.995 | 20 | 0.835938 [0.789062, 0.878906] | 0.586756 [0.481968, 0.691580] | 0.218028 [0.037232, 0.385979] | 0.397918 | MIXED |
| B 2.2 | 0.99 | 2 | 0.937500 [0.906250, 0.964844] | 0.698347 [0.600373, 0.788280] | 0.657014 [0.574293, 0.737360] | 0.675003 | ROBUST |
| B 2.2 | 0.995 | 8 | 0.921875 [0.886719, 0.953125] | 0.657846 [0.565613, 0.749022] | 0.518752 [0.386754, 0.637829] | 0.590708 | MIXED |
| B 2.4 | 0.99 | 0 | 0.937500 [0.906250, 0.964844] | 0.730624 [0.633609, 0.816044] | 0.699689 [0.635286, 0.765517] | 0.699689 | ROBUST |
| B 2.4 | 0.995 | 0 | 0.933594 [0.902344, 0.960938] | 0.688504 [0.595016, 0.773960] | 0.667220 [0.604132, 0.731246] | 0.667220 | ROBUST |
| B 2.6 | 0.99 | 0 | 0.902344 [0.863281, 0.937500] | 0.644928 [0.553963, 0.741641] | 0.612965 [0.549125, 0.678248] | 0.612965 | ROBUST |
| B 2.6 | 0.995 | 0 | 0.902344 [0.863281, 0.937500] | 0.608670 [0.524329, 0.709120] | 0.585313 [0.524301, 0.647740] | 0.585313 | ROBUST |
| B_fixed 1.8 | 0.99 | 0 | 0.925781 [0.890625, 0.957031] | 0.650908 [0.553814, 0.735018] | 0.642838 [0.578650, 0.708298] | 0.642838 | ROBUST |
| B_fixed 1.8 | 0.995 | 0 | 0.921875 [0.886719, 0.953125] | 0.615829 [0.522802, 0.701473] | 0.616184 [0.554149, 0.682505] | 0.616184 | ROBUST |
| B_fixed 2.0 | 0.99 | 0 | 0.953125 [0.925781, 0.976562] | 0.709313 [0.611467, 0.786685] | 0.713792 [0.650459, 0.778907] | 0.713792 | ROBUST |
| B_fixed 2.0 | 0.995 | 0 | 0.949219 [0.921875, 0.972656] | 0.671605 [0.576344, 0.748365] | 0.682493 [0.621714, 0.744909] | 0.682493 | ROBUST |
| B_fixed 2.2 | 0.99 | 0 | 0.976562 [0.957031, 0.992188] | 0.716609 [0.625444, 0.813709] | 0.727306 [0.665172, 0.791519] | 0.727306 | ROBUST |
| B_fixed 2.2 | 0.995 | 0 | 0.972656 [0.953027, 0.992188] | 0.675879 [0.587940, 0.774335] | 0.695347 [0.634935, 0.758436] | 0.695347 | ROBUST |
| B_fixed 2.4 | 0.99 | 0 | 0.949219 [0.921875, 0.972656] | 0.733725 [0.640026, 0.820868] | 0.696281 [0.634403, 0.760764] | 0.696281 | ROBUST |
| B_fixed 2.4 | 0.995 | 0 | 0.949219 [0.921875, 0.972656] | 0.699809 [0.605542, 0.778225] | 0.664896 [0.605639, 0.725479] | 0.664896 | ROBUST |
| B_fixed 2.6 | 0.99 | 0 | 0.878906 [0.835938, 0.917969] | 0.629429 [0.526637, 0.712718] | 0.583186 [0.516976, 0.650425] | 0.583186 | ROBUST |
| B_fixed 2.6 | 0.995 | 0 | 0.878906 [0.835938, 0.917969] | 0.602669 [0.500449, 0.680750] | 0.558772 [0.493935, 0.624792] | 0.558772 | ROBUST |

No ties occurred in any cell/threshold, so W = wins/256 exactly. The median gate tau was finite in every resample (0 resamples with infinite median), because at most 20 of 256 seeds are censored.

## Summary
- ROBUST: 15 of 18 cell/threshold rows. In every cell with 0 censored gate seeds, worst-case D equals primary D exactly (the replacement never applies).
- MIXED: 3 rows, all with censored gate seeds:
  - B 2.0 at 0.99: M lower 0.504407 > theta, worst-case D 0.331334 [0.168358, 0.480762], lower 0.168358 <= theta. Primary D 0.466252 was already INCONCLUSIVE.
  - B 2.0 at 0.995: M lower 0.481968 > theta, worst-case D 0.218028 [0.037232, 0.385979], upper bound 0.385979 is itself below theta. Primary D 0.397918.
  - B 2.2 at 0.995 (primary cell): M lower 0.565613 > theta, worst-case D 0.518752 [0.386754, 0.637829], lower 0.386754 <= theta, while primary lower was 0.501847 > theta. Under the worst-case replacement this primary cell would not meet the lower-bound > theta bar.
- NOT ROBUST: 0 rows. M's lower bound exceeds theta in all 18 rows; M is insensitive to censoring here because fewer than half the seeds are censored.
- W: every W lower bound is above 0.79; the lowest is B 2.0 at 0.995, 0.789062. W does not enter the verdict.

## Ambiguities resolved (and how)
1. Worst-case D CI seed. SPEC s7 fixes the seed as 505000 + k per test number. I used that seed for each cell's HO test: primary k (1, 3, 7, ... 39) and the exploratory k for B 2.0 (101, 103) and B_fixed 2.6 (107, 109). Evidence this is right: the primary D/CI reproduce analysis.json exactly.
2. "Fresh rng for each statistic and cell": I started a new `default_rng(20261214)` for each of W and M in each of the 18 cell/threshold rows. Because each starts fresh and draws the same `integers(0, 256, size=(10000, 256))`, every one uses identical resample indices, so the choice has no numerical effect.
3. tau for W and M: raw tau_c (not tau* = max(1, tau)). No tau is 0 or blank-but-uncensored, so the two coincide. Censored gate: loss for W, +inf for M.
4. Medians: numpy.median (SPEC designer decision 12.3; mean of the two middle values for n = 256).
5. "analysis.json": taken as `B/analysis.json`, since B/results.csv is the designated input. RECONCILE.md reports A and B identical, but I did not read A/.
6. Percentiles: np.percentile default (linear), as in SPEC s7.
7. Verdict comparisons are strict: lower bound > theta; a lower bound equal to theta would count as not exceeding.

## Limits
Single blind analyst output; not reconciled. The worst-case replacement (3,000,000) is an arbitrary severe penalty, not an estimate of the true tau. No files outside this folder were written; nothing pushed.

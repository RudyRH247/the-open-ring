# RECONCILE: Exp 1 v5 censoring-sensitivity check, analyst A vs analyst B

Date: 2026-12-14 (America/Chicago). Reconciler: Grok Bot (not blind; read both outputs after both finished).
**EXPLORATORY AND POST HOC.** This check was designed after the v5 results were known. It carries no adoption weight. **The preregistered v5 verdicts are unchanged**: Claim_B5 and Claim_Bf5 stay ADOPTED as reconciled in ../RECONCILE.md (ledger L-20261214-0004). The label for this check is **lead**, not verified, even though the two analysts agree.
Labels below: [VERIFIED] = compared or recomputed by me in this session; [LEAD] = exploratory finding.

## 1. Comparison result

**0 mismatches. Maximum absolute difference 0.0 across every compared value.** [VERIFIED]

Rows matched by (cell, threshold), after normalising the cell names (A writes B(2.2), B writes B 2.2; the B_fixed naming is the same apart from the parentheses). 18 rows in each file, 18 matched keys, none unmatched.

| compared item | max abs diff A vs B | mismatches |
|---|---|---|
| n, gate censored count, open censored count | 0 | 0 |
| W, W CI low, W CI high | 0.0 | 0 |
| M, M CI low, M CI high, resamples with infinite median | 0.0 | 0 |
| worst-case D, CI low, CI high | 0.0 | 0 |
| primary D, CI low, CI high | 0.0 | 0 |
| test number k | 0 | 0 |
| sensitivity verdict (ROBUST / MIXED) | equal on 18/18 | 0 |

The same comparison on the JSON files (A/sensitivity.json, B/results_sensitivity.json) also gives max abs diff 0.0 and 0 mismatches. Values are identical as text, not only within a tolerance.

Format and metadata differences, none affecting a value:
- Column names and column order differ (A: gate_cens, D_worst, primary_lo; B: gate_censored, worst_D, primary_D_ci_lo, and so on).
- B's CSV has extra columns (n_wins, n_ties, median_open, median_gate, primary_D_analysis_json, primary_D_diff, M_lo_gt_theta, worst_D_lo_gt_theta, label). A has primary_key and primary_verdict.
- B's CSV has no primary-verdict column. A's primary_verdict agrees with A/analysis.json on all 18 rows (INCONCLUSIVE for B(2.0) at 0.99 and 0.995, SUPPORTED elsewhere).
- B/code.sha256 verifies for B's four listed files. A has no code.sha256.
- Label strings differ only in punctuation ("EXPLORATORY POST-HOC" vs "EXPLORATORY POST HOC").

### Ambiguities
A lists 9 items in ambiguities.md. B's ambiguities.md only points to a section of REPORT.md, where B lists 7 items. I compared them.
- Both start a fresh default_rng(20261214) for each statistic and cell, so all rows share the same resample indices. Both say this has no numerical effect.
- Both use the SPEC seed 505000 + k (k = the primary test number) for the worst-case D CI, and np.percentile with the default linear interpolation.
- Both use np.median and natural logs, and strict ">" for lower bound > theta.
- Censored gate: both count it as a loss for W and as +inf for M. A uses tau* = max(1, tau) for uncensored gates in the worst case; B uses raw tau for W and M and notes no tau is 0, so they coincide.
- No ambiguity was resolved differently in a way that changes a value or verdict. [VERIFIED by the 0.0 differences above.]
- Both analysts state they read no forbidden folder.

## 2. Results (exploratory, post hoc) [LEAD]

theta = ln 1.5 = 0.405465. Verdict rule used by both: ROBUST if the M lower bound and the worst-case D lower bound both exceed theta; MIXED if exactly one does; NOT ROBUST if neither does. I checked that every row's verdict follows this rule.

| cell | thr | gate censored | W [95% CI] | M [95% CI] | worst-case D [95% CI] | primary D [95% CI] (primary verdict) | verdict |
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

Table values are rounded to 6 decimals; the CSVs hold full precision.

Summary: **15 ROBUST rows, 3 MIXED rows, 0 NOT ROBUST.** The MIXED rows are B(2.0) at 0.99, B(2.0) at 0.995 and B(2.2) at 0.995. **M stays robust in all 18 rows**: its lowest lower bound is 0.481968 (B(2.0) at 0.995), above theta. W is reported only and does not enter the verdict; its lowest lower bound is 0.789062.

## 3. Negative, at equal prominence [LEAD]

**B(2.2) at 0.995, a primary cell of Claim_B5, fails the worst-case stress test.** Its worst-case D is 0.518752 with CI [0.386754, 0.637829]. The lower bound 0.386754 is below theta = 0.405465, by 0.018711. The preregistered primary test for the same cell was SUPPORTED, with lower bound 0.501847. The gate is censored on 8 of 256 seeds at 0.995.

The other two MIXED rows are B(2.0), which is not in a primary band and whose primary tests were already INCONCLUSIVE:
- B(2.0) at 0.99: worst-case D 0.331334 [0.168358, 0.480762]; gate censored 15/256.
- B(2.0) at 0.995: worst-case D 0.218028 [0.037232, 0.385979]; the upper bound is itself below theta; gate censored 20/256.

What this does and does not say:
- **The 3,000,000 replacement is a severe penalty, not an estimate.** It sets each censored gate run to ten times the 300,000-step cap. It shows how far the result moves if censored gate runs are treated as very slow. It does not estimate when those runs would actually have reached the threshold, and it is not a bound derived from the data.
- The preregistered rule caps a censored run at 300,000, which favours the gate (PREREG P4). The worst case goes the other way. The truth for the censored runs lies somewhere between, and this check does not locate it.
- M is a median-based statistic and is insensitive to censoring here, because at most 20 of 256 seeds are censored. Its robustness does not offset the worst-case result; the two statistics answer different questions.
- Because the check is post hoc, it does not change the preregistered verdicts. It does weaken how firmly B(2.2) at 0.995 can be read, and it is a reason to treat that cell as the weakest one, as the v5 reconcile already noted (lower bound 0.5018, gate censored 8/256 at 0.995).

## 4. Limits
- Two analysts agreeing shows the computation is reproducible, not that the stress test is the right one.
- I compared the CSV and JSON outputs in full and read both reports and ambiguity lists. I did not rerun the analysts' code.

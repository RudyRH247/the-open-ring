# RECONCILE: Exp 1 v5 (cycle 8), implementer A vs implementer B

Date: 2026-12-14 (America/Chicago). Reconciler: Grok Bot (non-blind; read both outputs after both finished). Script: reconcile.py (this folder), raw output reconcile_out.json.
Labels: [VERIFIED] = I recomputed or compared it this session; [LEAD] = single-source or not rechecked; [SPECULATION] = forecast or interpretation.

## 1. Outcome

**S5 (SPEC s10): STRONG. [VERIFIED]** Both implementations report Claim_B5 = ADOPTED and Claim_Bf5 = ADOPTED. Under PREREG s6 rule 2 this satisfies the ledger condition (S5 STRONG, both implementations ADOPTED).

Frozen files checked first [VERIFIED]: PREREG.md sha256 3b3755e167613d78263e0b99d5ed15209dc892e345dafa24846948f71f60b9ba and SPEC.md 0998e941f5b54f8fa74337db924acda29f2aedebdd26a4f4a98f5b3eeb690d7d match FROZEN.sha256 (as do the three REF files). A/code.sha256 and B/code.sha256 both verify against the code files in each folder.

STRONG requires (SPEC s10), and observed:

| criterion | observed |
|---|---|
| identical key sets, 5,172 rows each (16 SANITY, 36 REF, 5,120 CONF) | 5,172 = 5,172; 5,172 common keys; 0 keys only in A; 0 only in B; same row order |
| steps_run, tau_*, cens_*, n_pass, n_fail identical on 100% of keys | 0 differing cells in every column |
| float columns within 1e-9 on >= 99% of keys | 100%; max abs diff 0.0 (bit-identical text) |
| D, ci_lo, ci_hi of tests 1..42 within 1e-9 | max abs diff 0.0 |
| all verdicts, cell pass flags, claim outcomes, band outcomes equal | 117 tests each (same k set), 117/117 verdicts equal; 9/9 V1 cells equal (max abs diff 4.4e-16); all cell flags, both claims, both proposed bands equal |

Also [VERIFIED]: exploratory tests k=101..189 have D/CI max abs diff 0.0 (matched by k, not by name); descriptives (20 cells) max abs diff 0.0; S_DISJ, S_REF, S_ORPH, S_STAT, S_PI, S_DET pass in both; results_sanity_compare.csv has 612 rows in both, same keys, same values, 0 nonzero abs_diff.

I also recomputed from B/results.csv alone (numpy, my own bootstrap with the SPEC seeds): HO99 B2.2 (k=1) D 0.6750 CI lower 0.6063; HO995 B2.2 (k=3) D 0.5907 CI [0.5018, 0.6747]; X-PROP B2.0 HO99 D 0.4663 CI [0.3636, 0.5630]; NI B2.2 D -0.000414 CI [-0.000838, -0.0000823]; all agree with analysis.json to printed precision. Medians and censoring counts below were also recomputed from results.csv.

## 2. Mismatch table

0 mismatches in any value or verdict. 6 differences in format or metadata, listed with both values. None changes a value, CI, n or verdict.

| # | where | A | B | effect |
|---|---|---|---|---|
| 1 | results.csv line terminator | CRLF (csv.writer default) | LF | none; byte-identical after stripping CR (cmp reports byte 198, the end of the header line) |
| 2 | results_sanity_compare.csv column "equal" on float rows | blank (A ambiguity 18) | True | none; 612 rows, same keys and values |
| 3 | analysis.json "threshold" on V1 tests k=6,12,18,24,30,36,42,106,112 | null (A amb. 5) | "level" (B amb. 4) | none; SPEC says "threshold or 'level'" |
| 4 | analysis.json n_gate_cens, X-SENS k=181 (B2.0, 0.99) | 0 | 15 | none; A counts censoring inside the evaluated subset (n=241), B over all 256 seeds. D, CI, n (241) and verdict equal |
| 5 | same, k=182 (B2.2) | 0 | 2 | same reason; n=254 in both |
| 6 | exploratory test key names (k 121-159) | XC99, XC995, XC09, XO09 | XCTRL99, XCTRL995, XCTRL09, XOPEN09 | none; matched by k. Extra fields differ (A: mechanical, gcens_condition, ggate_condition, n_excluded; B: exp_D) and descriptives key names differ (control_faster_frac / orphans / n_cens vs control_faster_fraction / orphan_signature_count / n_censored); the values agree |

The note in the brief that A reported the B2.4 median as 18,246: **not found [VERIFIED]**. A/REPORT.md (line 306) and A/analysis.json say 18245.5, the same as B and as my recomputation from results.csv. So there is no rounding question in A's files; the 18,246 must have come from somewhere else (a chat summary, I did not find it).

### Ambiguities compared (A: 18 items, B: 18 items)
Both lists were written before the first CONF run. Differences in reading, checked against outputs:
- Guard field. A: names the guard that changed the verdict (so "both" cannot occur); also writes gcens_condition / ggate_condition booleans. B: reports which guard conditions are met ("both" possible). The analysis.json "guard" value is equal in A and B on all 117 tests. The readings would differ only where a gate or comparator is censored on more than 25 seeds; here the maximum is 20 (gate B2.0 at 0.995) in the guarded tests, so no value or verdict is affected. Exploratory comparisons against control have the comparator censored 256/256; both implementations apply no guards to them (mechanical).
- INCONCLUSIVE stays INCONCLUSIVE under a guard (B amb. 2); A applies the same rule per SPEC. No verdict affected.
- X-SENS census counts (rows 4 and 5 above) and threshold field (row 3). No value affected.
- Argmin ties: A takes the first (smallest delta), B lists all ties; no ties occurred (B: 2.4 at both thresholds; B_fixed: 2.2 at both), equal in A and B.
- No ambiguity resolved differently changes a value, CI, verdict or outcome. [VERIFIED by the 0.0 max abs diffs above.]
- Disclosures: neither reports reading a forbidden file. B ran ls on cycle8/exp1v5/ and cycle7/exp1v4/ (directory names only). Both report deviations: none.

## 3. Headline results [VERIFIED] (n = 256 seeds, theta = ln 1.5 = 0.4055; SPEC s7: SUPPORTED iff CI lower bound > theta, FALSIFIED iff CI upper bound < theta, else INCONCLUSIVE)

Claim_B5 (B at 2.2, 2.4, 2.6): ADOPTED. Claim_Bf5 (B_fixed at 1.8, 2.0, 2.2, 2.4): ADOPTED. All 28 H tests SUPPORTED, all 7 NI PASS, all 7 V1 PASS (A and B).

Lower CI bounds of the H tests (D = ln-ratio of restricted time to threshold; open or timing-matched null divided by gate):

| cell | HO99 | HN99 | HO995 | HN995 |
|---|---|---|---|---|
| B 2.2 | 0.6063 | 0.6180 | **0.5018 (weakest of all 28)** | 0.5215 |
| B 2.4 | 0.6353 | 0.6504 | 0.6041 | 0.6182 |
| B 2.6 | 0.5491 | 0.5534 | 0.5243 | 0.5280 |
| B_fixed 1.8 | 0.5787 | 0.6448 | 0.5541 | 0.6177 |
| B_fixed 2.0 | 0.6505 | 0.7163 | 0.6217 | 0.6825 |
| B_fixed 2.2 | 0.6652 | 0.6836 | 0.6349 | 0.6529 |
| B_fixed 2.4 | 0.6344 | 0.6463 | 0.6056 | 0.6160 |

The lowest HN lower bound is 0.5215 (HN995 B 2.2); the highest of all is 0.7163. Every one of the 28 lower bounds is above theta = 0.4055 by at least 0.096. NI D is +0.00005 (CI about [0, 0.00014]) in every primary cell except B 2.2 (see negatives).

### Primary tests k=1..42 (from A/analysis.json; B identical)
Columns: k, test, D, 95% CI, n, exp(D) (geometric-mean speed-up), verdict, gate censored / comparator censored (seeds).

| k | test | D | CI | n | exp(D) | verdict | cens g/c |
|---|---|---|---|---|---|---|---|
| 1 | HO99_B_2.2 | 0.6750 | [0.6063, 0.7458] | 256 | 1.964 | SUPPORTED | 2/0 |
| 2 | HN99_B_2.2 | 0.6852 | [0.6180, 0.7515] | 256 | 1.984 | SUPPORTED | 2/0 |
| 3 | HO995_B_2.2 | 0.5907 | [0.5018, 0.6747] | 256 | 1.805 | SUPPORTED | 8/0 |
| 4 | HN995_B_2.2 | 0.6001 | [0.5215, 0.6766] | 256 | 1.822 | SUPPORTED | 8/0 |
| 5 | NI_B_2.2 | -0.0004 | [-0.0008, -0.0001] | 256 |  | PASS | -/- |
| 6 | V1_B_2.2 | 1.7909 | [1.7671, 1.8174] | 256 |  | PASS | -/- |
| 7 | HO99_B_2.4 | 0.6997 | [0.6353, 0.7655] | 256 | 2.013 | SUPPORTED | 0/0 |
| 8 | HN99_B_2.4 | 0.7136 | [0.6504, 0.7785] | 256 | 2.041 | SUPPORTED | 0/0 |
| 9 | HO995_B_2.4 | 0.6672 | [0.6041, 0.7312] | 256 | 1.949 | SUPPORTED | 0/0 |
| 10 | HN995_B_2.4 | 0.6806 | [0.6182, 0.7455] | 256 | 1.975 | SUPPORTED | 0/0 |
| 11 | NI_B_2.4 | 0.0000 | [-0.0000, 0.0001] | 256 |  | PASS | -/- |
| 12 | V1_B_2.4 | 1.8075 | [1.7918, 1.8236] | 256 |  | PASS | -/- |
| 13 | HO99_B_2.6 | 0.6130 | [0.5491, 0.6782] | 256 | 1.846 | SUPPORTED | 0/0 |
| 14 | HN99_B_2.6 | 0.6153 | [0.5534, 0.6767] | 256 | 1.850 | SUPPORTED | 0/0 |
| 15 | HO995_B_2.6 | 0.5853 | [0.5243, 0.6477] | 256 | 1.796 | SUPPORTED | 0/0 |
| 16 | HN995_B_2.6 | 0.5871 | [0.5280, 0.6480] | 256 | 1.799 | SUPPORTED | 0/0 |
| 17 | NI_B_2.6 | 0.0000 | [-0.0000, 0.0001] | 256 |  | PASS | -/- |
| 18 | V1_B_2.6 | 1.8557 | [1.8390, 1.8728] | 256 |  | PASS | -/- |
| 19 | HO99_B_fixed_1.8 | 0.6428 | [0.5787, 0.7083] | 256 | 1.902 | SUPPORTED | 0/0 |
| 20 | HN99_B_fixed_1.8 | 0.7050 | [0.6448, 0.7679] | 256 | 2.024 | SUPPORTED | 0/1 |
| 21 | HO995_B_fixed_1.8 | 0.6162 | [0.5541, 0.6825] | 256 | 1.852 | SUPPORTED | 0/0 |
| 22 | HN995_B_fixed_1.8 | 0.6760 | [0.6177, 0.7370] | 256 | 1.966 | SUPPORTED | 0/1 |
| 23 | NI_B_fixed_1.8 | 0.0000 | [-0.0000, 0.0001] | 256 |  | PASS | -/- |
| 24 | V1_B_fixed_1.8 | 1.0469 | [1.0348, 1.0591] | 256 |  | PASS | -/- |
| 25 | HO99_B_fixed_2.0 | 0.7138 | [0.6505, 0.7789] | 256 | 2.042 | SUPPORTED | 0/0 |
| 26 | HN99_B_fixed_2.0 | 0.7780 | [0.7163, 0.8427] | 256 | 2.177 | SUPPORTED | 0/1 |
| 27 | HO995_B_fixed_2.0 | 0.6825 | [0.6217, 0.7449] | 256 | 1.979 | SUPPORTED | 0/0 |
| 28 | HN995_B_fixed_2.0 | 0.7440 | [0.6825, 0.8089] | 256 | 2.104 | SUPPORTED | 0/1 |
| 29 | NI_B_fixed_2.0 | 0.0000 | [-0.0000, 0.0001] | 256 |  | PASS | -/- |
| 30 | V1_B_fixed_2.0 | 1.2619 | [1.2505, 1.2737] | 256 |  | PASS | -/- |
| 31 | HO99_B_fixed_2.2 | 0.7273 | [0.6652, 0.7915] | 256 | 2.069 | SUPPORTED | 0/0 |
| 32 | HN99_B_fixed_2.2 | 0.7471 | [0.6836, 0.8126] | 256 | 2.111 | SUPPORTED | 0/2 |
| 33 | HO995_B_fixed_2.2 | 0.6953 | [0.6349, 0.7584] | 256 | 2.004 | SUPPORTED | 0/0 |
| 34 | HN995_B_fixed_2.2 | 0.7141 | [0.6529, 0.7771] | 256 | 2.042 | SUPPORTED | 0/2 |
| 35 | NI_B_fixed_2.2 | 0.0000 | [0.0000, 0.0001] | 256 |  | PASS | -/- |
| 36 | V1_B_fixed_2.2 | 1.4234 | [1.4125, 1.4351] | 256 |  | PASS | -/- |
| 37 | HO99_B_fixed_2.4 | 0.6963 | [0.6344, 0.7608] | 256 | 2.006 | SUPPORTED | 0/0 |
| 38 | HN99_B_fixed_2.4 | 0.7056 | [0.6463, 0.7652] | 256 | 2.025 | SUPPORTED | 0/0 |
| 39 | HO995_B_fixed_2.4 | 0.6649 | [0.6056, 0.7255] | 256 | 1.944 | SUPPORTED | 0/0 |
| 40 | HN995_B_fixed_2.4 | 0.6731 | [0.6160, 0.7299] | 256 | 1.960 | SUPPORTED | 0/0 |
| 41 | NI_B_fixed_2.4 | 0.0000 | [-0.0000, 0.0001] | 256 |  | PASS | -/- |
| 42 | V1_B_fixed_2.4 | 1.5272 | [1.5183, 1.5363] | 256 |  | PASS | -/- |

### V1 (validity test as defined in SPEC; columns as written by A analysis.json: a, n_eval, D with CI, mean g of gate and of timing-matched null; B identical within 4.4e-16)
| cell | a | n_eval | D [CI] | mean g gate | mean g null | verdict |
|---|---|---|---|---|---|---|
| B_2.2 | 0 | 256 | 1.791 [1.767, 1.817] | 2.565 | 0.774 | PASS |
| B_2.4 | 0 | 256 | 1.808 [1.792, 1.824] | 2.603 | 0.795 | PASS |
| B_2.6 | 0 | 256 | 1.856 [1.839, 1.873] | 2.643 | 0.788 | PASS |
| B_fixed_1.8 | 0 | 256 | 1.047 [1.035, 1.059] | 1.604 | 0.557 | PASS |
| B_fixed_2.0 | 0 | 256 | 1.262 [1.250, 1.274] | 1.927 | 0.665 | PASS |
| B_fixed_2.2 | 0 | 256 | 1.423 [1.413, 1.435] | 2.159 | 0.736 | PASS |
| B_fixed_2.4 | 0 | 256 | 1.527 [1.518, 1.536] | 2.298 | 0.771 | PASS |
| B_2.0 | 0 | 256 | 1.800 [1.772, 1.831] | 2.523 | 0.723 | PASS |
| B_fixed_2.6 | 0 | 256 | 1.601 [1.591, 1.610] | 2.362 | 0.761 | PASS |

### Descriptive per cell (censored seeds at 0.99 / 0.995; median restricted time to 0.9, 0.99, 0.995; orphan-signature count)
| cell | censored 0.99 / 0.995 | median t 0.9 | median t 0.99 | median t 0.995 | orphan sig. |
|---|---|---|---|---|---|
| control | 256 / 256 | 6252.0 | 300000.0 | 300000.0 | 0 |
| open | 0 / 0 | 31602.5 | 37884.5 | 38781.5 | 1 |
| B_2.0 | 15 / 20 | 15543.5 | 20367.5 | 21567.5 | 5 |
| B_2.2 | 2 / 8 | 14498.0 | 18844.0 | 20087.5 | 6 |
| B_2.4 | 0 / 0 | 14200.0 | 18245.5 | 19481.0 | 0 |
| B_2.6 | 0 / 0 | 15598.5 | 19878.0 | 21100.0 | 0 |
| B_fixed_1.8 | 0 / 0 | 15441.0 | 19759.5 | 20949.5 | 0 |
| B_fixed_2.0 | 0 / 0 | 14771.5 | 18638.5 | 19813.0 | 0 |
| B_fixed_2.2 | 0 / 0 | 14168.5 | 18503.0 | 19728.5 | 0 |
| B_fixed_2.4 | 0 / 0 | 14068.5 | 18189.0 | 19262.0 | 0 |
| B_fixed_2.6 | 0 / 0 | 16011.5 | 20188.5 | 21227.0 | 0 |

Medians to 0.99: open 37,884.5; B2.4 18,245.5; B_fixed 2.2 18,503 (all three match the brief). Open: 0 censored at 0.99 and 0.995. Control: 256/256 censored at both (median 300,000 by construction). Descriptive argmin of mean ln tau*: B at 2.4 and B_fixed at 2.2, at both 0.99 and 0.995 (no selection enters any rule).

## 4. Negatives, at equal prominence [VERIFIED]

1. **Weakest cell: B(2.2) at 0.995.** HO995 lower bound 0.5018 (D 0.5907, exp 1.805), the smallest of 28 H tests; its margin over theta is 0.096. The gate is censored at 0.995 on 8/256 seeds (2/256 at 0.99). A censored gate gets the 300,000 cap, which is more favourable to the gate than the true (unobserved, larger) time (PREREG P4), so the 0.5018 is biased upward by an amount I cannot compute from these data. X-SENS (drop censored seeds) exists only at 0.99: B2.2 D 0.6912 [0.6250, 0.7588], n = 254, SUPPORTED. There is no 0.995 sensitivity test. Counts of 2 and 8 stay below the 25-seed guard.
2. **Orphan signatures [VERIFIED]:** B(2.0) 5, B(2.2) 6, open 1, every other cell 0 (including all B_fixed cells and N cells). SPEC definition: a full-length run with 0.985 <= R_last10 < 0.995 (consistent with a node stranded by the gate; v4 seed 4026 was the model case). B(2.2), a band cell of Claim_B5, therefore does strand nodes on 6 of 256 seeds.
3. **Exploratory B(2.0) fails [VERIFIED]:** HO99 D 0.4663 CI [0.3636, 0.5630] INCONCLUSIVE (lower bound below theta), HN99 SUPPORTED (0.5360), HO995 D 0.3979 [0.2863, 0.5015] INCONCLUSIVE, HN995 INCONCLUSIVE (0.4648), NI PASS (-0.0015), V1 PASS. Gate censored 15 (0.99) / 20 (0.995). Failed tests 101, 103, 104. **Proposed band for B {2.0, 2.2, 2.4, 2.6} = PARTIAL** (passing 2.2, 2.4, 2.6; reasons for B_2.0: NO SPEED GAIN OVER OPEN, ORPHAN/THRESHOLD SENSITIVE, INCONCLUSIVE). So the Claim_B5 band stops at 2.2; whether B(2.0) is much slower is not settled. Bf2.6 passes all four H tests (lower bounds 0.4895 to 0.5170), so the proposed B_fixed band {2.0..2.6} is ADOPTED; Bf2.6 is exploratory.
4. **NI at B(2.2) is negative [VERIFIED]:** D -0.000414, CI [-0.000838, -0.000082], PASS (margin -0.01). Per-seed worst -0.0388; 2 of 256 seeds are below -0.01. All other NI D are about 0.0000 or small; B2.0 -0.0015. The gate costs a small, nonzero amount of final consensus at 2.2.
5. **Control is faster to 0.9 [VERIFIED]:** X-0.9 (gate vs control, positive = gate faster): all 9 gate cells have D between -0.8345 and -0.9977 (exp about 0.37 to 0.43), CI upper bounds below 0 (FALSIFIED as a speed claim). Control medians to 0.9: 6,252 vs open 31,602.5 vs gates 14,068.5 to 16,011.5. Control's tau* at 0.9 is smaller than the gate's on 0.988 to 0.996 of seeds in every gate cell (0.0 at 0.99 and 0.995, because control never gets there). The gate is faster than open, not faster than no-gate control, to a moderate consensus level.
6. **Gate-vs-control comparisons at 0.99 and 0.995 are lower bounds only [VERIFIED]:** control never reaches 0.99 (256/256 censored), so D = 2.4 to 2.8 (see tables) is set mostly by the 300,000 cap; the SUPPORTED verdicts are mechanical and are not an adoption criterion. The honest statement is "control does not reach 0.99 on any seed within 300,000 steps; the speed-ratio is at least that of the table".
7. **Throttling nulls are not faster than open [VERIFIED]:** XTHROT (null vs open, positive = null faster) D from -0.0698 to +0.0065; no D is positive beyond 0.0065, CIs include 0 except k=161 (N_B 2.0: -0.0698 [-0.1347, -0.0045], slightly slower than open). All FALSIFIED as a speed-up by 1.5x, which is what the claims need (the gate's speed-up is not due to timing alone). The designer's P5 warning (sign unstable across seed sets) stands: v4 CONF showed the null slower than open; design seeds showed it faster.
8. **Level cost (X-LEVEL, descriptive):** gate minus control final level +0.048 to +0.050 (CIs width <= 0.0015), no verdict. Control's mean R_last10 is 0.9502 (open 0.99995, B2.2 0.99954), so control plateaus near 0.95 (I recomputed these from results.csv; SPEC defines X-LEVEL as gate minus control).
9. **Scope [SPECULATION, from PREREG R1/R2]:** one simulator, N = 200, one topology family, no faulty nodes; the designer had seen v4 CONF and the design seeds. ADOPTED here means the pre-registered rule held on fresh seeds in this model.

### Exploratory (labelled exploratory; D, CI, verdict, matched by k)
X-PROP k=101..112 (B 2.0 and B_fixed 2.6):
| k | test | D | CI | n | exp(D) | verdict | cens g/c |
|---|---|---|---|---|---|---|---|
| 101 | HO99_B_2.0 | 0.4663 | [0.3636, 0.5630] | 256 | 1.594 | INCONCLUSIVE | 15/0 |
| 102 | HN99_B_2.0 | 0.5360 | [0.4340, 0.6327] | 256 | 1.709 | SUPPORTED | 15/0 |
| 103 | HO995_B_2.0 | 0.3979 | [0.2863, 0.5015] | 256 | 1.489 | INCONCLUSIVE | 20/0 |
| 104 | HN995_B_2.0 | 0.4648 | [0.3537, 0.5729] | 256 | 1.592 | INCONCLUSIVE | 20/0 |
| 105 | NI_B_2.0 | -0.0015 | [-0.0023, -0.0008] | 256 |  | PASS | -/- |
| 106 | V1_B_2.0 | 1.8000 | [1.7723, 1.8306] | 256 |  | PASS | -/- |
| 107 | HO99_B_fixed_2.6 | 0.5832 | [0.5170, 0.6504] | 256 | 1.792 | SUPPORTED | 0/0 |
| 108 | HN99_B_fixed_2.6 | 0.5766 | [0.5124, 0.6399] | 256 | 1.780 | SUPPORTED | 0/0 |
| 109 | HO995_B_fixed_2.6 | 0.5588 | [0.4939, 0.6248] | 256 | 1.749 | SUPPORTED | 0/0 |
| 110 | HN995_B_fixed_2.6 | 0.5520 | [0.4895, 0.6144] | 256 | 1.737 | SUPPORTED | 0/0 |
| 111 | NI_B_fixed_2.6 | 0.0000 | [0.0000, 0.0001] | 256 |  | PASS | -/- |
| 112 | V1_B_fixed_2.6 | 1.6006 | [1.5909, 1.6103] | 256 |  | PASS | -/- |

X-CTRL 0.99 (k=121..129; gate cells in SPEC order B 2.0, 2.2, 2.4, 2.6, Bf 1.8, 2.0, 2.2, 2.4, 2.6; control censored on all 256 seeds, so lower bounds only):
| k | test | D | CI | n | verdict |
|---|---|---|---|---|---|
| 121 | XC99_B_2.0 | 2.5200 | [2.4316, 2.6033] | 256 | SUPPORTED |
| 122 | XC99_B_2.2 | 2.7288 | [2.6774, 2.7790] | 256 | SUPPORTED |
| 123 | XC99_B_2.4 | 2.7535 | [2.7067, 2.7977] | 256 | SUPPORTED |
| 124 | XC99_B_2.6 | 2.6667 | [2.6155, 2.7174] | 256 | SUPPORTED |
| 125 | XC99_B_fixed_1.8 | 2.6966 | [2.6640, 2.7290] | 256 | SUPPORTED |
| 126 | XC99_B_fixed_2.0 | 2.7676 | [2.7330, 2.8031] | 256 | SUPPORTED |
| 127 | XC99_B_fixed_2.2 | 2.7811 | [2.7417, 2.8186] | 256 | SUPPORTED |
| 128 | XC99_B_fixed_2.4 | 2.7501 | [2.7074, 2.7921] | 256 | SUPPORTED |
| 129 | XC99_B_fixed_2.6 | 2.6370 | [2.5879, 2.6833] | 256 | SUPPORTED |

X-CTRL 0.995 (k=131..139):
| k | test | D | CI | n | verdict |
|---|---|---|---|---|---|
| 131 | XC995_B_2.0 | 2.4214 | [2.3222, 2.5127] | 256 | SUPPORTED |
| 132 | XC995_B_2.2 | 2.6142 | [2.5419, 2.6813] | 256 | SUPPORTED |
| 133 | XC995_B_2.4 | 2.6907 | [2.6459, 2.7336] | 256 | SUPPORTED |
| 134 | XC995_B_2.6 | 2.6088 | [2.5613, 2.6553] | 256 | SUPPORTED |
| 135 | XC995_B_fixed_1.8 | 2.6397 | [2.6082, 2.6708] | 256 | SUPPORTED |
| 136 | XC995_B_fixed_2.0 | 2.7060 | [2.6725, 2.7388] | 256 | SUPPORTED |
| 137 | XC995_B_fixed_2.2 | 2.7188 | [2.6831, 2.7546] | 256 | SUPPORTED |
| 138 | XC995_B_fixed_2.4 | 2.6884 | [2.6477, 2.7272] | 256 | SUPPORTED |
| 139 | XC995_B_fixed_2.6 | 2.5822 | [2.5359, 2.6277] | 256 | SUPPORTED |

X-0.9 control vs gate (k=141..149):
| k | test | D | CI | n | verdict |
|---|---|---|---|---|---|
| 141 | XC09_B_2.0 | -0.9346 | [-0.9855, -0.8853] | 256 | FALSIFIED |
| 142 | XC09_B_2.2 | -0.8550 | [-0.9072, -0.8020] | 256 | FALSIFIED |
| 143 | XC09_B_2.4 | -0.8668 | [-0.9212, -0.8106] | 256 | FALSIFIED |
| 144 | XC09_B_2.6 | -0.9685 | [-1.0326, -0.9055] | 256 | FALSIFIED |
| 145 | XC09_B_fixed_1.8 | -0.9223 | [-0.9668, -0.8777] | 256 | FALSIFIED |
| 146 | XC09_B_fixed_2.0 | -0.8496 | [-0.8965, -0.8027] | 256 | FALSIFIED |
| 147 | XC09_B_fixed_2.2 | -0.8345 | [-0.8840, -0.7855] | 256 | FALSIFIED |
| 148 | XC09_B_fixed_2.4 | -0.8715 | [-0.9249, -0.8183] | 256 | FALSIFIED |
| 149 | XC09_B_fixed_2.6 | -0.9977 | [-1.0564, -0.9387] | 256 | FALSIFIED |

X-OPEN 0.9, open vs gate (k=151..159):
| k | test | D | CI | n | verdict |
|---|---|---|---|---|---|
| 151 | XO09_B_2.0 | 0.7099 | [0.6391, 0.7815] | 256 | SUPPORTED |
| 152 | XO09_B_2.2 | 0.7895 | [0.7162, 0.8651] | 256 | SUPPORTED |
| 153 | XO09_B_2.4 | 0.7777 | [0.7060, 0.8491] | 256 | SUPPORTED |
| 154 | XO09_B_2.6 | 0.6760 | [0.6058, 0.7483] | 256 | SUPPORTED |
| 155 | XO09_B_fixed_1.8 | 0.7222 | [0.6510, 0.7955] | 256 | SUPPORTED |
| 156 | XO09_B_fixed_2.0 | 0.7949 | [0.7245, 0.8679] | 256 | SUPPORTED |
| 157 | XO09_B_fixed_2.2 | 0.8100 | [0.7402, 0.8818] | 256 | SUPPORTED |
| 158 | XO09_B_fixed_2.4 | 0.7730 | [0.7036, 0.8435] | 256 | SUPPORTED |
| 159 | XO09_B_fixed_2.6 | 0.6468 | [0.5739, 0.7207] | 256 | SUPPORTED |

X-THROT, null vs open at 0.99 (k=161..169):
| k | test | D | CI | n | verdict |
|---|---|---|---|---|---|
| 161 | XTHROT_N_B_2.0 | -0.0698 | [-0.1347, -0.0045] | 256 | FALSIFIED |
| 162 | XTHROT_N_B_2.2 | -0.0102 | [-0.0749, 0.0522] | 256 | FALSIFIED |
| 163 | XTHROT_N_B_2.4 | -0.0139 | [-0.0741, 0.0448] | 256 | FALSIFIED |
| 164 | XTHROT_N_B_2.6 | -0.0023 | [-0.0607, 0.0545] | 256 | FALSIFIED |
| 165 | XTHROT_N_Bf_1.8 | -0.0621 | [-0.1297, 0.0066] | 256 | FALSIFIED |
| 166 | XTHROT_N_Bf_2.0 | -0.0642 | [-0.1331, 0.0035] | 256 | FALSIFIED |
| 167 | XTHROT_N_Bf_2.2 | -0.0198 | [-0.0869, 0.0463] | 256 | FALSIFIED |
| 168 | XTHROT_N_Bf_2.4 | -0.0094 | [-0.0694, 0.0507] | 256 | FALSIFIED |
| 169 | XTHROT_N_Bf_2.6 | 0.0065 | [-0.0510, 0.0649] | 256 | FALSIFIED |

X-LEVEL (k=171..179, no verdict):
| k | test | D | CI | n | verdict |
|---|---|---|---|---|---|
| 171 | XLEVEL_B_2.0 | 0.0482 | [0.0474, 0.0489] | 256 | None |
| 172 | XLEVEL_B_2.2 | 0.0493 | [0.0488, 0.0497] | 256 | None |
| 173 | XLEVEL_B_2.4 | 0.0498 | [0.0496, 0.0499] | 256 | None |
| 174 | XLEVEL_B_2.6 | 0.0498 | [0.0496, 0.0499] | 256 | None |
| 175 | XLEVEL_B_fixed_1.8 | 0.0498 | [0.0496, 0.0499] | 256 | None |
| 176 | XLEVEL_B_fixed_2.0 | 0.0498 | [0.0496, 0.0499] | 256 | None |
| 177 | XLEVEL_B_fixed_2.2 | 0.0498 | [0.0496, 0.0499] | 256 | None |
| 178 | XLEVEL_B_fixed_2.4 | 0.0498 | [0.0496, 0.0499] | 256 | None |
| 179 | XLEVEL_B_fixed_2.6 | 0.0498 | [0.0496, 0.0499] | 256 | None |

X-SENS, 0.99 excluding censored seeds (k=181..189):
| k | test | D | CI | n | verdict |
|---|---|---|---|---|---|
| 181 | XSENS_B_2.0 | 0.6181 | [0.5499, 0.6858] | 241 | SUPPORTED |
| 182 | XSENS_B_2.2 | 0.6912 | [0.6250, 0.7588] | 254 | SUPPORTED |
| 183 | XSENS_B_2.4 | 0.6997 | [0.6363, 0.7648] | 256 | SUPPORTED |
| 184 | XSENS_B_2.6 | 0.6130 | [0.5505, 0.6782] | 256 | SUPPORTED |
| 185 | XSENS_B_fixed_1.8 | 0.6428 | [0.5793, 0.7097] | 256 | SUPPORTED |
| 186 | XSENS_B_fixed_2.0 | 0.7138 | [0.6506, 0.7797] | 256 | SUPPORTED |
| 187 | XSENS_B_fixed_2.2 | 0.7273 | [0.6662, 0.7918] | 256 | SUPPORTED |
| 188 | XSENS_B_fixed_2.4 | 0.6963 | [0.6355, 0.7599] | 256 | SUPPORTED |
| 189 | XSENS_B_fixed_2.6 | 0.5832 | [0.5188, 0.6487] | 256 | SUPPORTED |

## 5. Designer predictions (PREREG s10, written before CONF; all SPECULATION) scored

"as forecast" = the favoured side (probability >= 50%) happened; "against the favoured side" = it did not. Brier score = mean of (p - outcome)^2 over the 23 scored events: **0.094** (0.25 = coin flip; lower is better). The events are correlated (the seven per-delta passes and the two claims share data), so treat the score as descriptive.

| event | stated p | happened | result |
|---|---|---|---|
| Stage 0 passes at first full attempt in both implementations | 85% | yes | as forecast |
| B 2.2 passes all six | 90% | yes | as forecast |
| B 2.4 passes | 93% | yes | as forecast |
| B 2.6 passes | 70% | yes | as forecast |
| B_fixed 1.8 passes | 70% | yes | as forecast |
| B_fixed 2.0 passes | 92% | yes | as forecast |
| B_fixed 2.2 passes | 93% | yes | as forecast |
| B_fixed 2.4 passes | 90% | yes | as forecast |
| Claim_B5 ADOPTED | 58% | yes | as forecast |
| Claim_Bf5 ADOPTED | 55% | yes | as forecast |
| Both claims ADOPTED | 42% | yes | against the favoured side |
| At least one ADOPTED | 70% | yes | as forecast |
| Open censored at 0.99 on >= 1 CONF seed | 80% | no | against the favoured side |
| Open censored on > 25 seeds (G-CENS) | 1% | no | as forecast |
| B(2.2) orphan signature on >= 1 CONF seed | 85% | yes | as forecast |
| Any B_fixed band cell with an orphan signature | 10% | no | as forecast |
| NI PASS at every band delta, both claims | 95% | yes | as forecast |
| V1 PASS at every band delta | 96% | yes | as forecast |
| X-PROP: B(2.0) HO99 SUPPORTED | 3% | no | as forecast |
| X-PROP: B_fixed(2.6) passes all six | 35% | yes | against the favoured side |
| Proposed-band outcome for B is not ADOPTED | 97% | yes | as forecast |
| X-0.9: control faster than every gate cell at 0.9 | 97% | yes | as forecast |
| S5 STRONG | 90% | yes | as forecast |

Requested items: Claim_B5 ADOPTED (58%) happened; Claim_Bf5 ADOPTED (55%) happened; both ADOPTED (42%) happened, (a 42% event); **open censored at >= 1 seed at 0.99 (80%) did NOT happen: open censored on 0 of 256 seeds at both 0.99 and 0.995. This is the one confident forecast that missed.** (The designer's basis was v4 seed 4175, censored in v4, and 1/64 on design seeds; on fresh seeds 5000..5255 that did not recur. One miss in 23 proves little about calibration, but it is the largest single squared error, 0.64.) Not scored because they did not apply: the failing test if a band delta fails (no band delta failed).

## 6. Limits
- This reconcile checks that two implementations of one SPEC agree; they share the SPEC and the v4 helper code (PREREG R7). Agreement does not show the SPEC is right.
- I am not blind: I read both outputs after both finished; the A/B implementers were blind to each other.
- I diffed analysis.json and results.csv in full; I compared the REPORT.md prose only by spot checks (medians). The two ambiguities files were read in full.
- A's code.sha256 lists work/test_synth.py and B's lists fixture_test/*.py; those test folders (A/work, B/fixture_test; synthetic/fake data, not results) are not published. The code hashes for the published scripts verify.

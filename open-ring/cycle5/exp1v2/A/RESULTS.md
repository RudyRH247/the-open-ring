# Exp 1 v2 — RESULTS / REPORT (blind implementer A)

Written 2026-12-13 ~20:45 CST. Frozen docs verified before any work: PREREG.md c6929349… OK, SPEC.md a3f9df53… OK.
Code: exp1v2_A.py 7df54c1f…, analyze.py 76445d9d… (code.sha256 / CODE.sha256; written before the first non-sanity run, unchanged afterwards). Python 3.13.5, numpy 2.5.5.
Runs: SANITY 168, SEL 640 (incl. 24 shared control rows), CONF 1280, LONG 128 = 2216 rows in results.csv. Single implementation; S5 (A vs B agreement) is the reconciler's job, so nothing here is blind-duplicated yet. All results below are [VERIFIED for implementation A only].

## 1. Sanity gate — PASSED (byte-identical)

| condition | A mean final_R (seeds 0..23) | reference | |diff| | pass |
|---|---|---|---|---|
| control | 0.95269543 | 0.95270 | <0.00001 | yes |
| noise_gate 0.05 | 0.50127201 | 0.50127 | <0.00001 | yes |
| noise_gate 0.1 | 0.65627406 | 0.65627 | <0.00001 | yes |
| noise_gate 0.2 | 0.74984232 | 0.74984 | <0.00001 | yes |
| noise_gate 0.4 | 0.72547411 | 0.72547 | <0.00001 | yes |
| noise_gate 0.8 | 0.78855293 | 0.78855 | <0.00001 | yes |
| noise_gate 1.6 | 0.82055040 | 0.82055 | <0.00001 | yes |

- S0 (edges + phi0, seeds 0..23): PASS, exact.
- S1: PASS. S2: PASS. Margins (gate − control): δ=0.8 **−0.16414** (ref −0.1641), δ=1.6 **−0.13215** (ref −0.1321).
- Max per-run |final_R_A − final_R_orig| over all 168 runs: **0.0** (byte-identical). Per-run file: results_sanity_compare.csv.
- S4 (determinism, control seed 100 run twice): PASS (identical R_last10).
- **S3 — MISMATCH with the PREREG expectation.** PREREG expected the phase-blind noise gate to show mean_absdiff_pass ≈ mean_absdiff_fail. It does not:

| δ | absdiff pass | absdiff fail | fail − pass |
|---|---|---|---|
| 0.05 | 0.7122 | 1.0318 | 0.3196 |
| 0.1 | 0.6533 | 1.0004 | 0.3471 |
| 0.2 | 0.5973 | 0.9887 | 0.3914 |
| 0.4 | 0.5838 | 1.0054 | 0.4216 |
| 0.8 | 0.5389 | 1.0619 | 0.5230 |
| 1.6 | 0.5350 | 1.1535 | 0.6185 |

  The gate's decision still provably ignores phases (the code reads only z and sigma). [SPECULATION, explanation not tested] The gap is a time confound: sigma starts at 0.6, so failures happen mostly early, when phases are spread; sigma shrinks over time, so passes happen mostly late, after phases have converged. **Consequence for the design: V1's 0.05 rad threshold can't tell an agreement-dependent gate from a phase-blind one,** since the phase-blind gate already clears it by 0.32–0.62 rad. V1 still passes for B by a much wider margin (below), so it doesn't change the verdict here, but the V1 criterion as written is weak.

## 2. Selection (SEL seeds 0..31, mean R_last10)

| δ | B | B_fixed | C |
|---|---|---|---|
| 0.05 | 0.0580 | 0.0643 | 0.0556 |
| 0.1 | 0.0599 | 0.0745 | 0.0556 |
| 0.2 | 0.0634 | 0.0913 | 0.0557 |
| 0.4 | 0.0742 | 0.1369 | 0.0563 |
| 0.8 | 0.1450 | 0.3503 | 0.0746 |
| 1.6 | **0.8760** | **0.9820** | **0.6246** |

**δ*_B = 1.6, δ*_B_fixed = 1.6, δ*_C = 1.6.** Flag: every δ* sits at the **upper edge of the grid**, and R climbs steeply with δ, so the true optimum may lie above 1.6, which wasn't tested. Each δ chosen on SEL was also the best δ on CONF (S-7).

## 3. Confirmation (CONF seeds 100..163, n=64, mean R_last10, 95% seed-bootstrap CI)

| condition | mean R_last10 | 95% CI | seeds ≥0.9 | reached 0.9 | median t_0.9 | pass rate |
|---|---|---|---|---|---|---|
| control | 0.9507 | [0.9500, 0.9514] | 64/64 | 64 | 6540.5 | – |
| open | 0.7598 | [0.6917, 0.8246] | 30/64 | 33 | 19062 | 1.0 |
| B (δ=1.6) | 0.8735 | [0.8276, 0.9150] | 42/64 | 44 | 19157 | 0.862 |
| B_fixed (δ=1.6) | 0.9816 | [0.9639, 0.9937] | 60/64 | 63 | 17053 | 0.893 |
| C (δ=1.6) | 0.5966 | [0.5286, 0.6625] | 12/64 | 13 | 25750 | 0.722 |

## 4. Primary hypotheses (PREREG s4)

- **H1: FALSIFIED.** D1 = mean(R_B(1.6) − R_control) = **−0.0772**, 95% CI **[−0.1236, −0.0366]**. The CI's upper bound is below +0.02, and in fact below 0. The corrected gate is significantly *worse* than plain noisy exchange at T=30000. The control mean is 0.9507 and B's is 0.8735.
- **H2: SUPPORTED.** D2 = mean(R_B(1.6) − R_open) = **+0.1137**, 95% CI **[+0.0461, +0.1836]**. D2 ≥ 0.02 and the CI's lower bound is above 0. With the same true-mean update rule, gating on agreement beats always accepting. B's mean is 0.8735 and open's is 0.7598.

## 5. Validity check V1 — PASS (with the caveat in S3)

For B at δ*=1.6 on CONF, averaged over 64 seeds: mean |true phase difference| was **0.2492** on passed attempts and **2.4417** on failed ones, a difference of **2.1925 rad** against the 0.05 threshold. B's acceptance is strongly agreement-dependent. Caveat: the phase-blind original gate also "passes" V1, by 0.32–0.62 rad, so the threshold isn't discriminating. B's gap is about 3.5× the largest phase-blind gap.

## 6. Adoption verdict (PREREG s5), implementation A alone

**PARTIAL, NOT ADOPTED.** H2 is SUPPORTED and H1 is FALSIFIED. Gating on agreement helps relative to the same update rule, but it doesn't beat noisy exchange. H1 FALSIFIED is the clean negative: the claim "a verification gate on real agreement improves consensus over exchange" is not supported by this implementation at T=30000. Final adoption status still depends on S5 reconciliation with implementer B.

## 7. Exploratory analyses (EXPLORATORY: no adoption weight, no multiplicity correction)

| test | definition | D | 95% CI | verdict (H1 rule, 0.02) |
|---|---|---|---|---|
| H3 (S-1) | C(1.6) − open | −0.1632 | [−0.2473, −0.0779] | FALSIFIED |
| D4 (S-2) | C(1.6) − control | −0.3541 | [−0.4218, −0.2876] | FALSIFIED |
| D5 (S-3) | B_fixed(1.6) − control | **+0.0309** | [+0.0131, +0.0432] | SUPPORTED |
| D6 (S-3) | B_fixed(1.6) − open | +0.2219 | [+0.1595, +0.2888] | SUPPORTED |
| D7 (S-4) | open − control | −0.1909 | [−0.2578, −0.1264] | FALSIFIED (open worse; matches the pre-stated expectation "negative") |
| D8 (S-6, T=150k, n=32) | B − control | +0.0311 | [+0.0218, +0.0396] | SUPPORTED |
| D9 (S-6, T=150k, n=32) | B − open | −0.0072 | [−0.0233, +0.0174] | FALSIFIED (no practical difference) |
| D10 (S-6, T=150k, n=32) | C − open | −0.1586 | [−0.2645, −0.0634] | FALSIFIED |

Long-horizon means (LONG seeds 100..131, last 15,000 of 150,000 steps; it was feasible, taking well under a minute): control 0.9502, open 0.9885, B(1.6) 0.9813, C(1.6) 0.8299.

Notable exploratory findings, at equal prominence:
- **The sign of the B-vs-control result flips with horizon.** At T=30k B loses to control (−0.077). At T=150k it beats control (+0.031). The H2 advantage over open at T=30k (+0.114) disappears at T=150k (−0.007, CI [−0.023, +0.017]). [SPECULATION] So most of what H1 and H2 measure at T=30k is convergence speed of the true-mean rule, not stuck states. Open and B both end above control once given time, because control's noisy update keeps a floor around R ≈ 0.95.
- **The fixed-noise gate B_fixed beats control at T=30k** (+0.031, CI excludes 0) where adaptive B loses. [SPECULATION] The adaptive sigma shrinks toward 0.02 and makes B stricter over time, which here hurts.
- **The oracle proximity gate C (Q-07) is worst of all**, below open and control at every δ, at both horizons. Refusing exchange between far-apart pairs on the true phases slows consensus. Q-07's proximity-dependent gate is a negative under this model.
- S-8: on CONF, B(1.6) is below control by more than 0.1 on 19/64 seeds, and open on 29/64. Control's R_last10 is never below 0.9, while B's is on 22/64 seeds and open's on 34/64. The bimodality expected in PREREG s9 is present.
- The full 18-cell curve, with CIs, paired differences to control and open, pass rates, components and time_to_0.9, is in analysis.json → curve. At δ ≤ 0.8 all gated variants mostly stay incoherent (R_last10 0.06–0.38).

## 8. Deviations

None from the analysis plan. Notes: (a) output files were written under both the PREREG names (ambiguities.md, code.sha256, REPORT.md) and the launcher's names (AMBIGUITIES.md, CODE.sha256, RESULTS.md), with identical content. (b) S2 margin sign: PREREG's wording "control minus gate in [−0.1691, −0.1591]" is sign-inconsistent; I evaluated gate − control (ambiguities.md item 19). It passes under either reading of the magnitude. (c) LONG runs use fresh T=150000 draw arrays, so they aren't continuations of the CONF T=30000 runs (ambiguities item 16). (d) Bootstrap order after H1 and H2 is my own fixed choice (ambiguities item 11); the exploratory CIs can differ slightly from B's for that reason alone.

## Verdicts
- H1: **FALSIFIED** (D1 −0.0772, CI [−0.1236, −0.0366])
- H2: **SUPPORTED** (D2 +0.1137, CI [+0.0461, +0.1836])
- Adoption bar: **PARTIAL, not adopted** (implementation A; pending S5)

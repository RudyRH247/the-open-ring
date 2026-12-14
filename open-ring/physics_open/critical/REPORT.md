# REPORT - upper BKT point of the 2D five-state clock model

> **Preregistration timestamp note.** PREREGISTRATION.md (commit 1cac00e, 2026-11-28 11:38:54 CST) and the TN addendum PREREGISTRATION_TN.md (commit ede5255, 2026-11-28 12:12:50 CST) were committed in this folder's own **local** git repository on 2026-11-28, before production. They were **not pushed to GitHub until 2026-12-14**, so the public timestamp is post-hoc and does not by itself prove the preregistration predates the results.

**Status (updated 2026-12-14): reconciled; label lead.** E1 beta_c1(q=5) = 1.0582 +/- 0.0008, but the validation controls C0.4 (XY: 1.1150 vs 1.11996) and C0.3a (Ising crossings off by 0.0046-0.0065) and TN V4 FAIL, so per the prereg no beta_c1 physics claim is supported; H1 and H2 are inconclusive. Full reconciliation, deviations and limits: **RECONCILE.md**. The A and B recomputations were written by one worker who had read the original code, so this is not a true blind duplicate; B's first run (v1) gave a false verdict and was corrected after the mismatch was seen.

## Question and why this one
Published values of the upper transition beta_c1 of the q=5 clock model form two groups that
disagree beyond quoted errors: ~1.0503-1.0519 (Borisenko et al. 2011 MC; Chen-Xie-Yu 2018,
Li et al. 2020, Li-Pai-Gu 2022 tensor networks) vs ~1.0556-1.059 (Chen-Hou-Fang-Deng 2022 worm
MC at L <= 1024; Hong-Kim 2020; Kumano et al. 2013). Other candidates were rejected: the 3D O(2)
nu/Lipa and 3D O(3) questions need precision (~1e-4 in nu) far beyond 2 shared cores; the 2D
5-state Potts transition is exactly known to be first order; J-Q deconfined criticality needs
large-scale QMC. Here a modest independent contribution is realistic: a *different observable*
(Z5 finite-twist helicity modulus, measured exactly as a winding number) analysed with a
different preregistered ansatz, plus a reproduction of the Chen et al. susceptibility ansatz on the
same data, with an XY control that measures how biased the helicity estimator is at our sizes.
This is a reproduction/cross-check, not a new best value.

## Validation (C0)
| check | result | pass? |
|---|---|---|
| C0.1 worm R_1, R_2, chi vs exact enumeration (q=5 3x3, q=2 4x4, q=3 3x3) | within 4 sigma (pytest) | PASS |
| C0.2 worm chi vs Wolff chi, q=5, L=16, beta=1.05 | within 4 sigma (pytest) | PASS |
| C0.3 Ising crossings of Z_ap/Z_p (L,2L) | L=16: 0.44077, L=24: 0.44104 vs exact 0.440687 (|dev| < 0.002) | interim PASS (L >= 32 pending) |
| C0.3 Ising chi/L^{7/4} at beta_c flat within 3%, L=32..128 | pending (L=64,128 running) | pending |
| C0.4 XY control E1 within 0.0015 of 1.11996 | interim (L<=64, Lmin=16): 1.128(9) | pending; interim shows a +0.008 bias at 1 sigma |

## Interim numbers (L <= 64; NOT the preregistered Lmax = 256 analysis)
| estimator | data | beta_c1 |
|---|---|---|
| E1 Weber-Minnhagen on Upsilon_5, Lmin=32 | q=5, L=32..64 | 1.0595(31) stat, chi2/dof = 1.05/2 |
| E1, Lmin=16 / 24 | q=5 | 1.0588(8) / 1.0599(10) |
| E1, Lmin=16 (control) | XY (q=64) | 1.128(9) vs exact-ish 1.11996(6) |
| E2 Chen ansatz, Lmin=24 | q=5, L=24..64 | 1.051(6) (underdetermined, chi2/dof = 23.9/30) |

Interim reading, with no claim attached: on L <= 64 the finite-twist helicity estimator reproduces
Kumano et al.'s value (1.059) with the same kind of observable, while the same estimator applied
to the XY control overshoots the known beta_BKT by ~0.008 (1 sigma). If that bias carried over to
q=5 it would move E1 toward group A. This is exactly the question the L = 96..256 data are meant to
answer; at the moment it is a hypothesis, not a result.

Helicity data (interim): Upsilon_5 at beta=1.040 falls from 0.726(7) (L=8) to 0.617(7) (L=64);
at beta=1.070 it goes from 0.813(10) (L=8) to 0.735(8) (L=64), i.e. it still decreases with L there at these sizes (see results/summary_q5hi.csv).

## Statistical reach (honest expectation)
The twist estimator R = <cos(2 pi W/5)> has per-point error ~0.0035 per 2e5 sweeps, nearly
independent of L (integrated autocorrelation ~3 sweeps, intrinsic variance ~0.4). With the planned
statistics sigma_tot(E1) will most likely exceed the preregistered 0.0015 needed for a decisive
H2 verdict; the expected outcome for H2 is "inconclusive" unless the XY-calibrated bias turns out to
be large and clean. E2 (susceptibility) is ~10x more precise per point.

## Deviations from the preregistration so far
1. The preregistration text says "~12:10 CST"; the actual commit time (git log) is ~11:38 CST. The
   commit time is authoritative; no production data existed at commit.
2. Queue reordered and Ising sweeps for L >= 48 cut to 2e4 (FAILED_EXPERIMENTS.md item 5).
3. Workers restarted twice from checkpoints (items 4, 5); new RNG seeds on each resume.

## Figures (interim)
* figures/q5hi_upsilon_E1.png - Upsilon_5(beta) for all L with 2/(pi beta), and E1 chi^2(beta) vs literature bands.
* figures/xy_upsilon_E1.png - same for the XY control.
* figures/ising_control.png - Z_ap/Z_p crossings vs exact beta_c.


---

# Addendum (12:06-12:45 CST): tensor-network push and E1 bias calibration

**Status: CHECKPOINT.** TN scans are still running (q=5 at chi=96; the XY-proxy control q=8 at chi=32).
Preregistration addendum: PREREGISTRATION_TN.md (commit ede5255, before any TN production scan).

## TN method
Single-site VUMPS (tn/vumps.py) on the row-transfer-matrix fixed point. The spin-basis site tensor
is fully leg-symmetric and exactly Z_q covariant. Primary estimator TN-eta: x_eff = -dln|m|/dln xi_chi
between consecutive chi. beta*(chi) is where x_eff = 1/8 (eta = 1/4), extrapolated in l = ln xi_chi.

## Validation
| check | result | status |
|---|---|---|
| V1 Ising ln Z per site vs Onsager (beta = 0.40, 0.43, 0.46) | max deviation 5e-15 | PASS |
| V1 Ising m vs Yang (beta = 0.46) | 0.8146381332316 vs 0.8146381332316 | PASS |
| V2 Ising TN-eta (fine grid, chi = 4..12, form P1) | 0.440691(42) vs exact 0.4406868 | PASS (only 3 chi-pairs gave crossings; see figure) |
| V3 XY proxy (q=8) | scan at chi = 32 of 16..96; no crossings yet | PENDING |
| V4 Z5: \|m\| decreases with chi at every beta (q=5, chi <= 64) | yes (e.g. beta=1.05: 0.498, 0.464, 0.445, 0.416, 0.397) | PASS so far |
| tensor symmetries, Z5 covariance, chi-convergence (pytest tests/test_tn.py) | pass | PASS |

## Interim TN result for q=5 (chi <= 64)
Crossings beta*(chi1 -> chi2), target 1/8: 16->24: 1.0631, 24->32: 1.0394, 32->48: 1.0585, 48->64: 1.0516
(ln xi_chi = 3.7 to 5.0). With the log-corrected target: 1.0473, 1.0772, 1.0587.
The 18 preregistered variants give values from 0.23 to 1.23. The usable 2-3 parameter fits give
1.044(28), 1.050(10), 1.085(34). **Not a measurement at this stage.**
Why: x_eff(beta) is almost flat (0.12-0.14) across beta = 1.04-1.07, so it meets the 1/8 line
nearly tangentially, and the chi = 24->32 pair is offset as a whole (likely a chi-dependent Z5 multiplet
or symmetry-breaking artefact; FAILED_EXPERIMENTS.md item 10). xi_chi <= 190 at chi = 64 is too small
for the BKT log corrections. Realistic expectation even with chi = 96: sigma_tot well above the
2e-3 "reproduction-level" bar. **This is not a new best value, and it is not yet a reproduction
either.** Figure: figures/tn_eta_crossing.png (left: Ising validation crossing at the exact beta_c;
right: q=5).

## E1 bias calibration with the XY control (MC data up to L = 96, results/bias_calibration.json)
For each size window [Lmin, Lmax] the identical E1 pipeline was run on XY (q=64) and q=5.
| window | E1 XY (truth 1.11996) | E1 q=5 | q=5 minus XY bias |
|---|---|---|---|
| 12-96 | 1.1286(118) | 1.0582(7) | 1.0496 |
| 16-96 | 1.1298(180) | 1.0586(5) | 1.0488 |
| 24-96 | 1.1308(115) | 1.0592(11) | 1.0484 |
| 32-96 | 1.1204(126) | 1.0586(38) | 1.0582 |
| 48-96 | 1.1146(120) | 1.0600(43) | 1.0654 |
Findings:
* The XY E1 values carry 0.012-0.018 errors, 3-4 times the 0.005 gap between groups A and B.
  The XY calibration therefore **cannot** currently show that the E1 bias explains, or rules out, the A/B gap.
  The bias-corrected q=5 values range from 1.048 to 1.065, consistent with both groups.
* The q=5 E1 values themselves are stable at 1.054-1.060 and drift *upward* as Lmin grows (1.0542 at
  Lmin=8 to 1.0600 at Lmin=48). Uncorrected, they sit with group B / Kumano, as in the main analysis.
* The calibration assumes the q=5 and XY biases are equal. This is an untested modelling assumption.
  Figure: figures/bias_calibration.png.


---

## Superseded

The status text below was the CHECKPOINT status at the top of this report before 2026-12-14. It is kept for the record and is superseded by the status above and by RECONCILE.md.

**Status: CHECKPOINT (interim, L <= 64).** Production for L = 96..256 is still running
(see HANDOFF.md). Nothing below is a final result; the preregistered verdicts are evaluated only
on the full data set.

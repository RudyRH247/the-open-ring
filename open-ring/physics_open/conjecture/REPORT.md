# REPORT — independent test of d_f = 1 + 3/[4(3+θ)] (2D Gaussian Ising spin glass, T = 0)

> **Preregistration timestamp note.** PREREGISTRATION.md (original commit 95c2876, 2026-11-28 11:47:48 CST) and its Amendment 1 (commit feb7b0f, 2026-11-28 11:55:41 CST) were committed in this folder's own **local** git repository on 2026-11-28, before production. They were **not pushed to GitHub until 2026-12-14**, so the public timestamp is post-hoc and does not by itself prove the preregistration predates the results.

**Status (updated 2026-12-14): reconciled; label lead.** The preregistered analysis on the frozen data (467 batch files, 287,700 samples; see DATA_FREEZE.md) gives D = -0.00085 +/- 0.00539, theta = -0.2739 +/- 0.0075, d_f = 1.2743 +/- 0.0047. Verdicts: H1 PASS, H2 PASS, H3 inconclusive at our precision, H4 Fisch theta not excluded. Full reconciliation, deviations and limits: **RECONCILE.md**. Note: results/summary.json in this folder is the 11-28 interim pipeline check (about 5% of the data), not this result. The A and B recomputations were written by one worker who had read the original code, so this is not a true blind duplicate.

## Question and why
AHHM (2006) conjectured (R) d_f = 1 + 3/[4(3+θ)] from SLE/CFT arguments. KW (2018), with exact ground
states up to L = 10 000, found θ = −0.2793(3), d_f = 1.27319(9) and D = d_f − 1 − 3/[4(3+θ)] = −0.00247(9),
a ≈27σ violation. We found no independent re-test. This is the one candidate (vs SYK/OTOC, ETH, MBL,
eigenstate entanglement) where an overloaded shared box can produce exact data at non-trivial sizes.

## Method (independent code path)
Z2-chain formulation: unsatisfied-bond sets with boundary = frustrated plaquettes; the top outer face is a
real node whose parity selects periodic vs antiperiodic boundaries; the bottom face is a free boundary.
Both ground states are solved with PyMatching 2.4.0 (sparse blossom). ΔE = E_AP − E_P; wall = U_P Δ U_AP.

## Validation (all passed)
- Brute force (L = 3, 4) and independent min-plus transfer matrix (L ≤ 10): max |ΔE_energy| = 5.7e-14 over
  ~11 000 energy comparisons (development run) and in the 13 pytest tests.
- Uniform ferromagnet: ΔE = 2L, ℓ = L exactly; gauge invariance; seam swaps P↔AP; wall has odd T-crossing.
- PyMatching weight discretisation (V5, `results/quantization_check.json`): coarsening 10× or 100× changes
  no ground-state energy (L = 32, 64, 128); 1000× coarser shifts energies by ≤ 1.2e-3.
- Sanity from pilot (excluded from analysis): ⟨|ΔE|⟩ ratio L=32→16 gives a local slope −0.285;
  ⟨ℓ⟩ local slopes 1.298 (32→64) and 1.283 (64→128), drifting toward KW's 1.273 — as expected with
  corrections to scaling.

## Results
**Final results pending (HANDOFF.md steps 2–3).** One *interim pipeline check* was run at 12:04 CST on
~5 % of the planned L ≤ 128 statistics (counts: 2000 for L = 8–32, 1000–1500 for 48–64, 750–800 for 96–128,
50 for 192), with 100 bootstrap replicas, purely to make sure the analysis code works before hours of compute.
These numbers are NOT the preregistered result and the stopping rule is time-based, so they do not affect it:

| analysis | θ (σ_tot) | d_f (σ_tot) | D (σ_stat, σ_sys, σ_tot) |
|---|---|---|---|
| all sizes with ≥25 samples (Lmin=16 for both) | −0.278 (0.024) | 1.2750 (0.0071) | −0.0005 (0.0046, 0.0036, 0.0058) |
| L ≤ 128 (Amendment 1) | −0.280 (0.021) | 1.2756 (0.0052) | −0.0002 (0.0037, 0.0019, 0.0041) |

Interim verdicts (as computed by the preregistered code): H1 PASS, H2 PASS, H3 inconclusive, H4 not excluded.
Systematic (fit-form) uncertainty on D is already comparable to the statistical one; with full statistics
σ_stat(D) should fall to ≈0.001, so H3 is still expected to come out inconclusive unless the correction-
to-scaling systematics shrink. Interim figure: `figures/main_result.png` (will be overwritten by the final run).

## Honest significance (a priori)
Preregistered power analysis: σ(D) ≈ 0.002–0.003 at L ≤ 128–256, comparable to |D_KW|. The expected
outcome of H3 is "inconclusive"; the useful outputs are independent θ and d_f values and the Lmin
dependence of D at intermediate sizes. This is a reproduction, not a discovery.


---

## Superseded

The status text below was the CHECKPOINT status at the top of this report before 2026-12-14. It is kept for the record and is superseded by the status above and by RECONCILE.md.

**Status: CHECKPOINT — production data are being generated; no estimates of θ, d_f, D have been computed yet
(deliberately: analysis runs once the preregistered L ≤ 128 targets are complete). See HANDOFF.md.**

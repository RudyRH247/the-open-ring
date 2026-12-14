# Preregistration — independent test of the AHHM SLE relation in the 2D Gaussian Ising spin glass

Written and committed **before any production run**. Pilot data (seeds 10^9 + …, ≤150 samples per L,
used only to estimate cost and per-sample variance) are excluded from all analyses.

## Question
Amoruso, Hartmann, Hastings & Moore (PRL 97, 267202, 2006; AHHM) conjectured, from an SLE/CFT argument,
that zero-temperature domain walls in the 2D Ising spin glass with Gaussian couplings obey

    d_f = 1 + 3 / [4 (3 + θ)]                                      (R)

with θ the stiffness (defect-energy) exponent and d_f the domain-wall fractal dimension.
Khoshbakht & Weigel (PRB 97, 064410, 2018; KW), using L up to 10 000, report θ = −0.2793(3),
d_f = 1.27319(9) (periodic–free boundaries, PFBC), and conclude that
D ≡ d_f − 1 − 3/[4(3+θ)] = −0.00247(9), i.e. (R) violated at ≈27σ (≈20σ with split samples).
Fisch (arXiv:0705.0046) further conjectured θ = (√6−3)/2 = −0.275255 exactly.
To our knowledge (literature search, Nov 2026) KW's violation claim has not been independently re-tested.

**Our contribution is an independent reproduction with an independent code path**
(Z2-chain formulation on the dual graph, solved with PyMatching's sparse-blossom MWPM, not
Kasteleyn-city matching), at **much smaller sizes (L ≤ 256) and lower precision than KW**.
Expected power (from pilot variances): σ(D) ≈ 0.002–0.003, comparable to |D_KW| = 0.0025.
**We therefore expect, a priori, that this study cannot by itself decide between D = 0 and D = D_KW.**
Its value is (i) an independent check of θ and d_f, (ii) an independent estimate of D with honest
errors, (iii) an Lmin-dependence (corrections-to-scaling) check at small/intermediate L.

## Model and observables
- L×L square lattice, periodic in x, free in y (PFBC, as KW's primary geometry). J_ij iid N(0,1).
- Exact ground states for periodic (P) and antiperiodic (AP) x-boundaries (two parity classes of the
  top-face node in the dual Z2 chain problem; see `src/sg2d.py`).
- ΔE = E_AP − E_P;  observable 1: ⟨|ΔE|⟩_J(L).
- Domain wall = U_P Δ U_AP (bonds whose satisfied/unsatisfied status differs; gauge invariant);
  observable 2: ⟨ℓ⟩_J(L) = mean number of bonds (dual edges) in it.

## Sizes, statistics, seeds
L ∈ {8,12,16,24,32,48,64,96,128,192,256}; targets: 40 000 samples for L ≤ 64, 20 000 for L = 96,128,
6 000 for L = 192, 3 000 for L = 256. Seed for sample i at size L: L·10^7 + i (numpy default_rng).
Batches are processed in interleaved order (by completion fraction) so that stopping early keeps the
data balanced. **Stopping rule:** stop when targets are reached or when compute time runs out; never
based on the values of the estimates. Whatever complete batches exist at freeze are all used.

## Validation (must pass before production numbers are trusted)
V1 Brute-force enumeration (L = 3,4) and an independent min-plus transfer matrix (L ≤ 10): energies
   agree to 1e-9. V2 Uniform ferromagnet: ΔE = 2L, ℓ = L exactly. V3 Gauge invariance and seam
   (P↔AP) symmetry. V4 Chains satisfy the plaquette/loop parity constraints; the wall has odd T-crossing.
V5 Weight-quantisation sensitivity of PyMatching (coarsen 10× and 1000× via a dummy edge) — report the
   size of the induced energy error; must be ≪ statistical error of ⟨|ΔE|⟩.

## Analysis plan (fixed now)
- Primary fits: weighted least squares of ln⟨|ΔE|⟩ and ln⟨ℓ⟩ vs ln L (pure power laws, slopes θ, d_f),
  over L ≥ Lmin. Lmin is the smallest value in {16,24,32,48,64} giving fit quality Q ≥ 0.10 for that
  observable (chosen separately for each observable, with the rule fixed here).
- Secondary (systematics) fits, with Lmin = 16: ⟨|ΔE|⟩ = A L^θ + C L^−2 (KW's form) and
  ⟨ℓ⟩ = A L^{d_f} (1 + B L^−1). Systematic error = |primary − secondary|; quoted separately.
- Errors: nonparametric bootstrap (≥ 500 replicas), resampling disorder samples within each L and
  re-running the full fit, so the θ–d_f correlation is propagated into D automatically.
  Also report KW-style split-sample D (even seeds → θ, odd seeds → d_f).
- σ_tot = sqrt(σ_stat² + σ_sys²).

## Hypotheses and pass/fail criteria
H1 (reproduce θ): |θ − (−0.2793)| ≤ 2 σ_tot → PASS (consistent with KW); else FAIL (tension with KW).
H2 (reproduce d_f): |d_f − 1.27319| ≤ 2 σ_tot → PASS; else FAIL.
H3 (relation R), using D and σ_D (bootstrap, incl. systematics):
  - D/σ_D ≤ −3 and |D − (−0.00247)| ≤ 2σ_D → **independent support for KW's violation**.
  - |D| ≤ 2σ_D and |D + 0.00247| ≥ 3σ_D → **supports R, in tension with KW**.
  - otherwise → **inconclusive at our precision** (the a-priori expected outcome); report σ_D and the
    sample size that would be needed.
H4 (Fisch θ = −0.275255): |θ + 0.275255| ≤ 2σ_tot → not excluded by our data; else excluded by our data.

## Out of scope / known limits
No PPBC (fully periodic), no SLE driving-function analysis, no bimodal couplings, L ≤ 256 only.

## Amendment 1 — 2026-11-28 ~11:55 CST (before any estimate of θ, d_f or D was computed)
Measured cost on the shared box is far above the pilot extrapolation because PyMatching run times are
heavy-tailed at large L (L=128: median 0.15 s, mean 0.53 s, max 8.9 s CPU per sample; L=192: median
0.6 s, mean 3.2 s, max 25 s) and we get only ~0.5 core per worker. The L=192/256 targets would need
≈1 day. Change (cost-based only, no results inspected): batch order now completes all L ≤ 128 targets
first (interleaved), then L = 192 and 256 (interleaved) as time permits. Fits use only sizes with
≥ 25 samples; the primary analysis is additionally reported restricted to L ≤ 128 so that it is
not driven by a few under-sampled large sizes. Everything else unchanged.

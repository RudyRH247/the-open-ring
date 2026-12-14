# Preregistration addendum: tensor-network (VUMPS) estimate of beta_c1, q = 5

Committed before any production TN scan (2026-11-28 ~12:15 CST; git log is authoritative).
Existing at commit time: tn/vumps.py; validation runs on 2D Ising (beta = 0.40, 0.43, 0.46,
chi <= 128) and one exploratory q=5 run at beta = 1.05 (chi = 16, 32, 64: xi = 32, 79, 183;
|m| = 0.50, 0.44, 0.40, i.e. finite-chi Z5 breaking). No beta_c1 estimate was made from it.

## Method
Single-site VUMPS for the row-transfer-matrix fixed point, spin-basis site tensor (fully
leg-symmetric, so one MPS is both boundaries). For each (q, beta, chi):
f (free energy), S (half-infinite entanglement entropy from C), xi_chi (correlation length of the
MPS transfer matrix), xi_ch (channel transfer matrix), |m| = |<e^{i theta}>| (finite-chi
symmetry-breaking order parameter), convergence error ||AC - AL C||.
For each chi the beta grid is swept upward reusing the previous fixed point; chi is then grown.

## Primary estimator TN-eta (finite-entanglement eta-crossing)
In the critical regime |m|(chi) ~ xi_chi^{-x1} with x1 = eta/2. At the upper BKT point eta = 1/4.
For consecutive chi pairs (chi_i, chi_{i+1}): x_eff(beta) = -Delta ln|m| / Delta ln xi_chi.
beta*(chi_i) = beta where x_eff = target, interpolated (cubic spline in beta).
* target T0 = 1/8 (no log correction);  target T1 = 1/8 - 1/(16 ln xi_chi) (log correction of
  m ~ xi^{-1/8} (ln xi)^{1/16} at BKT).
Extrapolation forms in chi -> infinity (variable l = ln xi_chi at beta*):
* X1: beta* = beta_c + a / l^2      (BKT)
* X2: beta* = beta_c + a / (l + b)^2
* X3: beta* = beta_c + a / l^2 + c / l^3
The central value is T1+X1 using the largest 4 chi-pairs; sigma_stat from the fit covariance
(scaled by sqrt(chi2/dof) if > 1) and VUMPS convergence (repeat with tol x10 on the last pair);
sigma_sys = max spread over {T0,T1} x {X1,X2,X3} x {last 3, last 4, last 5 pairs}.
sigma_tot = sqrt(stat^2 + sys^2).

## Validation (must pass before the q=5 number is quoted as anything)
V1 Ising: free energy vs Onsager to < 1e-10 and m vs Yang for beta > beta_c to < 1e-8 (chi = 32).
V2 Ising TN-eta pipeline (eta = 1/4, no logs, extrapolation beta* - beta_c ~ 1/xi_chi): within
   max(2 sigma, 2e-4) of 0.4406868.
V3 XY control = q=8 clock (upper transition equals XY to ~1e-5 since the extra flux
   sectors are weighted by I_8(1.12)/I_0 ~ 1e-6): TN-eta with the same forms within
   max(2 sigma_tot, 5e-4) of beta_BKT = 1.11989 (Ueda & Oshikawa 2021, T = 0.892943(2)) /
   1.11996(6) (Komura & Okabe 2012).
V4 Z5 handling: |m|(chi) must decrease with chi at every beta in the q=5 scan window
   (finite-chi symmetry breaking only); free energy must be chi-converged to < 1e-8.

## Verdict categories
* "new best value": sigma_tot <= 2e-4 AND V2, V3 pass AND all 18 variants agree within 2 sigma_tot.
* "reproduction-level": sigma_tot <= 2e-3 and V2, V3 pass; compared with groups A (1.0503-1.0519)
  and B (1.0556(9)) using the same 2/3-sigma rule as the MC preregistration.
* otherwise "inconclusive".
Plan: q=5 beta in [1.030, 1.080] step 0.005; chi in {16, 24, 32, 48, 64, 96} (128 if time);
q=8 beta in [1.10, 1.14] step 0.005, chi up to 64-96; Ising beta in [0.430, 0.450] step 0.0025,
chi up to 64. Any cut is reported.

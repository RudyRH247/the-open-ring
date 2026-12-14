# Preregistration: high-temperature BKT point of the 2D five-state clock model

Written and committed **before any production data were generated**
(2026-11-28, ~12:10 CST). Only code-validation runs on L <= 128 with
<= 2000 sweeps (benchmarks) existed at commit time; none at the production
temperatures were analysed for beta_c.

## Question

The square-lattice q = 5 clock model, H = -sum cos(theta_i - theta_j), theta in 2 pi Z_5 / 5,
has two transitions. For the upper (high-T, disorder -> quasi-long-range-order)
transition the published estimates of beta_c1 split into two groups that
disagree beyond their quoted errors (as tabulated in Chen, Hou, Fang, Deng 2022, Table 1,
and the primary papers, see LITERATURE.md):

| group | source | beta_c1 |
|---|---|---|
| A | Borisenko et al. 2011 (MC) | 1.0510(10) |
| A | Chen, Xie, Yu 2018 (HOTRG) | 1.0504(1) |
| A | Li, Yang, Xie, Tu, Liao, Xiang 2020 (TN) | 1.0503(2) |
| A | Li, Pai, Gu 2022 (loop-TNR) | 1.0519(6) |
| B | Chen, Hou, Fang, Deng 2022 (worm MC, L<=1024) | 1.0556(9) |
| B | Hong & Kim 2020 (HOTRG Fisher zeros) | 1.058(1) |
| B | Kumano et al. 2013 (MC, finite-twist helicity, L<=256) | 1.059 (no error) |

A second, older dispute concerns the *nature* of this transition: Baek & Minnhagen
(2010) and Baek, Minnhagen & Kim (2013) report that the helicity modulus does not
vanish in the high-T phase and call the transition non-BKT; Kumano et al. (2013)
argue that this is an artefact of the infinitesimal-twist definition and that the
Z_5-quantized (finite-twist) helicity modulus shows the BKT universal jump.

**Realistic contribution.** With <= 2 cores for a few hours we cannot beat the
precision of Chen et al. 2022 (L <= 1024). What we can add is an *independent
observable on independent code*: the Z_5 finite-twist helicity modulus Upsilon_5
computed exactly (no reweighting) as a winding observable in the flow
representation, analysed with the Weber-Minnhagen universal-jump ansatz, plus a
reproduction of Chen et al.'s susceptibility ansatz on the *same* data. If the two
estimators disagree on the same data, the A/B split is likely methodological.

## Model, algorithm, observables

* Worm algorithm in the high-T Z_q flow representation (src/worm.py);
  w(k) = sum_m I_{k+mq}(beta).
* R_m(L,beta) = < cos(2 pi m W / q) >, W = net Z_q flux through a column (x and
  y averaged) = Z(Delta_m)/Z(0) exactly, Delta_m = 2 pi m / q.
* Upsilon_q(L,beta) = -(2/beta) ln R_1 / Delta_1^2  (Kumano et al. eq. 5).
* chi(L,beta) = (worm steps)/(closed-worm steps) = sum_r <cos(theta_0 - theta_r)>.
* Infinitesimal-twist helicity modulus (Kumano eq. 2) from an independent Wolff
  spin code (src/wolff.py), for the H1 diagnostic only.
* Errors: per-(L,beta) jackknife over >= 50 blocks; fit errors by parametric
  bootstrap (200 resamples) of the jackknifed data.

## Production plan

* q = 5: beta in {1.040, 1.045, 1.050, 1.0525, 1.055, 1.0575, 1.060, 1.065, 1.070};
  L in {8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256}.
  Sweeps (1 sweep = L^2 worm steps): 2e5 for L <= 128, 1e5 for L = 192, 256.
* Control XY proxy, q = 64 (indistinguishable from XY at these beta):
  beta in {1.105, 1.11, 1.115, 1.12, 1.125, 1.13, 1.135}; same L; 1e5 sweeps for L <= 128, 5e4 for 192/256.
* Control Ising, q = 2: beta in {0.430, 0.435, 0.440, 0.4407, 0.445, 0.450}, L in {8..128}, 1e5 sweeps.
* If time is short, sizes/sweeps may be cut; any cut is reported in REPORT.md.

## Estimators (fixed now)

**E1 (primary): Weber-Minnhagen universal jump.** For each beta on a fine grid,
Upsilon(L,beta) is obtained per L by a quadratic fit in beta to the simulated
points; then fit Upsilon(L) = (2/(pi beta)) [1 + 1/(2 ln L + C)] with C free over
Lmin <= L <= 256. beta_c(E1) = argmin chi^2(beta). Primary Lmin = 32; systematic
error = max deviation over Lmin in {16, 24, 48}. sigma_tot = sqrt(stat^2 + sys^2).

**E2 (reproduction of Chen et al. 2022 ansatz on our data):**
chi = L^{7/4} (ln L + C1)^{1/8} [a0 + a1 eps (ln L + C2)^2 + a2 eps^2 (ln L + C2)^4],
eps = beta_c - beta, fitted to all (L >= 32, beta) points. Same Lmin systematic.

## Pass/fail criteria

C0 (validation; must pass before any physics claim):
1. Worm R_1, R_2, chi vs exact enumeration (q=5, 3x3; q=2, 4x4): within 4 sigma.
2. Worm chi vs Wolff chi (q=5, L=16, beta=1.05): within 4 sigma.
3. Ising: beta where R_1 (Z_ap/Z_p) of L and 2L cross, for L >= 16, within 0.002 of
   beta_c = ln(1+sqrt2)/2 = 0.440687; chi/L^{7/4} at beta_c constant within 3% for L=32..128.
4. XY control: E1 with the same sizes recovers beta_BKT = 1.11996(6) (Komura & Okabe 2012)
   within 0.0015. If it fails, the q=5 E1 value is reported together with the
   XY bias b_XY = beta_c(E1,XY) - 1.11996; the verdict below uses the uncorrected value,
   and the corrected value is shown separately and labelled post hoc.

H1 (nature of the upper transition):
* "BKT supported" if (a) Upsilon_5 decreases with L for L >= 32 at beta = 1.040 and
  1.045 and its L=256 value is < 0.5 x its L=32 value at beta = 1.040, and (b) the E1 fit
  at its optimum has chi^2/dof < 2 for Lmin = 32.
* "non-BKT supported" if Upsilon_5 at beta = 1.040 is constant within errors for
  L >= 64 at a nonzero value, or the E1 universal fit has chi^2/dof > 3 for every beta
  while a fit with free jump amplitude A (Upsilon -> A 2/(pi beta)) is acceptable with
  |A - 1| > 3 sigma.
* Otherwise "inconclusive".
* Diagnostic (reproduction of Baek-Minnhagen): infinitesimal-twist helicity at
  beta = 1.00 remains nonzero and L-independent (L = 16..64).

H2 (location): with beta_c(E1) +- sigma_tot:
* "favours group B" if |beta_c - 1.0556| < 2 sigma_tot and |beta_c - 1.0505| > 3 sigma_tot;
* "favours group A" if |beta_c - 1.0505| < 2 sigma_tot and |beta_c - 1.0556| > 3 sigma_tot;
* otherwise "inconclusive". A decisive verdict additionally requires sigma_tot <= 0.0015.
* E1 vs E2 on the same data: "methodological tension" if they differ by > 3 sigma (combined).

Any deviation from this plan will be listed in REPORT.md under "Deviations".

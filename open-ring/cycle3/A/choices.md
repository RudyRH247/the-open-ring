# Q-04 choices (Producer A) — written BEFORE any result run

Time written: Mon Dec 14 2026 01:15:28 GMT+0000 (Coordinated Universal Time)

Source text used: page.txt section 5 and Atlas 2.1-2.3. Everything not stated there is a free choice listed here and FIXED.

## From the page (kept)
- N=200 observers; random 4-regular graph (non-geometric); 30,000 steps; paired seeds; delta sweep.
- Each observer: local phase + predictive model of each neighbour's phase with uncertainty.
- GATE: i predicts j's phase; j (holder) confirms iff prediction within delta; only on pass do they reconcile; on fail the correction shrinks i's uncertainty.
- CONTROL: observe each other through the same noise, move toward what they observe; no verification, no correction learning.
- Measure: Kuramoto R = |mean exp(i*theta)| at the final step.
- Page: "Noise, which the gate excludes" => in GATE, reconciliation on a pass is exact (noise-free); noise enters the gate only via the correction channel.

## Free choices (mine)
1. Graph: per seed, random 4-regular simple graph by stub-pairing with rejection until simple and connected. 400 edges.
2. Step = ONE pairwise interaction: uniform random undirected edge, uniform random orientation (i = initiator/predictor, j = holder). T = 30,000 interactions (page Atlas wording: "30,000 interactions"). Not 30,000 synchronous sweeps.
3. Initial phases ~ U[0, 2pi). Natural frequencies omega = 0 (no drift).
4. Observation noise: Gaussian, sigma = 0.3 rad, wrapped to (-pi, pi]. (SENSITIVITY changes this, see below.)
5. Step size kappa = 0.5 for all moves toward a (observed or exact) partner phase.
6. CONTROL interaction (i,j): i gets obs_j = theta_j + eps1, j gets obs_i = theta_i + eps2 (independent noise, computed from PRE-update phases); theta_i += kappa*wrap(obs_j - theta_i); theta_j += kappa*wrap(obs_i - theta_j). No models.
7. GATE models: each directed pair (i->j) holds point estimate m_ij and variance v_ij. Init m_ij ~ U[0,2pi), v_ij = pi^2. Same initial m_ij for every delta within a seed.
8. GATE interaction (i initiates on j): v_ij += q with q = 0.01 (staleness inflation, because j moves via other interactions). Prediction p = m_ij. PASS iff |wrap(p - theta_j)| <= delta. On PASS: exact reconcile, d = wrap(theta_j - theta_i); theta_i += kappa*d; theta_j -= kappa*d (kappa=0.5 => exact midpoint). Models unchanged on pass. On FAIL: correction c = theta_j + eps (same sigma); Kalman K = v_ij/(v_ij + sigma^2); m_ij += K*wrap(c - m_ij); v_ij *= (1-K). No phase movement on fail (beta=0, as in Exp 1).
9. Pairing: for each seed the graph, initial phases and initial models come from an init stream; the interaction sequence (edge, orientation, noise draws) comes from a separate pre-generated dynamics stream. Control and every delta use the identical graph, initial phases and interaction sequence (common random numbers).
10. Seeds: 24 paired seeds (>=8 required; page used 24). delta in {0.05, 0.2, 0.4, 0.8, 1.6}.
11. Metrics: final R (primary). Secondary/exploratory: fraction of runs with R>=0.9; largest connected component (graph edges) of exact agreement |dtheta|<1e-6, as fraction of N.

## Preregistered reading (from task)
REPRODUCES iff mean(control R) - max_delta mean(gate R) > 0.02. Otherwise DOES NOT REPRODUCE.
(Best gate = delta with highest mean R among the 5; reported with both values whatever the sign.)

## Pre-declared sensitivity check
The single free choice I judge most consequential: the observation-noise level sigma (page attributes the result to noise: "Noise, which the gate excludes, is precisely what lets exchange escape defects"). Sensitivity run: sigma = 0.6 (doubled), everything else identical. Verdict reported for it separately; "flips" = verdict differs from the main verdict.

## Pre-declared exploratory extras (not the sensitivity; labelled exploratory)
- X1: gate reconcile through the noisy channel like the control (tests the "exact reconcile" choice).
- X2: T = 300,000 interactions (tests the budget/step-unit choice).

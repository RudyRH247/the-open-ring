# Q-04 choices (Producer B) — written BEFORE any run; fixed afterwards

Source: page.txt §5 and Atlas Domain 2 (2.1, 2.2). The page specifies: N=200, random 4-regular graph, local phase per observer,
predictive model of each neighbour's phase with uncertainty, gate with tolerance delta (j confirms iff |pred - theta_j| <= delta),
reconcile only on pass, on fail the correction shrinks i's uncertainty, control = exchange through the same noise with no verification and
no correction learning, R = Kuramoto order parameter, 30,000 steps, 24 paired seeds (I use 16), delta swept in {0.05..1.6}.
Everything below is NOT specified by the page; it is my choice.

## Fixed choices
1. Step = ONE pairwise interaction (page says "30,000 interactions"). Directed edge (i->j) drawn uniformly from the 800 directed edges. T = 30,000 steps (aimed value, not reduced; C code makes this cheap).
2. Phases theta in [0,2pi), initial uniform i.i.d. Natural frequencies omega = 0 (no background time on the substrate). No drift term.
3. Observation noise sigma = 0.30 rad (Gaussian, wrapped). Same sigma is used in control observation and as initial prediction uncertainty s0 in gate.
4. Reconcile/step size kappa = 0.25: on a pass theta_i += kappa*d, theta_j -= kappa*d with d = wrap(theta_j - theta_i). EXACT, noise-free (page: gate "excludes noise", builds "exact" agreement).
5. Control: both endpoints observe each other through independent noise y_i = theta_j + sigma*eps, y_j = theta_i + sigma*eps (from pre-update values), each moves kappa*wrap(y - theta). No predictive model, no learning.
6. Gate model: each directed edge (i->j) holds mean mu_ij and uncertainty s_ij. Init: mu_ij = theta_j + sigma*eps (one noisy initial observation), s_ij = s0 = sigma.
   Prediction made by i = mu_ij + s_ij*eps (uncertainty = sampling spread of the prediction). j confirms iff |wrap(pred - theta_j)| <= delta.
   PASS: reconcile (item 4) then mu_ij <- new theta_j; s_ij unchanged.
   FAIL: no phase moves ("beta = 0", per Exp 1 not OE2). Holder gives specific exact correction: mu_ij <- theta_j; s_ij <- max(s_min, gamma*s_ij), gamma = 0.9, s_min = 0.01.
7. Metrics: R = |mean exp(i theta)| at the FINAL step (page: "mean final R"). Also fraction of seeds with R>=0.9 and largest exactly-agreeing connected component (edge counts as agreeing if |dtheta|<0.01 rad; reported as fraction of N) — secondary, exploratory.
8. Paired seeds: 16 seeds (page used 24). For seed s, graph (rejection-sampled pairing model, no loops/multi-edges) and initial theta and initial mu are identical across conditions. The interaction-selection stream is identical across conditions (own RNG seeded from s); noise draws come from a third stream and diverge by necessity.
9. delta grid: {0.05,0.1,0.2,0.4,0.8,1.2,1.6} = in-band (page band 0.05..1.6), used for "best gate". Extra EXPLORATORY out-of-band points: 2.4, 3.2 (>= pi means every pair passes: pure noise-free consensus; excluded from the verdict because it removes the gate; reported anyway).
10. Verdict rule (preregistered by the task): REPRODUCES iff mean control R - mean best-gate R > 0.02, where best gate = the in-band delta with highest mean final R. Else DOES NOT REPRODUCE.
11. Sensitivity (single, declared now): the most consequential free choice is the noise level sigma (page itself says noise is what lets exchange escape defects). Re-run everything with sigma = 0.80 (s0 = 0.80 too), all else fixed. Report whether verdict flips.
    Extra EXPLORATORY (not the declared sensitivity): sigma = 0.05, and T = 300,000 steps at sigma = 0.30 — labelled exploratory, not used for any verdict claim.
12. Implementation: C (gcc -O2), xoshiro256** RNG, seeds listed in results. Scripts: oe.c, run.py.

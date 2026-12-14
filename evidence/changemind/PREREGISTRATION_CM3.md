# Preregistration CM3 — Population annealing (bip4, N=1024) + torus stability test

Written 2026-11-28, BEFORE any CM3 run. Amended only by dated note below, never
after seeing results.

## Why a different method
- CM1 (fixed beta=10 MCMC): not equilibrated (Rhat 2.36, drift -3.4 sigma).
- WL-A (hot start): 9 capped levels, never below S/E 0.78.
- WL-B (cold start + bursts): stopped by its own rule after 30M steps, never
  below S/E 0.095 after leaving the cold start.
- Common failure: swap dynamics cannot traverse the action range at N=1024.
  Parallel tempering was already costed as infeasible (166 replicas, ~720 h per
  round trip). Population annealing (PA) is a genuinely different method: it
  carries a POPULATION through the anneal with resampling instead of asking one
  chain (or a ladder of chains) to diffuse across the barrier. No round trips
  are needed; the cost scales as (population) x (beta steps) x (sweeps), not K^3.

## Question (unchanged)
Do equilibrated beta=10 states of the exact Ollivier-curvature action on
bipartite 4-regular graphs at N=1024 show a finite stable dimension near 2, or
does the negative result survive equilibration?

## Model (unchanged from gen 11)
- Space: bip4, N=1024, E=2048. Move: double-edge swap preserving the
  bipartition. Action S = -sum_e kappa_0(e), exact Ollivier curvature.
- Code: the package's Chain class and _sweeps_swap (validated) are imported
  read-only for the MCMC sweeps. Resampling is new code in changemind only.
  NOTHING is written into the package; outputs live in changemind/results/pa/.

## PA protocol (fixed in advance)
- Population: R = 100 replicas, all starting as independent random bip4 graphs
  (beta = 0 samples, seeds 401..500).
- Beta ladder: ~170 steps from beta=0 to beta=10, spaced by delta = 0.8 / sigma_S(beta)
  using the gen-11 scan sigma_S values (interpolated; sigma_S = 10 beyond beta=4),
  the same ladder costed for PT. The spacing keeps delta*sigma_S ~ 0.8 so the
  resampling weights stay well-behaved (ESS stays high) at every step.
- At each step: (1) resample by systematic resampling with weights
  w_i = exp(-delta_beta * (S_i - S_min)); (2) run 2 MCMC sweeps at the new beta
  for every replica (Chain.run, constant beta).
- Family tracking: each replica carries an ancestor ID (0..99 at beta=0),
  copied on resampling. Distinct-ancestor count is the collapse diagnostic.
- Checkpointing: full population (nbr, deg, S, ancestor per replica) + current
  beta index saved to changemind/results/pa/ckpt/ after every beta step.
  Resumable across VM replacement.
- Cost estimate: 100 replicas x 166 steps x 2 sweeps x 0.17 s/sweep ~= 95 min.

## Validation (before any dimension claim)
- At each of the 9 gen-11 scan betas, the PA population's mean <S/E> must match
  the scan mean: within 2 combined sigma at beta <= 2.0; at beta > 2.0 the scan
  chains were still descending, so PA must be at or BELOW the scan mean (never
  above by more than 2 sigma). Same rule as CM2.
- Population health: final distinct-ancestor count >= 20 of 100, and the beta=10
  mean S/E stable across the last 3 beta steps (changes < 1 sigma of the
  population spread).

## Production / measurement (only if validated + healthy)
- Measure dimensions with the package's measure_graph on 10 final replicas
  chosen as the 10 with distinct ancestors spanning the S/E range (lowest,
  median, highest S/E among distinct ancestors, plus 7 spread across the range).
- Equilibrated beta=10 action: the population mean <S/E> at beta=10.

## Verdict criteria (fixed in advance; same as CM1/CM2)
- EQUILIBRATED iff: validation passes AND population healthy (above).
- MIND CHANGES (pending multi-N test) iff equilibrated AND, across the 10
  measured replicas, median d_vol AND median d_Weyl are both in [1.5, 2.5],
  they agree within 0.5, and median giant fraction >= 0.99.
- MIND UNCHANGED iff equilibrated AND median d_vol >= 4 or median d_Weyl >= 2.5
  or they disagree by > 0.5.
- If NOT equilibrated (collapse or validation failure): no dimension verdict.
  Report and stop.

## Companion diagnostic — torus stability test (fixed in advance)
- Separate from PA. Two chains, torus start (the package's own control start),
  fixed beta=10, N=1024, 3000 sweeps, seeds 301/302, using the CM1 driver
  pattern. The torus is the known geometric state (S/E ~ 0, flat).
- STAYS GEOMETRIC iff final d_vol and d_Weyl both in [1.5, 2.5], flat fraction
  >= 0.8, and S/E < 0.15 in both chains.
- MELTS iff S/E rises above 0.4 or d_vol > 4 in both chains (disorders toward
  random-graph values).
- This is a STABILITY diagnostic only, not a verdict: it tests whether the
  geometric phase is even metastable at beta=10. It does not by itself change
  or keep my mind; it informs the PA interpretation.

## What this does NOT do
- No writes into the package. No changes to gen-11/gen-12 data. No reuse of
  WL-A/WL-B ln_g or histograms. No dimension claim from PA unless it validates
  AND stays healthy AND agrees with the CM1 hint direction; a signal here still
  needs the multi-N follow-up and, ideally, a second independent PA run.

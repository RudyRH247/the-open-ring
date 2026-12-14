# Change-my-mind test CM2 — DRAFT preregistration (Wang–Landau)

Date: 2026-11-28. Author: Muse (for Rudy). Location: `~/workspace/heart_physics_12/changemind/`.
Status: **DRAFT ONLY — not preregistered, nothing run, no code written.**
This draft was prepared while Rudy decides on the switch proposed in the main
chat on 2026-11-28 at 18:44 UTC. It becomes the preregistration only if Rudy
accepts Wang–Landau AND these rules are frozen before any run. If he wants
different binning, flatness, or validation thresholds, this draft is edited
first — the run never starts from an unfrozen draft.

## Why CM2, and why not parallel tempering
CM1 (PREREGISTRATION_CM1.md, results in CM1_RESULTS.md) failed equilibration:
split-Rhat 2.36 (needs < 1.1), drift -3.39 sigma, tau_int ~215 sweeps at
beta=10, N=1024, after 3000 sweeps per chain. Per its own rules, no dimension
verdict was drawn. Its preregistration named parallel tempering as the next step.
The main agent then calculated (presented 2026-11-28 18:44 UTC, not
independently verified in this draft) that full PT at N=1024 needs ~166
replicas and ~720 hours per round trip, and proposed Wang–Landau instead:
one chain, flat-histogram walk over the action, no replica ladder.

## Question (unchanged from CM1)
Do EQUILIBRATED beta=10 states of the exact Ollivier-curvature action on
bipartite 4-regular graphs show a finite, stable dimension — or does the
negative result survive equilibration?

## Model (unchanged from gen 11 / CM1)
P(G) proportional to exp(-beta * S), S = -sum_edges kappa_0(e), exact Ollivier
curvature (idleness 0), no hard-core approximation. Space: bip4 (4-regular
bipartite, double-edge swap Metropolis, numba, local updates).
Code: models/ollivier_action.py, imported read-only; outputs to
changemind/results/ only, nothing written into the package.
Note for the implementer: the existing Chain.run() is fixed-beta Metropolis
driven by a betas array (see changemind/cm1_driver.py). Wang–Landau needs a
new driver with the WL acceptance rule (accept with probability
min(1, g(S_old)/g(S_new))), reusing the same local Delta-S machinery
(models/ollivier_action.py computes the action change exactly from the
neighbourhood a swap touches). Do not bolt WL onto the fixed-beta runner.

## Energy range and binning (proposed — freeze before running)
- N = 1024, degree 4, so E = 2048 edges. Work in S/E (action per edge).
- Observed range: CM1 traces start at S/E ~0.88 (random start) and were still
  falling at 0.094-0.102 after 3000 sweeps, so the true beta=10 mean is at or
  below ~0.09. Proposed range: S/E in [0.0, 0.9].
- Proposed bin width: Delta(S/E) = 0.005, i.e. ~180 bins. If the walk stalls
  at the low edge (bins below ~0.05 never visited), that is a finding to
  report, not a reason to silently shrink the range mid-run.
- Seeds: fresh, chosen before running (not 101-103, which were CM1's).

## Convergence criteria (proposed — freeze before running)
WL is certified only if ALL of the following hold:
1. Flat histogram: every visited bin's count >= 80% of the mean bin count,
   at the final modification factor.
2. Modification factor schedule: start ln f = 1, halve on each flat stage,
   down to ln f <= 1e-7. Report ln g(S) change between the last two stages.
3. Reweighting validation (see below) passes.
4. Round-trip check: the walk traverses the full visited S/E range (lowest to
   highest occupied bin and back) at least 3 times during the final stage.
If any fails, the verdict is "not certified" — same status as CM1's
"not equilibrated": no dimension verdict is drawn.

## Reweighting validation (built-in check, proposed thresholds)
Reweight the learned density of states g(S) to each of gen-11's nine bip4
scan betas at N=1024 — beta in {0.5, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4}
(SCAN_BETAS in experiments/gen11_ollivier.py; scan jobs
scan_bip4_N1024_b<b>_random in results/gen11/jobs/) — and compare predicted
<S/E> against the gen-11 scan values.
- PASS: at least 8 of 9 betas agree within 2 combined standard errors, and
  any miss is documented with its beta and size. (Threshold is a proposal:
  freeze the exact count before running.)
- The beta=10 prediction is NOT part of validation: CM1's 0.094-0.102 was
  itself unequilibrated, so agreement there would be consistency with a
  drifting chain, not with equilibrium. Report it, do not gate on it.

## Dimension verdict (identical bar to CM1 — the bar does not move)
Only if WL is certified, draw equilibrated beta=10 configurations from the
reweighted ensemble and measure them with experiments.gen11_ollivier.measure_graph
(the same measurer CM1 used), on the giant component:
- PILOT SIGNAL (would change Muse's mind, pending the multi-N test):
  d_vol and d_Weyl BOTH in [1.5, 2.5] and agreeing within 0.5,
  giant fraction >= 0.99 in the sampled configurations.
- PILOT NO-SIGNAL: d_vol >= 4 or d_Weyl >= 2.5 or the two disagree by > 0.5,
  with certification passed. The negative result survives equilibration at
  this N. Muse's mind is unchanged; report and stop (an N=2048 confirmation
  run is optional).
- Anything else (e.g. estimators land between the two cases): report as
  inconclusive at this N; do not claim a signal.

## Phase 2 (only if PILOT SIGNAL)
Same as CM1: full multi-N test at beta=10 (N = 512, 1024, 2048, same protocol
adapted to WL), then H11-1 criteria C1-C4. A full C1-C4 pass WITH certification
changes Muse's mind. Anything else does not.

## Runtime and cost (unverified estimate)
The main agent estimated roughly 1-2 hours of compute for the WL run at
N=1024. That is an estimate from the proposal, not a measured figure; the
draft records it so the actual runtime can be compared against it.

## What this test cannot do
- One N cannot pass C2/C3/C4 (they need a size series). The pilot is a
  go/no-go gate only.
- It does not test the Ollivier action at other degrees, the hard-core space
  (gen 12 covers KTB21 cubic), or parallel tempering.
- A WL run that certifies but lands in the inconclusive band does not change
  Muse's mind and does not license a re-run with looser thresholds.

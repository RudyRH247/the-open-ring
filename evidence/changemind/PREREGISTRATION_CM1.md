# Change-my-mind test CM1 — preregistration (written BEFORE any runs)

Date: 2026-11-28. Author: Muse (for Rudy). Location: `~/workspace/heart_physics_12/changemind/`.
This test uses the HEART_PHYSICS_NEXT code (models only, imported read-only) but writes
NOTHING into the package. All outputs go to `changemind/results/`.

## Question
Muse's stated position: in every model tested, emergent structure was only as present as
the assumptions inserted, so geometry does not emerge from these graph ensembles.
Gen-11's bip4 result (H11-1 FAIL) is the strongest evidence — but its states were NOT
equilibrium-certified (split-Rhat ~2.0-2.2, drift -3.4 sigma over the 600-sweep hold,
tau_int ~87 sweeps), and a 5x slower anneal reached much lower action. So the failure
could be kinetic, not physical.

CM1 asks: do EQUILIBRATED beta=10 states of the exact Ollivier-curvature action on
bipartite 4-regular graphs show a finite, stable dimension — or does the negative
result survive equilibration?

## Model (unchanged from gen 11)
P(G) proportional to exp(-beta * S), S = -sum_edges kappa_0(e), exact Ollivier curvature
(idleness 0), no hard-core approximation. Space: bip4 (4-regular bipartite, double-edge
swap Metropolis, numba, local updates). Code: models/ollivier_action.py, imported.

## Pilot design (Phase 1)
- Fixed beta = 10, N = 1024, random starts, 3 chains, seeds 101, 102, 103.
- Each chain: 3000 sweeps (1500 equilibration + 1500 measurement). Trace recorded every sweep.
- Checkpoints every 50 sweeps to changemind/results/ckpt/ (resumable; a killed run resumes).
- Measurement: final-state graph measured with experiments.gen11_ollivier.measure_graph
  (imported): giant fraction, kappa stats, d_vol / d_Weyl / d_gap / d_dist on the giant component.

## Criteria (fixed before running)
EQ (equilibration), on S/E over the measurement half, across the 3 chains:
- split-Rhat < 1.1 (models/diagnostics.py), AND
- |drift| < 1 sigma over the measurement half in every chain, AND
- tau_int < 1500/50 = 30 sweeps... (see note: gen-11 tau_int was ~87 at beta=10 hold;
  if tau_int stays ~87, EQ requires the longer hold to still show Rhat < 1.1 and no drift;
  the tau_int < 30 sub-criterion is DROPPED — Rhat + drift are the certification, tau_int
  is reported, not a gate. Rationale: tau_int ~87 with a 1500-sweep hold still gives
  ~17 independent samples per chain, enough for Rhat to be meaningful.)

- If EQ FAILS: verdict is "not equilibrated". NO dimension verdict is drawn. Next step is
  longer runs or parallel tempering — not a claim in either direction.
- If EQ PASSES, compare equilibrated final states to the gen-11 quench values at N=1024
  (d_vol ~4.5, d_Weyl ~2.5-2.8, mean distance ~9.6, S/E ~0.13):
  - PILOT SIGNAL (would change Muse's mind, pending the multi-N test): d_vol and d_Weyl
    BOTH in [1.5, 2.5] and agreeing within 0.5, giant fraction >= 0.99 in all chains.
    That would mean the quench was misleading and a ~2D equilibrated phase exists.
  - PILOT NO-SIGNAL: d_vol >= 4 or d_Weyl >= 2.5 or the two disagree by > 0.5, with EQ
    passed. That means the negative result survives equilibration at this N.
    Muse's mind is unchanged; report and stop (a N=2048 confirmation run is optional).

## Phase 2 (only if PILOT SIGNAL)
Full multi-N test at beta=10: N = 512, 1024, 2048, 3 chains each, same protocol, then
H11-1 criteria C1-C4 (connectivity, power-law vs log growth, estimator agreement <= 0.6
at largest N, size stability <= 0.3). A full C1-C4 pass WITH equilibration certified
changes Muse's mind. Anything else does not.

## What this test cannot do
- One N cannot pass C2/C3/C4 (they need a size series). The pilot is a go/no-go gate only.
- It does not test the Ollivier action at other degrees, the hard-core space (gen 12 covers
  KTB21 cubic), or parallel tempering. If EQ fails even at 3000 sweeps, PT is the next step.
- Seeds 101-103 and all counts above were chosen before seeing any CM1 output.

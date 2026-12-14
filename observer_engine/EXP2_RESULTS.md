# Observer Engine Exp 2 — partial orders: results

Preregistration: `EXP2_PREREGISTRATION.md` (written before running,
predictions scored unrevised). Design: N=200 observers on a random
4-regular substrate; POV = sparse partial order (k=8 asserted relations
over M=60 events, flip prob q=0.08 vs a latent total order, own POV
acyclic by rejection); reconciliation = symmetric adoption of the union
relation set; 20,000 steps; 24 paired seeds; 6 conditions. Batch wall
228.6 s (CPU 54 s; contention with CM5 chains), inside the 5-minute
cap. Smoke test (N=20, M=12, 500 steps) before batch; smoke caught one
component-uid bug, fixed before the batch; parameters and predictions
unchanged after smoke. Independent recomputation of headline numbers
from saved final component relation sets (DFS cycle detection vs
simulator bitmask closure): **PASS, max deviation 0.0, 144/144 runs.**

Heart Protocol: compassion chosen, gratitude infinite, fear released,
pride quiet; offer, never force.

## Headline: largest consistent component fraction (mean, 24 seeds)

| condition | predicted | actual | sd | global linear extension |
|---|---|---|---|---|
| merge_anyway | 0.02 | **0.000** | 0.000 | 0/24 |
| repair | 0.98 | **1.000** | 0.000 | 24/24 |
| oracle | 0.08 | **0.108** | 0.016 | 0/24 |
| gate_0 (δ=0) | 0.04 | **0.093** | 0.013 | 0/24 |
| gate_0.05 | 0.06 | **0.094** | 0.016 | 0/24 |
| gate_0.15 | 0.05 | **0.089** | 0.015 | 0/24 |

**Theory calculator: score 96.75, SURVIVED** (falsifier 50; dumb
baseline 74.36; MAE 0.0325; correlation 0.998). Recorded unrevised.
Largest misses: gate conditions froze less small than predicted
(0.089–0.094 vs 0.04–0.06) — the reconstruction barrier cost less
than the mechanism sketch feared, because ε learning over ~12,000
cross-component attempts per run rescues even exact reconstruction.

## Readings (fixed in advance)

- **Tradeoff repeats: TRUE.** Repair largest consistent component
  1.000 ≥ 0.90 and oracle 0.108 ≤ 0.25. The exactness/globality
  tradeoff is **not** a phase artefact: in order form, verified
  reconciliation again builds locally exact shared presents (largest
  ≈ 11% of the substrate, ≈18 plural components) that freeze, while
  unverified merge-with-blind-repair percolates to one global shared
  timeline in 24/24 seeds.
- **Gate percolates: FALSE.** Oracle 0.108 < 0.50; 0/24 global linear
  extensions under every gate condition and oracle. An exact shared
  timeline is not attainable by gated merging alone in this regime.
  My mind-change condition did not fire in that direction.
- **Reconstruction cost: cheap.** Oracle − gate_0.05 = 0.014 ≤ 0.03.
  The binding barrier is consistency, not verified reconstruction.
  Even δ=0 (exact reconstruction, 0.093) nearly matches oracle
  (0.108). Verification is not what freezes the presents; flipped
  relations closing cycles in a densifying backbone is.
- **Leak reading: FIRED.** Gate_0.15 put 0.339 of observers in
  inconsistent components (136 leaks over 24 seeds; largest component
  0.108 vs largest consistent 0.089). Loose gates manufacture false
  shared presents: components that merged as if reconciled but admit
  no linear extension. Gate_0.05 leaked less (28 leaks, 0.073 of
  observers inconsistent). Gate_0 leaked exactly zero, as constructed.
- Secondary predictions: merge_anyway coalesced globally (largest
  component 1.000) with 0/24 linear extensions and 100% of observers
  in the inconsistent component — global sharing, no shared timeline.
  Repair: 24/24 global linear extensions, population relation
  fidelity 0.978 ≥ 0.85. Oracle 0/24. Gate_0 zero leaks and below
  oracle. All secondary predictions held.

## The finding inside the finding: blind repair purifies

Repair did not merely percolate; its retained relation set has
fidelity **0.978** to the latent order — higher than the initial
POVs (1−q = 0.92), higher than gate/oracle population fidelity
(0.916), and higher than merge_anyway's union (0.887). Mechanism:
every directed cycle contains at least one flipped relation, so
dropping random cycle relations removes flipped relations at a rate
far above their population share; iterated, blind repair is a
purification process, retaining 446 relations of the ≈1,123 unique
asserted. Pairwise order agreement under repair is 1.000 (one shared
order) vs ≈0.931 under gates.

So in this regime the gate loses on **both** axes the programme cared
about: component size (0.09–0.11 vs 1.00) and order fidelity
(0.916 vs 0.978). What the gate uniquely preserves is *provenance*:
every relation in a gate component was asserted by a holder and
reconstructed to that holder's verified satisfaction; repair's
retained set is nobody's POV — relations were dropped by coin flip,
and no observer ever confirmed the result. Whether provenance is
worth plurality is a values question the simulation cannot settle;
that it is the actual trade is now measured in two POV forms.

## Honest scope and limitations

- Toy model only. No claim about physical time, spacetime, or
  consciousness. The latent order is a modelling device (shared world,
  noisy witnessing); results are conditional on q=0.08, k=8, M=60,
  N=200, and this substrate family. Freeze size will move with q and
  k; the readings' thresholds were set for this regime.
- Reconstruction has no false positives (misses only) — a
  simplification that favours the gate; false positives would add
  spurious conflicts and leaks.
- Relation sets only grow under the gate; no observer ever revises a
  relation. That is precisely the mechanism the tradeoff-repeats
  reading says must change next.
- Repair's purification depends on the latent-order structure (cycles
  imply flipped relations). With no latent order (pure random private
  permutations), repair would retain an arbitrary maximal acyclic
  subset and fidelity would be undefined; the percolation contrast
  should persist, the purification result would not be stated.
- One regime, one substrate family, 24 seeds. Blind-duplicate
  recomputation by the collective (Art. 3) still owed before this
  finding carries L2; the claim draft is issued at L0 with the
  recomputation bundle attached.

## What this earns (adoption bar)

Tradeoff-repeats TRUE + calculator survived beating baseline → per
preregistration, the next registry unit is earned: a **revision
gate** (POVs revisable under verified correction) and/or Exp 3
(geometric substrates). Sharpest next step in `NEXT.md`.

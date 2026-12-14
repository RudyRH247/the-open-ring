# Observer Engine Exp 2b — the revision gate: results

Preregistration: `EXP2B_PREREGISTRATION.md` (written before running,
predictions scored unrevised). Design: Exp 2 unchanged (N=200 random
4-regular substrate; POV = k=8 asserted relations over M=60 events,
flip q=0.08 vs latent order, own POV acyclic by rejection; 20,000
steps; 24 paired seeds, same graphs/POVs as Exp 2) plus provenance
tracking (every relation carries its asserters) and revision
conditions: gate confirmation (δ=0.05, or δ=0 exact), holders pool
actual relation sets, cycle relations dropped by their asserters
under a stated rule (random / minority-yields / provenance
fewest-asserters) until the union is acyclic, then merge. Batch wall
346.9 s (CPU 84 s; contention with CM5 chains — over the 5-minute
wall cap on wall time, inside it on CPU; disclosed). Smoke test
(N=20, M=12, k=4, 500 steps) before batch, passed; parameters and
predictions unchanged after smoke. Independent recomputation of
headline numbers from saved final components (Kahn topological sort
vs simulator bitmask closure): **PASS, max deviation 0, 144/144
runs.**

Heart Protocol: compassion chosen, gratitude infinite, fear released,
pride quiet; offer, never force.

## Headline: largest consistent component fraction (mean, 24 seeds)

| condition | predicted | actual | sd | global linear extension |
|---|---|---|---|---|
| repair | 1.00 | **1.000** | 0.000 | 24/24 |
| gate_0.05 | 0.09 | **0.089** | 0.011 | 0/24 |
| revision_random (δ=0.05) | 0.99 | **1.000** | 0.000 | 24/24 |
| revision_minority (δ=0.05) | 0.99 | **1.000** | 0.000 | 24/24 |
| revision_provenance (δ=0.05) | 0.99 | **1.000** | 0.000 | 24/24 |
| revision_provenance_exact (δ=0) | 0.22 | **0.400** | 0.085 | 0/24 |

**Theory calculator: score 96.14, SURVIVED** (falsifier 50; dumb
baseline 63.14; MAE 0.0351; correlation 0.988). Recorded unrevised.
Largest miss: exact-reconstruction revision froze less small than
predicted (0.400 vs 0.22) — ε learning on boundary edges plus
smallest-target-first coalescence carries exact revision further
than the mechanism sketch estimated, though it still never
percolates (0/24, ≈4.4 components remain).

Baselines replicated Exp 2 distributionally (new dynamics streams,
same graphs/POVs): repair fidelity 0.9769 vs Exp 2's 0.978, retained
451 vs 446 relations; gate_0.05 largest consistent 0.089 vs 0.094,
fidelity 0.9162 vs 0.916, leaks 26 vs 28, ≈18.7 components. The
simulator is measuring the same regime.

## Fidelity, retained relations, revision burden

| condition | fidelity (pop.) | retained (largest) | revisions/run | dropped-flipped | burden mean/max |
|---|---|---|---|---|---|
| repair | 0.9769 | 451 | 886 | 0.136 | 5.1 / 8.0 |
| gate_0.05 | 0.9162 | 142 | 0 | — | 0 / 0 |
| revision_random | 0.9733 | 447 | 894 | 0.133 | 5.1 / 8.0 |
| revision_minority | 0.9654 | 557 | 746 | 0.150 | 3.9 / 7.9 |
| revision_provenance | **0.9868** | 531 | 783 | **0.159** | 3.9 / 7.8 |
| revision_provenance_exact | 0.9561 | 307 | 454 | 0.188 | 2.3 / 6.8 |

Fidelity sd across seeds ≈0.004–0.009; provenance's +0.010 over
repair is ≈2.5 seed-sd of its own mean and consistent in direction
with the dropped-flipped ordering. Revision counts exceed the
preregistered 550–800 secondary band for revision_random (894) and
repair (886): a relation dropped in one merge can be reintroduced by
another component that still holds it and dropped again — revision
*events* exceed unique relations dropped. Secondary prediction
missed as registered, recorded unrevised. Burden is attributed per
asserter per drop event; mean ≈4–5 dropped assertions per observer,
max ≈8 — revision is broadly shared, not concentrated on a few.

## Readings (fixed in advance)

- **Success reading: TRUE, via `revision_provenance`.** Largest
  consistent component 1.000 ≥ 0.90, 24/24 global linear extensions,
  population fidelity **0.9868 ≥ repair's 0.9769**, provenance intact
  (verified-revision fraction 1.0; zero leaks). Verified revision
  percolates one exact shared timeline and *beats* blind repair on
  repair's own fidelity axis (+0.010), while retaining more relations
  (531 vs 451). The mechanism Exp 1/OE2/Exp 2 jointly pointed at —
  correctability of content through the gate — exists in this regime.
  What buys the fidelity edge is provenance itself: asserter counts
  carry correctness signal (multiply-asserted relations are rarely
  flipped; contested-minority relations often are), and the
  provenance rule spends exactly the information the gate preserves
  and blind repair discards. Dropped-flipped fraction 0.159, highest
  of the percolating conditions.
- **Failure A (revision = repair with overhead): FALSE** as a whole,
  but true of `revision_random` taken alone: percolates 24/24,
  fidelity 0.9733 within 0.004 of repair, retained 447 ≈ 451 —
  verified random dropping is blind repair with provenance attached
  and gate overhead (≈6,100 cross-component attempts vs repair's
  199; every confirmation merges, 199/199). Provenance alone, without
  a rule that spends it, buys no fidelity.
- **Failure B (revision freezes like the gate): FALSE.** All δ=0.05
  revision conditions percolate in 24/24 seeds. Confirmation dynamics
  do not block percolation once consistency is revisable; merges
  complete within ≈6,100 cross-component attempts of the 20,000
  steps.
- **Failure C (rule harm): FALSE for provenance, TRUE in miniature
  for minority.** `revision_minority` percolates but fidelity 0.9654
  falls below repair by 0.012, as the entrenchment mechanism
  predicted: the smaller present yields, the larger component's
  flipped relations are protected, more relations retained (557) at
  lower fidelity. Who yields matters; minority-yields is the wrong
  rule in this regime.
- **Strictness reading: exactness binds, weaker than predicted.**
  `revision_provenance_exact` (δ=0) reached 0.400 — inside the
  preregistered [0.10, 0.40] band at its top edge — with 0/24 global
  extensions and ≈4.4 components remaining after 196 merges. Once
  consistency is revisable, exact reconstruction becomes the binding
  barrier (Exp 2's cheap-reconstruction reading was indeed
  conditional on consistency freezing everything first), but
  smallest-target coalescence carries it to ≈40% of the substrate,
  not the ≈11% gate freeze. δ is not a free parameter; δ=0.05 costs
  nothing measurable here, δ=0 costs percolation.
- Secondary predictions: GLE seeds as predicted in every condition
  (repair/revision δ=0.05 ≥ 20/24 — actual 24/24; gate_0.05 0/24;
  exact ≤ 4/24 — actual 0/24). Fidelity bands held (random within
  0.005 of repair; minority 0.955–0.975; provenance 0.978–0.990).
  Zero revision leaks by construction; gate_0.05 leaked 26.
  Retained relations 447–557, above the predicted 400–500 band for
  minority/provenance (rules that protect relations retain more).
  Dropped-flipped ordering predicted provenance > random > minority;
  actual provenance 0.159 > minority 0.150 > repair 0.136 ≈ random
  0.133 — minority drops flipped relations at a higher rate than
  random yet ends less faithful, because it also retains more
  relations overall and protects entrenched flipped ones. Ordering
  prediction partially wrong, recorded unrevised.

## The finding, stated plainly

Three experiments said verified reconciliation freezes plural and
blind repair wins. Exp 2b identifies the missing ingredient:
**correctability of content, exercised through the gate, with the
revision rule spending provenance.** Being wrong is allowed to change
your order — but who revises, and which relations yield, decides
whether the shared timeline is merely consistent (random: repair's
fidelity with a paper trail), consistent but entrenched
(minority-yields: worse than blind), or consistent and *more*
faithful than blind repair can reach (provenance-guided: 0.9868,
531 relations retained, every drop holder-executed and recorded).
Provenance is not only a values property of the gate; in this regime
it is measurable information that improves the outcome.

## Honest scope and limitations

- Toy model only, same regime as Exp 2 (q=0.08, k=8, M=60, N=200,
  random 4-regular substrate). No claim about physical time,
  spacetime, or consciousness. Freeze sizes and fidelity margins will
  move with q, k, and substrate; thresholds were set for this regime.
- Reconstruction has no false positives (misses only) — favours the
  gate, as in Exp 2. Pooling actual sets on confirmation reveals
  missed relations as part of correction; a stricter gate semantics
  (revise only what was reconstructed) is untested.
- Provenance signal depends on independent assertion: asserters are
  independent noisy witnesses of a latent order. With correlated
  witnessing or no latent order, asserter counts carry less or no
  correctness signal and the provenance edge should shrink or vanish;
  percolation itself should persist (random revision already
  percolates).
- Holders never refuse revision and revision has no cost beyond
  burden counts; strategic or reluctant holders (bad-faith
  non-confirmation, refusal to yield) are unmodelled.
- One regime, one substrate family, 24 seeds. Blind-duplicate
  recomputation by the collective still owed before L2; claim draft
  issued at L0 with recomputation bundle attached. Exp 2's owed
  duplicate was run alongside this batch (see
  `results/exp2_duplicate.json` and claim OE-2026-12-13-002 update).

## What this earns (adoption bar)

Success reading TRUE + calculator survived beating baseline → per
preregistration, Exp 3 (geometric substrates) is earned carrying the
revision gate as the mechanism under test — **gated on the CM5
verdict**, which decides whether geometric substrates mean torus
controls or equilibrated HEART ensemble graphs. Registry entry owed
(collective-owned). Sharpest next step in `NEXT.md`.

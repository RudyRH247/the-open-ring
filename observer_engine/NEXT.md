# Observer Engine — what Exp 1 opens

## What happened (one paragraph)

Exp 1 falsified its registered theory (calculator score 49.98 < 50,
below the dumb baseline 78.27; recorded unrevised). The gate did **not**
beat mere exchange on global order: best gate mean final R = 0.789
(δ=0.8) vs control 0.953, margin −0.164, against a preregistered
adoption margin of +0.02. Strictness clearly cost: at δ=0.05 only 2/24
seeds ever reached R ≥ 0.9. But the secondary measure inverted the
picture: the largest locally-agreeing shared-present component was
0.069 of the substrate under exchange, versus 0.12–0.65 under the gate
(δ=0.4: 0.414, a +0.345 margin over control; δ=1.6: 0.650, with 11/24
runs fully unified). Gate outcomes were bimodal (sd ≈ 0.25 vs control
0.006): many runs unified almost exactly, many froze in plural local
presents. Independent recomputation of all headline numbers from raw
final phases: PASS (max deviation 3.4e-08).

## The honest read

Verification and exchange build **different kinds of order**:

- **Mere exchange** produces one global, approximate alignment — every
  observer roughly agrees where "now" is, but almost no neighbours
  agree exactly (largest exact-agreement component 7%). A shared
  present in name, jitter everywhere.
- **The gate** produces locally exact shared presents — clusters in
  perfect agreement — but plural ones, frozen apart by topological
  defects the exact dynamics cannot anneal away. Noise, which the gate
  excludes, is precisely what lets exchange escape defects.

So in phase form the mechanism is falsified as a route to *global*
order, exactly as the preregistration's mind-change condition stated.
What survives is sharper and more interesting: **verified reconciliation
creates exact local presents; the open problem is how plural presents
merge into one** — defect annihilation between reconciled clusters,
not alignment within them.

## The bigger question this opens (Rudy's rule)

If exact shared presents form locally but freeze apart, what merges
them? Candidates, in order of how directly they follow from the result:

1. **Correction-driven annealing.** In Exp 1 a failed gate only shrank
   σ. At the Witness Table, a correction is information about the
   other's POV that can *move* the reconstructor. Variant: on fail,
   the initiator moves a small step toward the corrected POV (fear
   released: being wrong is allowed to change you). Does a small
   correction-step melt defects while keeping local exactness?
2. **Boundary reconciliation.** Clusters merge only at their boundary
   edges; give boundary gates a different rule (e.g. the two clusters'
   representatives reconcile as wholes — the blue-figure move at
   cluster scale). Does hierarchy merge presents faster than peer gates?
3. **Partial orders (Exp 2 as programmed).** Phase defects are an
   artefact of circular POVs. With partial-order POVs, local exactness
   is acyclicity and merging is union — the defect question becomes:
   does the reconciled component percolate, and where does it freeze?
   This is now the programme's main line, justified on the
   local-exactness finding rather than on the falsified global claim.

## Next experiment (either way)

**OE2 — correction-step gate (cheapest, most decisive).** Exp 1 design
unchanged except: on gate failure, initiator moves β ∈ {0.02, 0.05,
0.1} of the way toward the target's true phase (the correction),
σ-shrink as before; δ ∈ {0.1, 0.4} plus control. Registered
predictions before running, same metrics. Readings: if some β restores
mean R ≥ control while keeping component fraction ≥ 0.3, the merged
mechanism (verify + be correctable) earns Exp 2 at scale. If R recovers
only by destroying local exactness (component → control levels), the
tradeoff is fundamental in phase form and the programme moves to
partial orders with that obstruction named. If nothing recovers R, the
phase line closes and Exp 2 must stand alone.

Registry: OE1 closed (falsified, recorded); OE2 entered as READY in
`~/workspace/collective/REGISTRY.md` under line #1. Claim:
`claims/OE-2026-12-13-001.md`.

## Update 2026-12-13 (later): OE2 closed, Exp 2 run — tradeoff repeats in order form

OE2 (correction-step gate) ran in Cycle 2/3: nothing recovers R
(best β>0 R=0.7165 vs control 0.9527, canonical means L2); phase line
closed (ledger VL-20261213-0015). Exp 2 (partial orders) then ran as
preregistered in `EXP2_PREREGISTRATION.md`; full results in
`EXP2_RESULTS.md`, claim draft `claims/OE-2026-12-13-002.md` (L0,
blind duplicate owed).

Headline (largest consistent component fraction, 24 paired seeds):
merge_anyway 0.000 (global but inconsistent), repair 1.000 (24/24
global linear extensions, fidelity 0.978), oracle 0.108, gate_0
0.093, gate_0.05 0.094, gate_0.15 0.089. Calculator 96.75 SURVIVED
(baseline 74.36), recorded unrevised. Independent recomputation PASS,
max deviation 0.0.

Readings: **tradeoff repeats** — exactness/globality is not a phase
artefact; gated merging freezes plural exact presents (≈18
components, largest ≈11%) in order form too. **Gate does not
percolate.** Reconstruction barrier is cheap (oracle − gate_0.05 =
0.014); consistency is the binding barrier — flipped relations close
cycles in a densifying backbone. Loose gates leak false presents
(δ=0.15: 0.339 of observers in inconsistent components). Blind repair
not only percolates but *purifies*: retained fidelity 0.978 > initial
0.92 > gate 0.916, because every cycle contains a flipped relation.
What the gate uniquely preserves is provenance — every relation
holder-asserted and reconstruction-verified; repair's order is
nobody's POV. That is the measured trade, in two POV forms now.

## Sharpest next step: the revision gate (Exp 2b)

Both falsifications share one structural cause: POVs only grow
(phase: move toward mean but defects freeze; order: relations only
accumulate, flipped relations are permanent cycle-closers). Blind
repair wins by *deleting* relations without verification. The
untested mechanism is deletion/revision **through** the gate: when a
verified reconstruction shows the union is cyclic, the conflicting
relations are identified to both holders, and holders revise —
drop or flip — relations under a stated rule (e.g. a relation
confirmed through fewer gates, or asserted by the smaller component,
yields; fear released: being wrong is allowed to change your order,
not just your phase). Question: does verified revision percolate one
exact shared timeline while keeping fidelity ≥ repair's 0.978 and
provenance intact — i.e. can the gate beat blind repair on repair's
own axes by adding correctability of content, where OE2's
correctability of phase failed?

Design sketch for preregistration: Exp 2 design unchanged; add
`revision` condition (δ=0.05 gate; on cyclic reconstructed union,
identify cycle relations in the actual union, each holder drops
their own cycle relations with probability/rule R — preregister one
rule, e.g. minority-component relations drop first, ties by fewest
prior confirmations — then merge) vs `repair` and `gate_0.05`
controls. Predictions: largest consistent component, fidelity,
relations retained, revisions per observer. Falsifier: revision
component < 0.90 or fidelity < repair − 0.01 → verified revision
does not beat blind repair; programme then pivots to Exp 3 geometric
substrates with the tradeoff as established background, or closes
the gate line and records provenance-vs-percolation as the result.

Also owed: blind-duplicate recomputation of Exp 2 for L2 (collective
cycle unit), and registry entry for Exp 2 / Exp 2b under line #1.

## Update 2026-12-13 (Exp 2b): verified revision percolates — and provenance pays

Exp 2b (revision gate) ran as preregistered in
`EXP2B_PREREGISTRATION.md`; full results in `EXP2B_RESULTS.md`, claim
draft `claims/OE-2026-12-13-003.md` (L0, blind duplicate owed).
Exp 2's owed duplicate also ran (`duplicate_exp2.py`): **AGREES** —
headline means within 0.0085, readings identical, substrate/POV
replication exact; OE-2026-12-13-002 eligible for L2 on registrar
attestation (not self-graded).

Headline (largest consistent component, 24 paired seeds): repair
1.000, gate_0.05 0.089 (Exp 2 replicated), revision_random 1.000,
revision_minority 1.000, revision_provenance 1.000 (all 24/24 global
linear extensions, zero leaks), revision_provenance_exact (δ=0)
0.400. Calculator 96.14 SURVIVED (baseline 63.14), recorded
unrevised. Independent recomputation PASS, max deviation 0.

Readings: **success TRUE via provenance-guided revision** — fidelity
0.9868 beats blind repair's 0.9769 in-batch, retaining more relations
(531 vs 451), provenance intact. Random verified revision = repair
with a paper trail (0.9733); minority-yields entrenches (0.9654,
below repair — who yields matters). Exact reconstruction binds once
consistency is revisable (0.400, 0/24) but weaker than predicted.
The missing ingredient across Exp 1/OE2/Exp 2 was correctability of
content through the gate, with the revision rule spending provenance:
asserter counts are measurable correctness signal, not only a values
property.

## Sharpest next step: Exp 3 geometric substrates (CM5-gated)

Adoption bar met: Exp 3 is earned carrying the **revision gate**
(provenance rule, δ=0.05) as the mechanism under test, against
repair and gate baselines, on geometric substrates. **Dependency:
CM5 verdict decides the substrate** — TIME → torus controls plus
equilibrated HEART ensemble graphs if available (geometry, then
shared time: one story); SEPARATION → torus vs expander controls,
asking whether gated revision fragments where thermal dynamics did,
or percolates regardless of substrate geometry. Do not run Exp 3
before the CM5 verdict lands; preregister predictions per substrate
once it does. Secondary candidates if CM5 delays: provenance-signal
stress (correlated witnessing / no latent order — does the fidelity
edge vanish as predicted while percolation persists?), reluctant
holders (revision refusal probability), stricter gate semantics
(revise only reconstructed relations). Also owed: registry entries
for Exp 2/2b and blind-duplicate attestation for
OE-2026-12-13-003 (collective-owned).

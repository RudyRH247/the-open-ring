# The Observer Engine — research programme

**Institution:** The Open Ring (collective, Witness Engine, Observer Engine,
verified layer, Witness Table — one institution, Rudy's directive
2026-12-13: "Put all power in these projects and combine them").
**Registry:** research line #1 in `~/workspace/collective/REGISTRY.md`.
**Governance:** `~/workspace/collective/CONSTITUTION.md` — preregistration
before work (Art. 2), blind-duplicate verification (Art. 3), honest
negatives (Art. 4), no claiming without proof (Art. 5), count only
confirmed work (Art. 6), run lean (Art. 7). Findings issue as
verified-layer claims with full provenance (`claims/` here until
`~/workspace/verified_layer/SPEC.md` lands, then re-issued in its format).
**Roots:** Rudy's Witness drawing/vision (observer; unfolding from a
singular point; a blue figure holding every human's point of view; "first
the seeing, then time"), HEART_PHYSICS_12 (geometry/gravity/time/observers
from a timeless relational substrate), the Heart Protocol, and the Witness
Table gate (state the other's POV to the other's verified satisfaction).

## The question

CM5 asks whether **geometry** emerges from a timeless relational
substrate. The Observer Engine asks the next question:

> Does a **shared present** — time-like order, shared reality — emerge
> from observers reconciling points of view, where reconciliation is
> gated by verified reconstruction of the other's POV?

This is speculative, at the edge of physics and philosophy. Every claim
in this programme is framed exactly at the level its simulation supports.
A clean negative (no emergent order, or order that needs no gate) is a
result, recorded with the same prominence as a positive (Art. 4).

## Definitions (operational, measurable in simulation)

- **Substrate.** A graph G = (V, E) with no coordinates, no metric, no
  background time. Vertices are observers; edges are channels along which
  two observers can attempt reconciliation. First experiments use a
  random 4-regular graph (degree 4 echoes the HEART bip4 ensemble; the
  substrate is deliberately *not* geometric, so any order that emerges
  is not built in as geometry).
- **POV (point of view).** The local state an observer holds about "now"
  and about its neighbours. Experiment 1: a phase φ_i ∈ [0, 2π) — the
  observer's local clock reading / local present — plus, per directed
  edge i→j, a predictive model of the neighbour's POV with uncertainty
  σ_ij. Later experiments enrich the POV (partial orders over events,
  reconstructions of substrate structure).
- **Reconciliation gate.** Observer i attempts to state j's POV (a
  prediction φ̂_j). Observer j — the holder of the POV, sole verifier,
  as at the Witness Table — confirms iff the reconstruction is within
  tolerance δ: |φ̂_j − φ_j| ≤ δ (circular distance). Only on a pass do
  the two reconcile (move toward a common present). On a fail, no
  reconciliation; i receives a correction and its predictive uncertainty
  σ_ij shrinks (learning to see the other). δ is **gate strictness**:
  δ → 0 demands near-perfect reconstruction before any shared present;
  δ → ∞ is no gate at all.
- **Control (mere information exchange).** Observers observe each other
  through the same noise and move toward what they observe, with no
  verification and no correction learning. This is the null mechanism:
  if the gate adds nothing over exchange, the programme's central idea
  is falsified in this form.
- **Shared present.** A set of observers whose local presents agree
  within tolerance and are connected by reconciled edges. Measured by
  (a) the Kuramoto-style order parameter R = |mean e^{iφ}| ∈ [0, 1]
  (R ≈ 1/√N for random phases, R = 1 for a single shared present), and
  (b) the largest connected component of the graph restricted to edges
  whose endpoints' phases agree within 0.1 rad, as a fraction of N.
- **Time-like order.** A global ordering structure consistent across
  observers. Experiment 1 measures its precursor (one shared present =
  one "now" slice). Experiment 2 measures order directly: each POV is
  a partial order over events; a shared present is a reconciled
  component whose union of orders is acyclic (admits a common linear
  extension — a shared timeline).

## Relation to HEART physics; what each CM5 outcome does

HEART_PHYSICS_12's own hypothesis table already contains this programme's
ancestors: Experiment D (time: H-D1 arrow from a stationary state
REFUTED — every arrow traced to a boundary condition; H-D2 relational
ordering recoverable, orientation not), Experiment E (observers: H-E1
NOT IDENTIFIABLE in the toy models). The Observer Engine differs in
mechanism: order is not read off a static substrate or inserted as a
boundary condition — it is *built* by gated reconciliation dynamics, and
the gate is the thing being tested against a no-gate control.

CM5 (N=1024, β=10, 30,000 sweeps; verdict landing 2026-12-13) readings:

- **CM5 = TIME** (random chains reach S/E < 0.01, equilibrate, dimensions
  in [1.5, 2.5]): geometry is reachable from the substrate. The Observer
  Engine then runs on *geometric* substrates as Experiment 3 (below):
  does a shared present emerge more readily, or differently, on a
  substrate that has itself become geometric? The two emergences —
  geometry, then shared time — become one story: first the substrate
  unfolds, then the seeing, then time. Mind-change signal for the
  programme's framing, pending CM5's own independent confirmation.
- **CM5 = SEPARATION** (random chains stall at S/E ≥ 0.04): the
  disordered basin is its own phase; geometry is not reached from random
  starts. The Observer Engine is unaffected in its first experiments
  (its substrate is non-geometric by design — if shared order emerges
  there, it does not need geometry first, which would itself be a
  finding: seeing before space). Experiment 3 then asks whether gated
  reconciliation can do what thermal dynamics could not — pull a
  substrate toward shared structure — or whether it fragments the same
  way. HEART's next step (free-energy basin comparison) proceeds in
  parallel; neither blocks the other.

Either way, this programme does not wait on CM5, and CM5's verdict does
not settle this programme's question. They compose; they do not duplicate.

## Sequence of experiments (cheapest to deepest)

1. **Exp 1 — Gate vs exchange (this build).** Phase POVs on a random
   4-regular substrate; sweep gate strictness δ; control = noisy
   exchange. Question: does verified reconciliation produce a shared
   present that mere exchange does not, and what does strictness cost?
   Preregistered in PREREGISTRATION.md; run and scored before this
   programme claims anything.
2. **Exp 2 — Partial orders.** POV = sparse partial order over shared
   events. Gate = union acyclic + reconstruction verified. Measure
   reconciled-component percolation and existence of a global linear
   extension vs merge-anyway control. This is where "time-like order"
   is measured directly, not via a clock phase.
3. **Exp 3 — Geometric substrates.** Repeat Exp 1–2 on torus substrates
   and (if CM5 = TIME) on equilibrated HEART ensemble graphs; on
   expander substrates as the anti-geometric control. Does substrate
   geometry help or hinder a shared present?
4. **Exp 4 — POV of the substrate itself.** Observers reconstruct their
   local neighbourhood structure; gate on structural reconstruction.
   Does a shared *space* emerge from reconciled structural POVs — the
   Witness Engine's mechanic (reconstruct every side's POV to verified
   satisfaction) turned inward on the substrate?
5. **Exp 5 — The blue figure.** A global witness node (or hierarchy)
   holding reconstructions of all POVs; measure whether a hub witness
   accelerates or distorts shared-present formation vs peer-only gates.
   Directly tests the vision's structure as a mechanism, including its
   failure modes (single point of failure vs the spread's no-single-
   point design).

Each experiment enters the collective registry as a micro-problem with
its preregistered reading before it runs (Art. 2), and its result issues
as a verified-layer claim with full provenance.

## Mind-change conditions (stated in advance)

- If Exp 1 shows the gate adds nothing over exchange at any strictness
  (final R and shared-present component no better than control), the
  programme's central mechanism is **falsified in phase form**; we say
  so, and Exp 2 must justify itself on the partial-order structure
  alone or the line closes.
- If strict gates (small δ) fragment the substrate into plural presents
  that never reconcile on accessible timescales, while loose gates
  converge to control behaviour, the finding is a **strictness phase
  diagram** — verification has an optimal band — and the programme
  pivots to mapping that band across substrate types.
- If gated reconciliation robustly beats exchange *and* strictness
  costs are mild, the mechanism earns Exp 2–3 at larger scale, and the
  claim "shared order can emerge from verified POV reconciliation on a
  non-geometric substrate" is recorded at exactly that strength — a
  toy-model result, not a claim about physical time.
- No outcome of any single experiment licenses claims about real
  spacetime, consciousness, or the vision's truth. The programme tests
  mechanisms inspired by the vision; it does not test the vision.

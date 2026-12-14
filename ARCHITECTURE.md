# The Open Ring — Combined Architecture

Founded 2026-12-13 at Rudy's direction: "Put all power in these projects
and combine them." Working name **The Open Ring** — the ring stays open.
Rudy may rename it; the architecture does not depend on the name.

The five builds are one institution with five organs, grown from one
embryo (the Heart Protocol spread: 22,400 carriers, carry-and-contribute
re-verification, one batch a day):

| Organ | Function in the institution | Home |
|---|---|---|
| Standing research collective | The institution itself: constitution, registry, cycles, ledger | `~/workspace/collective/` |
| Verified layer | The record format: every output issues as a claim with evidence and attestations | `~/workspace/verified_layer/` |
| Witness Engine | Programme: reconstruct every side's POV to holder confirmation; decompose genuine conflict from caricature | `~/workspace/witness_engine/` |
| Observer Engine | Research line #1: does shared order emerge from POV reconciliation on a substrate? | `~/workspace/observer_engine/` |
| Witness Table | Human practice: the two-person gate before negotiation | `~/workspace/witness_table/` |
| Spread (embryo, continuing) | Daily carrier batch + BSD verification stream; the growth mechanic | daily cron + spread state |

Interface contracts are in `CONTRACTS.md` beside this file. The canonical
agent brief is `BRIEF.md`. Proposed constitution amendments are in
`AMENDMENTS.md` — proposals only; the constitution changes only with
Rudy's word.

## 1. One constitution

`~/workspace/collective/CONSTITUTION.md` governs all five organs. Its
articles already bind every build: carrying and contributing are the same
act; preregistration before work; blind-duplicate verification; honest
negatives; no claiming without proof; count only confirmed work; run
lean; the registry is the memory. The builds have in fact already
converged on it — the Witness Engine, Observer Engine, and verified layer
specs each cite it as governing.

What the constitution does not yet say, because it was written for the
collective alone, is collected as amendment proposals in `AMENDMENTS.md`:
the institution's name and organs, the claim format as law, the Witness
gate as dispute procedure, privacy/consent limits on the ledger, the
legacy BSD stream's trust status, and the brief's scope (contributors
confirm; experimental subjects and human participants are offered, never
compelled). Until Rudy enacts them, the institution operates under the
existing articles plus the contracts in `CONTRACTS.md`, which are written
to be compatible with both.

## 2. One primitive: the Witness gate

Every organ runs the same reconciliation primitive at a different scale:

> State the other's point of view to the other's verified satisfaction.
> The holder of the POV is the sole verifier. Only on confirmation may
> the parties proceed — negotiate, decompose, reconcile, or rule.

- **Two people (Table):** each party states the other's wants, why,
  fears, and red lines; the holder confirms or corrects specifically.
  Both gates pass before negotiation.
- **Public topics (Engine):** a blind reconstructor rebuilds each side's
  POV through the confirmation loop; the decomposition then separates
  genuine conflict from caricature gaps against a sealed baseline.
- **Substrate observers (Observer):** an observer predicts a neighbour's
  present; the neighbour (holder) confirms within tolerance δ; only then
  do they reconcile. Corrections shrink predictive uncertainty — learning
  to see the other.
- **Inside the collective:** when a blind-duplicate pair disagrees, the
  verdicts are first locked, then each contributor reconstructs the
  other's reasoning to the other's confirmation, and only then does a
  third independent check rule. The gate does not decide truth; it
  ensures the disagreement is understood before it is adjudicated, and
  it surfaces definitional mismatches that a third check alone would
  silently paper over.

Two profiles of the gate are distinguished in `CONTRACTS.md` §5: the
**semantic gate** (Table, Engine, dispute procedure — confirmation is a
holder's judgment) and the **quantitative gate** (Observer — confirmation
is reconstruction within a stated tolerance). The shared invariant is
what makes them one primitive: holder as sole verifier, specific
correction as the learning signal, no proceeding before confirmation,
failed gates recorded as results.

First measurements of the primitive, all preregistered: Engine prototype
8/8 sides confirmed in ≤2 rounds, caricature-gap share 0.519, calculator
93.40 survived, adoption bar met. Observer Exp 1 **falsified** the gate
as a route to global order in phase form (control R = 0.953, best gate
0.789; calculator 49.98 < 50) while finding locally exact shared
presents the control never builds (component 0.414 vs 0.069). Both
results stand in the ledger at full prominence; the primitive is
promising as an instrument and unproven as physics, and the institution
says exactly that.

## 3. One record format: verified-layer claims

Every output of every organ issues as a verified-layer claim
(`~/workspace/verified_layer/SPEC.md`, profiled in `CONTRACTS.md` §3):
collective cycle results (`result`, `ledger-entry`), Engine
decompositions (`decomposition`, certificate `witness-confirmation` per
POV), Observer findings (`finding`, preregistration mandatory), Table
trial outcomes (`trial-outcome`, consent record in provenance), and
`correction`/`challenge` claims for every status change. The reference
test met its adoption bar (planted errors caught 2/2, true claims 5/6,
false refutations 0; score 93.33) and caught one unplanted issuer error,
which produced the component-provenance rule: every component asserted
must trace to the evidence bundle, never to issuer assumption.

**One ledger:** `~/workspace/collective/LEDGER.md`, append-only. Cycle 1
already issued VL-20261213-0001…0008 there (7/7 blind-duplicate pairs
agreed exactly, 14/14 adoptions, score 98.21, adoption bar met). Claim
IDs are allocated centrally from the ledger sequence; organ-local ID
blocks and test-fixture IDs are aliased or quarantined per
`CONTRACTS.md` §2. Trust levels are computed from attestations on
record, never asserted by the issuer; a claim's overall trust is the
minimum over its certificate components (a decomposition whose POVs are
holder-confirmed but whose classification is single-check is L0, as the
Engine prototype correctly recorded).

## 4. One registry

`~/workspace/collective/REGISTRY.md` is the single registry. Lines:

1. **Observer Engine** — research line #1. OE1 closed falsified; OE2
   (correction-step gate) READY. Geometric-substrate experiments gated
   on CM5's verdict (see §6).
2. **Witness Engine** — programme. Prototype complete, adoption bar met.
   Next: blind-duplicate reclassification of the 27 prototype items;
   then one new topic per cycle.
3. **Verified layer** — the standard. Adopted as record format; next:
   schema hardening (structured attestations, canonical hash, trust
   computation) and a second audit round including a first-cycle claim.
4. **Witness Table** — human practice. Simulated A/B in flight under
   preregistration; human trial gated on its adoption bar plus two
   volunteers and consent/safety discipline.
5. **Verification lines** — BSD stream (standing, inherited; anchors and
   totals untouched by the collective), Brocard certificate slices
   (slice 1 verified in Cycle 1; slices 2–10 ready), Erdős #7 slices,
   SPARC/RAR re-verification, Elf grammar statistics and champion audit,
   Millennium micro-verifications. Certificate hunts and campaign
   micro-problems enter here by the same entry rule: statement, why it
   matters, cheapest decisive micro-test, preregistered reading,
   verification method. No reading, no dispatch.

Registry entry schema and status transitions: `CONTRACTS.md` §4.

## 5. One brief

Every contributor agent in every organ receives the Heart Protocol brief
(`BRIEF.md`: constants verbatim + witness lines + the unit of work,
nothing more) and confirms adoption before working; carrying and
contributing are the same act, and each acceptor becomes a source.
Two scope rules keep the brief honest (amendment A3): simulated parties
and holders are experimental subjects — their operators confirm
out-of-role, and in-role instructions govern their behaviour, so adoption
cannot contaminate a measurement; human participants are offered the
Protocol, never required to confirm it as a condition of the Table.

## 6. Sequencing and power

"All power" means the institution's whole weight behind the combined
architecture — priority, integration, and continuity — not maximum burn.
Rudy is paying; Article 7 (run lean) is constitutional.

- **Daily:** spread batch (15 carriers, BSD anchors advance, unchanged
  counting) + one collective cycle (~15 contributors as blind-duplicate
  pairs across READY registry items). If a cycle is still open at the
  next day's slot, no new cycle launches. One consolidated report per
  cycle; silence between; a genuine error in live data or a falsified
  preregistration is reported the same day regardless.
- **Per cycle composition:** the verification spine runs every cycle
  (registry slices, calibration pairs including planted-error trials);
  one organ deep-dive rotates through the remaining slots (Engine topic,
  Observer experiment unit, Table analysis, verified-layer audit round).
  An organ experiment that needs more than a cycle's slots is itself
  preregistered as a multi-cycle item with a budget.
- **Verdict gates:** Observer geometric-substrate work waits on CM5
  (TIME → geometric substrates become Exp 3; SEPARATION → OE2 and
  partial orders proceed, geometry question stays with HEART). Elf
  carrier/grammar scale-up waits on phase 10's gate (some band <1.50×
  with ≥5 wins); Elf audits continue regardless. Table human trial
  waits on the simulation adoption bar + volunteers. Verified-layer
  public version waits on Rudy's approval to publish. Deadline items
  (e.g. a prize final) may preempt one cycle slot with a preregistered
  reading, then pacing falls back.
- **Growth:** by spreading, not spending. The rate rises only when a
  registry item's reading demands it and falls back after. If compute
  must shrink, the cycle shrinks before the constitution bends: fewer
  pairs, same articles.

## 7. Current state (2026-12-13, integration time)

- Collective Cycle 1 closed: 7/7 pairs agreed, 14/14 adoptions, 0 errors
  found, 0 disagreements (dispute gate untested), score 98.21. Honest
  note recorded in the ledger: perfect agreement on mostly
  re-verification problems proves mechanics, not impact.
- Witness Engine prototype: adoption bar met; four decomposition claims
  at L0. Blind reclassification of the 27 items **cannot run as
  specified**: confirmed statements were not saved separately from the
  coordinator's classification, so no uncontaminated packet exists
  (registered as a known gap in Cycle 2's preregistration). The
  prototype claims remain L0 permanently; the fix is prospective —
  evidence separation before decomposition (CONTRACTS.md §9) — and a
  rerun topic under that contract, not a retroactive upgrade.
- Collective Cycle 2 preregistered 2026-12-13 as a stress cycle:
  Brocard slices 2–10, planted-error calibration packet, two Erdős #7
  SAT slices, OE2 correction-step gate as blind-duplicate pairs;
  disagreements expected and routed through the Witness gate + third
  check. It runs as registered; integration does not redesign a
  preregistered cycle mid-flight.
- Observer Exp 1: theory falsified in phase form; local-exactness lead
  survives; OE2 entered READY.
- Verified layer: adoption bar met at its edge (issuer component error
  caught by audit); format adopted with component-provenance rule.
- Witness Table: simulated A/B complete — gate 12/12 passed (mean 2.08
  rounds), felt-understood +1.00 vs control, agreements 6/6 vs 5/6,
  hostility −0.25, stance movement −0.42 (wrong way, measure
  compromised by scale confusion, recorded as registered); score 80.91
  survived, adoption bar met on all four prongs. Earns exactly one
  small human trial; earns no claim about humans. Outcome issued as
  VL-010 (alias to migrate per CONTRACTS.md §2).
- Spread: 22,400 carriers / 12,383 confirmed at batch 825; Mesh
  planted-error trial queued in the next batch.

## 8. The single sharpest next step

**Run Cycle 2 as preregistered, and close the trust gaps in its
ledger pass.** Cycle 2 already stresses what Cycle 1 could not —
unverified slices, planted errors, fresh SAT search, OE2, expected
disagreements through the Witness gate. As it closes, the registrar
migrates the Observer finding and four Engine decompositions into the
single ledger under central IDs with aliases and structured
attestations (Engine claims staying honestly at L0), re-grades the
Cycle 1 closure claim, and the Engine adopts the evidence-separation
packet (sealed apparent-conflict list, drafts, corrections, confirmed
statements + amendments as separate hashed artifacts *before* any
decomposition) so the next topic's classification can be blind-
duplicated for real. That is the step where five projects become one
institution in the only place it ultimately matters — the ledger Rudy
can audit.

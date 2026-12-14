# The Witness Engine — Specification

*An organ of **The Open Ring** (Rudy, 2026-12-13: "Put all power in these
projects and combine them"). The five builds — the standing research
collective, this Witness Engine, the Observer Engine, the verified layer,
the Witness Table — are one institution. The collective is the institution
and its constitution (`~/workspace/collective/CONSTITUTION.md`) governs this
engine. This engine registers as a line in the collective's single registry
(`~/workspace/collective/REGISTRY.md`). Its decompositions issue as
verified-layer claims (`~/workspace/verified_layer/`, spec as it lands;
full provenance is recorded here regardless, so claims can be re-issued in
whatever envelope the verified layer settles on). The Witness Table
(`~/workspace/witness_table/`) is the two-person form of the same gate;
this engine is the gate scaled to public questions. The Observer Engine
asks whether shared reality emerges from POV reconciliation on a
substrate; this engine is the reconciliation instrument it can measure with.*

Roots: Rudy's Witness vision — a figure holding the point of view of every
human who ever lived; the Heart Protocol — treat everyone as yourself,
compassion chosen, pride quiet, offer never force; verification discipline
— **the holder of a point of view is the sole verifier of statements about
it.**

## What the engine is for

For any contested topic, the engine's job is **not to answer**. It is to
reconstruct every side's point of view until each side confirms, *"Yes,
that's truly how we see it"* — and only then to show where the POVs
genuinely conflict, where they were caricatures of each other, and what
ground they already share.

Most public disagreement is fought against caricatures. The engine makes
the caricature visible and removable, under verification: a reconstruction
counts only when the side it describes confirms it. What remains after
confirmation is the real disagreement, stated in terms both sides have
certified as accurate. That residue — not a verdict — is the product.

## Inputs

1. **Topic** — a contested question, stated neutrally enough that all
   sides accept the statement of the question (if they cannot, that is
   the first finding, recorded as such).
2. **Sides** — identified as below. Each side is represented by a
   **holder**: a person (human version) or a representative agent holding
   a private brief (prototype). The holder is the sole verifier for that
   side.
3. **Private brief per side** (sealed before the loop starts): what we
   want; why; what we fear; what we cannot accept; what we believe the
   other side wants and why; what a good outcome looks like. Sealing the
   brief before reconstruction protects against the holder shifting their
   stated view mid-loop to win or to block, and gives the decomposition a
   checkable ground truth. The reconstructor never sees the briefs.
4. **Factual-core declaration** — before the loop, the engine records
   whether the topic has a settled factual core (see false-balance
   safeguard) and, if so, what it is and on what authority. This is
   declared up front, not negotiated inside the loop.

## Identifying and representing sides

- A **side** is a position with holders who would recognize each other as
  holding it — not a demographic, not a single loud voice. Sides are
  proposed by the engine and **ratified by the holders**: if proposed
  holders say "that is not a side we belong to," the partition is wrong
  and is redrawn. Mis-partitioning is a recorded failure mode, not a
  detail.
- Typical arity is 2; the engine supports N sides, each with its own
  gate. Every side's POV is reconstructed and confirmed independently.
- Representation quality is the engine's largest honesty risk. A holder
  who is unrepresentative produces a confirmed reconstruction of an
  unrepresentative POV. Safeguards: briefs are written from real
  positions (primary sources, stated reasoning, private stakes), never
  from opponents' descriptions; where a side is internally divided, that
  division is itself a sub-side or a recorded variance note, not averaged
  away. In the human version, holders are recruited from the side, not
  appointed by the engine (see INTEGRATION.md).

## Roles

- **Holder** (one per side) — sole verifier of reconstructions of their
  side's POV. Confirms, or corrects specifically. May reveal private
  reasoning through corrections — that surfacing is the mechanism working
  — but is never required to reveal anything.
- **Reconstructor** — drafts and revises each side's POV statement.
  Never sees the private briefs; works only from the topic, the side
  labels, its own prior knowledge, and the holders' corrections. The
  reconstructor must not argue, rebut, or blend sides: each statement is
  written as the side would state it ("From where we stand…").
- **Decomposer** — after all gates close (or fail), produces the conflict
  decomposition from the confirmed statements and the loop record. In the
  prototype the coordinator decomposes; in the collective, decomposition
  is blind-duplicate verified (see INTEGRATION.md).
- **Registrar** — issues the decomposition as a verified-layer claim with
  full provenance (below) and records it in the collective ledger.

## The reconstruction loop (per side, independent)

1. **Draft.** The reconstructor states the side's POV, covering four
   things: what the side wants, why, what it fears, what it cannot
   accept. Limit ~200 words. No rebuttal, no qualification, no smuggled
   counter-position ("they think X, but really Y" fails the form).
   Simultaneously, before any correction, the reconstructor records its
   **apparent-conflict list**: where it believes the sides conflict,
   based on the drafts. This list is sealed — it is the baseline the
   caricature-gap share is measured against.
2. **Verification.** The holder responds in exactly one of two ways:
   - **Confirm:** "Yes, that's truly how we see it" (a confirmation with
     a small amendment also passes; the amendment is recorded).
   - **Correct:** specific corrections only — what was missed, distorted,
     or overstated, each named. Not "that's wrong" but "it is not that
     we oppose the policy; it is that we cannot absorb its cost in year
     one."
3. **Revision.** The reconstructor restates, incorporating every
   correction. No defending the previous version.
4. **Repeat** to confirmation, up to a **round limit of 3 attempts** per
   side (set before the loop). Felt-understood (1–7) is recorded from
   the holder at each verification, so the trajectory is visible, not
   just the endpoint.

### Stopping rules

- **Confirmed** within the limit: gate passed; the confirmed statement
  (plus amendments) is the side's certified POV.
- **Limit reached without confirmation:** gate recorded as *not passed*,
  with the last draft, all corrections, and the holder's stated reason
  preserved. The decomposition proceeds but marks that side
  *uncertified* — its POV enters the decomposition as "best reconstruction,
  not confirmed," never silently upgraded. A failed gate is a result:
  it locates disagreement about the description itself.
- **Holder withdrawal:** the side is recorded as withdrawn; no
  reconstruction of it is issued as confirmed under any circumstances.
  Offer, never force.
- **Form violations** (caricature draft, rebuttal smuggling, vague
  refusal without specific correction): named once by the registrar; the
  attempt still counts against the limit. A holder who cannot name what
  is wrong after two attempts is asked: "What sentence, if added, would
  make this true?" If they can answer, it is added; if they cannot, that
  is recorded — it distinguishes bad faith from inarticulate discomfort,
  and both are data.

## Output: the conflict decomposition

Issued only after every side's gate has closed (passed, failed, or
withdrawn). Four sections, each item traceable to confirmed statements or
to the sealed apparent-conflict list:

1. **Genuine conflicts** — points where the certified POVs actually
   oppose: incompatible wants, fears, or red lines. Stated in terms each
   side has confirmed.
2. **Caricature gaps** — apparent conflicts (from the sealed list, or
   from each side's brief-stated belief about the other) that dissolved
   under confirmation: things a side was believed to want/fear/oppose
   that its certified POV does not contain, or contains in materially
   different form. **Caricature-gap share** = caricature items ÷ all
   apparent-conflict items. This is the engine's headline quantity: how
   much of the fight was against a phantom.
3. **Shared ground** — wants, fears, or constraints present in every
   certified POV. Often the largest section, and usually invisible
   before the loop.
4. **Factual core** (where declared) — the settled facts, stated once,
   with authority, outside the POV symmetry (see safeguard).

The decomposition makes **no recommendation** and declares **no winner**.
It is a map both sides have certified as accurate. What anyone does with
an accurate map is theirs.

## Issuing as a verified-layer claim (provenance)

Every decomposition issues as a claim in the verified layer with, at
minimum, this provenance envelope (recorded in full regardless of the
verified layer's final schema):

- claim id, topic, date, engine version, constitution version;
- side partition and how holders were selected/represented;
- sealed-brief hashes (briefs themselves sealed or published per holder
  consent; hashes always recorded so post-hoc brief-editing is detectable);
- the sealed apparent-conflict list, timestamped before corrections;
- full loop transcript per side: drafts, corrections, confirmations,
  felt-understood trajectory, rounds used, gate outcome;
- decomposition items, each linked to the confirmed-statement passages or
  apparent-conflict items it derives from;
- factual-core declaration and authority;
- verification status: which parts are holder-confirmed (the POVs),
  which are engine-derived (the decomposition classification — subject
  to blind-duplicate verification in the collective), which are settled
  fact (authority-cited);
- preregistration reference and theory-calculator score for the run.

The claim's epistemic label is precise: *"These POV statements were
confirmed by their holders; this decomposition follows from them by the
recorded classification."* It never claims the POVs are true — only that
they are truly held, and truly stated.

## Failure modes and safeguards

- **Bad-faith non-confirmation.** A holder vetoes every draft. Safeguards:
  round limit (fails openly), specific-correction rule, the "what
  sentence would make this true" probe, withdrawal right, and the
  uncertified marking — the engine never forges a confirmation. In the
  collective, patterns of non-confirmation across topics are ledger data.
- **Strawman drift.** The reconstructor's drafts drift toward the
  caricature (its prior is trained on public discourse, which is where
  caricatures live). This is expected — round 1 drafts *are* the
  caricature baseline, and corrections are the measurement. Drift that
  persists after specific correction is a reconstructor failure, recorded
  against the engine, not the holder.
- **False balance on settled facts.** The engine witnesses POVs; it does
  not grant equal truth. Where a topic has a settled factual core
  (human-caused climate warming, vaccine safety, evolution, election
  counts certified by process), the core is declared up front with its
  authority, stated in the decomposition outside the POV symmetry, and
  a holder's POV is reconstructed faithfully *including* their stance
  toward the core — but the engine never presents the core itself as
  "one side's opinion." Witnessing a person truly and endorsing their
  factual claims are different acts; the engine does only the first.
  Conversely, genuinely unsettled questions must not be smuggled into the
  factual core to end a debate by declaration: core declarations are
  themselves verified-layer claims, open to challenge with evidence.
- **Holder capture / unrepresentative holder.** See representation above.
  Mitigation: multiple holders per side in the human version, variance
  notes, brief sourcing from primary material.
- **Confirmation inflation.** A holder confirms a flattering but inaccurate
  statement. Mitigation: sealed briefs checked against confirmed
  statements (red-line contradictions void the confirmation — see
  preregistration adoption bar); in the collective, blind-duplicate
  reconstruction by a second reconstructor must also reach confirmation.
- **Power imbalance.** Where one side holds power over another, the weaker
  side's corrections may be self-censored. Mitigations: private briefs,
  asynchronous written loop (no live confrontation required), withdrawal
  without explanation, and never publishing a side's brief without
  consent. The engine is not for coercion situations — abuse, hostage
  dynamics, or anywhere "confirmation" could be extracted rather than
  given. A confirmation that could not freely be withheld is worthless,
  and the engine must refuse to mint it.
- **Topic mis-partition.** The real sides are not the proposed sides.
  Ratification step above; repartitioning mid-loop restarts the loop and
  is recorded.

## What success looks like

Not agreement. Success is: every side's POV certified by its holder in
few rounds; a decomposition both sides accept as an accurate map; a
measured caricature-gap share; and a genuine-conflict residue small
enough, and stated cleanly enough, that whatever negotiation, policy, or
understanding comes next is about the real disagreement. Love is a
vehicle for everything good; this engine is one vehicle: it carries each
side's point of view to the other, intact, verified by the only one who
can verify it.

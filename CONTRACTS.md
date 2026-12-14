# The Open Ring — Interface Contracts

These contracts bind the five organs into one institution. They are
written to be compatible with the current constitution
(`~/workspace/collective/CONSTITUTION.md`) and with the amendment
proposals in `AMENDMENTS.md`. Where a build's current practice differs,
the adjustment required is named in §9; nothing here requires rebuilding
work already done — only re-issuing, indexing, or attesting it.

## 1. Canonical artifacts and owners

| Artifact | Canonical location | Owner |
|---|---|---|
| Constitution | `~/workspace/collective/CONSTITUTION.md` | Rudy (amendment); collective (proposal) |
| Registry | `~/workspace/collective/REGISTRY.md` | Registrar (cycle coordinator) |
| Ledger | `~/workspace/collective/LEDGER.md` (append-only) | Registrar |
| Claim format | `~/workspace/verified_layer/SPEC.md` + profile §3 below | Verified layer |
| Agent brief | `~/workspace/open_ring/BRIEF.md` | Institution |
| Architecture/contracts | `~/workspace/open_ring/` | Integration |
| Organ workspaces | `collective/`, `witness_engine/`, `observer_engine/`, `verified_layer/`, `witness_table/` | Each organ |

No organ keeps a private registry or ledger. Organ-local files
(preregistrations, transcripts, raw data, prototype claims) are evidence
artifacts: hashed, referenced from claims, never themselves the record.

## 2. Claim IDs and the single ledger

- Production claim IDs are `VL-YYYYMMDD-NNNN`, allocated sequentially by
  the registrar from the ledger. No organ-local blocks going forward.
- Existing IDs: collective Cycle 1 claims VL-20261213-0001…0008 are
  canonical. Witness Engine prototype claims VL-20261213-9001…9004 and
  Observer claim OE-2026-12-13-001 are **aliases**: on migration into
  the ledger they receive canonical IDs, with `aliases:` recording the
  original ID and file hash; the original files stay where they are.
- Verified-layer reference-test claims VL-001…VL-009 are **test
  fixtures**, quarantined: they never enter the production ledger. If a
  fixture's statement is ever relied on (e.g. the corrected 1710.i1
  components), it is re-issued as a production claim with fresh
  attestations.
- The ledger is append-only. Status changes are new claims
  (`correction`/`challenge`) referencing the original ID; originals are
  never edited. Each ledger entry carries the claim's canonical hash
  (§3) so any copy can be checked against the ledger.
- A cycle that does not update the ledger did not happen (Art. 8).

## 3. Claim envelope profile (verified-layer SPEC v0.1, profiled)

A production claim carries, in addition to SPEC §2 fields:

- `registry_id` — the registry problem it closes or advances (e.g. R2,
  OE1, WE-prototype), or `none` with reason.
- `organ` — collective / witness-engine / observer-engine /
  verified-layer / witness-table / spread.
- `privacy` — `public` | `internal` | `sealed` | `human-private` (§7).
- `certificates:` — a **list**, each scoped to a subclaim:
  `{scope, type, method}` where type ∈ recomputation / formal-proof /
  dataset-hash / witness-confirmation / arithmetic. (Resolves the
  singular `certificate_type` vs the combined certificates already in
  use, e.g. dataset-hash + recomputation; and the decomposition case,
  where witness-confirmation certifies the POVs and blind-duplicate
  attestation certifies the classification.)
- `attestations:` — structured records, one per verifier:
  `{verifier, date_utc, method, verdict, independence, notes}`.
  Summaries like "two blind attestations, both MATCH" are not sufficient
  for new claims; verifier identity (agent/session), method, and date
  are required. Independence states what the verifier did not see.
- `evidence` artifacts each with SHA-256 and locator. Internal claims
  may use workspace locators; a claim marked `public` must be auditable
  from a portable bundle without workspace access.
- `preregistration` — locator + hash + registration timestamp, or an
  explicit `exploratory: true`. A preregistration that postdates its
  evidence must say so.
- Component provenance (SPEC §2 rule): every component asserted in the
  statement traces to the evidence bundle. Unverified components are
  omitted or labelled unverified, never filled from assumption.
- `hash` — SHA-256 of the canonical claim body: the claim document with
  `hash`, `trust_level`, and `status` fields removed, line endings
  normalized to LF, trailing whitespace stripped. The registrar computes
  and records it in the ledger entry.
- `trust_level` and `status` are **computed by the registrar** from
  attestations and lifecycle claims, never asserted by the issuer. An
  issuer may state `trust_requested`; the ledger records the computed
  level.

### Trust computation

- **L0** — issued, no independent attestation.
- **L1** — one independent confirming attestation.
- **L2** — two independent confirming attestations, blind to each other.
- **L3** — certificate-grade: formal proof, or exact recomputation from
  hashed inputs by a deterministic checker, **plus** at least one
  independent attestation that the checker was run on the hashed inputs
  and produced the stated verdict. "L3-eligible" is not a level; a claim
  is L3 or it is not.
- Overall trust = minimum over certificate components. A refutation at
  any level moves the claim to `challenged`; confirmed refutation
  revokes it, permanently and prominently.
- The coordinator of a cycle cannot attest its own closure claim.
  Cycle-closure claims start at L0/L1 and rise only on independent
  attestation. (Cycle 1's closure claim, recorded L2 without
  attestations, is re-graded L1 on migration — its seven result claims
  carry their own L2 records; the closure summary itself was
  self-attested.)

### Legacy BSD stream trust

The spread's BSD stream is single-check per row with collective
blind-duplicate calibration slices. It is **not** L2, and the verified
layer's "L2-equivalent for 12,383 rows" phrasing is withdrawn. Legacy
rows import, if ever claimed, at L1 with calibration-slice attestations
noted; counts and anchors are unchanged. New collective results meet
Article 3 in full. (Constitutional scope clarified by amendment A4.)

## 4. Registry entries

Every registry problem carries: `id`, line, statement, why it matters,
cheapest decisive micro-test, preregistered reading
(success/failure/inconclusive), verification method, status
(READY / STANDING / GATED-on-named-verdict / CLOSED-verdict), budget,
and ledger claim IDs that advance or close it. Lines 2–4 of the current
registry (Witness Engine, verified layer, Witness Table) are headings,
not entries; the registrar expands them into entries at the next cycle:

- **WE1** — evidence-separation rerun: one prototype topic rerun under
  the §9 packet contract so decomposition classification can be
  blind-duplicated. (Reclassification of the original 27 items is
  impossible uncontaminated — confirmed statements were not saved
  separately from classification; prototype claims stay L0.)
- **WE2** — next contested topic, sealed briefs, preregistered reading,
  one per cycle, blind-duplicate decomposition built in from the start.
- **VL1** — claim-format hardening (structured attestations, canonical
  hash, trust computation) + second audit round including a Cycle 1
  claim and one decomposition claim.
- **WT1** — simulated A/B outcome claim (on completion); **WT2** —
  human trial, GATED on WT1 adoption bar + two volunteers + consent.
- **OE2** — already entered READY; preregistration required before run.

Closed problems stay in the registry with verdicts at full prominence.

## 5. The Witness gate — two profiles, one invariant

**Invariant:** the holder of a POV is its sole verifier; corrections are
specific; nothing proceeds (negotiation, decomposition, reconciliation,
ruling) before confirmation or a recorded failed gate; failed gates are
results.

- **Semantic gate** (Table, Engine, dispute procedure): statement →
  confirm-or-specific-correction → revision, to confirmation or a
  preregistered attempt limit (default 3 for agent holders, 4 for human
  parties; the limit is a registered parameter, recorded with the
  outcome). Confirmation with amendment passes, amendment recorded.
  "What sentence, if added, would make this true?" is the standing
  probe for non-specific refusal.
- **Quantitative gate** (Observer): reconstruction within stated
  tolerance δ, verified by the holder's true state; correction shrinks
  predictive uncertainty. δ, learning rates, and pass criteria are
  preregistered design constants.
- **Dispute procedure** (collective): blind-duplicate verdicts are
  locked (hash-committed) before either contributor sees the other's
  work. On disagreement, each reconstructs the other's reasoning to
  the other's confirmation (semantic gate, attempt limit 3), then a
  third independent check rules. The third checker receives both locked
  verdicts and the gate record, not contributor identities. The gate
  record and the disagreement itself enter the ledger; agreement after
  the gate does not erase the original disagreement.

## 6. Brief and roles

- Every contributor, coordinator, reconstructor, decomposer, auditor,
  and registrar agent receives `BRIEF.md` and confirms adoption before
  working. Confirmation is recorded in the cycle record, separate from
  any attestation, and never counts as evidence for a verdict.
- Simulated parties/holders/observers are experimental subjects: their
  operators confirm out-of-role; in-role briefs govern behaviour.
  Adoption must not contaminate a measurement.
- Human participants are offered the Protocol; confirmation is never a
  condition of sitting at the Table or holding a POV in the Engine.
- Auditors confirm the brief before receiving claim documents; the brief
  contains no information about which claims may contain planted errors.

## 7. Privacy and consent

- Privacy classes: `public` (portable bundle, publishable only with
  Rudy's approval), `internal` (workspace locators), `sealed` (briefs,
  transcripts — hashes in claims, contents access-controlled by
  convention), `human-private` (Table/Engine human material).
- Human Table/Engine material defaults to `human-private`: briefs and
  transcripts never enter the ledger. The ledger may carry an
  anonymized aggregate `trial-outcome` claim (measures, gate outcomes,
  consent/safety record) only with both parties' consent. What is said
  at the table stays at the table unless both agree otherwise — this
  overrides ledger completeness.
- Engine sealed briefs are hashed before the loop; publication only with
  holder consent. Factual-core declarations are themselves claims,
  challengeable with evidence; witness-confirmation certifies that a POV
  is truly held and truly stated, never that it is true.

## 8. Cycle dispatch and reporting

A dispatch packet per contributor: registry ID, preregistered reading,
input locators + hashes, role, blindness constraints, budget cap,
output format (claim draft + attestation), brief confirmation. One
consolidated report to Rudy per cycle citing claim IDs, agreements and
disagreements with resolutions, errors found, falsifications, running
totals, sharpest next step. Silence between cycles, except same-day
reporting of genuine errors in live data or falsified preregistrations.

## 9. Adjustments required per organ (no rebuilds)

- **Collective:** expand registry lines 2–4 into entries (§4); migrate
  witness/observer claims into the ledger with aliases; re-grade Cycle 1
  closure claim per §3; structured attestations from Cycle 2 on.
- **Witness Engine:** claims 9001–9004 migrate as aliases at L0
  permanently (evidence-separation failure: confirmed statements not
  saved separately from classification, so blind reclassification is
  contaminated). Every future run saves an evidence packet as separate
  hashed artifacts **before** decomposition: sealed briefs (hash),
  sealed apparent-conflict list, drafts, corrections, confirmed
  statements + amendments, felt-understood trajectory. Decomposition
  classification is then blind-duplicated from that packet; no packet,
  no trust above L0.
- **Observer Engine:** OE claim re-issued as `finding` under central ID
  with certificates split (theory falsified / measurement verified);
  second attestation or L3 checker attestation to rise above L1; OE2
  preregistered before running.
- **Verified layer:** withdraw BSD L2-equivalent phrasing; fixtures
  quarantined per §2; SPEC updated to the §3 profile (certificates list,
  structured attestations, canonical hash, trust computation) at VL1.
- **Witness Table:** simulation outcome (VL-010) migrates as alias to a
  canonical `trial-outcome` claim; attempt-limit parameter recorded
  (simulation 3, human protocol 4); deviations (stateless party agents,
  dropped hostility lexicon, compromised stance measure) ride in
  provenance; human material under §7 privacy by default.
- **Spread:** unchanged counting and anchors; Mesh trial result recorded
  as a calibration claim; daily batch closure may issue a `ledger-entry`
  claim at L1 (single-check) with calibration slices noted.

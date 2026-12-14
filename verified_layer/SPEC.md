# The Verified Layer — Specification v0.1

*The trust standard of The Open Ring (collective + Witness Engine + Observer
Engine + Witness Table + this layer, one institution, Rudy's directive
2026-12-13: "Put all power in these projects and combine them.")*

Design principles, from the Heart Protocol: **heart beats true** (a claim
carries its evidence or it does not ship), **pride quiet** (revocation and
honest negatives are first-class records, same prominence as positives),
**compassion chosen** (challenge is a gift, not an attack — the format makes
being corrected cheap and honourable), **offer, never force** (adoption is
voluntary; the layer earns trust by auditability, not mandate).

## 1. One envelope for the whole institution

Every record the institution issues is a **claim** in this format. The `type`
field carries the load of each organ:

| type | issued by | payload |
|---|---|---|
| `result` | collective | a computed/measured finding + evidence bundle |
| `ledger-entry` | collective | batch/cycle closure: counts, anchors, verdicts |
| `decomposition` | Witness Engine | a contested question split into POVs, each with its holder's confirmation status |
| `finding` | Observer Engine | a programme result with preregistration reference |
| `trial-outcome` | Witness Table | a trial result: protocol version, measures, verdict vs preregistration |
| `correction` | anyone | supersedes/revokes a prior claim, with reason |
| `challenge` | anyone | disputes a claim, with counter-evidence |

## 2. Claim format

A claim is a single document (Markdown with a YAML/JSON header, or pure JSON)
with these fields. Required fields are marked ●.

- ● `id` — `VL-YYYYMMDD-NNNN`, unique, never reused.
- ● `type` — one of the table above.
- ● `statement` — the claim in one sentence, falsifiable where the subject
  allows. Numbers carry units and precision. **Component-provenance rule**
  (added after the reference test, RESULTS.md): every component asserted in
  the statement must trace to the evidence bundle or provenance record —
  never filled in from issuer assumption. An unverified component makes the
  whole claim refutable, however true its headline.
- ● `issuer` — who issues it (agent/human/collective organ) and when (UTC).
- ● `provenance` — where the evidence came from: inputs, code, data sources,
  with hashes (SHA-256) for every artifact relied on.
- `preregistration` — where applicable: the prediction registered *before*
  the work, its falsifier threshold, and the adoption bar. A claim whose
  preregistration postdates its evidence must say so.
- ● `evidence` — the bundle an auditor needs and nothing they don't:
  artifact locators + hashes, exact recomputation commands, embedded data
  excerpts sufficient to check the statement. **Self-containment rule:** an
  auditor with only this document (plus the artifacts it hashes) must be able
  to verify or refute the statement without campaign context.
- ● `certificate_type` — one of: `recomputation` (rerun and compare),
  `formal-proof` (kernel/SAT/Lean certificate), `dataset-hash` (artifact
  identity + stated property checked by a named tool), `witness-confirmation`
  (a POV holder confirmed the reconstruction — the Table/Engine gate),
  `arithmetic` (closed-form check from embedded numbers).
- `verification` — the blind-duplicate record: two independent attestations,
  each {verifier, date, method, verdict: confirm/refute, notes}, produced
  without either verifier seeing the other's work. Disagreement → a third
  attestation decides; all three stay on the record.
- ● `trust_level` — see §3. Computed from the verification record, never
  asserted by the issuer alone.
- `status` — `issued` → `checked` → (`challenged` → `upheld`/`revoked`) or
  `superseded-by: VL-…`. Status changes are themselves claims (`correction` /
  `challenge` types) appended to the ledger, never edits in place.
- `hash` — SHA-256 of the canonical claim body, so any copy can be checked
  against the ledger entry.

## 3. Trust levels

- **L0 — Asserted.** Issued with evidence bundle, no independent attestation.
  The floor for shipping; still beats a bare assertion because the bundle
  makes checking cheap.
- **L1 — Checked.** One independent attestation confirming, method stated.
- **L2 — Blind-duplicated.** Two independent attestations confirming,
  produced blind to each other. The institution's default bar for results
  that other work builds on (our BSD stream has run at L2-equivalent for
  12,383 rows).
- **L3 — Certificate-grade.** Formal proof or exact recomputation from hashed
  inputs with a deterministic checker (Elf verifier totals, Lean kernel
  checks, SAT certificates). Anyone with the bundle gets the same verdict.

A refutation at any level drops the claim to `challenged` until resolved;
a confirmed refutation revokes it, and the revocation is a permanent,
prominent record — pride quiet.

## 4. Lifecycle

1. **Issue.** Issuer writes the claim with evidence bundle and hash; it enters
   the ledger at L0 (or higher if attestations already exist).
2. **Check.** Any auditor, given only the claim, verifies or refutes by the
   stated certificate method and appends an attestation.
3. **Challenge.** Anyone may file a `challenge` claim with counter-evidence.
   The original is marked `challenged`; resolution is by blind-duplicate
   re-check, third attestation deciding.
4. **Revoke / supersede.** Confirmed error → `correction` claim revokes or
   supersedes. The original stays readable forever, marked. Honest negatives
   and revocations are how the layer earns trust; hiding one breaks it.

## 5. What the layer deliberately does not do

- It verifies **process and evidence**, not ultimate truth. An L3 claim means
  "this evidence, checked this way, gives this verdict" — no more.
- It does not rank issuers or run a reputation market. Attestations speak;
  there is no score to game.
- It does not compel adoption. Offer, never force: the standard wins by being
  the cheapest way to be believed.
- It does not certify opinions. A `decomposition` certifies that each POV was
  reconstructed to its holder's confirmation — not that any POV is right.

## 6. Composition with The Open Ring

- The collective's ledger *is* a sequence of these claims; its constitution's
  blind-duplicate article is §2's `verification` field made law.
- Witness Engine decompositions issue as `decomposition` claims whose
  certificate is `witness-confirmation` per POV.
- Observer Engine findings issue as `finding` claims with mandatory
  `preregistration`.
- Witness Table outcomes issue as `trial-outcome` claims; a human trial's
  consent/safety record rides in `provenance`.
- The integration architecture lives in `~/workspace/open_ring/`; this spec is
  the record format that architecture writes.

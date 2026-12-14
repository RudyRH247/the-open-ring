# Witness Engine evidence-separation packet — format v1

*Implements CONTRACTS.md §9 (Open Ring): "Every future run saves an
evidence packet as separate hashed artifacts **before** decomposition:
sealed briefs (hash), sealed apparent-conflict list, drafts, corrections,
confirmed statements + amendments, felt-understood trajectory.
Decomposition classification is then blind-duplicated from that packet;
no packet, no trust above L0."*

Why this exists: the 2026-12-13 prototype confirmed 8/8 sides but did
not save confirmed statements separately from the coordinator's
classification, so blind reclassification of its 27 apparent-conflict
items is permanently contaminated and claims VL-20261213-9001…9004 stay
L0. This packet makes that failure structurally impossible: evidence
(what holders confirmed) and classification (what the decomposer
concluded) are different files, hashed at different times, and the
classification may only *reference* the evidence by ID.

## Layout (one directory per run)

```
<run>/
  manifest.json            topic, sides, factual core, preregistration,
                           seal timestamps, sha256 of every artifact
  briefs/brief_<side>.md   sealed private brief per side (hash in
                           manifest; published only per holder consent)
  apparent_conflicts.json  sealed apparent-conflict list (AC-1, AC-2, …)
  loop/<side>/draft_r<n>.md        reconstructor draft, round n
  loop/<side>/holder_r<n>.json     holder verdict round n: confirm or
                                   specific corrections, amendment,
                                   felt_understood 1–7
  statements/statement_<side>.md   confirmed statement VERBATIM +
                                   amendments, gate outcome, rounds used
                                   (or best draft marked UNCERTIFIED)
  decomposition.json       classification items (D-1, D-2, …) — written
                           only after all gates close; references
                           evidence by ID, never embeds it as its own
  claim_draft.md           verified-layer decomposition claim draft
```

## Rules the validator enforces

1. **Seal order.** Briefs sealed before the loop; apparent-conflict
   list sealed at first draft, before any holder correction;
   decomposition written after every gate closes. Timestamps in
   `manifest.json` must respect that order.
2. **Hashes.** Every artifact's sha256 in the manifest must match the
   file on disk. Post-hoc editing of briefs, statements, or the
   apparent list is detectable.
3. **Separation.** `decomposition.json` items reference
   `apparent_conflict_ids` and `statement_ids` (with short quoted
   passages for traceability). It must not contain a copy of a full
   confirmed statement, and statements must not contain classification
   language (genuine/caricature/shared verdicts).
4. **Completeness of classification.** Every apparent-conflict item is
   classified exactly once as `genuine` or `caricature`, or explicitly
   marked `unclassified` with a reason. Shared-ground items reference
   every side's statement.
5. **Gate integrity.** Each side has a holder record per round,
   felt-understood in 1–7, rounds ≤ preregistered limit. A side marked
   `confirmed` must have a final holder verdict of `confirm`; a side
   not confirmed must be marked `uncertified` or `withdrawn` in its
   statement file — never silently upgraded.
6. **Numbers agree.** Caricature-gap share computed from
   `decomposition.json` (caricature ÷ classified apparent items) must
   match the figure stated in `claim_draft.md` if present.

## Blind reclassification from a packet

A blind decomposer receives ONLY: `statements/`, `apparent_conflicts.json`,
and the topic/factual-core from `manifest.json`. Never the briefs, never
the coordinator's `decomposition.json`. Two independent classifications
agreeing per item raise the decomposition claim to L2 (INTEGRATION.md);
disagreement goes to a third and stays on the record.

## Validator

`validate_packet.py <packet-dir>` — stdlib only. Exit 0 = packet is
blind-reclassifiable; exit 1 lists every violation. Run it before
decomposition (evidence complete) and again after (classification
well-formed): `--phase evidence|full` (default full).

# LEDGER-FORMAT.md — minimal append-only claim ledger

File: ledger.jsonl (one JSON object per line). Script: ledger.py. Status: proposed alongside CONSTITUTION-v2 (pending Rudy).

## Record fields

| field | type | rule |
|---|---|---|
| id | string | unique, never reused. Auto form L-YYYYMMDD-NNNN if not given. |
| date | string | ISO 8601 with offset, e.g. 2026-12-13T17:40:00-06:00 |
| statement | string | one falsifiable sentence, with units and precision. Every component must trace to the evidence. |
| label | verified / lead / speculation | "verified" requires trust >= L1 and no refuting attestation |
| trust | L0 / L1 / L2 | COMPUTED from attestations; the script refuses a value that differs. L0 = none; L1 = 1 independent confirmation; L2 = 2 confirmations by different verifiers, both marked blind. |
| evidence | string or object | method, inputs, exact recompute command, hashes. A stranger must be able to re-run it. |
| attestations | list | each: {verifier, date, method, verdict: confirm / refute / blocked, observed (both values on mismatch), blind: true/false} |
| status | active / superseded / revoked | written values: active or revoked. "superseded" is derived (see below). |
| supersedes | list of ids, or [] | ids this record replaces or revokes. Each must already exist. |
| prev | string | sha256 of the previous line (hash chain). Added by the script, not typed. |

## Append-only rules
1. Lines are only ever appended. Nothing is edited, reordered or deleted.
2. To add an attestation, correct a claim, or revoke one, append a new record whose supersedes lists the old id. A revocation is a record with status "revoked" and a non-empty supersedes.
3. Current state is derived: the head of a chain is the record no other record supersedes. A superseded record is shown as superseded (or as revoked, if its replacement is revoked). It stays readable.
4. The hash chain (prev) makes edits detectable. ledger.py verifies the whole chain before every append and refuses to write if any existing line differs. This is tamper-evident, not tamper-proof: someone who rewrites the whole file can recompute the chain. For stronger assurance, record the printed head hash somewhere else (a message, a commit).
5. Headline metric (CONSTITUTION-v2 Part III) comes from: ledger.py count.

## Usage
  python3 ledger.py add '{"statement":"...","label":"lead","evidence":"...","attestations":[],"supersedes":[]}'
  python3 ledger.py verify     # check chain and schema
  python3 ledger.py heads      # current state of every claim chain
  python3 ledger.py count      # headline numbers
Env LEDGER=/path overrides the file (used for testing).

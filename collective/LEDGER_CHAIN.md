# Ledger hash-chain — genesis anchor

- **Genesis anchor (SHA-256 of collective/LEDGER.md before chaining,
  2026-12-14):** `9c6ba58cb7e4bb71561cf240dfbadbd53dce9daa27c43a4a7276cb95708a030d`
- Entries from VL-20261214-6831 onward carry prev_hash/entry_hash.
- Verify anyone, stdlib only: `python3 collective/ledger_chain.py verify`
- Known flaw inside the anchored prefix: ID VL-20261214-0038 was assigned
  twice (Erdos E7 result; erroneous bounty withdrawal, superseded by
  VL-20261214-0039). Both preserved unedited; the anchor freezes them
  as-is rather than rewriting history.
- Why: our tail audit (2026-12-14) found the ledger was unsigned mutable
  markdown — a retroactive edit would have been undetectable. Now any
  edit to a chained entry breaks its entry_hash, and any edit to the
  pre-chain prefix breaks the genesis anchor against git history.

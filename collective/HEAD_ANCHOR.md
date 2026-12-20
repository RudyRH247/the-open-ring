# Canonical ledger head anchor

The public hash-chained ledger (`collective/LEDGER.md`) is
tamper-evident, not tamper-proof: a whole-file rewrite with
recomputed hashes is not detectable from the file alone. This
file is the external anchor the kit README and KERNEL.md point
to — after every registrar append, the head hash is published
here, and the public git history of this repo timestamps it.

- **Anchored at entry:** VL-20261220-0009 (Cycle 11 closure,
  2026-12-20)
- **Chained entries at anchor:** 92
- **head_hash (entry_hash of VL-20261220-0009):**
  `5cc444cc41d7d3df7b4c42a90f02f212201a226a066bb77ec185e7ff73396f70`
- **prev_hash of VL-20261220-0009:**
  `384b767b156b3ec72547ef12bc02e1443edf0eb827a46a4efdf053b49ab19aaa`

Verify: `python3 collective/registrar.py verify` against a copy
of LEDGER.md, then compare the last entry's hash to the value
above. If they differ, the ledger file you hold is not the file
this anchor was published for.

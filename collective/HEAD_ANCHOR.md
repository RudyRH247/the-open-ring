# Canonical ledger head anchor

The public hash-chained ledger (`collective/LEDGER.md`) is
tamper-evident, not tamper-proof: a whole-file rewrite with
recomputed hashes is not detectable from the file alone. This
file is the external anchor the kit README and KERNEL.md point
to — after every registrar append, the head hash is published
here, and the public git history of this repo timestamps it.

- **Anchored at entry:** VL-20261229-0001 (Cycle 20 Item K-030 —
  independent checked decision for Open Ring Kernel MCP release
  v0.3.0: UNQUALIFIED PASS, blind pair 5/5, 2026-12-29)
- **Chained entries at anchor:** 166
- **head_hash (entry_hash of VL-20261229-0001):**
  `bed035a46b582fbe00c92b68078b6a7681ebbd61f63ffe307e222bc967c03f80`
- **prev_hash of VL-20261229-0001:**
  `9228f6aa55ee68d4f30a0d8f0d15015c5f49ac4491ab4d4102cb92ba1e1c8282`

Verify: `python3 collective/registrar.py verify` against a copy
of LEDGER.md, then compare the last entry's hash to the value
above. If they differ, the ledger file you hold is not the file
this anchor was published for.

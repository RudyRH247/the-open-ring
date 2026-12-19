# Canonical ledger head anchor

The public hash-chained ledger (`collective/LEDGER.md`) is
tamper-evident, not tamper-proof: a whole-file rewrite with
recomputed hashes is not detectable from the file alone. This
file is the external anchor the kit README and KERNEL.md point
to — after every registrar append, the head hash is published
here, and the public git history of this repo timestamps it.

- **Anchored at entry:** VL-20261219-0003 (Kernel v0.2.1
  outside-review fix batch, 2026-12-19)
- **Chained entries at anchor:** 74
- **head_hash (entry_hash of VL-20261219-0003):**
  `aba5f2cab8e31b9623ec9e8043acb07c5b646384e312cc520cfa0f84dc2f0dcf`
- **prev_hash of VL-20261219-0003:**
  `3bd46c6cb1933030da7ca39c654a805b3bd9d592a1a185ad7fbd136ebb9b9d01`

Verify: `python3 collective/registrar.py verify` against a copy
of LEDGER.md, then compare the last entry's hash to the value
above. If they differ, the ledger file you hold is not the file
this anchor was published for.

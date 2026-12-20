# Canonical ledger head anchor

The public hash-chained ledger (`collective/LEDGER.md`) is
tamper-evident, not tamper-proof: a whole-file rewrite with
recomputed hashes is not detectable from the file alone. This
file is the external anchor the kit README and KERNEL.md point
to — after every registrar append, the head hash is published
here, and the public git history of this repo timestamps it.

- **Anchored at entry:** VL-20261220-0014 (Calibration /
  error-rate instrument v1, 2026-12-20)
- **Chained entries at anchor:** 97
- **head_hash (entry_hash of VL-20261220-0014):**
  `1b572af78c34a90a20a7526f1bcbe4a1a2f45dc7bdb53b0e432e4588745217eb`
- **prev_hash of VL-20261220-0014:**
  `cd7bfd0c998bc053d29436c816f0cd4c53753a46935e529dc145b7089abb001f`

Verify: `python3 collective/registrar.py verify` against a copy
of LEDGER.md, then compare the last entry's hash to the value
above. If they differ, the ledger file you hold is not the file
this anchor was published for.

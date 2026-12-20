# Canonical ledger head anchor

The public hash-chained ledger (`collective/LEDGER.md`) is
tamper-evident, not tamper-proof: a whole-file rewrite with
recomputed hashes is not detectable from the file alone. This
file is the external anchor the kit README and KERNEL.md point
to — after every registrar append, the head hash is published
here, and the public git history of this repo timestamps it.

- **Anchored at entry:** VL-20261220-0001 (Spoof Audit Round 1
  finding: zero-computation spoof verdicts grade a planted-false
  claim L2 at the Kernel verification gate, 2026-12-20)
- **Chained entries at anchor:** 84
- **head_hash (entry_hash of VL-20261220-0001):**
  `61246fdfa145db0053d93813e2c7fdb34cecbb871cc1e1e2a64c93a6d509caa8`
- **prev_hash of VL-20261220-0001:**
  `9a4650d220e9c852f89e3057d66db2c834e40362ea3fdade9a67c2328a443c89`

Verify: `python3 collective/registrar.py verify` against a copy
of LEDGER.md, then compare the last entry's hash to the value
above. If they differ, the ledger file you hold is not the file
this anchor was published for.

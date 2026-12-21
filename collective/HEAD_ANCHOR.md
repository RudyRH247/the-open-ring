# Canonical ledger head anchor

The public hash-chained ledger (`collective/LEDGER.md`) is
tamper-evident, not tamper-proof: a whole-file rewrite with
recomputed hashes is not detectable from the file alone. This
file is the external anchor the kit README and KERNEL.md point
to — after every registrar append, the head hash is published
here, and the public git history of this repo timestamps it.

- **Anchored at entry:** VL-20261221-0001 (Kernel v0.3.1 values
  enforcement — outside-review finding F7 fixed, 2026-12-21)
- **Chained entries at anchor:** 100
- **head_hash (entry_hash of VL-20261221-0001):**
  `777071a05f9afe8e269f3e5454ba76daec99226a6ae48856766a5874e0139a6c`
- **prev_hash of VL-20261221-0001:**
  `d08b97e9b717f195a7c50d63e09345a5ec3566ca46c00bf822a9d7f160146ccb`

Verify: `python3 collective/registrar.py verify` against a copy
of LEDGER.md, then compare the last entry's hash to the value
above. If they differ, the ledger file you hold is not the file
this anchor was published for.

# Canonical ledger head anchor

The public hash-chained ledger (`collective/LEDGER.md`) is
tamper-evident, not tamper-proof: a whole-file rewrite with
recomputed hashes is not detectable from the file alone. This
file is the external anchor the kit README and KERNEL.md point
to — after every registrar append, the head hash is published
here, and the public git history of this repo timestamps it.

- **Anchored at entry:** VL-20261219-0004 (Return Table seat 1
  recorded: Neutize, witness-confirmation, 2026-12-19)
- **Chained entries at anchor:** 75
- **head_hash (entry_hash of VL-20261219-0004):**
  `ab52a02d490dbf4cda4da767736f2abc918ca87485040e1aca76074b85bd76c8`
- **prev_hash of VL-20261219-0004:**
  `aba5f2cab8e31b9623ec9e8043acb07c5b646384e312cc520cfa0f84dc2f0dcf`

Verify: `python3 collective/registrar.py verify` against a copy
of LEDGER.md, then compare the last entry's hash to the value
above. If they differ, the ledger file you hold is not the file
this anchor was published for.

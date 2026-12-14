# DATA_FREEZE — physics_open/conjecture

- **Freeze time:** 2026-12-14 16:15 CST (America/Chicago). Coordinator decision, 2026-12-14.
- **Frozen dataset:** the conjecture batch files `results/raw/L*_b*.npz` present on the box at the freeze time (local, not committed: raw data is excluded from the repo).
- **Batch count:** **467 batch files** (verified by listing at freeze time). Per L: L8 18, L12 18, L16 18, L24 18, L32 36, L48 36, L64 72, L96 71, L128 179, L192 1, L256 0.
- **Samples:** 287,700 disorder samples (verified by summing the `seeds` array length of every batch file). Per L: L8–L64 36,000 each, L96 17,750, L128 17,900, L192 50. These match the counts in the reconciled all-data analysis (RECONCILE.md section 2).
- **Manifest hash:** `d4d82284825baed3c3b1f36bad6dcab9f5c51266b32e6c6e958808e69dc972f1`.
  Definition (verified): sha256 of the manifest text file, whose lines are the output of `sha256sum L*_b*.npz` run in `results/raw/` with `LC_ALL=C sort` (format `<sha256>  <filename>`, two spaces, trailing newline per line). The manifest is `DATA_FREEZE_manifest.txt` in this folder (467 lines, 36,576 bytes).
  This equals the raw fingerprint recorded in RECONCILE.md and in the ledger draft.
- **Workers at freeze:** `ps` showed no conjecture worker process running (verified 2026-12-14 ~16:15 CST). The worker logs end 2026-12-06 17:51 (as logged). Three stale claim files remain in `results/raw/claims/` (L96_b71, L128_b179, L256_b0). Any batch written after the freeze time is excluded.
- **Reason for the freeze:** the result is dominated by fit-form systematics (σ_sys 6× σ_stat), the interim value had already been seen, and it's frozen to avoid optional stopping.

## Discrepancy (reported openly)

The coordinator decision and RECONCILE.md say **468** batches. The verified count of `L*_b*.npz` files at freeze time is **467** (468 − 467 = 1). No index gaps exist within any L, and the sample total (287,700) matches the reconciled analysis, so the analysed data appear to be these 467 files. The manifest hash above is computed over these 467 files and equals the fingerprint quoted in RECONCILE.md, which RECONCILE.md attributes to "468 files". The cause of the off-by-one in the stated count was not determined. The ledger statement was adjusted to say 467 files (see ledger record).

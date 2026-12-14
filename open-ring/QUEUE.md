# QUEUE.md: Open Ring daily cycle work queue (under CONSTITUTION-v2)
Rules: each cycle takes the top 2–3 READY items. Two blind verifiers each, plus 1–2 planted-false briefs per batch (key kept off disk, in the coordinator's task notes). Results go to the ledger via ledger.py. One consolidated report per cycle. If nothing is READY, the cycle is just a ledger integrity check (ledger.py verify) and stays quiet unless it fails.
Status: READY / BLOCKED(reason) / DONE(cycle, ledger ids)

| # | Item | Status |
|---|------|--------|
| Q-01 | Correction record for the founding page: the confirmed errors from cycle 1 (130× not reproduced; spread totals; provenance 0016 vs 0024; two vs three cycles; best gate 0.789 vs 0.821; loose covering bounds) as a ledger record that the founding page's v1 figures need correction | DONE (cycle 2, L-20261213-0020) |
| Q-02 | SPARC galaxy RAR: try to reproduce "RAR beats baryons-only in 137 of 141 galaxies, median 0.080755 vs 0.484675 dex" from public SPARC data under a stated, preregistered cut. Exploratory, so label it a lead unless the cut is confirmed | DONE (cycle 2) |
| Q-03 | Erdős #7: extend the exact-maximum covering computation to new odd modulus sets (for example, adding 33, 39, 55, 63), with exact maxima and certificates | DONE (cycle 2) |
| Q-04 | Observer Engine: reimplement the gate vs exchange model from the page's description; check whether the qualitative result (gate < control) holds. Re-simulation, so label it exploratory | DONE (cycle 3) |
| Q-05 | U-01 to U-16 source data (curve labels, residues, campaign files, calculator formula, ledger VL-20261213-*) | BLOCKED (needs Rudy to share source files) |
| Q-06 | C-17 lead: status of the reported Lean proof of RH (refereed or not) | DONE (cycle 3) |
| Q-07 | Observer Engine: test a proximity-dependent gate (pass requires the phases to already be within δ, not just an accurate prediction). Both producers flagged this as one way the page's frozen plural states could arise. Exploratory; preregister before running | DONE (cycle 5, L-20261213-0035: negative, worst gate at every δ) |
| Q-08 | Calibration batch: re-run planted-error checks on a fresh set of briefs (auditor catch rate is the v2 headline metric). Harder version: no planted error may be contradicted by another claim in the same packet (cycle 3 weakness, L-20261213-0040) | READY |
| Q-10 | Exp 1 v3: run from the frozen preregistration in cycle6/exp1v3/ (PREREG sha256 164326548b0f…, SPEC eeb8dad03a02…). Two blind implementers, sanity gates first, about 1 h compute each. δ grid to π, primary horizon 300k, time-matched null validity test, H1–H4 | READY |

# Changelog

## 2026-12-13 — Cycle 5, Exp 1 v2 (corrected agreement gate)

Ledger records: L-20261213-0034 (primaries) and L-20261213-0035 (exploratory). Files: `open-ring/cycle5/exp1v2/`.
Preregistration frozen before any run: PREREG.md sha256 c69293497ba9…, SPEC.md sha256 a3f9df5320fc… (see FROZEN.sha256; both verified OK at staging).
Two blind implementations (A and B) of the frozen spec; both agree.

The gate under test accepts a neighbour's report only when the reported neighbour phase is within delta of the receiver's own phase.

**Primary results (64 fresh confirmation seeds, T=30,000, R over last 10%):**

- Sanity: the original Exp 1 reproduced byte-for-byte.
- delta* = 1.6 for every gate, at the upper edge of the tested grid.
- **H1 FALSIFIED:** gate minus plain exchange = −0.0772, 95% CI [−0.124, −0.037].
- **H2 SUPPORTED:** gate minus always-accept (same update) = +0.1137, 95% CI [+0.046, +0.184].
- Validity check passed.
- **Verdict: PARTIAL. Not adopted.**

**Exploratory (no adoption weight):**

- The Q-07 proximity gate (accepts only when the true phases are already within delta) is the worst condition at every delta: C minus always-accept −0.163, CI [−0.247, −0.078]. Q-07 is negative.
- With fixed observation noise, the gate beats plain exchange (+0.031, CI [+0.013, +0.043]).
- At long horizon (T=150,000) the gate beats plain exchange (+0.031), and the gate vs always-accept gap vanishes (−0.007, CI spans 0). So the T=30,000 primaries mainly measure convergence speed (speculation).
- The original phase-blind noise gate also shows a pass/fail phase gap (0.3–0.6 rad, a timing effect), so the preregistered 0.05 rad validity bar was too weak.

**Ledger in this commit:** `open-ring/ledger.jsonl`, 35 records, chain verified with `open-ring/ledger.py verify` (head ae00022edfce…). `LEDGER-FORMAT.md`, `CONSTITUTION-v2.md`, `REGISTRY.md`, `QUEUE.md` and finished cycles (claims, batch1, cycle2, cycle3, cycle4) are under `open-ring/`.

Not included at staging: the cycle 5 blind checks (then in progress; added after reconciliation, see below), planted-error answer keys, and the uploaded evidence bundle (`sources/`).

## 2026-12-13 — Cycle 5 blind checks (reconciled)

Ledger records L-20261213-0036 to L-20261213-0040. Files: `open-ring/cycle5/A/` and `open-ring/cycle5/B/` (PREREG, RESULTS, scripts, small outputs and logs). Two blind checkers, A and B, reconciled.

**Confirmations:**

- **Galaxy 137/141 reproduces exactly (0036, verified L2).** Under the rule documented in the bundle's run.py and Field_Report (Q<=2, inc>=30, errV/V<=0.10, gbar>0, at least 3 radii): 141 galaxies, 2,688 radii, 137 RAR wins, medians 0.080755 vs 0.484675. Robustness: the RAR keeps a majority in every cut variant (A: 108 of 108, B: 864 of 864), but the exact 141/137 depends on the cut.
- Exact covering maxima, proved optimal (0038): E3 41,575 of 51,975; E1 3,685 of 4,725; E2 11,094 of 15,015.
- BSD: 200 of 200 sampled rows match Cremona allbsd (0037).
- All 10,000 Brocard witnesses re-verify (0040, checker B).

**Corrections and mismatches (same weight as the confirmations):**

- **0036 corrects and supersedes 0023 and 0025.** Cycles 2 and 3 left out the error cut, so their "not reproduced" verdict and the "post-hoc cut" lead were wrong.
- **BSD row count mismatch (0037):** the BSD file has **6,195** rows, not 12,383. 12,383 matches the spread micro-task total instead. The LMFDB cross-check was not done (captcha).
- **E2 composites (0038):** the composites' extra coverage is exactly **1,839**, not the cited 1,968. 1,968 is only the plain sum 720+480+288+240+240, an upper bound. The cited bounds for E3 (<=49,526) and E1 (<=4,549) are true but loose.
- **Elf 12,348 uncheckable (0039):** the 50 per-puzzle counts in theory_log.json sum to 12,348, but they come from submission_v3, which is not in the bundle. On the same 50 puzzles, v13 gives 12,300 and v14 gives 12,287.
- **Calibration (0040):** 2 planted errors given to each blind checker, 4 of 4 caught, 0 false alarms. Critique: in the cycle 3 planted packet, 8 of the 9 errors are contradicted by a true claim in the same packet, so the earlier 9/9 catch rate overstates checker skill.
- Minor unresolved difference: A and B decompose the old galaxy counts 153 and 149 differently (0036).

**Ledger in this commit (updated):** `open-ring/ledger.jsonl`, 40 records, chain verified with `open-ring/ledger.py verify` (head 956f04113cdd…).

**Left out of this commit:**

- Compiled binaries `cycle2/B/s5_exact` and `cycle3/B/oe` (their C sources are included), available on request.
- Large observer raw outputs `cycle4/A/observer_rerun/results/exp2_raw.json`, `exp2b_raw.json`, `cycle4/B/observer/results/exp2_raw.json` and `exp2b_raw.json` (1.3–2.1 MB each), available on request.
- Downloaded third-party data for the cycle 5 checks (`cycle5/A/sparc/`, `cycle5/A/cremona/`, copies under /tmp).
- Planted-error answer keys, and the uploaded evidence bundle (`sources/`).

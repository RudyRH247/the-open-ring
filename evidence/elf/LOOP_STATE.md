# Elf Calculator campaign — optimisation loop state

**Main goal: WIN Kaggle Santa 2026 — Elf Calculator ($50,000). Final submission deadline 2027-01-28.**
Rudy's framing (2026-12-06): the theory calculator is the instrument for proposing,
predicting, falsifying, ranking and selecting candidate winning ideas — not a reporting
layer. Every registered theory must be a concrete cost-cutting mechanism. Measurement
with no path to a better score gets cut.

## Objective and yardstick
- Objective: lowest VERIFIED total instruction count across the 1,000 scored puzzles.
- Frontier yardstick: leaderboard #1 was **122,629 total on 2026-12-04** (~5 instructions/target).
  Every iteration is measured against closing THIS gap, not just against our previous version.
- Validity gate: elfcalc.verify() — nothing counts unless it verifies.

## The loop
weak-joint ranking → new theory (registered in theory_log.json with prediction +
mechanism + falsifier BEFORE running) → test on practice set → adopt only if it beats
the reigning champion on verified totals → new champion → rebuild submission CSV → repeat.

## Baseline strategy (Rudy, 2026-12-06 — supersedes a pure-solver3 first submission)
1. Adopt the best OPEN-LICENSE public solver / best-program set (claimed ~126,000–128,000
   total) as the starting submission — only after the provenance gate (publicly posted
   with an open license or explicit public sharing on Kaggle; anything private, leaked,
   or unclear is rejected and reported) AND after every adopted program passes our own
   elfcalc verifier. Nothing enters the submission on anyone else's say-so.
2. Calibration anchors (parent-verified 2026-12-06): official sample submission totals
   exactly 1,490,379 under our counting. Prize pool $50,000 total: $12,000 first prize,
   plus the $10,000 Rudolph Prize for longest time at #1 between 2026-11-17 and 2027-01-28.
3. Then the theory loop attacks the WORST puzzles of the adopted set first (ranked by
   cost and by excess over the practice lower-bound pattern); each cut is a registered
   theory; only verified improvements are adopted. solver3 is the fallback set and the
   cutting engine.
4. Current-#1 figure to resolve: 122,629 (our web check, 2026-12-04) vs ~124,995 reported
   newer — the adopted-set worker must state source and date for the figure it uses.
5. HARD LIMITS: no Kaggle login, no submission upload — preparation only; submitting is
   Rudy's act under his account.

## Current state (2026-12-13, daily refresh 12 complete)
- **Champion: submission_v14.csv = 124,493** (checker: OK, 1,000 puzzles, 0 invalid).
  = v13 (124,541) + 41 refresh-12 swaps (−48), all first carried by
  alexchilton (CC0), whose bank alone verifies at 124,493 — the merged
  champion equals the best single bank (goodpjw2008 our_programs also 124,493).
  Rudy submitted 125,103 (v1) himself; v14 supersedes all earlier versions.
- **#1: 122,358** (team "wata"; newest snapshot in the CC0
  leaderboard-history dataset still 2026-12-10 02:00:43 UTC — the tracker
  dataset zip is MD5-identical to the refresh-11 freeze, lastUpdated
  2026-12-10T02:01:09Z, so #1 may have moved since; #2 Victor Mercklé
  122,426). **Gap: 2,135** (narrowed by 48; the refreshed champion would
  rank ~61st in that snapshot). Gated pool grew 82 → 84 datasets
  (15 changed, 2 new this round). Full detail: REFRESH12_REPORT.md.
- Phase 10 (PHASE10_REPORT.md, theory_log index 12): Rudy's directive to
  try a genuinely new approach (theory calculator + Heart Protocol) was
  tested as maximum-sharing "carrier" construction — greedy DAG growth by
  generosity score (service to all uncovered targets), candidates from
  live-pool pairs, randomized restarts. Registered predictions
  1.85×/2.15×/2.00× by band; actuals on the 60-puzzle subset
  **3.80×/8.43×/7.95×, 0 wins, cut 0**. Calculator score 71.47
  SURVIVED the 50.0 falsifier but below the dumb baseline (75.92) —
  hollow survival. Adoption bar and follow-on gate NOT met; no full run,
  no submission rebuild. Diagnostic: champion's chosen value ranks
  median ~250–560th of ~2,700 candidates under hand generosity — local
  sharing scores cannot identify the right hubs. Another measured wall;
  refresh remains the only producing mechanism. Untried: imitation
  policy, MCTS + learned value (both low honest odds).
- Phase 7 (PHASE7_REPORT.md): the decision-level beam spike ran under
  theory_log index 9 (registered before running). **A real width-slope
  exists — the campaign's first — but it is ~1.04% per doubling, far
  too shallow.** Subset (same 12, champion 3,013): w1 7,595 (2.5207×,
  12/12), w4 7,390 (2.4527×, 12/12), w16 6,703 on 11/12 (2.4313×);
  wins vs champion 0 at every width; calculator score 60.34 →
  SURVIVED; substantive falsifier did not fire. **Extension gate NOT
  met** (best ratio 2.4313× ≥ 2.0×) — top-50 extension not run.
  Extrapolation: 2.0× needs ~19 more doublings, parity ~85 — **no
  bigger-machine package is justified by this evidence.** Incidental
  gain: the beam's greedy configuration (2.52× at ~7 s/puzzle) beats
  v2 mode C (2.84×) and is now the standing DAG baseline. Refresh:
  −2 (scored_0332, scored_0632); drift continues to slow.
- Phase 8 (distillation + private constructor, theory_log index 10,
  registered before running): the frontier's grammar was distilled from
  120 champion programs (DISTILL.md) — one growing zero-waste DAG,
  deep-divisor hubs (92–94% of intermediates share gcd > 1 with a
  target), additive-offset finishes (78–90% of targets), rolling
  just-in-time hubs, register saturation in the expensive band; our
  engines' static vocabulary covers only 6–20% of champion
  intermediates. The combined constructor (DAG v2 + decision-beam
  greedy + Theory A + distill_gen seeding + local-search polish) ran a
  60-puzzle stratified subset: ratios cheap 2.2986× / median 2.7377× /
  expensive 2.5028×, **0 wins, subset cut 0** — combining everything
  bought ~1–3% over the best single component. Calculator score
  **94.09 → theory SURVIVED** (predictions, incl. the two unmeasured
  bands, priced honestly), but the **adoption bar was NOT met** (needs
  wins in ≥2 bands or subset cut ≥30) and the **follow-on gate was NOT
  met** (needs a band <1.50× with ≥5 wins) — so the full 1,000-puzzle
  application was NOT run, per the preregistered gate. Champion
  unchanged: v9 = 124,997; private-method swaps 0. The private-method
  route is measured flat like the rest; the daily refresh remains the
  only mechanism producing verified cuts.
- Phase 5 attacked the global-DAG engine's two named inefficiencies (theory_log
  index 7, registered before running):
  - **DAG v2: both fixes work, neither closes.** Ablations on the same top 50
    (champion 12,348; phase-4 DAG 40,320): scheduler fix alone 39,048 (+1,272),
    residual planner alone 36,801 (+3,519), both **35,809 (2.900× aggregate,
    2.889× median)**, interaction −280. Wins vs champion: 0/50. Predictions
    (total 31,471; sub-predictions 3,150 / 5,699) overshot ~2× → **calculator
    score 42.16, theory FALSIFIED as registered**; the substantive falsifier did
    not fire (2.900× < 3.0×, both contributions positive). Decomposition
    correction: the shared NAF ladder finishes ~94% of targets (151/160
    sampled), not ~half as phase 4 estimated.
  - **Top-150 extension NOT run** — preregistered gate (v2 ≤ 1.5× on top 50,
    total ≤ 18,522) not met at 2.900×.
  - Refresh drift continues: −13 this phase (incl. scored_0878 −4); the public
    frontier's best single bank now equals our merged 125,077. #1's 122,585
    still sits 2,492 below the whole public frontier — a private method.
- Honest ceiling read (updated, PHASE5_REPORT.md §e): the trajectory
  6.5× → 3.265× → 2.900× is fix-driven, not budget-driven; on the current v2
  engine NO per-puzzle budget multiple credibly reaches 122,585 (even 50×
  budget at a generous 5%-per-doubling lands ≈2.1–2.2×, still >2× from the
  <1.0× parity the top-150 route needs). A genuine run requires the different
  architecture phase 4 named — a register-state beam search (width ≫ 1) at
  10–50× v2's per-puzzle budget (~6–30 min/puzzle) on the top ~150 puzzles
  ≈ 15–75 CPU-hours on Rudy's bigger machine, success condition per-target
  cost < 7.7 (v2: ≈22.4), success genuinely uncertain.
- Phase 6 (feasibility spike, PHASE6_REPORT.md): the register-state beam
  search was tested at widths 1/8/32 on 12 top-50 puzzles under a registered
  theory (theory_log index 8). **Clean negative: 0/12 completions at every
  width, zero targets covered in 36 runs, calculator score 0.0, theory
  FALSIFIED.** Width bought nothing (w8 spent 7.9× w1's time for identical
  0 coverage; w32 timed out at ~⅓ the depth). Traced cause: the
  raw-instruction closeness objective gives no credit for ladder
  completeness; covering a target needs a ~13-step partial-sum chain whose
  rungs + anchors the objective and the 48-register file cannot support.
  **The bigger-machine beam package is NOT built** (Rudy's Task-4 gate:
  positive spike verdict required). Rudy's "push for #1" stands; the named
  next route is a beam over DAG-construction DECISIONS (one step = a whole
  target derivation, inheriting the v2 planner's ladder machinery), spiked
  cheaply here before any machine ask — honest odds ~1-in-10 or less for
  the full gap (see PHASE6_REPORT.md §d).
- Theory queue (next):
  1. **Daily refresh** — cheap, always first; drift mostly slow (−13, −1, −2)
     but refresh 6 landed −22, refresh 7 −55, refresh 8 −87, refresh 9 −93, refresh 10 −32 and refresh 11 −244 and refresh 12 −48. It is now the only
     mechanism still producing verified cuts.
  2. **Decision-level beam: MEASURED AND CLOSED** (phase 7) — slope real
     (~1.04%/doubling) but ~85 doublings short of parity; no machine
     package. Its greedy configuration (2.52×) is the standing DAG
     baseline if the DAG route is ever revisited.
  3. Deeper LNS (depth >6) on the adopted programs — untested, expected weak
     (depth ≤6 was a verified zero); only as a cheap second engine.
  4. Any further push requires a genuinely new construction idea, entering
     via theory_log registration as always — not more width or budget on
     measured routes.
- submission_v14.csv is ready for Rudy to submit (his act, his account). Nothing
  uploaded from here.

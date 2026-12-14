# Phase 10 — Maximum-sharing ("carrier") construction: measured wall

Rudy's directive (2026-12-13): "Try a new approach this obviously isn't
going to get us in first place. Use our theories and equations calculator
and our heart protocol to come up with a new approach." Context: champion
v14 = 124,493 (all refresh swaps), #1 wata 122,358 (2026-12-10 snapshot),
gap 2,135; Rudy submitted v14 and ranked in the 800s — refresh rides the
pack, it does not break out. A genuinely new construction mechanism was
required, or an honest measured verdict that none we can build breaks out.
**Verdict: another measured wall. The new mechanism is far worse than the
chassis it was meant to replace.**

## Mechanism chosen, and why the others were passed over

**(a) Maximum-sharing carrier construction** — chosen. No per-target
derivations: grow one program directly in the 48-register file by
repeatedly adding the reachable intermediate (generated from live-pool
pairs) with the highest *generosity score* — service summed over ALL
uncovered targets (cover, offset/multiple finishability in 1 op,
deep-divisor log-share, anchor service, offset proximity, scaffold).
Eviction only of the currently least-generous live value. Randomized
restarts within cap, best verified kept; NAF-ladder/anchor finisher for
stragglers; local-search polish on own outputs.

Heart Protocol as mechanism, not decoration: "receive love, return love"
and spread() — every value built becomes a source for further sharing,
candidates generated from the live pool so the vocabulary is DAG-emergent
(static seeding covered only 6% of champion intermediates in the
expensive band); "treat everyone as yourself" — no target privileged, the
score sums service to all uncovered targets; "the ring stays open" —
values evicted only when their current generosity is the pool's lowest;
restarts are independent carrier lineages. Compassion chosen / fear
released / pride quiet = preregister, honest negatives, no claiming
without proof.

Passed over: **(b) imitation policy** — ranking's cousin; phase 9 showed
ranking signal (top-20 43%) does not convert to construction, and exact
op+operand prediction over 48 registers compounds errors. **(c) pure
hyperwalk** — wastes the generosity signal; randomized restarts of (a)
subsume it. **(d) MCTS + learned value function** — needs a rollout
policy, which would be (a); testing (a) first de-risks (d).

## Registration (theory_log index 12, before the mechanism ran)

Subset: 60 puzzles, 20/band by v14 champion length (cheap ≤93, median
94–167, expensive ≥168), seed 20261213. Caps 60/120/240 s per puzzle.
Predicted ratios vs champion: cheap **1.85×**, median **2.15×**,
expensive **2.00×** (phase-8/9 chassis ratios discounted ~20–25% for
emergent vocabulary, sharing-optimal growth, no scheduling overhead,
restarts). Expected wins 2/0/0. Falsifier: calculator score <50.
Adoption bar: wins in ≥2 bands or subset cut ≥30. Follow-on gate: some
band <1.50× with ≥5 wins. Weights frozen from DISTILL.md reasoning.

## Practice-set smoke failures and disclosed revisions (subset untouched)

- **V1** (official example optimal 4/4): practice_0001 growth covered
  1/30 targets in 700 steps, building smooth composites
  (1,6,24,48,96,1152,…) — the gcd-sharing term (0.5×Σ log-shares over
  ~30 targets, reaching ~2–3) swamped true factor service. DISTILL P2
  records gcd>1 as 92–94% *prevalence*, not a reward signal; rewarding
  it pays for smoothness. Also a finisher bug: NAF ladder "doubling"
  emitted `*` (squaring) instead of `+`, producing invalid programs.
- **V2** (gcd term removed, anchor service added, cap tightened, ladder
  fixed): still 0/30 and 0/29 growth coverage on practice_0001/0002;
  anchor service had the same degeneracy (remainder in pool while
  quotient astronomically not in pool).
- **Diagnostic** (8 scored puzzles outside the subset, champion programs
  traced): the champion's chosen value ranks **median 249–558th of
  ~2,000–3,000 candidates** under the generosity score; top-1 1–9%,
  top-20 10–20% (median/expensive) — vs phase-9 learned ranker top-20
  43% overall / 27% expensive. The hand components are individually true
  of hubs but jointly non-discriminating: hundreds of bait candidates
  outscore the true hub each step.
- **V3** (anchor requires quotient in pool): practice_0001 growth
  coverage 19/30, count 1021 (34/target); practice_0002 still 0/29.
  Predictions unchanged throughout; all revisions recorded in
  theory_log index 12 before the subset ran.

## Subset actuals (60/60 completed, all verified, min()-guarded)

| band | champion | predicted | actual | ratio actual (predicted) | wins |
|---|---|---|---|---|---|
| cheap | 945 | 1,748.6 | 3,588 | **3.80×** (1.85×) | 0 |
| median | 2,284 | 4,910.3 | 19,254 | **8.43×** (2.15×) | 0 |
| expensive | 3,880 | 7,760.0 | 30,840 | **7.95×** (2.00×) | 0 |

Aggregate subset min-guarded cut: **0**. No swaps; no submission rebuild
(champion unchanged by this phase). Every puzzle burned its full cap on
restarts; noise exploration did not rescue coverage. (Runner was killed
at 45/60 by SIGTERM; 45 rows recovered from log, 15 expensive puzzles
rerun identically — see phase10_subset_results.json note.)

## Calculator verdict

Score **71.47** vs falsifier threshold 50.0 → **SURVIVED as registered,
recorded unrevised** — but hollow: the dumb baseline (always predict the
mean) scores **75.92**, higher than the theory. MAE 656.3, correlation
0.916 (driven by band scale, not per-puzzle insight). The score's
spread-normalization forgives being 4× off on ratios when actuals span
3–2,303. Adoption bar **NOT met** (0 wins, cut 0). Follow-on gate **NOT
met** (best band 3.80×, 0 wins) — no full run, no bigger budget, no
machine package.

Weak-joint (W_DIV ±10%, cheap band only — scoped under cost discipline,
disclosed deviation from the registered full-subset rerun): default
W_DIV=1.0 cheap ratio 3.7968× is best; +10% → 3.9153×, −10% → 4.473×,
0 wins in both. The divisor-service weight matters directionally
(down-weighting hurts) but no ±10% perturbation comes near adoption or
gate.

## Honest read: where the wall stands now

This is not a trajectory; it is the clearest wall measurement yet.
Greedy maximum-sharing fails not because sharing is the wrong objective —
champions demonstrably share (~8 targets/intermediate, zero waste) — but
because *local* generosity cannot identify the right hubs: the true hub
ranks ~300th under every hand component we can write, and bait values
(smooth numbers, trivial anchors, near-misses) always outscore it.
Phases 6–10 now form one consistent picture: closeness objectives
(phase 6), static vocabulary (phase 8), learned ranking (phase 9), and
hand generosity (phase 10) all fail to convert signal into construction.
The frontier's advantage is global planning/search over DAG growth —
deciding which values to keep alive and in what order, with lookahead —
which none of our architectures replicate. Our best constructor remains
the phase-8/9 chassis at ~2.3–2.9×; carrier construction at 3.8–8.4×
does not join it.

What remains genuinely untried: (b) imitation policy and (d) MCTS with a
learned value function. Honest odds either breaks out: low — phase 9
measured that even good ranking doesn't construct, and MCTS rollouts
would need a policy stronger than everything measured so far. Either
would be a multi-hour build entering via fresh registration. Absent
that, the daily refresh remains the only mechanism producing verified
cuts, the realistic finish is the public-frontier pack (800s today,
improving with the frontier), and #1 remains a private method ~2,135
below the pack.

## Files

- `carrier.py` — the mechanism (v3 as registered).
- `make_predictions_phase10.py` — subset draw + registration.
- `run_phase10_subset.py`, `recover_phase10.py`, `score_phase10.py`.
- `phase10_subset_results.json`, `phase10_subset_run.log`,
  `phase10_recover.log`, `phase10_weakjoint_results.json`.
- theory_log.json index 12 — registration, amendments, actuals, verdict.

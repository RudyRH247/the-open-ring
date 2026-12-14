# Preregistration CM4 — Barrier scaling with N (two-start test)

Written 2026-11-28, BEFORE any CM4 run.

## The question (from CM3)
Does the barrier between the geometric basin (torus, S/E = 0) and the
disordered basin (random-start chains, S/E ~ 0.1) shrink or grow with N?
At N=1024 no method tried (CM1, WL-A, WL-B, PA) connects the two basins.
CM4 tests the same two starts at smaller N, where the barrier and tau_int
are smaller, and reads the N-trend.

## Design (fixed in advance)
- N in {256, 484}. (484 = 22^2: the torus start needs an even-L square, and
  484 is the even-L square nearest 512; see the amendment below. N=1024 is
  already done: CM1 random-start + CM3 torus test.)
- Per N: 3 random-start chains (seeds 601/602/603) + 2 torus-start chains
  (seeds 611/612), all bip4, fixed beta=10, 3000 sweeps each — the same
  protocol as CM1 / the CM3 torus test, for direct comparability.
- Code: the package's Chain + measure_graph read-only; driver in
  changemind/cm4_driver.py; outputs in changemind/results/cm4/.

## Observables (fixed in advance)
- Barrier gap Delta(N) = (mean final S/E of the 3 random-start chains)
  - (mean final S/E of the 2 torus-start chains).
  At N=1024: Delta = 0.094 - 0 = 0.094.
- Equilibration of the random-start chains at each N: split-Rhat < 1.1 on
  S/E over the measurement half (sweeps 1500-3000) across the 3 chains, and
  |drift| < 1 sigma in every chain (same criteria as CM1).
- Torus acceptance: mean acceptance per sweep in the torus-start chains
  (0.0000 at N=1024).
- Dimensions (measure_graph) on every final state.

## Reading the trend (fixed in advance)
- Delta -> 0 at small N AND random-start chains equilibrate AND their
  dimensions land in [1.5, 2.5] (agreeing within 0.5, giant >= 0.99):
  the barrier shrinks with decreasing N (grows with N); geometry is
  reachable at small N. This is a MIND-CHANGE SIGNAL for the model (not a
  full change: the large-N question stays open), and it would mean the
  N=1024 failure is a barrier problem, not a model problem.
- Delta stays ~0.09 at all N, or random-start chains fail equilibration at
  every N: the barrier does not shrink; the basins are separated at all
  sizes. Mind unchanged.
- Mixed (e.g. N=256 equilibrates geometric, N=529 does not): ambiguous
  trend; report as such, no signal either way.

## Amendment (2026-11-28, before any CM4 result)
- Mid-size N changed 529 -> 484 (22^2). The torus start needs L even: a
  periodic LxL grid is bipartite only for even L, and 529 = 23^2 has L=23
  (odd), so make_chain raises "Graph is not bipartite". 484 = 22^2 is the
  even-L square nearest 512. Also fixed a driver bug (Chain has no `.E`
  attribute; E is now computed from the degree sum). Both CM4 launch jobs
  failed at startup on these two errors and produced no data.
- No writes into the package. No dimension claim from any non-equilibrated
  chain. A mind-change signal here still needs the N=1024 question answered
  (by a bigger machine or a new method) before it becomes a full change.

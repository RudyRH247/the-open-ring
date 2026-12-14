# CM4 Results — Barrier scaling with N (two-start test)

Written 2026-11-28, after the runs. Preregistration: PREREGISTRATION_CM4.md
(amended once before any result: mid-size N 529 -> 484, even-L torus
constraint; driver bug fix).

## What ran
Per N in {256, 484}: 3 random-start + 2 torus-start chains, bip4, fixed
beta=10, 3000 sweeps each. N=1024 reference is CM1 (random) + CM3 torus test.

## Results
| N | random finals S/E | mean | drift (sigma) | split-Rhat | torus acc | Delta |
|---|-------------------|------|---------------|------------|-----------|-------|
| 256 | 0.0566, 0.0723, 0.0625 | 0.0638 | -211, -210, -196 | 5.40 | 0.0000 | 0.064 |
| 484 | 0.0739, 0.0677, 0.0604 | 0.0673 | -296, -413, -307 | 3.15 | 0.0000 | 0.067 |
| 1024 | 0.0959, 0.1023, 0.0935 | 0.0972 | -3.4 (CM1) | 2.36 | 0.0000 | 0.097 |

Delta(N) = mean random final S/E - torus final S/E (torus is 0 at every N).

## Dimensions (final states, non-equilibrated — hints only)
| N | random d_vol | random d_weyl | random flat | torus d_vol | torus d_weyl |
|---|--------------|---------------|-------------|-------------|--------------|
| 256 | 1.99, 2.02, 2.16 | 1.23, 1.49, 1.58 | 0.86-0.89 | 1.98 | 1.45 |
| 484 | 2.46, 2.47, 2.42 | 1.53, 1.61, 1.56 | 0.87-0.89 | 1.99 | 1.82 |
| 1024 | 3.35, 3.48, 3.51 | 2.10, 2.30, 2.05 | ~0.82 | 1.99 | 1.97 |

## Verdict (per preregistration)
- Equilibration: FAILED at both N. Split-Rhat 5.40 (256) and 3.15 (484),
  both far above 1.1; drift is hundreds of sigma in every chain. The chains
  are still descending steeply at the end of 3000 sweeps at every size tried.
- Delta: narrows from 0.097 (1024) to 0.067 (484), then stalls at 0.064
  (256). It does NOT reach 0. The barrier shrinks with decreasing N down to
  ~484 and then stops shrinking.
- Mind-change signal: NO. Requires equilibration; none equilibrated.
  Mind unchanged.
- Torus: frozen (acceptance exactly 0.0000) at every N. The geometric
  basin's local escape barrier does not shrink with N at all.

## Two methodological findings
1. The dimension estimators have N-dependent bias: a PERFECT torus measures
   d_weyl = 1.45 at N=256, 1.82 at 484, 1.97 at 1024. Judging raw d_weyl
   against 2.0 at small N is misleading; the right comparison is the torus
   reference at the same N — and against that, the random chains' d_weyl
   (1.23-1.58 at 256; 1.53-1.61 at 484) is close to geometric.
2. d_vol in the quench states grows with N (2.0 -> 2.45 -> 3.4) while the
   chains are still descending — dimension estimates from non-equilibrated
   quenches are not comparable across N.

## Next question (for Rudy)
CM4 leaves a sharper unknown than it started with: the gap stalls at
~0.065 and no chain equilibrates in 3000 sweeps at ANY size. Is the stall
a matter of TIME (the chains would reach the torus given 10x more sweeps)
or a real phase separation (they never will)? The cheap decisive test is
long runs at N=256: 30,000 sweeps (~30 min/chain). If they reach S/E ~ 0
and equilibrate, it is time. If they stall at ~0.06 forever, it is
separation — and then the answer needs a new move set or Rudy's bigger
machine.

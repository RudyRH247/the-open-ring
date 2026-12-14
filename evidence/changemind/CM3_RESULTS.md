# CM3 Results — Population annealing (bip4, N=1024) + torus stability test

Written 2026-11-28, after the runs, from the checkpoint and logs.
Preregistration: PREREGISTRATION_CM3.md.

## What ran
- PA: R=100 replicas, beta ladder 0 -> 10 in 173 steps (delta = 0.8/sigma_S),
  2 MCMC sweeps per step, seeds 401-500. One runtime restart at step 34/173;
  resumed from checkpoint, identical command. Finished 2026-11-28 21:50:50 CST.
- Torus test: 2 chains, torus start, beta=10, 3000 sweeps, seeds 301/302.

## Torus stability test — STAYS GEOMETRIC (diagnostic only)
- Both chains: final S/E = -0.0000, d_vol = 1.9917, d_weyl = 1.9696,
  flat fraction = 1.000, giant = 1.000.
- Acceptance was EXACTLY 0.0000 in every sweep of both chains: zero moves
  accepted in ~12M proposals. The torus is a deep frozen local minimum at
  beta=10, not an equilibrated state. It proves the geometric phase is
  metastable; it does not prove it is the equilibrium.

## PA — NOT EQUILIBRATED. No dimension verdict (per preregistration)
Final: beta=10, population mean S/E = 0.1959 +- 0.0014, ESS = 98.

### Validation vs gen-11 scan: FAILS above beta=2
| beta | PA mean S/E | scan mean S/E | diff (combined sigma) | result |
|------|-------------|---------------|-----------------------|--------|
| 0.5  | 0.9505 | 0.9497 | +0.2 | PASS |
| 1.0  | 0.8820 | 0.8795 | +0.4 | PASS |
| 1.25 | 0.8242 | 0.8231 | +0.2 | PASS |
| 1.5  | 0.7524 | 0.7500 | +0.3 | PASS |
| 1.75 | 0.6740 | 0.6646 | +1.1 | PASS |
| 2.0  | 0.5841 | 0.5788 | +0.7 | PASS |
| 2.5  | 0.4576 | 0.4052 | +7.6 | FAIL |
| 3.0  | 0.3909 | 0.2838 | +32.7 | FAIL |
| 4.0  | 0.3114 | 0.1941 | +21.2 | FAIL |

(Scan n=3 chains assumed for the combined sigma; the beta>2 failures are
5-10x the scan's own sd, so they do not depend on that assumption.)
PA tracked the scan perfectly up to beta=2, then fell behind and stayed warm.

### Population health: FAILS
- Final distinct ancestors: 1 of 100 (prereg requires >= 20).
  The population collapsed to a single family by step 50 (beta ~ 2.0).
- Last-3-steps stability passes (0.1968 -> 0.1963 -> 0.1959, changes < 1 sigma),
  but that does not rescue the run: a collapsed population can be stably wrong.
- ESS stayed healthy throughout (43-98), so ESS alone does not catch family
  collapse. The ancestor count did its job.

### The decisive comparison
PA's beta=10 S/E = 0.1959 is HOTTER than CM1's fixed-beta chains at the same
beta (0.094-0.102, still descending) and hotter than the gen-11 anneal finals
(0.125-0.137). PA never found the cold states that ordinary MCMC reaches
easily. It annealed one warm family and locked it in.

## Diagnosis: annealing lag
The ladder was spaced for weight overlap (delta*sigma_S ~ 0.8), not for
relaxation. With tau_int ~ 200+ sweeps and only 2 sweeps per beta step, the
population trailed the equilibrium curve by ~100 steps, and resampling
amplified the lag into a single-family collapse. PA is not the wrong method
in principle; it was run too fast for this landscape. Fixing it at N=1024
needs ~50-100 sweeps/step, which costs ~20-40 hours on this VM: not feasible
here.

## Verdict
- PA: NOT equilibrated. No dimension measurement was made (the prereg forbids
  it for a disqualified run). No dimension verdict. Mind unchanged.
- Combined picture after CM1 + WL-A + WL-B + PA + torus test: at N=1024 the
  landscape has (at least) two basins — the frozen geometric torus basin
  (S/E = 0) and the disordered basin random-start chains explore (S/E ~ 0.1
  and falling) — and no method tried so far connects them. Which basin holds
  the Gibbs weight at beta=10 is still open.

## Next question (for Rudy)
Does the barrier between the two basins shrink or grow with N? That is the
question PA's failure leaves behind, and it is answerable: at N=256/512 the
barrier and tau_int are smaller, so the same methods may equilibrate there,
and the N-trend then tells us about large N. The alternative is running the
same tests on Rudy's bigger machine.

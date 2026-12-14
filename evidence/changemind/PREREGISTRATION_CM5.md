# Preregistration CM5 — Time vs separation at N=1024 (Rudy's machine)

Written 2026-11-28, BEFORE any CM5 run. To be run on Rudy's bigger machine
(4 workers), where 30,000-sweep chains are feasible. The driver is
changemind/cm5_driver.py; it checkpoints every 250 sweeps and resumes from
its .npz, so it survives restarts.

## The question (from CM4)
CM4 showed the gap between the random-start basin and the torus stalls at
S/E ~ 0.065 and no chain equilibrates in 3,000 sweeps at ANY size tried
(N=256, 484, 1024). Is the stall a matter of TIME (the chains would reach
the torus given 10x more sweeps) or a real phase SEPARATION (they never
will)? CM5 answers it at N=1024 with 10x longer runs.

## Design (fixed in advance)
- N=1024, bip4, fixed beta=10, 30,000 sweeps each.
- Jobs: 3 random-start chains (seeds 701/702/703) + 1 torus-start chain
  (seed 711). The torus chain tests whether acceptance stays exactly 0
  over ~60M proposals.
- Code: the package's Chain + measure_graph read-only (same pattern as the
  CM1 driver). Nothing is written into the package. Outputs:
  changemind/results/cm5/ (jobs + checkpoints).
- Measurement window: sweeps 15000-30000 (the second half).

## Equilibration criteria (fixed in advance; same as CM1)
- Split-Rhat < 1.1 on S/E over the measurement half across the 3 random
  chains, AND |drift| < 1 sigma in every random chain (drift = linear-fit
  slope of S/E over the measurement half, in units of its standard error).

## Readings (fixed in advance)
- TIME: random chains reach S/E < 0.01 AND equilibrate AND their dimensions
  land in [1.5, 2.5], agreeing within 0.5, giant fraction >= 0.99 (judged
  against the N=1024 torus reference: d_vol 1.99, d_weyl 1.97). Then the
  CM1/CM4 stall was time, geometry IS reachable at N=1024, and the
  equilibrium is geometric. This is a MIND-CHANGE SIGNAL at N=1024 — the
  original question — pending a second independent confirmation.
- SEPARATION: random chains stall at S/E >= 0.04 (or equilibrate there with
  d_vol >= 2.5 or the two estimators disagreeing by > 0.5). Then the
  disordered basin is its own phase at beta=10; the geometric basin is not
  reached from random starts even given 10x time. Mind unchanged. The next
  question then becomes a free-energy comparison between the basins, not
  more dynamics.
- Torus chain: acceptance exactly 0 over 30,000 sweeps confirms the torus
  is absolutely frozen at beta=10; any nonzero acceptance is reported with
  its rate and the final S/E.

## Cost
- ~3 hours per chain on the small VM; on Rudy's machine with 4 workers in
  parallel, roughly 1-2 hours wall time for all four (estimate; the actual
  runtime is recorded in each job file). Run overnight if unsure — the
  checkpoints make it safe.

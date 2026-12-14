# CM5 Results — SEPARATION (time vs separation at N=1024)

Run 2026-12-13 (chains started here after Rudy: "Proceed and do whatever
you need"; his bigger-machine run is now optional replication). Analysis
run firsthand against `PREREGISTRATION_CM5.md` (written 2026-11-28, before
any CM5 run). Job outputs: `results/cm5/jobs/*.json`, bookkeeping error
0.0 in all four chains.

## Design as preregistered

N=1024, bip4, β=10, 30,000 sweeps each: 3 random-start chains
(seeds 701/702/703) + 1 torus-start chain (seed 711). Measurement window
sweeps 15,000–30,000. Equilibration: split-R̂ < 1.1 on S/E across the
random chains AND |drift| < 1σ in every random chain.

Preregistered readings:

- **TIME:** random chains reach S/E < 0.01 AND equilibrate AND dimensions
  in [1.5, 2.5] agreeing within 0.5, giant fraction ≥ 0.99.
- **SEPARATION:** random chains stall at S/E ≥ 0.04 (or equilibrate there
  with d_vol ≥ 2.5 or estimators disagreeing by > 0.5). Then the
  disordered basin is its own phase at β=10; mind unchanged; next question
  is a free-energy comparison between basins, not more dynamics.
- **Torus:** acceptance exactly 0 over 30,000 sweeps confirms absolute
  freezing at β=10.

## Result: SEPARATION

Random chains, final S/E: **[0.0403, 0.0537, 0.0439]**, mean **0.0460** —
all three at or above the 0.04 stall line, none near the 0.01 TIME line.
Split-R̂ = **5.11** (criterion < 1.1: failed). Drifts
**[−717.9, −923.6, −878.2]** σ (criterion |drift| < 1σ: failed by orders
of magnitude). Not equilibrated.

Geometry estimators, random chains: d_vol **2.43 / 2.79 / 2.66**,
d_Weyl **1.48 / 1.58 / 1.56** — the two estimators disagree by ~1.0,
far beyond the 0.5 agreement TIME required. Flat fraction ~0.90–0.92,
giant fraction 0.82–0.91 (TIME required ≥ 0.99). The random-start basin
at 30,000 sweeps is not geometric by any preregistered measure.

Torus chain (seed 711): S/E = **−0.0000**, acceptance **0** over 30,000
sweeps, d_vol **1.99**, d_Weyl **1.97**. Absolute freezing confirmed, as
in CM3/CM4: the geometric basin is a deep frozen minimum, and thermal
dynamics at β=10 does not connect the two basins in either direction
within this budget.

Verdict against the preregistration: **SEPARATION**. The CM1/CM4 stall
was not merely time at 10× budget. Mind unchanged — geometry is not
reached from random starts at N=1024, β=10, by single-swap dynamics.

## Honest scope

- SEPARATION is the preregistered reading **at this budget** (30,000
  sweeps), not a proof about infinite time. The chains were still
  descending slowly at the end (large negative drifts are the signature:
  S/E still falling, nowhere near stationary). A much longer run might
  cross lower; the preregistration deliberately priced that question at
  10× the CM4 budget, and at that price the answer is separation.
- This says nothing about which basin holds the Gibbs weight. The torus
  could still be the equilibrium phase, unreachable by these dynamics;
  the disordered basin could win on entropy. That is exactly the
  free-energy question the preregistration named as next.
- One N (1024), one β (10), one move class (single swap; CM6 showed a
  k=4 block rewire is correct but not effective — the barrier is in the
  action landscape, not the proposal kernel).

## Consequences

- **Observer Engine Exp 3 takes the separation branch.** Exp 2b showed
  verified revision through the Witness gate percolates one exact shared
  present where gated merging froze plural. Exp 3 (geometric substrates)
  is now ungated with the design question: can verified revision pull
  separated substrates together where thermal dynamics could not?
- **SPARC-scale idea parked.** The HEART-intrinsic-scale vs galaxy RAR
  test was gated on CM5 TIME; on SEPARATION it stays parked until/unless
  a geometric equilibrium is established by other means.
- **Next methods** (per CM6 recommendation and the preregistration):
  free-energy comparison between the basins (the deciding quantity),
  defect-targeted rewire (new Hastings factor), or the block kernel as a
  mixer at intermediate β inside a tempering ladder. More single-swap
  dynamics at β=10 is the one thing this result rules out as informative.

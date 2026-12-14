# CM6 prototype test report — k-edge block-rewire move

Written 2026-11-28, after the tests. This is a PROTOTYPE evaluation, not a
preregistration. No long runs were launched; no CM5 file and no CM1–CM4
result was touched. Implementation: `changemind/cm6_blockmove.py`; raw test
outputs: `changemind/results/cm6/*.json`.

## What was built
A symmetric k=4 block-rewire move for bip4 graphs under the exact
Ollivier-curvature action, reusing the package's own njit helpers
(`_local_sum`, `_collect`, `_remove`, `_add`, `has_edge`) exactly the way
`_sweeps_swap` does, so ΔS is computed by local updates only — the full
`total_curvature` is never recomputed per proposal. The move picks 4 edges
uniformly, removes them, and reconnects the 4 U-stubs to the 4 V-stubs by a
uniform random non-identity permutation, resampled until no multi-edge is
created. The kernel mixes block moves with single double-edge swaps
(`p_block`, 0 = single only, 1 = block only) so the two can be compared on
identical graphs in the same code path.

## Kernel tests — all pass

### (a) Bookkeeping: PASS
N=64, 20,096 block moves at β=10, verify mode on (incremental S checked
against `-total_curvature` after EVERY accepted move):
- verified moves: **542**; max error: **0.00e+00**; bookkeeping error at end: **0.0**
- Hastings ratio over all proposals: **[1.0000, 1.0000]** (exactly 1)
- block acceptance while descending: 0.0270; final S/E 0.0742 (7 s runtime)

### (b) Detailed balance at β=0: PASS
Block-only chain, N=64, 2,000 sweeps (256,000 moves) at β=0, vs 200 fresh
random bip4 graphs:
- chain S/E (2nd half): **0.6975 ± 0.0535**
- fresh random S/E: **0.6921 ± 0.0531**
- difference: **+1.30σ** (within noise); block acceptance at β=0: 1.000, as expected
- Hastings ratio: [1.0000, 1.0000]

### (c) Cold-graph acceptance: measured, NOT the hoped-for gain
Quench: N=256 random start, 3,000 single-swap sweeps at β=10 → S/E **0.0479**,
quench single-swap acceptance **0.0021** (matches CM4's ~0.002). Then 200
sweeps of each move type on identical copies of that cold graph:
- block acceptance: **0.0042**; S/E after: 0.0479 (unchanged)
- single acceptance: **0.0014**; S/E after: 0.0479 (unchanged)
- Hastings ratio: [1.0000, 1.0000]; block moves skipped (no valid perm): 0

The block move accepts only ~2–3× as often as a single swap on a cold
graph, and the accepted moves are (nearly) all neutral — neither move type
lowers the action at all in 200 sweeps on this graph.

## Benchmark: mixed chain vs CM4 single-swap-only
N=256, β=10, 3,000 sweeps, p_block=0.5, random start (seed 802), 176 s:

| quantity | mixed (block+single) | CM4 single-only (3 chains) |
|---|---|---|
| final S/E | 0.0605 | 0.057–0.072 |
| drift (2nd half) | −340σ | −196σ to −211σ |
| d_vol | 1.91 | 1.99–2.16 |
| d_weyl | 1.23 | 1.23–1.58 |
| flat fraction | 0.887 | 0.857–0.891 |
| block acceptance | 0.0044 | — |
| single acceptance (same chain) | 0.0024 | 0.0017–0.0022 |

The mixed chain lands squarely INSIDE the CM4 single-only range on every
metric. It does not descend faster or further, and its drift is if anything
worse. The block move changes nothing about the quench trajectory.

## The bug the Hastings check caught (fixed)
The first version checked validity only with `has_edge` against the reduced
graph, and the Hastings ratio came out **1.0909 (= 12/11)** instead of 1.
Root cause: when two chosen edges share a U endpoint AND two share a V
endpoint, a permutation can propose the SAME edge twice — a multi-edge that
the `has_edge` check cannot see (the edge is absent from the reduced graph).
The duplicate then corrupts the graph: a `_remove` leaves a stray copy
behind, so the reverse count is computed against a different graph than the
forward count. The fix is the pairwise-distinctness condition in
`_count_valid`/`_pick_valid` (two proposed edges must not coincide). After
the fix the ratio is exactly 1.0000 on every proposal in every test. The
episode is a good argument for the explicit two-sided counting: the ratio
is provably 1 for this proposal, but only the empirical check caught the
implementation flaw.

## Why the move does not help (diagnosis)
A 4-edge rewire disturbs ~4× the local structure of a single swap, so its
typical |ΔS| is LARGER, and at β=10 the acceptance exp(−β·ΔS) punishes
exactly that. The bigger jump buys ~2–3× acceptance and mostly-neutral
accepted moves, not a way through the barrier. The bottleneck is not the
move size: on a cold graph almost every structural change increases S, so
no blind local rewire — single or block — accepts often. The barrier is in
the action landscape, not in the proposal kernel.

## Recommendation: NOT ready as the basis of a CM6 preregistration
The kernel is CORRECT (bookkeeping exact, Hastings ratio exactly 1,
β=0 uniformity confirmed) and is worth keeping as a validated tool — but a
CM6 built on "same quench, block moves instead of single swaps" would very
likely fail the same way CM1/CM4 did, because the benchmark shows no
descent advantage at the β and N that matter. Do not preregister CM6 on
this move as-is.

What could make a CM6 instead, if CM5 says separation:
- A move that is not blind: e.g. a defect-targeted rewire that picks edges
  adjacent to non-flat (defect) edges. That changes the proposal
  distribution, so the Hastings factor must be re-derived for it (it will
  NOT be 1 in general) — new prototype, new kernel tests.
- Or use the validated block kernel where it helps: at intermediate β,
  where ΔS matters less, inside a tempering/annealing ladder — i.e. the
  move as a mixer, not as the barrier-crosser.
- Or abandon dynamics for the separation question and compare the basins
  by free energy instead (e.g. estimate the log-partition-function ratio
  between the torus basin and the disordered basin).

## Caveats
- Test (b) is a +1.30σ agreement on the S/E mean (and matching stds), from
  200 fresh graphs — a pass, but not a high-precision uniformity proof.
  A stronger check would use more fresh samples and a second statistic.
- Test (c) and the benchmark are single-seed comparisons (quench seed 801,
  benchmark seed 802) against three CM4 chains; the 2–3× acceptance factor
  is indicative, not precise. The no-descent-advantage conclusion is robust
  to that, since the mixed final S/E sits inside the CM4 range.
- The Hastings ratio being exactly 1.0000 is verified empirically on every
  proposal in these tests (tens of thousands); the proof in the code comment
  plus the β=0 uniformity test is the argument that it holds in general.
- Speed: a mixed sweep costs ~2× a single-swap sweep (larger local-sum
  set); 3,000 mixed sweeps at N=256 took 176 s on this VM.

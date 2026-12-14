# Preregistration CM2 — Wang-Landau equilibration test of the Ollivier action (bip4, N=1024)

Written 2026-11-28, BEFORE any CM2 run. Amended only by dated note below, never after
seeing results.

## Background and why the method changed
- CM1 (fixed beta=10, 3 x 3000 sweeps) FAILED to equilibrate (split-Rhat 2.36, drift
  -3.4 sigma, tau_int ~215 sweeps, action still falling). No dimension verdict drawn.
- Parallel tempering was costed from gen-11 scan data (sigma_S ~ 13-30): a full-range
  ladder beta=0.5..10 needs ~166 replicas and ~92,000 swap cycles (~720 hours) per
  round trip at N=1024. Infeasible on this VM. Rudy chose Wang-Landau instead.
- Wang-Landau (WL) learns the density of states g(S) with ONE chain doing a
  flat-histogram walk in the action S. No replica ladder; cost scales with the
  S-range diffusion, not K^3. Same physics question, same verdict rules as CM1.

## Question
Do equilibrated beta=10 states of the exact Ollivier-curvature action on bipartite
4-regular graphs at N=1024 show a finite stable dimension near 2, or does the
negative result survive equilibration?

## Model (unchanged from gen 11)
- Space: bip4 (bipartite 4-regular simple graphs, N=1024, E=2048). Move: double-edge
  swap preserving the bipartition. Action S = -sum_e kappa_0(e), exact Ollivier
  curvature, idleness 0.
- Code: the package's own validated njit helpers are imported read-only
  (models.ollivier_action: _collect, _local_sum, _remove, _add, has_edge,
  total_curvature, make_chain). ONLY the acceptance rule is new (WL instead of
  Metropolis). NOTHING is written into the package; outputs live in
  changemind/results/wl/.

## WL protocol (fixed in advance)
- Bins: S/E in [-0.1, 1.2], width 0.005 (260 bins). S is a multiple of 0.25, so bins
  are well populated.
- Proposal: identical to the package's _sweeps_swap single step. WL acceptance:
  p = min(1, exp(ln_g[bin_old] - ln_g[bin_new])). After each step:
  ln_g[bin_current] += ln_f; hist[bin_current] += 1.
- ln_f schedule: start 1.0, halve at each level. Level ends when the histogram is
  FLAT: min(hist[visited]) >= 0.8 * mean(hist[visited]) over bins visited in this
  level, AND the visited range spans S/E in [0.05, 0.90] (cold and hot ends both
  reached). Cap 5,000,000 steps per level; if the cap is hit without flatness,
  halve ln_f anyway and RECORD the failure (it counts against convergence).
- Convergence: ln_f < 1e-4 reached with every level flattened (no cap failures).
  If any level hit its cap, the run is marked NOT CONVERGED and no dimension
  verdict is drawn.
- Checkpointing: full state (nbr, deg, S, ln_g, hist, hist_level, ln_f, step count,
  chunk seed) saved to changemind/results/wl/ckpt/ after every 200,000-step chunk.
  Resumable across VM replacement.
- Runs: WL-A (seed 201) first. WL-B (seed 202, independent) second, ONLY if WL-A
  converges and validates. Two runs are the R-hat-like cross-check: they must agree.

## Validation (before any dimension claim)
Reweight the converged g(S) to compute <S/E>(beta) at the 9 gen-11 scan betas
(0.5, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0) and compare with the scan means.
- At beta <= 2.0 (scan chains closest to equilibrated): agreement within 2 combined
  sigma, where sigma combines the scan sd and the WL reweighting uncertainty.
- At beta > 2.0: the scan chains were still descending, so their means are biased
  HIGH. WL must be at or BELOW the scan mean there (never above by more than 2 sigma).
- If validation fails, the WL run is rejected: no dimension verdict, report and stop.

## Production sampling (only if converged + validated)
- Freeze ln_g (ln_f = 0). Flat-histogram walk, 2,000,000 steps, recording the graph
  every 100,000 steps (20 snapshots per run).
- For beta=10, each snapshot has weight w = exp(-10*S - ln_g[bin(S)]). Draw 8
  snapshots per run by weighted resampling, spread across the production run.
- Measure each drawn graph with the package's measure_graph (same as CM1).
- Equilibrated beta=10 action: the reweighted mean <S/E>(beta=10) from g(S).

## Verdict criteria (fixed in advance)
- EQUILIBRATED iff: WL converged (above) AND validated (above) AND WL-A and WL-B
  reweighted <S/E>(beta=10) agree within 2 combined sigma AND the drawn samples'
  d_vol / d_Weyl scatter is consistent with sampling noise (no systematic drift
  across the production run).
- MIND CHANGES (pending multi-N test) iff equilibrated AND, across the 16 drawn
  samples, median d_vol AND median d_Weyl are both in [1.5, 2.5], they agree within
  0.5 of each other, and median giant fraction >= 0.99.
- MIND UNCHANGED iff equilibrated AND median d_vol >= 4 or median d_Weyl >= 2.5 or
  they disagree by > 0.5.
- If NOT equilibrated: no dimension verdict. Report the failure and the next step
  (longer WL / 1/t-WL / different method). Do not move the goalposts.

## What this does NOT do
- No writes into the package. No changes to gen-11/gen-12 data. No claim about
  large-N behaviour from N=1024 alone: a signal here warrants a multi-N follow-up
  (N=512/2048), exactly as in CM1's Phase 2.

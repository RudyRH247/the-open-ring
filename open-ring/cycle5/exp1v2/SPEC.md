# Exp 1 v2 — SPEC (implementation spec, frozen at write time)

Status: FROZEN design document. Written by the designer before any v2 condition has been run by anyone.
Companion: PREREG.md (hypotheses, falsifiers, analysis, adoption bar). Read both.
Source of truth for the original model: `/workspace/open-ring/sources/upload1/evidence_bundle/observer/exp1_gate_vs_exchange.py`
(cited below as ORIG:<line>, line numbers as in `cat -n` of that file, 174 lines).
Original reference results: same folder, `exp1_raw.json` (168 runs, per-run `final_R`, and `graphs` with edges + phi0 for seeds 0-23) and `exp1_summary.json`.

Labels used: [VERIFIED] = read directly from the files above this session; [DESIGN] = a choice made here, fixed; [SPECULATION] = not established.

## 0. Ground rules for implementers (blind duplicates)

1. Two implementers (A, B) work independently in `/workspace/open-ring/cycle5/exp1v2/A/` and `.../B/`. Neither reads the other's directory, nor any file in this folder other than PREREG.md and SPEC.md. Do not read cycle3/ A or B either (it is a different design).
2. The designer's algorithm text in section 3 is normative. Where this spec is silent, do NOT choose silently: write the choice into `A|B/ambiguities.md` BEFORE running anything, and choose the most literal reading of ORIG.
3. You MAY copy `circ_diff`, `random_regular_graph` and the graph/phi0 construction verbatim from ORIG:23-26, 29-47, 148-150 (these are not under test). You must write the run loop yourself from section 3; do not copy ORIG:75-132 and edit it.
4. Do not run any new-condition (control-stream, open, B, B_fixed, C) simulation until the sanity gate (PREREG section 6, step S0-S2) has passed. Debugging is allowed only against the sanity data (original conditions). Log every sanity attempt (what changed, result) in `sanity_log.md`.
5. Before the first non-sanity run: write `code.sha256` (sha256 of your single implementation file) and `env.txt` (python and numpy versions). The implementation file must not change afterwards. If a bug is found later, do not edit in place: copy to a new file, record it in `deviations.md` with the reason, and report both runs' outputs.
6. No outcome peeking: do not print or inspect any aggregate (mean R, D, CI) of a non-sanity condition until the whole run is finished and `results.csv` is written. Progress logs may show counts and timings only.
7. Report errors, mismatches and negatives as prominently as matches, with both values.

## 1. The original model, pinned [VERIFIED unless marked]

The original is NOT a continuous-time Kuramoto model. There is no K, no dt, no per-step Gaussian forcing term and no natural frequency. It is an asynchronous pairwise "gossip" on a graph (see ambiguity list in section 8). The terms in the brief map as follows:

| Brief term | In the original | Value | Cite |
|---|---|---|---|
| N | number of observers | 200 | ORIG:139 (`n=200`), design in exp1_raw.json |
| topology | random 4-regular simple graph, configuration model, whole-matching rejection; E = 400 undirected edges | deg 4 | ORIG:29-47, 149 |
| coupling "K" | ALPHA, the fraction of the way each endpoint moves | 0.3 | ORIG:16 |
| noise | observation noise sigma, Gaussian, applied to the reported phase | SIGMA0 = 0.6 | ORIG:17, 104-105 |
| dt | none; one step = one pairwise interaction on one uniformly random edge with random initiator | n/a | ORIG:93-94, 99-102 |
| T | steps | 30000 | ORIG:139 |
| initial phases | iid Uniform[0, 2pi), drawn from the graph RNG immediately after the graph | | ORIG:150 |
| graph/phi0 RNG | `np.random.default_rng(7919*seed + 13)` | | ORIG:148 |
| dynamics RNG | `np.random.default_rng(1000003*seed + 101*ci + 7)`, ci = condition index | | ORIG:154 |
| draws per run | in this order: `edge_idx = rng.integers(0,E,size=steps)`, `flip = rng.integers(0,2,size=steps)`, `z = rng.standard_normal(size=(steps,2))` | | ORIG:93-95 |
| seeds (original) | 0..23 | 24 | ORIG:139 |
| conditions (original) | control (ci=0), then delta in [0.05, 0.1, 0.2, 0.4, 0.8, 1.6] with ci = 1..6 | | ORIG:19, 140, 153 |
| circular difference | `d=(a-b)%2pi; d-2pi if d>pi else d`, so range is (-pi, pi] | | ORIG:23-26 |
| per-step bookkeeping | running sums sx, sy of cos/sin; R = hypot(sx, sy)/n; `set_phi` updates sums incrementally then stores `new % 2pi` | | ORIG:79-89 |

Original control step (ORIG:103-109), for initiator i and target j, with u,v = edges[e], `(i,j) = (v,u) if flip[t] else (u,v)` (ORIG:101-102):
`obs_j = phi[j] + z[t,0]*0.6`; `obs_i = phi[i] + z[t,1]*0.6`; `new_i = phi[i] + 0.3*circ_diff(obs_j, phi[i])`; `new_j = phi[j] + 0.3*circ_diff(obs_i, phi[j])`; both computed from pre-update phases, then both set.

Original gate step (ORIG:110-123), the part being replaced: `d = 2*e + flip[t]`; `err = circ_diff(z[t,0]*sigma[d], 0.0)`; pass iff `abs(err) <= delta`; on pass both phases move 0.3 toward the **noise-free** circular mean of the two TRUE phases (mean = atan2(sin_i+sin_j, cos_i+cos_j), `new_x = phi[x] + 0.3*circ_diff(mean, phi[x])`), `sigma[d] = max(0.02, 0.9*sigma[d])`; on fail nothing moves and `sigma[d] = max(0.02, 0.92*sigma[d])`; `sigma` is a list of length 2E, initial 0.6 (ORIG:92). **err depends only on z[t,0] and sigma[d]; phases do not enter it** (ORIG:112). This is the design flaw. [VERIFIED by reading ORIG:112-113; also reported by the cycle-4 blind checkers.]

## 2. What stays identical in v2

Everything in section 1 except the acceptance test. In particular the pass-move rule (noise-free circular mean, alpha 0.3), sigma bookkeeping constants (init 0.6, factors 0.9 pass / 0.92 fail, floor 0.02), graph, phi0, T, N, alpha, the RNG draw layout.

## 3. Algorithms (normative)

Common per-step prologue (ALL conditions, identical to ORIG:100-102): `e = int(edge_idx[t]); u,v = edges[e]; (i,j) = (v,u) if flip[t] else (u,v); d = 2*e + (1 if flip[t] else 0)`. All three arrays are always drawn in full, in the layout above, even when a condition ignores some of them (this keeps streams identical across conditions that share ci).

Common epilogue: after the step's update, `R_t = hypot(sx,sy)/N` using the incrementally maintained sums (do it this way, not by recomputing from phases, so floating-point results can coincide). Record R_t for t >= T - T//10 (t = 27000..29999 for T=30000, 0-indexed, i.e. 3000 values, each AFTER step t's update).

Definitions: `circ_diff` as ORIG:23-26. `pass_move(i,j)`: `mean = atan2(sin(phi_i)+sin(phi_j), cos(phi_i)+cos(phi_j))`; `new_i = phi_i + 0.3*circ_diff(mean, phi_i)`; `new_j = phi_j + 0.3*circ_diff(mean, phi_j)`; `set_phi(i,new_i); set_phi(j,new_j)` (both new values computed before either set, as ORIG:115-120).

**control (ci=0):** exactly ORIG:104-109 (section 1). No gate. Pass rate undefined.

**noise_gate(delta) (original, sanity only):** exactly ORIG:111-123. ci = index of delta in the grid + 1 (so 1..6). Reproduces the original.

**open (ungated, true-mean update):** always do `pass_move(i,j)`. No sigma. Purpose: isolates the effect of the gate from the effect of the update rule (the original compared a noise-free-mean update against a noisy-observation update, so "gate vs control" mixes two things). Uses stream ci=0. pass_rate = 1 by definition.

**corrected_gate B, "agreement-predicted gate" (the main v2 gate), parameter delta, adaptive sigma:** Receiver (= initiator) i holds the prediction "my neighbour is where I am", i.e. predicted neighbour phase `pred = phi[i]` (DESIGN: the consensus prediction; chosen so that acceptance depends on actual agreement; a learned per-edge belief was considered and rejected because it would test neighbour stability, not agreement, see PREREG section 9). The neighbour's reported phase is `rep = phi[j] + sigma[d]*z[t,0]` (observation noise sigma_obs = sigma[d], same per-directed-edge adaptive sigma as the original: init 0.6, floor 0.02). Then:
- `err = circ_diff(rep, phi[i])`
- pass iff `abs(err) <= delta` (<=, as ORIG:113)
- pass: `pass_move(i,j)`; `sigma[d] = max(0.02, 0.9*sigma[d])`
- fail: no phase moves; `sigma[d] = max(0.02, 0.92*sigma[d])`
`phi[i]`, `phi[j]` are the PRE-step phases (nothing changes before the test). z[t,1] unused. Stream ci=0 (common random numbers with control and open).

**corrected_gate_fixed B_fixed (sensitivity variant):** as B but `sigma_obs = 0.6` constant, no sigma bookkeeping. rep = phi[j] + 0.6*z[t,0].

**proximity_gate C (Q-07), parameter delta:** oracle version of B: `err = circ_diff(phi[j], phi[i])` using TRUE phases, pass iff `abs(err) < delta` (STRICT <, per the Q-07 wording; the original's <= and this differ only on a measure-zero set but implement as written). pass: `pass_move(i,j)`; fail: no move. No sigma. z not used. Stream ci=0.

**Stream indices (DESIGN):** control, open, B, B_fixed, C all use ci = 0, i.e. `default_rng(1000003*seed + 7)`: identical edge schedule, orientation and noise draws across these conditions for a given seed (common random numbers, pairs the comparison). noise_gate(delta) uses the ORIGINAL ci = 1..6 (needed for byte reproduction). Control's stream is the same in the original (ORIG:154 with ci=0), so control reproduces the original control.

## 4. Seeds and graphs

For seed s: `grng = default_rng(7919*s+13)`; edges = `random_regular_graph(200, 4, grng)`; phi0 = `list(grng.uniform(0, 2pi, size=200))` (ORIG:148-150). All conditions of a seed share edges and phi0.

| Set | Seeds | Used for |
|---|---|---|
| SANITY | 0..23 | reproduction of the original; control + noise_gate x6 |
| SEL (selection) | 0..31 | choosing delta* per variant (PREREG section 4). Includes the sanity seeds |
| CONF (confirmation) | 100..163 (64 seeds) | all confirmatory tests. Fresh seeds, never used to choose anything |
| LONG | 100..131 (first 32 of CONF) | long-horizon secondary (T=150000) |

## 5. Condition grid and run list (normative)

delta grid G = [0.05, 0.1, 0.2, 0.4, 0.8, 1.6].
- SANITY seeds 0..23: control, noise_gate(delta) for delta in G (7 conditions, ci as in ORIG).
- SEL seeds 0..31 and CONF seeds 100..163 (96 seeds): control, open, B(delta) x6, B_fixed(delta) x6, C(delta) x6 = 20 conditions. (control on seeds 0..23 is the same run as the SANITY control; compute once, use for both.)
- LONG: seeds 100..131, T=150000, conditions control, open, B(delta*_B), C(delta*_C) where delta* from PREREG section 4 (selected on SEL at T=30000). The long-horizon metric window is the last 10% = last 15000 steps.
Run count: 24x7 (sanity; control shared, so +144 new) + 96x20 + 32x4 = about 2200 runs at T=30000 (+128 at 150000). Pure Python is fine (~minutes to an hour).

## 6. Per-run outputs (`results.csv`, one row per run, exactly these columns)

`set` (SANITY|SEL|CONF|LONG), `seed`, `T`, `condition` (control|open|noise_gate|B|B_fixed|C), `delta` (blank for control/open), `ci`, `final_R` (R after the last step, as ORIG:127), `R_last10` (mean of the recorded R_t, section 3 epilogue), `time_to_09` (first t+1 with R>=0.9, blank if never; as ORIG:98, 124-125, 0 if R0>=0.9), `largest_component_frac` (ORIG:50-72, tol 0.1, on final phases), `pass_rate` (passes/T; blank for control), `mean_absdiff_pass`, `mean_absdiff_fail` (mean of |circ_diff(phi_i, phi_j)| on the PRE-step true phases over attempts that passed / failed; blank if none; blank for control; for open, fail is blank).
Also write `results_sanity_compare.csv`: per (seed, condition) in SANITY: your final_R, the original final_R from exp1_raw.json, and abs difference. Floats written with repr / 17 significant digits.

## 7. Analysis (normative; implement exactly, in `analyze.py`, run once, after results.csv exists)

All as in PREREG section 4-5. Bootstrap: `rng = np.random.default_rng(20261213)`; for each test, `idx = rng.integers(0, n, size=(10000, n))`; `boots = diffs[idx].mean(axis=1)`; CI = `np.percentile(boots, [2.5, 97.5])` (linear interpolation, numpy default). The tests are evaluated in the fixed order listed in PREREG section 4 so that the rng sequence is the same for both implementers. Write `analysis.json` with the keys named in PREREG section 8.

## 8. Ambiguities and flaws in the original that I had to resolve (designer's list)

1. [VERIFIED] No K, dt or continuous noise exist. The brief's "K" is ALPHA = 0.3 and "noise" is the 0.6 observation noise. Resolved by the mapping table above; nothing was invented.
2. [VERIFIED] ORIG docstring (ORIG:3-6) and PROGRAMME.md say the gate "predicts the neighbour's phase" and "on fail ... correction". The code has no prediction and no correction other than shrinking sigma (ORIG:112, 123). v2 supplies a prediction (the receiver's own phase, B) only for acceptance. The correction/learning story is not implemented; only the sigma shrink bookkeeping is kept (that is the original's behaviour).
3. [VERIFIED] The docstring says PREREGISTRATION.md; that file is not in the evidence bundle (only PROGRAMME.md). The original preregistered predictions are only recoverable from exp1_summary.json `_scoring`. I did not rely on it.
4. [VERIFIED from exp1_summary.json] The page's "best gate delta=0.8, margin -0.164" is NOT the best gate by mean final_R. By the summary, delta=1.6 has the higher mean (0.82055 vs 0.78855). control - best = 0.95270 - 0.82055 = 0.13215, i.e. margin -0.1321 at delta=1.6; the -0.1641 figure is at delta=0.8. Both are sanity targets (PREREG section 6). The brief's phrasing "best gate delta=0.8" is therefore a mismatch with the original's own summary.
5. [VERIFIED] The original metric is final_R (the R after the last step, ORIG:127), not the mean over the last 10% of steps. v2's primary metric is R_last10 (as the brief asks); the sanity gate is judged on final_R so that it compares like with like. Both are recorded in every run.
6. [VERIFIED] The original "paired seeds" share graph and phi0 across conditions, but noise/schedule streams differ per condition (ci in ORIG:154). v2 new conditions share the ci=0 stream (stricter pairing). noise_gate keeps the original ci to reproduce.
7. [VERIFIED] The z[t,1] draw is unused in the gate branch, and z[t,0] serves as the gate noise. v2 uses z[t,0] as the report noise for B, B_fixed; z[t,1] stays unused.
8. [VERIFIED] The gate in the original uses the noise-free true circular mean on pass while control moves toward noisy observations. Contrast also in speed: per exchange the phase difference shrinks by a factor 0.4 in control (each moves 0.3 of the way toward the other's observation) vs 0.7 under the true-mean rule (each moves 0.3 of the way to the midpoint). From exp1_summary.json, median time_to_09 among runs that reached it is 5991.5 (control) vs 20726 (delta=1.6), 22015 (0.8): the original gate is slower to converge even when it passes ~everything (pass_rate 0.9997 at delta=1.6). So "gate vs control" is confounded with the update rule. The `open` condition exists to remove that confound. [The explanation of the slowness is a derivation, labelled SPECULATION until the open condition is run.]
9. [VERIFIED] circ_diff returns (-pi, pi] (ORIG:23-26), though its docstring says [-pi, pi]. Only matters at exact pi. Keep as coded.
10. [VERIFIED] The incremental sx, sy sums are floating-point accumulations (ORIG:79-89); R at step t depends on update order. Implement identically (initial sums by python `sum` over phi0 in index order; `set_phi` does `sx += cos(new) - cos(phi[i]); sy += ...` using the stored old phase, then `phi[i] = new % 2pi`, note cos/sin are taken of the UNWRAPPED `new`, as in ORIG:82-86). Order of the two set_phi calls: i then j.
11. [VERIFIED] On pass, the gate stores sigma updates after the move; B/B_fixed/C do not change that order for phases.
12. [VERIFIED] The graph sampler consumes a variable number of RNG draws; expected acceptance for a 4-regular configuration model is roughly e^-3.75 = 0.02 [SPECULATION: textbook asymptotic], so many retries per seed are normal. Phi0 is drawn after, from the same generator, so it depends on the number of retries; use ORIG's function verbatim.

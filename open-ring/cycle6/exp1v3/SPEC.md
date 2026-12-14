# Exp 1 v3 — SPEC (implementation spec, frozen at write time)

Status: FROZEN design document, written by the designer before any v3 confirmation or tuning run. Companion: PREREG.md (hypotheses, rules, power, budget). Read both. Where they differ, SPEC governs algorithms and PREREG governs decisions.
Labels: [VERIFIED] read from a file this session; [DESIGN] chosen here and fixed; [SPECULATION] not established.
Original model source of truth: `/workspace/open-ring/sources/upload1/evidence_bundle/observer/exp1_gate_vs_exchange.py` (ORIG, line numbers as in `cat -n`, 174 lines), with `exp1_raw.json` and `exp1_summary.json` beside it.
v2 documents (frozen, readable): `/workspace/open-ring/cycle5/exp1v2/PREREG.md` (sha256 c6929349…) and `SPEC.md` (sha256 a3f9df53…). v3 restates every algorithm it needs below; v2 SPEC sections 1 and 3 are an authoritative second description of the same model, and a v3 vs v2 difference is a v3 SPEC rule.

## 0. Ground rules for implementers (two blind duplicates)

1. Two implementers, A and B, work only in `/workspace/open-ring/cycle6/exp1v3/A/` and `.../B/`. Neither reads the other's directory.
2. ALLOWED reads: this SPEC.md, PREREG.md, `REF/v2_reference.csv` (in this folder, read-only, hash in FROZEN.sha256), ORIG and its json files, v2 PREREG.md and SPEC.md. FORBIDDEN: anything under `cycle5/` other than those two v2 documents (in particular cycle5/exp1v2/A and /B, which hold v2 implementations and results), `cycle6/exp1v3/design/` (the designer's timing code and power calculations), `cycle6/exp1v3/A` or `B` of the other implementer, `ledger.jsonl`, `cycle3/`, `cycle4/`. If you have already seen a forbidden file, say so in ambiguities.md before you start and continue.
3. You MAY copy `circ_diff`, `random_regular_graph`, `largest_component_frac` and the graph and phi0 construction verbatim from ORIG:23-26, 29-47, 50-72, 148-150 (not under test). Write the run loop yourself from section 3; do not copy ORIG:75-132 and edit it.
4. Where this SPEC is silent, do NOT choose silently. Write the choice into `ambiguities.md` BEFORE running anything and choose the most literal reading of ORIG and of this SPEC.
5. Stage order is mandatory (section 5): Stage 0 (sanity) must fully pass before Stage 1; Stage 1 before Stage 2; Stage 2 before Stage 3. Before the first non-sanity run write `code.sha256` (sha256 of your single implementation file, plus analyze.py) and `env.txt` (python and numpy versions). Implementation files must not change afterwards. A bug found later is not fixed in place: copy to a new file, record in `deviations.md` with the reason, and report both runs' outputs.
6. No outcome peeking: do not print, plot or inspect any aggregate (mean R, any D, CI, delta*-table, gap) of a non-sanity condition until Stage 3 is finished and results.csv is written. Progress logs may show counts and timings only. Exception: the delta* selection (section 5, Stage 1) is computed by code and written to `delta_star.json`; you may read the selected values, not the table of means behind them (the code writes that table to `tune_means.json`, which is opened only at report time).
7. Budget guard: log wall time per stage in `timing.json`. If at any point the projected total exceeds 2 hours of single-core time, stop and ask the designer; do not cut seeds or conditions yourself.
8. Report errors, mismatches and negatives as prominently as matches, with both values.
9. Use `NPROC` at most 4 worker processes (the two implementers may run at the same time on an 8-core box).

## 1. The model, pinned [VERIFIED from ORIG and v2 SPEC unless marked]

It is NOT a continuous-time Kuramoto model: it is asynchronous pairwise gossip on a graph. One step = one interaction on one uniformly random edge with a random initiator.
- N = 200 observers; random 4-regular simple graph (configuration model with whole-matching rejection, ORIG:29-47), E = 400 undirected edges, sorted edge list of (u,v) with u<v.
- ALPHA = 0.3 (fraction of the way each endpoint moves); SIGMA0 = 0.6 (observation noise); SIGMA_MIN = 0.02.
- Graph and initial phases for seed s: `grng = default_rng(7919*s+13)`; `edges = random_regular_graph(200, 4, grng)`; `phi0 = list(grng.uniform(0, 2*pi, size=200))` (ORIG:148-150). All conditions of a seed share edges and phi0.
- Dynamics RNG: `default_rng(1000003*seed + 101*ci + 7)`. Draws per run, in this order, always all three in full whatever the condition uses: `edge_idx = rng.integers(0, E, size=T)`, `flip = rng.integers(0, 2, size=T)`, `z = rng.standard_normal(size=(T, 2))`. ci = 0 for every condition except the ORIGINAL noise gate reproduction in Stage 0 (ci = 1..6, section 3).
- `circ_diff(a,b)`: `d=(a-b)%2pi; return d-2pi if d>pi else d`, range (-pi, pi] (ORIG:23-26). Keep as coded.
- Per-step prologue (all conditions): `e=edge_idx[t]; u,v=edges[e]; (i,j)=(v,u) if flip[t] else (u,v); d=2*e+(1 if flip[t] else 0)`; i is the initiator/receiver. Phases `phi[i], phi[j]` used in every test are the PRE-step phases.
- Order parameter: running sums `sx, sy` of cos and sin of the phases, initial sums by python `sum` over phi0 in index order; `set_phi(k,new)` does `sx += cos(new) - cos(phi[k]); sy += sin(new) - sin(phi[k]); phi[k] = new % 2pi` (cos and sin of the UNWRAPPED new, old value is the stored wrapped phase; ORIG:79-89). `R_t = hypot(sx,sy)/N` taken after step t's update (t = 0-indexed). Do not recompute R from the phases.
- `pass_move(i,j)` [v2 SPEC s3]: `mean = atan2(sin(phi_i)+sin(phi_j), cos(phi_i)+cos(phi_j))`; `new_i = phi_i + 0.3*circ_diff(mean, phi_i)`; `new_j = phi_j + 0.3*circ_diff(mean, phi_j)`; both new values computed first from the pre-step phases, then `set_phi(i,new_i)` then `set_phi(j,new_j)`.

## 2. Constants and grids [DESIGN]

- T_P = 300000 (primary horizon), T_30 = 30000 (secondary, v2 horizon), T_600 = 600000 (asymptote check). All divisible by 3000 and by 1000.
- delta grid G3 (12 values, exactly these floats): [0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, math.pi]. `math.pi` is the python float. Note [DESIGN, derivable, checked by sanity S-PI]: because circ_diff returns values in (-pi, pi], |err| <= math.pi is always true, so B(math.pi) and B_fixed(math.pi) accept every attempt and must reproduce the OPEN condition per run.
- Original delta grid for Stage 0 only: [0.05, 0.1, 0.2, 0.4, 0.8, 1.6] with ci = 1..6.
- Metric windows, with w = T//10 and 0-indexed t: `R_last10` = mean of R_t for t in [T-w, T) (PRIMARY metric; for T_P this is steps 270000..299999); `R_prev10` = mean of R_t for t in [T-2w, T-w); `R_w30k` = mean R_t for t in [27000, 30000) (blank if T<30000); `R_w150k` = mean R_t for t in [135000, 150000) (blank if T<150000); `final_R` = R after the last step.

## 3. Algorithms (normative)

All use the prologue of section 1 and draw all three arrays in full.

**control** (ci=0): ORIG:104-109. `obs_j = phi[j] + 0.6*z[t,0]`; `obs_i = phi[i] + 0.6*z[t,1]`; `new_i = phi[i] + 0.3*circ_diff(obs_j, phi[i])`; `new_j = phi[j] + 0.3*circ_diff(obs_i, phi[j])`; compute both from pre-step phases, then set_phi(i), set_phi(j). No gate; pass statistics blank.

**open** (ci=0): always `pass_move(i,j)`. pass_rate = 1.

**noise_gate(delta)** (ORIGINAL flawed gate, ORIG:111-123): `err = circ_diff(z[t,0]*sigma[d], 0.0)`; pass iff `abs(err) <= delta`; pass: `pass_move(i,j)` and `sigma[d] = max(0.02, 0.9*sigma[d])`; fail: no move and `sigma[d] = max(0.02, 0.92*sigma[d])`. `sigma` is a list of length 2E, initial 0.6. Stream: ci = index of delta in the ORIGINAL grid + 1 in Stage 0 (reproduction); ci = 0 in Stage 2 (the V1 reference run at delta*_B).

**B(delta)** (corrected gate, adaptive noise; the v2 primary gate): `rep = phi[j] + sigma[d]*z[t,0]`; `err = circ_diff(rep, phi[i])`; pass iff `abs(err) <= delta`; pass: `pass_move(i,j)` then `sigma[d] = max(0.02, 0.9*sigma[d])`; fail: no move, `sigma[d] = max(0.02, 0.92*sigma[d])`. z[t,1] unused. ci=0.

**B_fixed(delta)**: as B with the constant `rep = phi[j] + 0.6*z[t,0]` and no sigma bookkeeping. ci=0.

**N_B(delta) and N_Bf(delta)** (timing-matched null gates, NEW in v3; phase-blind by construction): for a seed, first run B(delta) (resp. B_fixed(delta)) at the same T and record, per step, whether it passed. Define `p[b] = (number of passes of that run in steps 1000*b .. 1000*b+999) / 1000` for b = 0..T/1000-1. Null stream: `nrng = default_rng(9000011*seed + 17)`, `u = nrng.random(size=T)` (float64 uniform on [0,1), one array, drawn in full). Null step: pass iff `u[t] < p[t//1000]` (strict <); pass: `pass_move(i,j)`; fail: nothing. No sigma and no use of z. The null run uses the same ci=0 dynamics stream (same edge schedule and orientation as B) and records the same pass statistics. Implementers re-run the matching gate inside the null job (deterministic), so no file hand-off is needed. A null with `p[b]=1` for all b must reproduce OPEN (sanity S-PI).

**Pass statistics** (every gated and null run): `n_pass, n_fail`; `pass_rate = n_pass/T`; `mean_absdiff_pass` and `mean_absdiff_fail` = mean of `abs(circ_diff(phi_i, phi_j))` on the PRE-step TRUE phases over attempts that passed (failed); blank if the count is 0. Open: fail blank.

**time_to_09**: first t+1 with R_t >= 0.9; 0 if R0 >= 0.9 initially; blank if never (ORIG:98, 124-125). **largest_component_frac**: ORIG:50-72, tol 0.1, on the final phases.

## 4. Seeds and sets [DESIGN]

| Set | Seeds | Role |
|---|---|---|
| SANITY | 0..23 | reproduction of the original (Stage 0, S-ORIG); also seeds 0..7 for S-PI |
| REPV2 | 100..163 (T=30000), 100..131 (T=150000) | reproduce v2 results from REF/v2_reference.csv (Stage 0, S-REP). Never used for any v3 inference |
| TUNE | 1000..1063 (64 seeds) | choose delta* (Stage 1). Fresh |
| CONF | 2000..2255 (256 seeds) | all confirmatory tests (Stage 2 and 3). Fresh, never used for selection |
| CONF64 | 2000..2063 (first 64 of CONF) | full-curve and asymptote analyses |
[VERIFIED by designer] The sets TUNE, CONF, v2's SEL (0..31) and CONF (100..163), and the designer's timing seed (9001) are pairwise disjoint, and the graph, dynamics (ci 0..6) and null RNG seed values 7919s+13, 1000003s+101ci+7, 9000011s+17 do not collide across any used seed. Verify the disjointness in code at start (S-DISJ).

## 5. Stages and run list (normative)

**Stage 0 — sanity. Everything here must pass before any other run.**
- S-ORIG (reproduce the ORIGINAL): SANITY seeds 0..23, T=30000: control (ci=0) and noise_gate(delta) for the six original deltas (ci 1..6). Compare final_R per run with `exp1_raw.json` `runs`, and edges and phi0 (rounded to 6 d.p.) with `graphs[str(seed)]`. PASS iff the graphs match exactly and max per-run |final_R - original| <= 1e-12 (v2 got 0.0 for both implementations; the aggregate bounds of v2 PREREG S1-S2 are implied).
- S-REP (reproduce v2 byte-for-byte): run exactly the REPV2 rows listed in `REF/v2_reference.csv` (352 rows: CONF seeds 100..163 at T=30000 for control, open, B(1.6), B_fixed(1.6); LONG seeds 100..131 at T=150000 for control, open, B(1.6)) with the v2 layout (T as the run length, ci=0, algorithms of section 3) and compare final_R and R_last10. PASS iff max abs difference <= 1e-9 over all 352 rows [the two v2 implementations differed from each other by at most 4.2e-13, VERIFIED]. Report the maximum.
- S-PI: seeds 0..7, T=30000: B(math.pi), B_fixed(math.pi) and N_B/N_Bf with all-ones p must each equal OPEN per run (final_R, R_last10, within 1e-12), and the pass_rate of B(math.pi) must be exactly 1.
- S-DET: control on seed 2000, T=30000, run twice: identical R_last10 and final_R.
- S-DISJ: assert the seed sets of section 4 are disjoint.
- If any S-test fails: STOP. No later result counts. Report the failure with both values; ask the designer; do not tune. Log every attempt in `sanity_log.md`.

**Stage 1 — tuning (fresh seeds, primary horizon).** TUNE seeds, T=T_P: B(delta) and B_fixed(delta) for all 12 delta in G3 (64 x 24 = 1536 runs). For variant V in {B, B_fixed}: `m_delta = mean over the 64 seeds of R_last10`; `best = argmax m_delta` (exact float ties to the smaller delta); `se = std(R_last10 of the best delta, ddof=1)/sqrt(64)`; `delta*_V = min{ delta in G3 : m_delta >= m_best - se }` (the smallest, i.e. strictest, delta within one standard error of the best mean). Write `delta_star.json` = {"B": ..., "B_fixed": ...}, `tune_means.json` (the m_delta and se; do not open until the report) and the sha256 of delta_star.json into `delta_star.sha256`, BEFORE Stage 2. delta* is never recomputed. Report whether delta*_V is interior (not 0.8 and not math.pi) and flag an edge selection.

**Stage 2 — primary confirmation.** CONF seeds 2000..2255, T=T_P, with delta*_B and delta*_Bf from Stage 1 (256 seeds x runs):
control; open; B(delta*_B); B_fixed(delta*_Bf); noise_gate(delta*_B) (ci=0, V1 reference only); N_B(delta*_B); N_Bf(delta*_Bf).

**Stage 3 — secondary and exploratory runs (after Stage 2's results.csv rows are written).**
- CURVE (T=T_P, CONF64 seeds 2000..2063): B(delta) and B_fixed(delta) for all 12 delta (1536 runs; the delta* cells are the same deterministic runs as Stage 2 and may be reused).
- S30 (T=T_30, all 256 CONF seeds): control, open, B(delta) and B_fixed(delta) for all 12 delta (26 conditions).
- S600 (T=T_600, CONF64 seeds 2000..2063): control, open, B(delta*_B), B_fixed(delta*_Bf).

## 6. Per-run outputs (results.csv, one row per run, exactly these columns)

`set` (SANITY|REPV2|TUNE|CONF|CONF64|S30|S600; a run used by more than one analysis is written once with the first matching set and addressed by (seed,T,condition,delta) in the analysis), `seed`, `T`, `condition` (control|open|noise_gate|B|B_fixed|N_B|N_Bf), `delta` (blank for control/open; for N_* the delta of the matched gate), `ci`, `final_R`, `R_last10`, `R_prev10`, `R_w30k`, `R_w150k`, `time_to_09`, `largest_component_frac`, `n_pass`, `n_fail`, `pass_rate`, `mean_absdiff_pass`, `mean_absdiff_fail`. Floats with `repr` (17 significant digits). Also write `results_sanity_compare.csv` (S-ORIG and S-REP rows: your value, reference value, abs difference).

## 7. Analysis (normative; `analyze.py`, run once, after results.csv is complete)

Bootstrap: `rng = np.random.default_rng(20261214)` created once at the start. For each test in the fixed order below: `idx = rng.integers(0, n, size=(10000, n))`, `boots = diffs[idx].mean(axis=1)`, CI = `np.percentile(boots, [2.5, 97.5])` (linear interpolation). `diffs` are per-seed paired differences ordered by ascending seed. Every test consumes the rng even if its inputs are degenerate, so that both implementers' sequences coincide.
Verdict function (theta = 0.01): SUPPORTED iff D >= theta and CI lower > 0; FALSIFIED iff CI upper < theta; else INCONCLUSIVE.

Order of tests (all differences are mean of per-seed R_last10 unless stated):
1. H1: B(delta*_B) - control, CONF, T_P, n=256.
2. H2: B(delta*_B) - open, same.
3. H3: B_fixed(delta*_Bf) - control, same.
4. H4: B_fixed(delta*_Bf) - open, same.
5. V1_B: per-seed `g = mean_absdiff_fail - mean_absdiff_pass` for B(delta*_B) and for N_B(delta*_B); `dg_s = g_B,s - g_N,s` over the seeds where both g are defined (both counts > 0); statistic mean(dg), same bootstrap. Also report the plain mean g for B, N_B and noise_gate(delta*_B) (the last descriptive only, not tested).
6. V1_Bf: the same for B_fixed(delta*_Bf) and N_Bf(delta*_Bf).
7-10. V2: for each of control, open, B(delta*_B), B_fixed(delta*_Bf): per-seed `R_prev10 - R_last10`, same bootstrap (the V2 rule uses the mean only; the CI is reported).
Exploratory (no adoption weight; labels are applied mechanically with the same verdict function and marked EXPLORATORY):
11. X_open-control: open - control, CONF, T_P.
12-15. Asymptote (S600, CONF64, n=64): B*-control, B*-open, Bf*-control, Bf*-open, on R_last10 at T_600.
16-19. v2 horizon (S30, n=256): B*-control, B*-open, Bf*-control, Bf*-open, on R_last10 at T_30 with the SAME delta* from Stage 1.
20-23. 150k window (Stage 2 runs, n=256): the same four differences on `R_w150k` at T_P.
24-25. v2's delta (CURVE, CONF64, T_P): B(1.6)-control, B(1.6)-open.
26+. Full curves: for variant in (B, B_fixed), for delta ascending over G3, for comparator in (control, open): at T_P on CONF64 (n=64) then at T_30 on all 256 seeds. Also report per cell: mean R_last10, fraction of seeds with R_last10 >= 0.9, pass_rate, median time_to_09 among runs that reached it and number reaching, number of seeds below control minus 0.1.
S-7 (selection robustness): report delta*_V, the full TUNE means (from tune_means.json), the CONF64 curve, and whether the CONF64-best delta equals delta*_V; the primary verdict always uses delta*_V.

Decision logic (implement exactly; PREREG s6 is the normative text):
- V1 per variant: evaluable iff at least 205 of 256 seeds have both g defined; PASS iff evaluable and CI lower bound of mean(dg) > 0.5 (radians); FAIL if evaluable and not PASS; else NOT EVALUABLE.
- V2 per variant claim: PASS iff |mean(R_prev10 - R_last10)| <= 0.005 for each of control, open and the claim's gate.
- Ceiling headroom (report, not a decision input): `1 - mean(open R_last10)` at T_P on CONF; if it is below theta (0.01) say so in the report.
- Claim_B uses H1, H2, V1_B and V2(control, open, B). Claim_Bf uses H3, H4, V1_Bf and V2(control, open, B_fixed).
- Outcome per claim, evaluated in this order: VOID (V1 FAIL); HORIZON-LIMITED (V2 FAIL); else ADOPTED (both hypotheses SUPPORTED and V1 PASS); PARTIAL (second hypothesis, the vs-open test, SUPPORTED and the first not, and V1 PASS); NOT ADOPTED otherwise, with the reasons recorded (all that apply) from: ATTRIBUTION FAILURE (vs-control SUPPORTED, vs-open not), FALSIFIED (either hypothesis FALSIFIED), INCONCLUSIVE (neither), VALIDITY NOT ESTABLISHED (V1 NOT EVALUABLE). Both implementers' outcomes are compared by the reconciler (PREREG s7, S5).

## 8. Required outputs per implementer

`results.csv`, `results_sanity_compare.csv`, `analysis.json`, `REPORT.md`, `ambiguities.md`, `sanity_log.md`, `code.sha256`, `env.txt`, `deviations.md` (may say "none"), `delta_star.json`, `delta_star.sha256`, `tune_means.json`, `timing.json`. `analysis.json` keys: sanity{S_ORIG,S_REP,S_PI,S_DET,S_DISJ, max_diffs}, delta_star{B,B_fixed,interior}, tests{H1..H4, V1_B, V1_Bf, V2_*, X*...: {D, ci_lo, ci_hi, verdict, n}}, claims{B,B_fixed:{outcome,reason}}, curve{...}, counts{n_runs_by_set}. `REPORT.md` states every result as a number with its CI, flags every mismatch with both values, and ends with the verdicts for H1-H4, V1, V2 and the two claim outcomes exactly as defined in section 7, with no interpretation beyond that.

## 9. Ambiguities and decisions by the designer

1. [VERIFIED] No K, dt or continuous noise exist; K is ALPHA and noise is SIGMA0 (see v2 SPEC s8).
2. [DESIGN] The proximity gate C of v2 is dropped from v3 (negative in v2, exploratory only, and not part of the Exp 1 question).
3. [DESIGN] N_B and N_Bf use one Bernoulli coin per step from a separate stream, with p taken per 1000-step block from the matching gate's own pass sequence. Why not the original noise gate as the null: its pass timing differs from B's at a given delta (different mechanism, not matched to B's pass-rate path). The original noise gate is still run at delta*_B and reported as a reference.
4. [DESIGN] The 1000-step block is a compromise: finer blocks give a noisier p, coarser blocks mismatch the timing of the fast early transition (v2: median time_to_09 about 19000).
5. [VERIFIED] v2 selected delta on T=30000 and v3 selects on T=300000; the grid is shifted (G3 starts at 0.8, where v2's gates were frozen, R about 0.15) because v2 showed delta <= 0.8 freezes the system.
6. [SPECULATION] At T_P all of control, open and the gates are near their plateaus. If this is false, V2 reports it.
7. v2's `S2` margin sign wording (control minus gate) was inconsistent; v3 uses per-run agreement with the original, which has no sign convention.

## Clarifications (dated, appended by the designer in answer to implementer questions; the text above is never rewritten)

(none at freeze)

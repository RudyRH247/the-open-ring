# Exp 1 v4 — SPEC (implementation spec, frozen at write time)

Status: FROZEN design document, written before any v4 tuning or confirmation run. Companion: PREREG.md (hypotheses, decisions, power, budget). Read both. Where they differ, this SPEC governs algorithms and PREREG governs decisions.
Labels: [VERIFIED] read or computed from a file; [DESIGN] chosen here and fixed.
Original model source of truth: /workspace/open-ring/sources/upload1/evidence_bundle/observer/exp1_gate_vs_exchange.py (ORIG, line numbers as in cat -n), with exp1_raw.json beside it.
The model is v3's model, unchanged. Everything you need is restated here; v3's frozen cycle6/exp1v3/SPEC.md sections 1 and 3 are an allowed second description, and a v4-vs-v3 difference is a v4 rule.

## 0. Ground rules for implementers (two blind duplicates)

1. Implementers A and B work only in /workspace/open-ring/cycle7/exp1v4/A/ and .../B/. Neither reads the other's directory.
2. ALLOWED reads: this SPEC.md, PREREG.md, REF/v3_reference.csv (read-only, hash in FROZEN.sha256), ORIG and exp1_raw.json, cycle6/exp1v3/SPEC.md and PREREG.md (frozen documents only). FORBIDDEN: cycle7/exp1v4/design/ (designer's pilot code, data and calculations), the other implementer's folder, everything under cycle6/exp1v3/ except its SPEC.md and PREREG.md (in particular its A/, B/, design/, RECONCILE.md), everything under cycle5/ except exp1v2/PREREG.md and SPEC.md, ledger.jsonl, cycle3/, cycle4/. If you already saw a forbidden file, say so at the top of ambiguities.md and continue.
3. You MAY copy circ_diff, random_regular_graph, largest_component_frac and the graph/phi0 construction verbatim from ORIG:23-26, 29-47, 148-150. Write the run loop yourself from section 3; do not copy ORIG:75-132 and edit it.
4. Where this SPEC is silent, do NOT choose silently: write the choice into ambiguities.md BEFORE running anything non-sanity, choosing the most literal reading of this SPEC and ORIG.
5. Stage order is mandatory (section 5). Before the first non-sanity run write code.sha256 (sha256 of every code file, including analyze.py) and env.txt (python and numpy versions). Code files must not change afterwards. A bug found later is not fixed in place: copy to a new file, record it in deviations.md with the reason, and report both runs' outputs.
6. No outcome peeking: do not print, plot or inspect any aggregate of a non-sanity condition (mean tau, any J, D, CI, gap, censoring count) until Stage 3 has finished and results.csv is complete. Progress logs show counts and timings only. Exception: Stage 1 code writes delta_star.json; you may read the two selected values, not the J table (tune_J.json is opened only at report time).
7. Budget guard: log single-core CPU (sum of per-job process time) per stage in timing.json. After Stage 0 and after each later stage, project the single-core total from measured us/step x remaining steps (section 8). If the projection exceeds 1.5 h, STOP and ask the designer; never cut seeds or conditions yourself.
8. Report errors, mismatches and negatives as prominently as matches, with both values.
9. At most 4 worker processes (NPROC <= 4).
10. Python >= 3.12 is required (built-in sum() of floats is compensated from 3.12; the reference values were made on 3.13.5 with numpy 2.5.5). Record versions in env.txt.

## 1. The model, pinned [VERIFIED from ORIG and v3 SPEC; unchanged from v3]

Asynchronous pairwise gossip on a graph (not continuous-time Kuramoto). One step = one interaction on one uniformly random edge with a random initiator.
- N = 200; random 4-regular simple graph (configuration model with whole-matching rejection, ORIG:29-47); E = 400 undirected edges; sorted edge list of (u, v) with u < v.
- ALPHA = 0.3; SIGMA0 = 0.6; SIGMA_MIN = 0.02.
- Graph and initial phases for seed s: grng = numpy.random.default_rng(7919*s + 13); edges = random_regular_graph(200, 4, grng); phi0 = [float(x) for x in grng.uniform(0, 2*pi, size=200)]. All conditions of a seed share edges and phi0.
- Dynamics RNG: rng = default_rng(1000003*s + 101*ci + 7). Draw, in this order and ALWAYS IN FULL with size L (the array length, section 2), whatever the condition uses and even if the run stops early: edge_idx = rng.integers(0, E, size=L); flip = rng.integers(0, 2, size=L); z = rng.standard_normal(size=(L, 2)). ci = 0 for every condition except noise_gate in S-ORIG (ci 1..6). NOTE: the arrays depend on L (flip and z come after edge_idx), so a run with L = 300000 is not a prefix-extension of a run with L = 30000.
- circ_diff(a, b): d = (a - b) % (2*pi); return d - 2*pi if d > pi else d. Range (-pi, pi]. Use exactly this expression.
- Per-step prologue (all conditions; t = 0..L-1): e = edge_idx[t]; (u, v) = edges[e]; (i, j) = (v, u) if flip[t] else (u, v); d = 2*e + (1 if flip[t] else 0). i is the initiator/receiver. phi[i], phi[j] used in every rule below are the PRE-step phases.
- Order parameter: running sums sx = sum(cos(x) for x in phi0), sy = sum(sin(x) for x in phi0) (Python built-in sum, index order). set_phi(k, new): sx += cos(new) - cos(phi[k]); sy += sin(new) - sin(phi[k]); phi[k] = new % (2*pi) (cos/sin of the UNWRAPPED new value; the old value is the stored wrapped phase). R_t = hypot(sx, sy)/N after step t's updates. Never recompute R from the phases. R_init = hypot(sx, sy)/N before step 0. (R_t may exceed 1 by ~1e-14 through accumulation; keep it as is.)
- pass_move(i, j): m = atan2(sin(phi_i) + sin(phi_j), cos(phi_i) + cos(phi_j)); new_i = phi_i + 0.3*circ_diff(m, phi_i); new_j = phi_j + 0.3*circ_diff(m, phi_j); compute both from pre-step phases, then set_phi(i, new_i), then set_phi(j, new_j).

## 2. Constants, grids, endpoints [DESIGN]

- T_cap = 300000: array length L for every TUNE, CONF, CURVE and REF run. L = 30000 for S-ORIG, S-PI, S-DET.
- Thresholds: c in {0.9, 0.99}. tau_c = 0 if R_init >= c; else the first (t + 1) with R_t >= c; CENSORED (blank) if no step reached it. Computed during the run (for early stop) or from the stored R_t list; same value.
- tau*_0.99 = 300000 if censored, else max(1, tau_0.99). Log: math.log(tau*).
- Delta grid G4 (exact Python float literals): [1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0]. math.pi is used only in S-PI.
- Original grid (S-ORIG only): [0.05, 0.1, 0.2, 0.4, 0.8, 1.6] with ci = 1..6.
- Window metrics (full-length runs only), w = L // 10: R_last10 = math.fsum(R_t for t in [L-w, L)) / w; R_prev10 = same over [L-2w, L-w); R_w30k = math.fsum over [27000, 30000) / 3000; final_R = R_{L-1}. For T_cap these are steps 270000..299999, 240000..269999, 27000..29999. Use math.fsum (resolves v3 A1/B1).
- Early stop (MANDATORY for TUNE and non-delta* CURVE runs, FORBIDDEN everywhere else): draw the arrays in full (size 300000), then run the loop and break immediately after the step at which tau_0.99 is first reached (that step's updates and pass statistics are included). steps_run = tau_0.99. If never reached, the run is full length. Window metrics are blank for early-stopped runs.

## 3. Algorithms (normative; unchanged from v3)

control (ci=0): obs_j = phi[j] + 0.6*z[t,0]; obs_i = phi[i] + 0.6*z[t,1]; new_i = phi[i] + 0.3*circ_diff(obs_j, phi[i]); new_j = phi[j] + 0.3*circ_diff(obs_i, phi[j]); then set_phi(i), set_phi(j). No pass statistics (all blank).
open (ci=0): always pass_move(i, j).
B(delta): rep = phi[j] + sigma[d]*z[t,0]; err = circ_diff(rep, phi[i]); pass iff abs(err) <= delta. Pass: pass_move(i, j), then sigma[d] = max(0.02, 0.9*sigma[d]). Fail: no move, sigma[d] = max(0.02, 0.92*sigma[d]). sigma = list of length 2E, initial 0.6. z[t,1] unused.
B_fixed(delta): rep = phi[j] + 0.6*z[t,0]; same pass rule; no sigma.
noise_gate(delta) (S-ORIG only): err = circ_diff(z[t,0]*sigma[d], 0.0); pass iff abs(err) <= delta; sigma bookkeeping exactly as B.
N_B(delta), N_Bf(delta) (timing-matched, phase-blind nulls): in the same job, first run the matching gate (B(delta) or B_fixed(delta)), full length, recording per step whether it passed. p[b] = (passes in steps 1000b .. 1000b+999)/1000 (Python float), b = 0 .. L/1000 - 1. Null stream: u = default_rng(9000011*s + 17).random(size=L) (one array, drawn in full). Null step: pass iff u[t] < p[t // 1000] (strict); pass: pass_move(i, j); fail: nothing. Same ci=0 dynamics stream. The gate run in that job IS the gate's CONF row (write it once; do not run it twice).
Pass statistics (every gated and null run, over the steps actually run): n_pass, n_fail; pass_rate = n_pass/steps_run; mean_absdiff_pass / mean_absdiff_fail = mean of abs(circ_diff(phi_i, phi_j)) on PRE-step true phases over passed / failed attempts (plain float += in step order, then divide), blank if that count is 0. open: n_pass = steps_run, n_fail = 0, mean_absdiff_fail blank (resolves v3 A5/B3). control: n_pass, n_fail, pass_rate, both means blank.
largest_component_frac is not required in v4.

## 4. Seeds and sets [DESIGN; disjointness VERIFIED by designer]

| Set | Seeds | L | Role |
|---|---|---|---|
| SANITY | 0..23 (S-ORIG); 0..3 (S-PI); 2000 (S-DET) | 30000 | reproduction and checks only |
| REF | 2000..2015 | 300000 | reproduce published v3 rows (S-REF); 2000..2003 also S-STOP |
| TUNE | 3000..3063 (64) | 300000 | choose delta* (Stage 1). Fresh |
| CONF | 4000..4255 (256) | 300000 | all confirmatory tests (Stage 2). Fresh |
| CURVE | 4000..4063 (CONF64) | 300000 | exploratory curves (Stage 3) |
Previously used seeds (must not intersect TUNE or CONF): 0..31, 100..163, 1000..1063, 2000..2255, 9001, 9100..9163.
S-DISJ (in code, at start): TUNE and CONF are disjoint from each other and from every previously used seed; and the integer seed values 7919s+13, 1000003s+101ci+7 (ci 0..6 for s <= 23, ci 0 otherwise) and 9000011s+17 over TUNE, CONF and all previously used seeds contain no duplicate. REF and SANITY are reproduction sets and are excluded from the disjointness test by design (resolves v3 A sanity-log issue).

## 5. Stages and run list (normative)

Stage 0 — sanity. Everything must pass before any other run. Log every attempt in sanity_log.md.
- S-DISJ: section 4.
- S-ORIG: seeds 0..23, L=30000: control (ci=0) and noise_gate(delta) for the six original deltas (ci = 1..6). PASS iff edges equal graphs[str(seed)]['edges'] and phi0 rounded to 6 d.p. equals the stored phi0 for every seed (exp1_raw.json: graphs[str(seed)] = {"edges": list of [u, v], "phi0": list of floats rounded to 6 d.p.}; runs = list of 168 dicts with keys seed, condition ("control" or f"delta_{d}", e.g. "delta_0.05"), final_R, time_to_09, ...), and max per-run |final_R - exp1_raw runs final_R| <= 1e-12 (v3: 0.0 in both implementations).
- S-REF: all 96 rows of REF/v3_reference.csv (columns: seed, T, condition, delta, v3_set, v3_final_R, v3_R_last10, v3_R_prev10, v3_R_w30k, v3_time_to_09, v3_n_pass, v3_n_fail, v3_mean_absdiff_pass, v3_mean_absdiff_fail, designer_tau_099; delta as text '2.4', '1.6', '2.0' or blank) (seeds 2000..2015, L=300000, full length, no early stop; cells control, open, B(2.4), N_B(2.4), B(1.6), B_fixed(2.0); N_B(2.4) uses the B(2.4) run of the same job). Compare: final_R, R_last10, R_prev10, R_w30k, mean_absdiff_pass, mean_absdiff_fail within 1e-9 (blank must equal blank); tau_0.9 == v3_time_to_09 exactly; n_pass and n_fail exactly (blank in REF = blank required, i.e. control; open REF n_fail = 0); tau_0.99 == designer_tau_099 exactly (blank = censored). Report the max abs difference per column. The v3_* columns are published values on which v3's two implementations agreed to 4.4e-16; designer_tau_099 comes from the designer's single private implementation that reproduced v3 exactly. If every v3_* column passes and only tau_0.99 disagrees, STOP and report both values: the designer may be wrong.
- S-PI: seeds 0..3, L=30000: B(math.pi), B_fixed(math.pi) and N_B with p = 1.0 in all 30 blocks (written as condition N_B, delta math.pi) must equal open per run: final_R and R_last10 within 1e-12, tau_0.9 and tau_0.99 equal; B(math.pi) n_fail == 0.
- S-STOP: seeds 2000..2003: B(2.4) and open run with early stop give tau_0.9 and tau_0.99 equal to the S-REF full runs, and steps_run == tau_0.99. (Log only; not written to results.csv.)
- S-DET: control on seed 2000, L=30000, twice: identical final_R and R_last10. (Log only; not written.)
- Any failure: STOP. No later result counts. Report both values, ask the designer, do not tune. A failure caused by your own checking code may be fixed (record it in sanity_log.md with the diagnosis), then Stage 0 is re-run in full.

Stage 1 — tuning (TUNE seeds, L=300000, early stop mandatory). B(delta) and B_fixed(delta) for all 9 deltas in G4 (64 x 18 = 1152 runs). For variant V: J_V(delta) = math.fsum(math.log(tau*_0.99(s)) for s in 3000..3063 ascending) / 64. m = min over G4. delta*_V = min{delta in G4 : J_V(delta) - m <= 1e-9}. Write delta_star.json = {"B": <float>, "B_fixed": <float>, "edge": {"B": bool, "B_fixed": bool}} (edge = delta* in {1.4, 3.0}), tune_J.json (J for every delta, m, tie sets, number censored per delta; do not open before the report), and delta_star.sha256 (sha256 of delta_star.json) BEFORE Stage 2. Never recomputed.

Stage 2 — confirmation (CONF seeds 4000..4255, L=300000, full length). Per seed: control; open; job B: B(delta*_B) then N_B(delta*_B); job Bf: B_fixed(delta*_Bf) then N_Bf(delta*_Bf). 6 runs per seed, 1536 rows.

Stage 3 — exploratory curves (CURVE seeds 4000..4063, L=300000, early stop mandatory). B(delta) and B_fixed(delta) for every delta in G4 except the selected delta* of that variant (those cells are the CONF rows: reuse, do not re-run). 64 x 16 = 1024 runs. Then analysis (section 7).

## 6. results.csv (one row per run, exactly these columns, in this order)

set, seed, L, condition, delta, ci, early_stop, steps_run, tau_090, tau_099, cens_099, final_R, R_last10, R_prev10, R_w30k, n_pass, n_fail, pass_rate, mean_absdiff_pass, mean_absdiff_fail
- set: SANITY | REF | TUNE | CONF | CURVE. Each (seed, L, condition, delta, early_stop) key is written exactly once, under the set of the stage that produced it. Rows from S-ORIG and S-PI are SANITY; S-STOP and S-DET runs are not written. The analysis addresses runs by (seed, L, condition, delta), ignoring set.
- condition: control | open | noise_gate | B | B_fixed | N_B | N_Bf. delta: repr(float) of the delta (for N_* the matched gate's delta; for S-PI N_B, repr(math.pi)); blank for control and open.
- early_stop: 1 or 0. cens_099: 1 if tau_0.99 censored else 0. tau_090/tau_099: integer or blank. Floats: repr (shortest round-trip). Blank = empty field.
- Sort rows by set order (SANITY, REF, TUNE, CONF, CURVE), then seed, condition, delta. Job execution order is free.
- Also write results_sanity_compare.csv: for every S-ORIG and S-REF comparison: seed, condition, delta, column, yours, reference, abs_diff (or equal True/False for integers).

## 7. Analysis (normative; analyze.py, run once after results.csv is complete)

Bootstrap for test number k: if n = 0, no generator is created and D, ci_lo, ci_hi are null. Else rng = np.random.default_rng(404000 + k); idx = rng.integers(0, n, size=(10000, n)); boots = x[idx].mean(axis=1); ci = np.percentile(boots, [2.5, 97.5]); D = float(np.mean(x)). x = numpy float64 array of per-seed values ordered by ascending seed.
Log-ratio value for gate X vs comparator Y on seed s: l_s = math.log(tau*_Y(s)) - math.log(tau*_X(s)) (threshold 0.99 unless stated; for 0.9 tests use the same formula with tau_0.9 and censoring at 300000).
H-verdict(D, ci) with theta = math.log(1.5): SUPPORTED iff D >= theta and ci_lo > 0; FALSIFIED iff ci_hi < theta; else INCONCLUSIVE. G-CENS (H2, H3, H5, H6 only): if the comparator is censored at 0.99 on more than 25 CONF seeds, FALSIFIED becomes INCONCLUSIVE-CENSORED.
NI-verdict: x_s = R_last10(X, s) - R_last10(open, s); PASS iff ci_lo > -0.01, else FAIL.
V1 (gate X, null N): a = #seeds with n_fail(X) = 0. If a > 51: GATE-INACTIVE (still compute and report everything below that is defined). Else E = seeds where n_pass and n_fail are > 0 for both X and N; x_s = (fail - pass mean absdiff of X) - (same of N). If |E| < 205: NOT EVALUABLE. Else PASS iff ci_lo > 0.5, else FAIL. Report a, |E|, D, CI, and plain means of g over E for X and for N.

Fixed test list (k: name: definition; all on CONF n = 256 unless stated):
1 H1: B* vs control. 2 H2: B* vs open. 3 H3: B* vs N_B*. 4 NI_B. 5 V1_B (B*, N_B*).
6 H4: Bf* vs control. 7 H5: Bf* vs open. 8 H6: Bf* vs N_Bf*. 9 NI_Bf. 10 V1_Bf (Bf*, N_Bf*).
(B* = B(delta*_B), Bf* = B_fixed(delta*_Bf), N_B* = N_B(delta*_B), N_Bf* = N_Bf(delta*_Bf).)
Exploratory (label EXPLORATORY; log-ratio ones get the H-verdict mechanically, without G-CENS; level ones report D and CI only):
11 X1: tau_0.9, B* vs control. 12 X2: tau_0.9, B* vs open. 13 X3: tau_0.9, Bf* vs control. 14 X4: tau_0.9, Bf* vs open.
15 X5: N_B* vs open (0.99). 16 X6: N_Bf* vs open (0.99).
17 X7: level R_last10, B* - control. 18 X8: level, Bf* - control.
19 X9: B(2.4) vs open, CONF64 (seeds 4000..4063, n=64), 0.99. 20 X10: B_fixed(2.0) vs open, CONF64, 0.99. (The CONF64 row of a delta* cell is its CONF row.)
21..38 curves: for variant in (B, B_fixed), for delta ascending over G4: variant(delta) vs open on CONF64, 0.99 (k = 21 + 9*variant_index + delta_index).
Descriptives (no bootstrap): per condition on CONF and per (variant, delta) on TUNE and CONF64: number censored at 0.99, median tau_0.99 over all seeds with censored = 300000, median tau_0.9, mean ln tau*. Selection robustness: delta* vs the CONF64 argmin of mean ln tau*_0.99 (same tie rule); say whether they agree. Edge flags.

Decision logic per claim (exactly PREREG s6): Claim_B uses (H1, H2, H3, NI_B, V1_B); Claim_Bf uses (H4, H5, H6, NI_Bf, V1_Bf). Order: STOPPED; VOID (V1 FAIL); ADOPTED (H_ctrl, H_open, H_null SUPPORTED, NI PASS, V1 PASS); PARTIAL (H_open and H_null SUPPORTED, V1 PASS, and H_ctrl not SUPPORTED or NI FAIL); else NOT ADOPTED with every applicable reason from: GATE INACTIVE, VALIDITY NOT ESTABLISHED, NO SPEED GAIN OVER OPEN, THROTTLING NOT EXCLUDED, FALSIFIED, INCONCLUSIVE, LEVEL COST (definitions PREREG s6). Implementer-level ADOPTED means the conditions above; S5 agreement is the reconciler's job.

## 8. Required outputs per implementer, and timing

Files: results.csv, results_sanity_compare.csv, analysis.json, REPORT.md, ambiguities.md, sanity_log.md, deviations.md (may say "none"), code.sha256, env.txt, delta_star.json, delta_star.sha256, tune_J.json, timing.json.
analysis.json keys: sanity {S_DISJ, S_ORIG, S_REF, S_PI, S_STOP, S_DET: {pass, max_diffs}}, delta_star {B, B_fixed, edge}, tests {"<k>_<name>": {k, D, ci_lo, ci_hi, n, verdict, exploratory: bool}}, v1 {B, B_fixed: {a, n_eval, mean_g_gate, mean_g_null, verdict}}, censoring {condition_key: n_censored}, claims {B, B_fixed: {outcome, reasons: [..]}}, descriptives {...}, counts {rows_by_set}.
REPORT.md: (1) sanity results with max differences; (2) delta* and the full J tables with censoring per delta; (3) primary table k = 1..10 with D, CI, n, verdict, and G-CENS status; also each log-ratio D as a speed-up factor exp(D); (4) V1 details; (5) the two claim outcomes with all reasons; (6) exploratory table, with X1/X3 (control faster to 0.9, if so) stated with equal prominence; (7) censoring counts; (8) timing; (9) ambiguities and deviations. No interpretation beyond the rules.
Expected cost [ESTIMATED from v3 timings ~1.0-1.4 us/step]: Stage 0 ~50 s, Stage 1 ~85 s, Stage 2 ~650 s, Stage 3 ~80 s single-core: ~15 min total, ~4-5 min wall at 4 processes. Stop at a 1.5 h projection.

## 9. Reconciler rule S5 (not for implementers)
STRONG iff tau_090, tau_099, cens_099, steps_run, n_pass, n_fail are identical on at least 99% of keys and every float column agrees within 1e-9 on at least 99% of keys, delta* identical, D of tests 1..10 within 1e-9, all verdicts and both claim outcomes equal. STATISTICAL iff same delta* values, verdicts and outcomes, and |D_A - D_B| <= 0.01 for log-ratio tests and <= 0.001 for NI and V1. Otherwise NOT CONFIRMED: report both values as a negative and settle with a third check. A delta* difference is NOT CONFIRMED by itself; the reconciler reports any J within 1e-9 of the minimum.

## 10. v3 ambiguities and how v4 resolves them
- A1/B1 window summation order: math.fsum (s2). A2 initial sums: built-in sum, Python >= 3.12 (s0.10, s1). A3 phi0 to Python float: required (s1). A4 reusing cos(old): allowed, identical values.
- A5/B3 open/control pass statistics: s3 (open n_fail = 0, fail mean blank; control all blank).
- A6/B4 gate re-run inside null job: run once in the same job, write once (s3).
- A7/B5 S-PI null with all-ones p: literal p = 1.0 vector; one N_B row with delta = math.pi (s5).
- A8/B6 S-DET row placement: not written (s5). A9/B15 set labels: s6.
- A10/B8 exploratory test order and RNG: one generator per test seeded 404000 + k (s7), so order cannot change CIs.
- A11/B9 n = 0 bootstrap: no generator, nulls, rule-defined verdict (s7).
- A12/A17 delta* ties at float noise: J on logs of integers via math.fsum, tolerance 1e-9, smaller delta (s5 Stage 1).
- A13/B14 budget projection: single-core CPU from process time (s0.7).
- A14 REPORT vs RESULTS naming: REPORT.md only (s8).
- A15/B2 time_to_09 semantics: s2 (tau_c, 0 if R_init >= c, blank if censored).
- A16 noise_gate mean g: noise_gate is not run outside S-ORIG.
- B7 v2-delta runs: X9/X10 use CONF64 (CURVE or CONF rows).
- B10 V2 tests: V2 is replaced by tau endpoints and G-CENS; there is no level-stability test.
- B11 INCONCLUSIVE reason: "any of the three H tests INCONCLUSIVE or INCONCLUSIVE-CENSORED" (PREREG s6).
- B12 implementer-level ADOPTED: s7 last paragraph.
- B13 job order: free; output order fixed (s6).
- B16 noise_gate operand order: circ_diff(z[t,0]*sigma[d], 0.0) as ORIG.
- v3 S-DISJ false alarm (A sanity log): s4 states exactly which sets must be disjoint.

## 11. Ambiguities decided by the designer
1. [DESIGN] Model unchanged; only endpoints, selection, V1 and seed sets changed (PREREG s2.1).
2. [DESIGN] Early stop changes nothing about tau (arrays drawn in full; the trajectory up to tau is identical), checked by S-STOP.
3. [DESIGN] For a censored early-stop run, steps_run = 300000 and the window metrics are filled (it ran full length). Write them.
4. [DESIGN] For an early-stopped gate run, pass statistics cover steps 0..tau-1 only.

## Clarifications (dated, appended by the designer in answer to implementer questions; text above is never rewritten)
(none at freeze)

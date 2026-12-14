# Exp 1 v5 — SPEC (implementation spec, frozen at write time)

Status: FROZEN, written before any v5 confirmation run. Companion: PREREG.md (hypotheses, decisions, power, budget). Read both. Where they differ, this SPEC governs algorithms and PREREG governs decisions.
Labels: [VERIFIED] read or computed from a file; [DESIGN] chosen here and fixed.
The model is v4's model (= v3's), unchanged, restated completely in s1-s3. cycle7/exp1v4/SPEC.md s1 and s3 are an allowed second description; where v4 and v5 differ, v5 rules.

## 0. Ground rules for implementers (two blind duplicates)

1. Implementer A works only in /workspace/open-ring/cycle8/exp1v5/A/, implementer B only in .../B/. Neither reads the other's folder.
2. ALLOWED reads: cycle8/exp1v5/SPEC.md, PREREG.md, FROZEN.sha256, REF/* (read-only; check hashes against FROZEN.sha256 first and STOP on mismatch); cycle7/exp1v4/PREREG.md, SPEC.md, RECONCILE.md, A/REPORT.md, B/REPORT.md (public frozen documents and reports); ORIG = /workspace/open-ring/sources/upload1/evidence_bundle/observer/exp1_gate_vs_exchange.py (for the verbatim helpers in 0.3 only).
   FORBIDDEN: cycle8/exp1v5/design/ (designer's code, design runs and power calculations), the other implementer's folder, every other file under cycle7/exp1v4/A/, cycle7/exp1v4/B/ and cycle7/exp1v4/design/ (in particular their code), everything under cycle3/..cycle6/, ledger.jsonl, QUEUE.md, open-ring-publish/. If you already saw a forbidden file, say so at the top of ambiguities.md and continue.
3. You MAY copy circ_diff, random_regular_graph and the graph/phi0 construction verbatim from ORIG:23-26, 29-47, 148-150. Write the run loop yourself from s3.
4. Where this SPEC is silent, do NOT choose silently: write the choice into ambiguities.md BEFORE the first CONF run, choosing the most literal reading of this SPEC.
5. Stage order is mandatory (s5). Before the first CONF run write code.sha256 (sha256 of every code file, including the analysis script) and env.txt (python and numpy versions). Code files must not change afterwards. A bug found later is not fixed in place: copy to a new file, record it in deviations.md with the reason, and report both runs' outputs.
6. No outcome peeking: do not print, plot or inspect any aggregate of a CONF condition (mean or median tau, D, CI, censoring count, orphan count) until Stage 1 has finished and results.csv is complete. Progress logs show job counts and timings only.
7. Budget guard: log single-core CPU (sum of per-job process time) per stage in timing.json. After Stage 0, project the single-core total = Stage-0 CPU + (measured us/step) x 1,536,000,000. If the projection exceeds 5400 s (1.5 h), STOP and ask the designer; never cut seeds or conditions yourself. Record the projection again after Stage 1.
8. Report errors, mismatches and negatives as prominently as matches, with both values.
9. At most 4 worker processes (NPROC <= 4).
10. Python >= 3.12 (built-in sum of floats is compensated from 3.12); reference values were made on Python 3.13.5, numpy 2.5.5. Record versions in env.txt. If your numpy differs and S-STAT fails, STOP and report.

## 1. The model, pinned [VERIFIED; unchanged from v4]

Asynchronous pairwise gossip on a graph. One step = one interaction on one uniformly random edge with a random initiator.
- N = 200; random 4-regular simple graph (configuration model with whole-matching rejection, ORIG:29-47); E = 400 undirected edges; sorted edge list of (u, v) with u < v.
- ALPHA = 0.3; SIGMA0 = 0.6; SIGMA_MIN = 0.02.
- Graph and initial phases for seed s: grng = numpy.random.default_rng(7919*s + 13); edges = random_regular_graph(200, 4, grng); phi0 = [float(x) for x in grng.uniform(0, 2*pi, size=200)]. All conditions of a seed share edges and phi0.
- Dynamics RNG: rng = default_rng(1000003*s + 7) (ci = 0 for every v5 run). Draw, in this order and ALWAYS IN FULL with size L: edge_idx = rng.integers(0, E, size=L); flip = rng.integers(0, 2, size=L); z = rng.standard_normal(size=(L, 2)). Every condition draws all three arrays.
- circ_diff(a, b): d = (a - b) % (2*pi); return d - 2*pi if d > pi else d. Range (-pi, pi]. Exactly this expression.
- Per-step prologue (t = 0..L-1): e = edge_idx[t]; (u, v) = edges[e]; (i, j) = (v, u) if flip[t] else (u, v); d = 2*e + (1 if flip[t] else 0). phi[i], phi[j] in every rule are the PRE-step phases.
- Order parameter: sx = sum(cos(x) for x in phi0), sy = sum(sin(x) for x in phi0) (Python built-in sum, index order). set_phi(k, new): sx += cos(new) - cos(phi[k]); sy += sin(new) - sin(phi[k]); phi[k] = new % (2*pi) (cos/sin of the UNWRAPPED new value; the old value is the stored wrapped phase). R_t = hypot(sx, sy)/N after step t's updates. Never recompute R from the phases. R_init = hypot(sx, sy)/N before step 0. R_t may exceed 1 by ~1e-14; keep it.
- pass_move(i, j): m = atan2(sin(phi_i) + sin(phi_j), cos(phi_i) + cos(phi_j)); new_i = phi_i + 0.3*circ_diff(m, phi_i); new_j = phi_j + 0.3*circ_diff(m, phi_j); both from pre-step phases; then set_phi(i, new_i), then set_phi(j, new_j).

## 2. Constants and endpoints [DESIGN]

- L = 300000 for every REF and CONF run; L = 30000 for S-PI and S-DET. No early stop anywhere in v5: every run is full length.
- Thresholds C = [0.5, 0.8, 0.9, 0.95, 0.99, 0.995] (exact Python float literals). For each c: tau_c = 0 if R_init >= c; else the first (t + 1) with R_t >= c; CENSORED (blank) if no step reached it. Comparison is R_t >= c with the float R_t as computed.
- Restricted time tau*_c = 300000 if censored else max(1, tau_c). Logs: math.log(tau*_c).
- Window metrics, w = L // 10: R_last10 = math.fsum(R_t for t in [L-w, L)) / w; R_prev10 = math.fsum over [L-2w, L-w) / w; R_w30k = math.fsum over [27000, 30000) / 3000; final_R = R_{L-1}.
- Band (primary): B: [2.2, 2.4, 2.6]; B_fixed: [1.8, 2.0, 2.2, 2.4]. Exploratory cells: B(2.0), B_fixed(2.6). All CONF gate deltas: B: [2.0, 2.2, 2.4, 2.6]; B_fixed: [1.8, 2.0, 2.2, 2.4, 2.6].
- theta = math.log(1.5). NI margin -0.01. V1 bar 0.5 rad, GATE-INACTIVE if a > 51, NOT EVALUABLE if |E| < 205.
- Orphan signature (descriptive): full-length run with 0.985 <= R_last10 < 0.995.

## 3. Algorithms (normative; unchanged from v4)

control: obs_j = phi[j] + 0.6*z[t,0]; obs_i = phi[i] + 0.6*z[t,1]; new_i = phi[i] + 0.3*circ_diff(obs_j, phi[i]); new_j = phi[j] + 0.3*circ_diff(obs_i, phi[j]); then set_phi(i, new_i), set_phi(j, new_j). No pass statistics (all blank).
open: always pass_move(i, j).
B(delta): rep = phi[j] + sigma[d]*z[t,0]; err = circ_diff(rep, phi[i]); pass iff abs(err) <= delta. Pass: pass_move(i, j), then sigma[d] = max(0.02, 0.9*sigma[d]). Fail: no move, sigma[d] = max(0.02, 0.92*sigma[d]). sigma = list of length 2E, initial 0.6. z[t,1] unused.
B_fixed(delta): rep = phi[j] + 0.6*z[t,0]; same pass rule; no sigma.
N_B(delta), N_Bf(delta) (timing-matched, phase-blind nulls): in the same job, first run the matching gate (B(delta) or B_fixed(delta)), full length, counting passes per 1000-step block: p[b] = (passes in steps 1000b .. 1000b+999)/1000 (integer count divided by 1000, Python float), b = 0 .. L/1000 - 1. Null stream: u = default_rng(9000011*s + 17).random(size=L) (drawn in full). Null step: pass iff u[t] < p[t // 1000] (strict); pass: pass_move(i, j); fail: nothing. Same dynamics stream (seed 1000003*s + 7). The gate run in that job IS the gate's row (written once).
Pass statistics (every gated and null run, all L steps): n_pass, n_fail; pass_rate = n_pass/L; mean_absdiff_pass / mean_absdiff_fail = mean of abs(circ_diff(phi_i, phi_j)) on PRE-step phases over passed / failed attempts (plain float += in step order, then divide), blank if that count is 0. open: n_pass = L, n_fail = 0, pass_rate = 1.0, mean_absdiff_pass over all steps, mean_absdiff_fail blank. control: n_pass, n_fail, pass_rate and both means blank.

## 4. Seeds and sets [DESIGN; disjointness VERIFIED by designer]

| Set | Seeds | L | Runs |
|---|---|---|---|
| SANITY | 0..3 (S-PI); 2000 (S-DET, not written) | 30000 | reproduction and checks only |
| REF | 4000, 4001, 4002, 4003, 4026, 4175 | 300000 | reproduce 36 published v4 rows (S-REF, S-ORPH) |
| CONF | 5000..5255 (256) | 300000 | all confirmatory and exploratory tests |
Previously used seeds (must not intersect CONF): 0..31, 100..163, 1000..1063, 2000..2255, 9001, 9100..9163, 3000..3063, 4000..4255, 900..963.
S-DISJ (in code, at start): CONF is disjoint from every previously used seed, and the integers 7919s+13, 1000003s+101ci+7 (ci 0..6 for s <= 23, ci 0 otherwise) and 9000011s+17 over CONF and all previously used seeds contain no duplicate (designer: 3,507 integers, 0 duplicates).

## 5. Stages and run list (normative)

Stage 0 — sanity. Everything must pass before Stage 1. Log every attempt in sanity_log.md.
- S-DISJ: s4.
- S-REF: run seeds 4000..4003, 4026, 4175 at L = 300000: control; open; job B(2.2) then N_B(2.2); job B_fixed(2.0) then N_Bf(2.0) (36 rows). Compare with REF/v4_ref_rows.csv (columns: seed, L, condition, delta, ci, early_stop, steps_run, tau_090, tau_099, cens_099, final_R, R_last10, R_prev10, R_w30k, n_pass, n_fail, pass_rate, mean_absdiff_pass, mean_absdiff_fail, designer_tau_050, designer_tau_080, designer_tau_095, designer_tau_0995; delta as text '2.2' / '2.0' or blank; early_stop is 0 everywhere). Floats final_R, R_last10, R_prev10, R_w30k, pass_rate, mean_absdiff_pass, mean_absdiff_fail within 1e-9 (blank must equal blank). Exact: steps_run, tau_090, tau_099, cens_099, n_pass, n_fail; your tau_050, tau_080, tau_095, tau_0995 must equal designer_tau_050 ... designer_tau_0995 (blank = censored). The non-designer columns are published v4 values on which v4's two implementations agreed exactly; the designer_* columns come from the designer's single implementation (a validated copy of v4 implementer A's model with extra thresholds). If every published column passes and only a designer_* column disagrees, STOP and report both values: the designer may be wrong. Report the max abs difference per column.
- S-ORPH: from the S-REF rows: seed 4026 B(2.2) has tau_099 = 34153, tau_0995 blank (censored), and 0.985 <= R_last10 < 0.995; seed 4175 open has cens_099 = 1. PASS iff all hold.
- S-STAT: using REF/v4_conf_rows.csv (all 1,536 v4 CONF rows, v4 column layout; per-seed cells control, open, B 2.2, N_B 2.2, B_fixed 2.0, N_Bf 2.0; seeds 4000..4255), recompute with v4's rules and v4's generator base 404000 + k: k=1 B(2.2) vs control at 0.99; 2 B(2.2) vs open; 3 B(2.2) vs N_B(2.2); 4 NI B(2.2); 5 V1 (B(2.2), N_B(2.2)); 6-10 the same for B_fixed(2.0) / N_Bf(2.0); 11 B(2.2) vs control at 0.9 (tau*_0.9 = 300000 if blank else max(1, tau_090)); 15 N_B(2.2) vs open at 0.99. Bootstrap and V1 exactly as s7 but with base 404000. PASS iff D, ci_lo, ci_hi each equal REF/v4_expected_tests.json within 1e-12, n equal, and the v4 verdict (v4 rule: SUPPORTED iff D >= theta and ci_lo > 0; FALSIFIED iff ci_hi < theta; else INCONCLUSIVE; NI and V1 as s7) equals verdict_v4; AND the v5 H-verdict (s7, no guards needed: censoring counts are below 26) of k = 2, 3, 7, 8 is SUPPORTED. (Designer check: max difference 0.)
- S-PI: seeds 0..3, L = 30000: open, B(math.pi), B_fixed(math.pi), and N_B with p = 1.0 in all 30 blocks (no gate run; written as condition N_B, delta math.pi) must equal open per seed: final_R and R_last10 within 1e-12, all six tau values equal; B(math.pi) n_fail == 0. Rows written as SANITY.
- S-DET: control on seed 2000, L = 30000, twice: identical final_R, R_last10 and all six tau. Not written.
- Any failure: STOP. No later result counts. Report both values, ask the designer, do not tune. A failure caused by your own checking code may be fixed (record it in sanity_log.md with the diagnosis), then Stage 0 is re-run in full.

Stage 1 — confirmation (CONF seeds 5000..5255, L = 300000, full length). Per seed, 11 jobs / 20 rows: control; open; for delta in [2.0, 2.2, 2.4, 2.6]: job B(delta) then N_B(delta); for delta in [1.8, 2.0, 2.2, 2.4, 2.6]: job B_fixed(delta) then N_Bf(delta). 5,120 CONF rows. Then analysis (s7), run once.

## 6. results.csv (one row per run, exactly these columns, in this order)

set, seed, L, condition, delta, steps_run, tau_050, tau_080, tau_090, tau_095, tau_099, tau_0995, cens_099, cens_0995, final_R, R_last10, R_prev10, R_w30k, n_pass, n_fail, pass_rate, mean_absdiff_pass, mean_absdiff_fail
- set: SANITY | REF | CONF. Rows: SANITY 16 (S-PI), REF 36, CONF 5,120: total 5,172.
- condition: control | open | B | B_fixed | N_B | N_Bf. delta: repr(float) (for N_* the matched gate's delta; S-PI N_B: repr(math.pi)); blank for control and open.
- steps_run = L always. cens_099 / cens_0995: 1 if censored else 0. tau_*: integer or blank. Floats: repr (shortest round-trip). Blank = empty field.
- Sort: set order (SANITY, REF, CONF), then seed ascending, then condition as a plain string ascending, then delta numerically ascending (blank first).
- Also write results_sanity_compare.csv: every S-REF comparison: seed, condition, delta, column, yours, reference, abs_diff (floats) or equal True/False (integers/blanks).

## 7. Analysis (normative; run once after results.csv is complete)

Bootstrap for test number k: x = numpy float64 array of per-seed values ordered by ascending seed; n = len(x). If n = 0: no generator, D/ci_lo/ci_hi null. Else rng = np.random.default_rng(505000 + k); idx = rng.integers(0, n, size=(10000, n)); boots = x[idx].mean(axis=1); ci_lo, ci_hi = np.percentile(boots, [2.5, 97.5]); D = float(np.mean(x)).
Log-ratio for gate X vs comparator Y at threshold c, seed s: l_s = math.log(tau*_c(Y, s)) - math.log(tau*_c(X, s)) (s2). Censoring table: PREREG s2.5.
H-verdict (theta = math.log(1.5)): SUPPORTED iff ci_lo > theta; FALSIFIED iff ci_hi < theta; else INCONCLUSIVE. Guards (primary tests and X-PROP only): G-CENS: comparator censored at c on > 25 of the test's seeds turns FALSIFIED into INCONCLUSIVE-CENSORED. G-GATE: gate X censored at c on > 25 seeds turns SUPPORTED into INCONCLUSIVE-CENSORED. Apply G-CENS then G-GATE. For N-vs-open tests (X-THROT) the "gate" is N.
NI-verdict: x_s = R_last10(X, s) - R_last10(open, s); PASS iff ci_lo > -0.01, else FAIL. Also report min x_s and #seeds with x_s < -0.01.
V1 (gate X, null N): a = #seeds with n_fail(X) = 0. E = seeds where n_pass > 0 and n_fail > 0 for both X and N; x_s = (mean_absdiff_fail - mean_absdiff_pass of X) - (same of N), seeds in E ascending; n = |E|. D and CI computed whenever n > 0 (reporting only). Verdict: GATE-INACTIVE if a > 51; else NOT EVALUABLE if n < 205; else PASS iff ci_lo > 0.5, else FAIL. Report a, n, D, CI, plain means of g over E for X and for N.

Fixed test list. Primary cells in order p = 0..6: B(2.2), B(2.4), B(2.6), B_fixed(1.8), B_fixed(2.0), B_fixed(2.2), B_fixed(2.4); null of B(delta) is N_B(delta), of B_fixed(delta) is N_Bf(delta). For cell p, k = 6p + j:
 j=1 HO99 (X vs open, c 0.99); j=2 HN99 (X vs N, 0.99); j=3 HO995 (X vs open, 0.995); j=4 HN995 (X vs N, 0.995); j=5 NI; j=6 V1.
 So k 1-6 B(2.2), 7-12 B(2.4), 13-18 B(2.6), 19-24 B_fixed(1.8), 25-30 B_fixed(2.0), 31-36 B_fixed(2.2), 37-42 B_fixed(2.4). Test key "<k>_<name>_<variant>_<delta>", e.g. "3_HO995_B_2.2".
Exploratory (label EXPLORATORY; no adoption weight):
 X-PROP: B(2.0): k 101-106; B_fixed(2.6): k 107-112 (same j order, same rules including guards). Mechanical proposed-band outcome per variant: apply the s8 decision logic to the cells {2.0, 2.2, 2.4, 2.6} of that variant (for B_fixed the 2.0, 2.2, 2.4 cells reuse the primary tests).
 Gate cells in order g = 0..8: B(2.0), B(2.2), B(2.4), B(2.6), B_fixed(1.8), B_fixed(2.0), B_fixed(2.2), B_fixed(2.4), B_fixed(2.6):
 121+g: X vs control, 0.99. 131+g: X vs control, 0.995. 141+g: X vs control, 0.9. 151+g: X vs open, 0.9. 161+g: N(delta) vs open, 0.99 (X-THROT; l_s = ln tau*(open) - ln tau*(N)). 171+g: level, x_s = R_last10(X) - R_last10(control) (D, CI only, no verdict). 181+g: X-SENS: X vs open at 0.99 over seeds where neither X nor open is censored at 0.99 (n may be < 256).
 Log-ratio exploratory tests get the H-verdict without guards, labelled "mechanical".
Descriptives (no bootstrap): for every CONF condition cell (control, open, 9 gates, 9 nulls) and every c in C: number censored, median tau*_c (numpy.median, censored = 300000), mean ln tau*_c (math.fsum / 256). For each gate cell and c in C: fraction of seeds where control's tau*_c < X's tau*_c (strict). Orphan-signature count per cell. Per variant: argmin over its gate cells of mean ln tau*_0.99 and of mean ln tau*_0.995 (descriptive only).

## 8. Decision logic per claim (exactly PREREG s6)

Claim_B5 cells: B(2.2), B(2.4), B(2.6). Claim_Bf5 cells: B_fixed(1.8), (2.0), (2.2), (2.4). A cell passes iff HO99, HN99, HO995, HN995 are SUPPORTED (after guards), NI PASS and V1 PASS.
Order: STOPPED (Stage 0 failed or budget stop; analysis normally never runs then); VOID (V1 FAIL in any cell); ADOPTED (every cell passes); PARTIAL (at least one cell passes); NOT ADOPTED. For VOID, PARTIAL and NOT ADOPTED list every applicable reason with its cell(s): GATE INACTIVE (V1 GATE-INACTIVE); VALIDITY NOT ESTABLISHED (V1 NOT EVALUABLE); NO SPEED GAIN OVER OPEN (HO99 or HO995 not SUPPORTED); THROTTLING NOT EXCLUDED (HOc SUPPORTED and HNc not, same c); ORPHAN/THRESHOLD SENSITIVE (H?99 SUPPORTED and its 0.995 twin not); FALSIFIED (any H FALSIFIED); INCONCLUSIVE (any H INCONCLUSIVE or INCONCLUSIVE-CENSORED); LEVEL COST (NI FAIL). PARTIAL also lists the passing cells. Implementer-level ADOPTED means these conditions; S5 agreement is the reconciler's job.

## 9. Required outputs per implementer (in A/ or B/), and timing

Files: REPORT.md, results.csv, analysis.json, results_sanity_compare.csv, ambiguities.md, deviations.md (may say "none"), sanity_log.md, code.sha256, env.txt, timing.json. No RESULTS.md. Do not write anywhere else (no __pycache__ outside your folder; set PYTHONDONTWRITEBYTECODE=1 or accept it inside your folder).
analysis.json keys: sanity {S_DISJ, S_REF, S_ORPH, S_STAT, S_PI, S_DET: {pass, details}}, tests {"<key>": {k, D, ci_lo, ci_hi, n, verdict, exploratory: bool, threshold or "level", n_gate_cens, n_comp_cens, n_both_cens, guard: "none" | "G-CENS" | "G-GATE" | "both"}}, v1 {"<variant>_<delta>": {a, n_eval, D, ci_lo, ci_hi, mean_g_gate, mean_g_null, verdict}} for all 9 cells, cells {"<variant>_<delta>": {passes: bool, failed_tests: [...]}} for the 7 primary and 2 exploratory cells, claims {B5, Bf5: {outcome, passing_cells, reasons: [...]}}, proposed_band {B, B_fixed: {outcome, reasons}}, descriptives {...}, counts {rows_by_set}, theta.
REPORT.md: (1) Stage 0 results with max differences; (2) primary table k = 1..42: D, CI, n, exp(D) for log-ratios, verdict, censoring counts, guard; (3) V1 table; (4) per-cell pass/fail and the two claim outcomes with all reasons; (5) exploratory tables, with X-0.9 (control vs gates at 0.9) and X-CTRL stated with equal prominence; the proposed-band outcome; (6) descriptives incl. censoring and orphan counts per cell and threshold; (7) timing; (8) ambiguities and deviations. No interpretation beyond the rules.
Expected cost [ESTIMATED]: Stage 0 ~15-20 s CPU; Stage 1 1,536 M steps at 1.2-1.45 us/step = 1,840-2,230 s CPU, ~8-10 min wall at NPROC 4; analysis < 1 min. Stop at a 5400 s projection.

## 10. Reconciler rule S5 (not for implementers)
The reconciler compares A/ and B/ only after both have finished.
STRONG iff: results.csv keys identical (5,172 rows each); steps_run, every tau_*, cens_099, cens_0995, n_pass, n_fail identical on 100% of keys; every float column within 1e-9 on at least 99% of keys; D, ci_lo, ci_hi of tests 1..42 within 1e-9; every primary and exploratory verdict, every cell pass flag, both claim outcomes and the proposed-band outcomes equal.
STATISTICAL iff not STRONG, but all primary verdicts, cell pass flags and both claim outcomes equal, |D_A - D_B| <= 0.01 for log-ratio tests and <= 0.001 for NI and V1 tests among k 1..42.
Otherwise NOT CONFIRMED: report both values as a negative and settle with a third check. The reconciler writes cycle8/exp1v5/RECONCILE.md with the S5 level, the max differences per column and per test, any mismatching keys, and every negative from both REPORTs with equal prominence.

## 11. What changed from v4 and why (summary; reasons in PREREG)
- No TUNE stage, no delta*; fixed bands; claims are intersection-union over the band (PREREG s2.2, s3, s6).
- H verdict: ci_lo > theta replaces "D >= theta and ci_lo > 0" (PREREG P2).
- Added threshold 0.995 as a required co-endpoint; thresholds 0.5, 0.8, 0.95 descriptive (PREREG P3, s8).
- vs-control removed from adoption (exploratory 121-139).
- Explicit censoring table and new gate-censoring guard G-GATE (PREREG s2.5, P4).
- No early stop; every run full length (all CONF cells feed NI/V1; simpler and removes S-STOP).
- Generator base 505000 + k (fresh draws); S-STAT proves the bootstrap is v4's using base 404000.
- Dropped S-ORIG (v4 reproduced it; the v5 chain is v4 rows -> v5 via S-REF); added S-ORPH and S-STAT.
- Python/numpy versions as v4.

## 12. Ambiguities decided by the designer
1. [DESIGN] ci is 0 for every v5 run; the column is dropped from results.csv (REF keeps v4's ci and early_stop columns, all 0).
2. [DESIGN] For V1, D/CI are computed over E whenever |E| > 0 even if the verdict is GATE-INACTIVE or NOT EVALUABLE (reporting only).
3. [DESIGN] Medians use numpy.median (mean of the two middle values for even n).
4. [DESIGN] Within a gate+null job the dynamics arrays may be drawn once and reused for the null run (identical values).
5. [DESIGN] A test whose x has n = 0 (only possible for 181+g) gets D, CI null and verdict "NOT EVALUABLE".

## Clarifications (dated, appended by the designer in answer to implementer questions; text above is never rewritten)
(none at freeze)

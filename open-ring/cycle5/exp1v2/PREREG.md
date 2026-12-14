# Exp 1 v2 — PREREGISTRATION (corrected gate; gate on real agreement)

Frozen: 2026-12-13, written by the designer before any v2 condition was run. Nothing in this document was informed by any v2 outcome (none exists). No simulation was run by the designer.
Labels: [VERIFIED] read from files this session; [DESIGN] chosen here, fixed; [SPECULATION] belief, not established; [LEAD] unconfirmed.
Model and algorithms: SPEC.md (normative). Original code: `/workspace/open-ring/sources/upload1/evidence_bundle/observer/exp1_gate_vs_exchange.py` (ORIG).

## 1. Question

Exp 1 (original) reported the verification gate losing to plain exchange: control mean final R 0.9527 vs gate 0.7886 at delta=0.8 (margin -0.1641), and 0.8206 at delta=1.6 (margin -0.1321, the true best gate by mean). [VERIFIED, exp1_summary.json]. Two blind cycle-4 checkers reproduced that byte-for-byte and found that the original gate's pass/fail is a function of noise only (ORIG:112-113), never of the observers' phase disagreement. So Exp 1 did not test "does gating exchange on real agreement help consensus". v2 tests that, with two corrected gates and an ungated baseline that removes the update-rule confound (SPEC section 8, item 8).

## 2. Conditions [DESIGN]

Over delta in G = {0.05, 0.1, 0.2, 0.4, 0.8, 1.6} (original grid, ORIG:19), at N=200, 4-regular random graph, T=30000, alpha=0.3, sigma0=0.6 (all as the original):
- control: noisy exchange (ORIG:103-109).
- open: always accept; true-circular-mean update. Ungated baseline with the gate's update rule.
- noise_gate: the original flawed gate, SANITY seeds only.
- B (corrected gate, the main one): accept iff |circ_diff(reported neighbour phase, receiver's predicted neighbour phase)| <= delta, prediction = receiver's own phase (the "we agree" prediction), report noise = adaptive sigma_ij as the original.
- B_fixed: B with fixed observation noise 0.6.
- C (proximity gate, Q-07): accept iff |phi_i - phi_j| < delta on the TRUE phases (oracle, no observation noise).
Exact algorithms: SPEC section 3. Seeds: SANITY 0..23; SEL 0..31; CONF 100..163 (SPEC section 4). Minimum seeds per condition is 24 (SANITY) / 32 (SEL) / 64 (CONF); requirement was at least 20.

## 3. Metric [DESIGN]

Primary metric R_last10: mean over the last 10% of steps (t = 27000..29999, R recorded after each step's update) of the Kuramoto order parameter R = |mean exp(i phi)|. Sanity metric: final_R (after the last step) as in the original. Both recorded for all runs.

## 4. Selection and primary tests (in this fixed order)

Selection (on SEL seeds only, T=30000): for each variant V in {B, B_fixed, C}, delta*_V = argmax over G of the mean R_last10 across the 32 SEL seeds. Ties (exact float equality) go to the smaller delta. delta*_V is fixed from SEL and never recomputed.

Paired differences on CONF seeds (n=64), per seed s: x_s = R_last10(variant at delta*, seed s) minus R_last10(comparator, seed s). Statistic D = mean(x_s). 95% CI: seed-bootstrap percentile (SPEC section 7: rng default_rng(20261213), 10000 resamples of the 64 seeds, np.percentile [2.5, 97.5]).

- **H1 (primary, directional: positive).** The corrected gate B at delta*_B gives a higher R_last10 than plain exchange: D1 = mean(R_B(delta*_B) - R_control). 
  - SUPPORTED iff D1 >= +0.02 and CI lower bound > 0.
  - **FALSIFIED (gate no better than exchange by a practical margin) iff CI upper bound < +0.02.** (Includes the case that the gate is worse.)
  - otherwise INCONCLUSIVE.
- **H2 (co-primary, directional: positive).** Gating on agreement helps given the same update rule: D2 = mean(R_B(delta*_B) - R_open). Same SUPPORTED / FALSIFIED / INCONCLUSIVE rules with the same 0.02 threshold.
- Order of bootstrap calls: H1, H2, then secondary tests in the order of section 7.

Stated beliefs before running (all [SPECULATION], recorded so they can be scored): H2 positive is more likely than not (about 55%) because refusing exchanges between near-opposite phases should avoid slow or stuck transients of the true-mean update; H1 positive is less likely (about 35%) because the ungated true-mean rule was already slower than control in the original (median time_to_09 20726 vs 5991.5 at delta=1.6 [VERIFIED]) and gating can only slow a rule further unless it prevents stuck states. These probabilities do not enter any decision rule.

## 5. Adoption bar (pre-stated)

The Ring adopts the claim "a verification gate on real agreement improves consensus over exchange" only if ALL hold:
1. Sanity gate passed (section 6) by both implementations.
2. H1 SUPPORTED and H2 SUPPORTED in both implementations (both required: H1 shows it beats exchange, H2 shows the gate, not the update rule, did it).
3. Validity check V1 passes for B at delta*_B: pooled over CONF seeds, mean |true phase difference| among passed attempts is smaller than among failed attempts by at least 0.05 rad (columns mean_absdiff_pass, mean_absdiff_fail, averaged over seeds). If V1 fails, B is not agreement-dependent and H1/H2 are VOID (design failure), not negative.
4. Agreement of the two blind implementations (section 6, step S5).
5. The result is scored in the ledger as a confirmed blind-duplicated claim at L2 and the report states both values of every margin.

PARTIAL (reported as such, not adopted): H2 SUPPORTED and H1 not. Means: gating on agreement helps relative to the same update rule, but does not beat noisy exchange.
NOT ADOPTED: anything else. In particular H1 FALSIFIED is recorded as a clean negative with equal prominence. Whatever the outcome, the page's statement that the gate "loses by 0.164" is already to be recorded as a reproduced number from a test that did not test the claimed hypothesis; v2 does not retroactively change that.

## 6. Sanity gate (must pass before any new-condition result counts) and implementation agreement

Reference: `exp1_raw.json` and `exp1_summary.json` in the observer folder. Reference means of final_R over seeds 0..23 [VERIFIED]: control 0.95270, delta 0.05: 0.50127, 0.1: 0.65627, 0.2: 0.74984, 0.4: 0.72547, 0.8: 0.78855, 1.6: 0.82055.

- S0 (graphs): for seeds 0..23 the implementation's edges (sorted list of pairs) and phi0 (rounded to 6 d.p.) equal `graphs[str(seed)]` in exp1_raw.json exactly.
- S1 (control): mean final_R over seeds 0..23 within 0.005 of 0.95270.
- S2 (noise gate): for every delta in G, mean final_R within 0.005 of the reference above; and in particular the margin (control mean minus delta=0.8 mean) lies in [-0.1691, -0.1591] (reference -0.1641) and (control minus delta=1.6 mean) in [-0.1371, -0.1271] (reference -0.1321). Required as asked: reproduction within 0.005. Expected (not required): per-run final_R equal to the original to <= 1e-9, because the model is deterministic given the seed. Report the maximum per-run absolute difference; if the aggregate check passes but per-run differences exceed 1e-6, say so prominently (it signals a different but statistically similar implementation, and then new conditions are not guaranteed to be comparable).
- S3 (flaw demonstration, informational): for noise_gate runs, mean_absdiff_pass vs mean_absdiff_fail should be about equal (the original gate is blind to phases). Report both values per delta. This confirms the independent finding; a large difference would be reported as a mismatch.
- If S0, S1 or S2 fails: STOP. No new-condition result counts. Report the mismatch with both values; ask the designer; do not tune.
- S4 (new-condition determinism): control rerun with the same seed twice gives identical R_last10.
- S5 (A vs B agreement, done by the reconciler, not by A or B): compare per-run R_last10 for every (set, seed, condition, delta) key. "Strong" agreement: at least 99% of runs differ by <= 1e-6 and primary D1, D2 differ by <= 1e-6. "Statistical" agreement: |D1_A - D1_B| <= 0.005, |D2_A - D2_B| <= 0.005, same delta*_B, same verdicts. Anything else: NOT CONFIRMED, the claim goes to a third check; the disagreement is reported as a negative result with both values.

## 7. Secondary analyses (exploratory; no adoption weight; all labelled as such)

Same bootstrap procedure; order of calls fixed here. All on CONF seeds unless stated.
- S-1: H3 (Q-07, exploratory): D3 = mean(R_C(delta*_C) - R_open); verdict rules as H1 with threshold 0.02.
- S-2: D4 = mean(R_C(delta*_C) - R_control).
- S-3: D5 = mean(R_B_fixed(delta*_Bfixed) - R_control); D6 = mean(R_B_fixed(delta*_Bfixed) - R_open) (sensitivity of H1/H2 to adaptive vs fixed observation noise).
- S-4: D7 = mean(R_open - R_control) (is the update rule alone the cause of the original deficit?). Pre-stated expectation [SPECULATION]: negative.
- S-5 (full curve): for every variant and delta, mean R_last10 on CONF with seed-bootstrap CI, paired difference to control and to open. Report all 18 cells plus the fraction of seeds with R_last10 >= 0.9, median time_to_09 among runs that reached it, number reaching, largest_component_frac, pass_rate. No multiplicity correction; labelled exploratory.
- S-6 (long horizon): LONG seeds 100..131 at T=150000: control, open, B(delta*_B), C(delta*_C), metric R_last10 over the last 15000 steps; D8 = B-control, D9 = B-open, D10 = C-open. Purpose: separate slow convergence from stuck states. [SPECULATION: if the deficit is convergence speed, it should shrink with T.]
- S-7 (selection robustness): report delta*_V and the SEL-seed means for each delta; report the CONF-seed mean at every delta (S-5) so that readers can see whether delta* chosen on SEL is also best on CONF. If the CONF-best delta differs from delta*, say so; the primary verdict still uses delta*.
- S-8: per-seed scatter diagnostics: number of CONF seeds in which the gate variant is below control by more than 0.1 (stuck/bimodal runs), for B(delta*_B), open, control.

## 8. Required outputs

Each implementer writes in its own folder: `results.csv`, `results_sanity_compare.csv`, `analysis.json`, `REPORT.md`, `ambiguities.md`, `sanity_log.md`, `code.sha256`, `env.txt`, `deviations.md` (may say "none"). `analysis.json` keys: sanity{S0,S1,S2,S3,S4,max_per_run_diff}, delta_star{B,B_fixed,C}, sel_means{variant:{delta:mean}}, tests{H1,H2,H3,D2..D10: {D, ci_lo, ci_hi, verdict, n}}, V1{mean_absdiff_pass, mean_absdiff_fail, diff}, curve{variant:{delta:{...}}}, counts{n_runs_by_set}. REPORT.md states every result as number with its CI, flags every mismatch, and ends with the verdicts for H1, H2 and the adoption bar as defined in section 5, without adding interpretation beyond that.

## 9. Design decisions with alternatives considered [DESIGN]

- Prediction = own phase. Alternative: a learned per-directed-edge belief of the neighbour's phase (as the programme text and cycle 3 reconstructions use). Rejected for the primary because a learned belief about j tests whether j's phase is predictable/stable, not whether i and j agree, which is exactly the original's conceptual gap. A learned-belief gate is a candidate follow-up (Q-09, not registered here).
- Selection/confirmation split: choosing the best delta of 6 on the same seeds that test it inflates the effect; delta* is selected on SEL and tested on fresh CONF seeds.
- Threshold 0.02: the brief's value; about 2 percentage points of R, which is also about 4x the control's seed-to-seed sd (0.0056, VERIFIED) in the original.
- Seeds: 64 confirmation seeds. The original gate runs have per-seed sd about 0.25 (bimodal, VERIFIED), so if gate runs are bimodal, a 0.02 effect will probably be inconclusive at n=64 [SPECULATION]; an INCONCLUSIVE outcome is acceptable and will be reported as such, with no extra seeds added after seeing results. If the Ring wants more power, that is a new preregistered run.
- open and B_fixed are additions beyond the brief, kept because without open the primary comparison cannot attribute an effect to gating.
- The two new variants share the control's random stream (common random numbers); this narrows CIs but means B and C see the same noise draws at the same steps even though their trajectories diverge.

## 10. Not allowed / deviations

No change to the analysis after any non-sanity aggregate is seen. Any deviation (including bug fixes) is recorded in deviations.md with both versions of the output, never as a silent edit. Questions about this spec go to the designer; the designer's answers are appended to a dated "Clarifications" section at the end of SPEC.md, not rewriting the text above.

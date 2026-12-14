# Exp 1 v3 — PREREGISTRATION (long horizon, wider delta grid, time-matched validity null)

Frozen: 2026-12-13 (America/Chicago), written by the designer before any v3 tuning or confirmation run. Normative algorithms: SPEC.md (same folder).
Labels: [VERIFIED] read or computed from files this session; [DESIGN] chosen here and fixed; [SPECULATION] belief, not established; [LEAD] unconfirmed.
Constitution: CONSTITUTION-v2 Art. 8 (preregister expensive or uncertain decisions). This is an adoption-gate experiment, so it is preregistered.

## 0. Designer disclosures (read before trusting anything below)

1. The designer has read v2's results (both implementations' RESULTS.md, the ledger records 0034 and 0035, and per-seed rows of A/results.csv) and used them for three things only: the horizon rule (s2.2), the power calculation (s5), and the theta choice (s4). No v3 outcome exists. No v3 TUNE or CONF seed has been run.
2. [VERIFIED] Timing runs (design/timing.py): 15 simulations on seed 9001 (in no v3 set), conditions open, B(1.6), B(2.4), B_fixed(2.0), control at T = 30000, 150000, 300000. Their outputs were discarded in-process; only wall times were printed and saved (design/timing_log.txt, timing_results.json). Nothing about R or any gate behaviour at delta > 1.6 has been seen by the designer.
3. The designer used v2 implementation A's code (a copy, design/v2code_for_timing.py) for those timings. That copy is forbidden to the v3 implementers (SPEC s0.2).
4. v2 left B and B_fixed at delta > 1.6 completely untested, so every v3 expectation in s10 about those deltas is [SPECULATION].

## 1. What v2 established, and the three weaknesses v3 must fix

[VERIFIED, ledger L-20261213-0034 and 0035; two blind implementations; 64 confirmation seeds; T=30000; metric = mean R over the last 10% of steps]
- delta* = 1.6 for B, B_fixed and C: the top edge of the grid [0.05..1.6]. Every gate with delta <= 0.8 was frozen (R about 0.06 to 0.38).
- H1 FALSIFIED: B(1.6) - control = -0.0772, CI [-0.1236, -0.0366]. H2 SUPPORTED: B(1.6) - open = +0.1137, CI [+0.0461, +0.1836]. Validity (pass/fail phase gap) passed: 0.2492 vs 2.4417 rad. Verdict: PARTIAL, not adopted.
- Exploratory (no adoption weight): proximity gate C worst; B_fixed(1.6) - control = +0.0309 [+0.0131, +0.0432]; at T=150000 (32 seeds) B - control = +0.0311 [+0.0218, +0.0396] and B - open = -0.0072 [-0.0233, +0.0174]; control, open, B, C long-horizon means 0.9502, 0.9885, 0.9813, 0.8299; the original noise gate also showed a pass/fail phase gap of 0.32 to 0.62 rad.

Weaknesses (stated by the owner and confirmed by the exploratory data) and the v3 fix for each:
1. Grid edge. delta* was the largest delta tested. Fix: grid G3 = [0.8, 1.0, ..., 2.8, math.pi] (12 values, SPEC s2), delta* chosen on 64 fresh TUNE seeds (1000..1063) at the primary horizon, disjoint from v2 (0..31, 100..163) and from the 256 CONF seeds (2000..2255). If delta* is still an edge (0.8 or math.pi) the report says so and the claim is labelled edge-selected. [DESIGN] At delta = math.pi the gate accepts everything, so B(math.pi) is exactly OPEN (checked by sanity S-PI): the top of the grid is the no-gate limit, so delta* = math.pi would mean "no gate is best".
2. Horizon. At T=30000 the primaries mostly measured convergence speed (the sign of H1 flipped between 30000 and 150000 steps). Fix: primary horizon T_P = 300000 by the rule in s2.2; the 30000-step results are kept as secondary on the same delta*.
3. Validity bar. The 0.05 rad bar was passed by the phase-blind original gate, so it could not tell agreement-dependent gating from timing. Fix: V1 compares the gate's gap with the gap of a time-matched phase-blind null gate and requires the excess to exceed 0.5 rad with a CI (s2.3).

## 2. Design [DESIGN]

### 2.1 Conditions
control (noisy exchange); open (always accept, true-mean update); B (adaptive-noise corrected gate, the v2 primary gate); B_fixed (fixed noise 0.6); N_B and N_Bf (time-matched phase-blind nulls); noise_gate (the original flawed gate, as a V1 reference only). The proximity gate C is dropped (v2: negative, exploratory). N = 200, 4-regular random graph, alpha 0.3, sigma0 0.6, the v2 model unchanged. Algorithms: SPEC s1 and s3.

### 2.2 Primary horizon rule
T_P = 3 x (the largest time_to_09 observed among converged runs of control, open and B(1.6) in v2's 32 LONG seeds at T=150000), rounded up to the next value of the ladder {150000, 300000, 600000}.
[VERIFIED from cycle5/exp1v2/A/results.csv, LONG rows] those maxima were control 16704, B(1.6) 61612, open 84500, so 3 x 84500 = 253500, and T_P = 300000. One open run (R_last10 = 0.632) never reached R >= 0.9 within 150000 steps (31 of 32 open runs reached it). B's own file was not re-read for time_to_09; its R values agree with A's to 4.2e-13.
The primary metric is R_last10 at T_P: mean of R_t over steps 270000..299999 (SPEC s2). 150000 steps is reported as a secondary window (R_w150k) and 30000 steps as a separate secondary run set; neither carries adoption weight.
Convergence adequacy guard V2 (s6): the metric must have stopped moving: |mean(R over steps 240000..269999) - mean(R over steps 270000..299999)| <= 0.005 for control, open and the gate in the claim. If V2 fails, the claim is HORIZON-LIMITED, not supported or falsified. A further check at T=600000 on 64 seeds (S600) is exploratory.

### 2.3 Validity test V1 (stronger)
For the gate at delta*, per seed g = mean |true phase difference| over failed attempts minus the same over passed attempts (pre-step true phases; whole run). The null gate N (N_B or N_Bf) accepts with probability p(t) taken from the matching gate's own pass rate in 1000-step blocks on the same seed, using independent coin flips that never look at a phase; so it has the same pass-rate timeline as the gate and zero phase dependence, and its g measures the timing confound alone. dg = g_gate - g_null per seed; V1 statistic = mean(dg) with the seed-bootstrap CI. PASS iff the CI lower bound is above 0.5 rad (and at least 205 of 256 seeds are evaluable, otherwise NOT EVALUABLE).
Why 0.5: v2's gap for B was 2.19 rad; the phase-blind original gates showed 0.32 to 0.62 rad of pure timing gap [VERIFIED]; 0.5 rad is about the middle of the artefact range and well under the B gap, so it must clear the artefact on top of the null's own gap, not instead of it. The original noise gate at delta*_B is also run and its gap reported, descriptive only. [DESIGN]
If V1 FAILS the claim is VOID (the gate is not agreement-dependent in the intended way), not negative.

### 2.4 Hypotheses (all on CONF, T_P, R_last10, paired per seed, n = 256, theta = 0.01)
- H1 (directional +): D1 = mean(R_B(delta*_B) - R_control). Does the corrected gate beat plain exchange?
- H2 (directional +): D2 = mean(R_B(delta*_B) - R_open). Does gating on agreement help given the same update rule?
- H3 (NEW, promoted from v2 exploratory): D3 = mean(R_B_fixed(delta*_Bf) - R_control). Does the fixed-noise gate beat plain exchange? (v2 exploratory at 30000 steps: +0.0309.)
- H4 (NEW, attribution partner of H3): D4 = mean(R_B_fixed(delta*_Bf) - R_open).
delta*_B and delta*_Bf are chosen separately on TUNE (SPEC s5 Stage 1) and never recomputed.
Per test: SUPPORTED iff D >= 0.01 and CI lower bound > 0; FALSIFIED iff CI upper bound < 0.01 (the gate is better than the comparator by less than the practical margin, or worse); otherwise INCONCLUSIVE.
Why theta = 0.01 and not v2's 0.02 [DESIGN]: at T_P the comparator open sits near 0.99 [v2 LONG: 0.9885], so the headroom above open is about 0.0115 and a 0.02 bar for H2 and H4 would be impossible to meet by construction. 0.01 is about 1.8 times the control's seed-to-seed SD (0.0056 in the original, 0.0020 in v2 LONG [VERIFIED]). Even at 0.01 the bar for H2/H4 is nearly the whole headroom; see risk R1.

### 2.5 Test statistic and CI
D = mean of per-seed paired differences. 95% seed-bootstrap percentile CI: `default_rng(20261214)`, 10000 resamples of the 256 seeds, `np.percentile([2.5, 97.5])`, tests in the fixed order of SPEC s7 (H1, H2, H3, H4, V1_B, V1_Bf, V2 x4, then the exploratory list). No multiplicity correction: two claims (B and B_fixed), each needing two supports, tests labelled primary vs exploratory.

### 2.6 Seeds and sample size
SANITY 0..23 and REPV2 100..163 / 100..131 (reproduction only), TUNE 1000..1063 (64), CONF 2000..2255 (256), CONF64 = first 64 of CONF (curves, T=600000). Seed sets are disjoint from each other, from v2's inference seeds and from timing seed 9001 (SPEC s4, checked in code).

## 3. Selection rule [DESIGN]
On TUNE at T_P, for each of B and B_fixed: m_delta = mean R_last10 over 64 seeds for each of the 12 deltas; best = argmax; delta* = the smallest delta whose m_delta >= m_best - SE, where SE = SD(best delta's per-seed R)/sqrt(64). Why: at a plateau many deltas tie within noise; plain argmax would pick one by chance and tends toward the loosest gate, which is the no-gate limit. The one-SE rule picks the strictest gate that is statistically as good as the best, so the confirmation tests the gating, not its absence.

## 4. Power argument (v2 effect sizes, normal approximation; design/power.py, design/power_log.txt)
Inputs [VERIFIED from v2 A/results.csv]: paired-difference SDs at T=150000 (32 seeds): B - control 0.0260, B - open 0.0608, open - control 0.0645; at T=30000 (64 seeds): B_fixed - control 0.0645. Effects from v2 at T=150000: B - control +0.031, B - open -0.007. delta* in v3 will differ from 1.6 and SDs there are unknown, so the table also uses SD x 1.5.
P(verdict) at n = 256, theta = 0.01:
- H1 true +0.031, SD 0.026 (or 0.039): P(SUPPORTED) = 1.000.
- H2 true -0.007, SD 0.061: P(FALSIFIED) = 0.994; with SD 0.0915: 0.844. H2 true 0.000: P(FALSIFIED) 0.746, P(INCONCLUSIVE) about 0.25, P(SUPPORTED) 0.004.
- H2 true +0.020, SD 0.061: P(SUPPORTED) = 0.996; SD 0.0915: 0.938. H2 true +0.010 (exactly theta): P(SUPPORTED) = 0.50.
- Minimal effect with 80% power for SUPPORTED: 0.0045 (SD 0.026), 0.0107 (SD 0.061), 0.0160 (SD 0.0915), at n=256; at n=128 the values are 0.0064, 0.0151 and 0.0226.
n = 256 is chosen because 128 would leave P(FALSIFIED | H2 true -0.007, SD x1.5) at 0.56 and P(SUPPORTED | H2 true +0.02, SD x1.5) at 0.70, while 256 costs only about 11 minutes of single-core time extra (CONF primary and S30 roughly double). It does not give power against a true H2 effect between 0 and +0.01: those end INCONCLUSIVE or FALSIFIED with substantial probability. The calculation assumes approximately normal paired differences; v2's differences are bimodal (stuck seeds), so the bootstrap is used for inference and the power figures are optimistic [SPECULATION] for H2 and H4.

## 5. Sanity gates (must all pass, in both implementations, before Stage 1)
Full text: SPEC s5 Stage 0.
- S-ORIG: v2's reproduction of the original: seeds 0..23 graphs and phi0 exact, per-run final_R within 1e-12 of exp1_raw.json for control and the six original noise gates (v2 got 0.0).
- S-REP: v2 must reproduce byte-identically before anything else runs: all 352 rows of REF/v2_reference.csv (sha256 17a890c7…, CONF seeds 100..163 at T=30000 for control, open, B(1.6), B_fixed(1.6); LONG seeds 100..131 at T=150000 for control, open, B(1.6)), final_R and R_last10, max abs difference <= 1e-9 (v2's two implementations agree to 4.2e-13 [VERIFIED], so exact float identity is not demanded of a third write-up, but any difference above 1e-9 means a different model).
- S-PI: B(math.pi), B_fixed(math.pi) and the all-ones nulls equal OPEN per run (within 1e-12), with pass_rate of B(math.pi) exactly 1.
- S-DET and S-DISJ: determinism, seed-set disjointness.
Failure of any: STOP, report both values, ask the designer. No tuning.
Implementation agreement S5 (reconciler, not the implementers): STRONG iff at least 99% of the per-run R_last10 values over all keys (set, seed, T, condition, delta) agree within 1e-6 and delta*_B, delta*_Bf, D1..D4 agree to 1e-6 and all verdicts and both claim outcomes are equal. STATISTICAL iff same delta* values and verdicts and outcomes and |D_A - D_B| <= 0.002 for D1..D4. Anything else: NOT CONFIRMED; a third check settles it and the disagreement is reported as a negative with both values. A delta* disagreement is a NOT CONFIRMED by itself; if some m_delta lies within 1e-9 of the selection boundary the reconciler flags the tie-break.

## 6. Decision rules (pre-stated; applied per claim)
Claim_B = {H1, H2, V1_B, V2(control, open, B)}. Claim_Bf = {H3, H4, V1_Bf, V2(control, open, B_fixed)}. The headline is Claim_B (the v2 claim carried forward); Claim_Bf is reported with equal prominence. They are never pooled.
Outcomes, evaluated in this order (SPEC s7):
1. VOID: V1 FAIL (gate not agreement-dependent beyond timing). H-verdicts are reported but carry no meaning for the claim.
2. HORIZON-LIMITED: V2 FAIL (R still moving at T_P). No support or falsification statement is made; S600 results are reported.
3. ADOPTED: vs-control test and vs-open test both SUPPORTED, V1 PASS, V2 PASS, sanity passed, S5 STRONG or STATISTICAL, both implementations give the same outcome, and the result is entered as an L2 claim.
4. PARTIAL: vs-open test SUPPORTED, vs-control test not SUPPORTED, V1 and V2 PASS. Meaning: gating on agreement helps given the same update rule but does not beat noisy exchange.
5. NOT ADOPTED, with every reason that applies: ATTRIBUTION FAILURE (vs-control SUPPORTED, vs-open not: the improvement belongs to the update rule, not to the gate); FALSIFIED (either test FALSIFIED); INCONCLUSIVE (neither test SUPPORTED nor FALSIFIED); VALIDITY NOT ESTABLISHED (V1 NOT EVALUABLE, e.g. a gate that rarely fails).
What counts as FALSIFICATION. Hypothesis level: the CI upper bound of its D is below 0.01 at T_P on CONF with delta* from TUNE, with V1 and V2 passing and both implementations agreeing. Claim level: a claim is falsified iff at least one of its tests is FALSIFIED under those conditions. The following do NOT count either way: results at delta outside G3, at T other than T_P (including all 30000-step and 150000-step results), exploratory tests, and any run done after seeing a non-sanity aggregate. If the T=30000 result disagrees in sign with the T_P result, the disagreement is reported and the primary verdict stays the T_P one.
Adoption never rests on one implementation and never on a single hypothesis.

## 7. Secondary and exploratory analyses (EXPLORATORY, no adoption weight)
Full list and order: SPEC s7 items 11 onward: open - control at T_P; asymptote at T=600000 (64 seeds); the v2 horizon (T=30000, same delta*, 256 seeds); the 150000-step window of the T_P runs; v2's own delta=1.6 at T_P; the complete delta curves for B and B_fixed at T_P (64 seeds) and T=30000 (256 seeds) against control and open, with pass rate, time_to_09, fraction of seeds >= 0.9, stuck-seed counts; selection robustness (TUNE means, CONF64 best delta). Labels use the same verdict function mechanically and are marked EXPLORATORY.

## 8. Compute budget [VERIFIED timings, ESTIMATED totals]
Timing runs (design/timing_log.txt, one core, seed 9001, pure python loop of v2 implementation A): open 1.42 to 1.68 us/step, B 1.44 to 1.54, B_fixed 1.40 to 1.52, control 1.05 to 1.06 us/step; 0.045 s for T=30000, 0.22 s for T=150000, about 0.45 s for T=300000 (open 0.427, B 0.448, B_fixed 0.456, control 0.319); graph build 0.015 s. Estimated single-core CPU (design computed with 1.5 us/step for gates and 1.06 for control):
- S-ORIG 7 s; S-REP 30 s; S-PI 1 s.
- TUNE 64 seeds x 24 cells x 300000 steps: 691 s.
- CONF primary 256 seeds x (control, open, B, B_fixed, noise_gate, plus N_B and N_Bf each re-running their gate) : 1003 s.
- CURVE 64 seeds x 24 cells at T_P: 691 s (upper bound; 4 cells per seed reuse).
- S30 256 seeds x 26 conditions at T=30000: 296 s.
- S600 64 seeds x 4 conditions at T=600000: 214 s.
Total 2934 s = 48.9 min single-core CPU; with 4 worker processes about 12 min wall, plus analysis (bootstrap: about 120 tests x 10000 x up to 256 resamples, under a minute). At a 2x overrun the single-core cost is still 1.63 h, below the 2 h limit. Implementers log stage times in timing.json and stop if the projection passes 2 h (SPEC s0.7). Estimates exclude implementer writing and debugging time. [Python 3.13.5, numpy 2.5.5 on the 8-core box.]
Run counts: about 1536 TUNE + 1792 CONF + 1536 CURVE (some reused) + 6656 S30 + 256 S600 + 168 + 352 + 32 sanity = about 12,300 runs per implementer.

## 9. Stated beliefs before running (all [SPECULATION]; recorded so they can be scored; none enters a decision rule)
- H1 SUPPORTED: 85% (the update rule alone beats exchange at long horizon: v2 open - control was +0.038 at T=150000).
- H2 SUPPORTED: 10%; H2 FALSIFIED: 50%; H2 INCONCLUSIVE: 40% (v2 long-horizon B - open was -0.007, CI spanning 0).
- H3 SUPPORTED: 80%; H4 SUPPORTED: 10%.
- delta*_B interior (not 0.8, not math.pi): 65%. delta*_B = math.pi (no gate best): 10%.
- V1 PASS for B: 90%. V2 PASS: 70% (open's slow or stuck tail, one stuck seed of 32 in v2 LONG).
- Claim_B outcome: ADOPTED 8%, PARTIAL 5%, NOT ADOPTED 75% (most likely ATTRIBUTION FAILURE or INCONCLUSIVE), VOID or HORIZON-LIMITED 12%.

## 10. Design risks, stated plainly
R1. Ceiling and attribution. At T_P all update rules near consensus, open is near 0.99, so H2 and H4 (gate vs open) have almost no headroom: a SUPPORTED verdict needs about +0.01 out of about +0.0115 available. The most likely outcome of the primary test is that H1 and H3 are SUPPORTED and H2 and H4 are not, which the rules call ATTRIBUTION FAILURE, "the gain over exchange belongs to the update rule". That outcome is a real result, not a failed experiment, but it means v3 may be unable to ever adopt the gate in this model.
R2. No adversary or fault in the model. The only thing a gate can filter is observation noise and disagreement. A gate whose goal is agreement is tested here only on speed and plateau of agreement. v3 cannot say anything about a gate's value against faulty or malicious nodes, which is the reason to want verification in the first place.
R3. Update-rule confound remains. The gates use the noise-free true-mean update, control uses noisy observations. That is why open exists; H1 and H3 alone can mislead, and the rules require H2/H4 for adoption.
R4. delta* selection is noisy where the plateau is flat. The one-SE rule is a convention, not an optimum. Different reasonable rules can pick different delta*; S-7 shows the curve.
R5. The null gate N is matched in 1000-step blocks to B's pass rate, not to B's pass rate conditional on phases. The null's own phases evolve under random acceptance, so its g may be slightly higher or lower than a perfect timing control would give. The 0.5 rad margin is a judgment ([DESIGN]); a result near the margin should be read as unresolved.
R6. High delta* makes V1 weak. If delta* is near math.pi the gate rarely fails; g is then undefined for many seeds, V1 is NOT EVALUABLE and the claim cannot be adopted however the H tests come out.
R7. Bimodal tails. v2's gate and open runs include stuck seeds (e.g. one open run at 0.632 after 150000 steps). The power calculation is normal-theory; with heavy tails the CIs are wider than assumed and INCONCLUSIVE is more likely.
R8. Horizon rule uses 32 v2 seeds; the maximum time_to_09 of 84500 could be exceeded in 256 seeds. V2 and S600 guard against it but do not prevent a HORIZON-LIMITED outcome.
R9. One network size, one topology family, one noise level (N=200, 4-regular, sigma 0.6). Nothing here generalises beyond that.
R10. Two implementers who share a spec agree on the mechanics, not on whether the spec is right; v2's A/B agreement to 4e-13 was expected, not a replication of the result.
R11. No multiplicity correction across four primary tests; with two claims the chance of at least one SUPPORTED by luck is not controlled at 5%.
R12. The designer has seen v2's long-horizon results; the T_P rule, theta and power calculation use them. v3 is therefore not independent of v2 in design, only in seeds.

## 11. Not allowed, deviations, frozen artefacts
No change to the analysis after any non-sanity aggregate is seen. Deviations (including bug fixes) go in deviations.md with both versions of the outputs. Questions go to the designer; answers are appended to the dated Clarifications section at the end of SPEC.md, never rewriting the text above. No confirmation seed has been run by the designer. Frozen files and hashes: FROZEN.sha256 (PREREG.md, SPEC.md, REF/v2_reference.csv, design/ files). Both documents and the reference file are chmod 444.

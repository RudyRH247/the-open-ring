# Exp 1 v4 — PREREGISTRATION (speed endpoint with headroom: time to high consensus)

Frozen: 2026-12-13 (America/Chicago), written by the designer before any v4 tuning or confirmation run. Normative algorithms: SPEC.md (same folder). Where the two differ, SPEC governs algorithms and this file governs hypotheses and decisions.
Labels: [VERIFIED] read or computed from files this session; [DESIGN] chosen here and fixed; [SPECULATION] belief, not established; [LEAD] unconfirmed.
Constitution: CONSTITUTION-v2 Art. 8. This is an adoption gate, so it is preregistered.
Owner go-ahead: Rudy, 2026-12-13 ("Do whatever you see fit"), relayed by the coordinating agent; queue row Q-11.

## 0. Designer disclosures (read before trusting anything below)

1. [VERIFIED] The designer read v3's frozen PREREG/SPEC, RECONCILE.md, both implementers' ambiguities.md, deviations.md, timing.json, tune_means.json and A/results.csv and B/results.csv (all public after v3). v3 outcomes are therefore known to the designer.
2. [VERIFIED] The designer wrote a private simulator (design/sim_design.py, from v3 SPEC s1-s3) and checked it against published v3 rows: seeds 2000-2001 (control, open, B(2.4), N_B(2.4), T=300000) and then all 96 REF rows (seeds 2000..2015, 6 cells). Max |designer - v3 A| = 0 for R_last10 and final_R; time_to_09, n_pass, n_fail identical (design/validate_v3_log.txt, design/make_ref_log.txt).
3. [VERIFIED] PILOT on DESIGN seeds 9100..9163 (64 seeds; in no v1-v4 inference set): 1472 runs at T=300000 (control, open, B and B_fixed at 9 deltas, three null gates). The designer has SEEN these outcomes and used them for the endpoint, threshold, delta grid, theta, power and the predictions in s9. This makes s9's predictions much better informed than v3's; it does not touch any TUNE or CONF seed. Pilot logs: design/pilot_analysis_log.txt, design/power_log.txt.
4. Implementers must not read design/ (SPEC s0.2).

## 1. What v3 showed and the four flaws v4 fixes [VERIFIED: ledger L-20261213-0042/0043, cycle6/exp1v3/RECONCILE.md, A/ and B/results.csv]

v3 (T_P = 300000, R_last10, 256 CONF seeds 2000..2255): NOT ADOPTED for both claims. A and B agreed on 121/121 tests.
- Flaw 1, ceiling. At T_P every open run sits at R = 1 to float precision (mean R_last10 1.0000, min 1.0000 on 256/256 seeds; headroom 1 - mean = 2.2e-16 < theta 0.01). Any gate-vs-open test on the level at T_P was impossible to support.
  v4 fix: the primary endpoint is TIME to high consensus (tau_0.99, s2.2), which has room on both sides for every comparator (s2.3).
- Flaw 2, delta* decided by float noise. One-SE rule with SE 1.94e-15 (B) / 1.83e-15 (B_fixed): B picked 2.4 by +6.7e-16; B_fixed picked math.pi (no gate) by rounding; A's and B's tune means differ in the 16th digit (2.8: 0.9999999999999998 vs ...997).
  v4 fix: selection criterion is the mean of ln(tau_0.99), computed with math.fsum from integers, ties defined with an absolute tolerance of 1e-9, deterministic tie-break to the smaller delta, and math.pi (the no-gate limit) is not in the selection grid (s3).
- Flaw 3, V1 undefined when the gate never rejects (V1_Bf 0/256 evaluable because B_fixed(pi) never fails).
  v4 fix: V1 is defined for every case, including GATE-INACTIVE (s2.5).
- Flaw 4 is the lead itself (v3 exploratory, no weight): at T=30000, B(2.4) - open = +0.2135 [+0.182, +0.245] with open mean 0.757; median time to R >= 0.9 on CONF at T_P: B(2.4) 14,819 vs open 31,860; the timing-matched null N_B(2.4) 30,235. v3 speculation: "the gate changes convergence speed, not the final level". v4 tests exactly that, with a speed endpoint for the first half and a non-inferiority test for the second.

## 2. Design [DESIGN]

### 2.1 Model and conditions
The v3 model, unchanged (SPEC s1, s3): N = 200, random 4-regular graph, asynchronous pairwise gossip, ALPHA 0.3, SIGMA0 0.6, same RNG streams. No change was essential: the flaws were in endpoints and rules, not the model, and reusing the model lets v4 reproduce v3 rows exactly (S-REF).
Conditions: control (noisy exchange), open (always accept, true-mean update), B(delta) (adaptive-noise corrected gate), B_fixed(delta) (fixed noise 0.6), N_B(delta) and N_Bf(delta) (timing-matched, phase-blind null gates). noise_gate only in sanity S-ORIG.

### 2.2 Primary endpoint
Run length (array length) T_cap = 300000 for every TUNE, CONF, CURVE and REF run (identical RNG streams to v3's T_P runs). R_t is the order parameter after step t (0-indexed).
tau_c = first (t + 1) with R_t >= c; 0 if the initial R (before any step) is >= c; CENSORED if no step in [0, T_cap) reaches c.
Primary threshold c = 0.99. Restricted time tau* = T_cap (300000) if censored, else max(1, tau_0.99).
Per seed s and pair (gate X, comparator Y): l_s = ln(tau*_Y(s)) - ln(tau*_X(s)). l_s > 0 means X reached R >= 0.99 sooner. Statistic D = mean over seeds of l_s, i.e. ln of the geometric-mean speed-up (restricted at the cap).
Why 0.99: it is above control's noise plateau (control never reaches it), below 1 so float noise cannot decide it, and open reaches it on every seed within the cap.

### 2.3 Why this endpoint has headroom for every comparator [VERIFIED numbers]
- open: v3 CONF (256 seeds, T=300000) median tau_0.9 = 31,860, max 189,923, 256/256 reached. Pilot (64 design seeds): open tau_0.99 median 36,153, max 169,890, 0/64 censored; mean ln tau* = 10.494 vs ln(300000) = 12.612, so open is 2.1 log units below the cap and about 10 above the floor. A gate can be faster or slower than open by a large factor without hitting a bound. Contrast v3's level endpoint: 2.2e-16 of room.
- N_B / N_Bf: pilot tau_0.99 medians 36,327-36,879, max 268,593, 0/64 censored at deltas 2.0 and 2.4.
- control: v3 CONF control R_last10 mean 0.9501 (min 0.9458); pilot max R_t over 300000 steps = 0.9755 on any seed; 64/64 censored at 0.99. control therefore always contributes tau* = 300000. H1/H4 are, in substance, "the gate attains R >= 0.99 within the cap, and how fast": D vs control is bounded above by ln(300000/1) and is a lower bound on the true speed-up. This is stated plainly, not hidden: on the coarser threshold 0.9, control is FASTER than every gate (v3: control median 6,171.5 vs B(2.4) 14,819); that comparison is reported as exploratory X1/X3 with equal prominence.

### 2.4 Hypotheses (CONF seeds 4000..4255, n = 256, paired by seed; theta = ln(1.5) = 0.4054651081081644)
Claim_B (headline; the gate carried forward from v2/v3), gate X = B(delta*_B):
- H1: X vs control, D on ln tau*_0.99. Does the gate reach high consensus faster than noisy exchange?
- H2: X vs open. Is the speed-up due to gating given the same update rule? (attribution to the gate)
- H3: X vs N_B(delta*_B). Is it due to agreement-dependent gating rather than throttling with the same pass-rate timeline? (attribution to agreement)
- NI_B: level non-inferiority. diff_s = R_last10(X, s) - R_last10(open, s) at T_cap (window steps 270000..299999). PASS iff the CI lower bound > -0.01. (The second half of the lead: the gate does not lower the final level by more than 0.01.)
- V1_B: validity (s2.5).
Claim_Bf, gate X = B_fixed(delta*_Bf): H4 (vs control), H5 (vs open), H6 (vs N_Bf(delta*_Bf)), NI_Bf, V1_Bf; same definitions.
Verdict for H1..H6: SUPPORTED iff D >= theta and CI lower bound > 0; FALSIFIED iff CI upper bound < theta; otherwise INCONCLUSIVE. Censoring guard (s2.6) can replace FALSIFIED by INCONCLUSIVE-CENSORED.
Why theta = ln(1.5): a gate must make high consensus at least 1.5x faster in geometric mean to be worth its rejections. It is stricter than a "25% faster" margin, chosen because the pilot effect is large (s5); it is below the pilot effect at every candidate delta*, so the bar is demanding but reachable. [DESIGN]

### 2.5 Validity V1 (defined for every case)
Per run: g = mean_absdiff_fail - mean_absdiff_pass (pre-step true phases, whole run, SPEC s3); defined iff n_pass > 0 and n_fail > 0.
For gate X and its null N on CONF:
1. a = number of seeds where X has n_fail = 0. If a > 51 (gate never rejects on more than 20% of seeds; this includes a gate that never rejects at all, a = 256): V1 = GATE-INACTIVE. On those seeds X is identical to open by construction; the claim cannot be adopted.
2. Else E = seeds where g_X and g_N are both defined. If |E| < 205: V1 = NOT EVALUABLE.
3. Else dg_s = g_X(s) - g_N(s) over E (ascending seed), mean and bootstrap CI (s2.7). PASS iff CI lower bound > 0.5 rad; else FAIL.
Pilot [VERIFIED, design seeds]: mean dg 1.775 (B 2.4, sd 0.111), 1.770 (B 2.0), 1.241 (B_fixed 2.0); 64/64 evaluable; v3 CONF passed V1_B at 1.82 rad.

### 2.6 Censoring and convergence guard
- G-CENS: for H2, H3, H5, H6 (comparator open or a null): if the comparator is censored on more than 25 of 256 seeds (> ~10%), a FALSIFIED verdict becomes INCONCLUSIVE-CENSORED (restriction at the cap shortens the comparator's time and biases D toward 0, so a negative is not trustworthy; a SUPPORTED verdict is conservative and stands).
- Control censoring is expected (s2.3) and is not guarded.
- Censoring counts per condition are always reported.
- G-LEVEL: NI uses R_last10 at T_cap; open is at R = 1 there (v3: 256/256), so NI measures whether the gate leaves seeds below the open level.

### 2.7 Statistics
Per test k (fixed numbering in SPEC s7), x = per-seed values ordered by ascending seed, n = len(x). D = np.mean(x). CI: rng = np.random.default_rng(404000 + k), idx = rng.integers(0, n, size=(10000, n)), boots = x[idx].mean(axis=1), CI = np.percentile(boots, [2.5, 97.5]) (numpy default linear interpolation). One fresh generator per test, so test order and skipped tests cannot shift another test's CI. If n = 0: no generator is created, D and CI are null, and the verdict is the n = 0 verdict written in that test's rule (V1: NOT EVALUABLE or GATE-INACTIVE; H tests cannot have n = 0 because CONF has 256 seeds for every condition).
Multiplicity: each claim requires ALL of its tests (intersection-union), so each claim's false-adoption rate is bounded by one test's one-sided 2.5%; no correction within a claim. The two claims are reported separately and never pooled; no correction across them (Claim_B is the headline). Exploratory tests carry no weight and are labelled.

### 2.8 Seeds [VERIFIED disjoint; SPEC s4]
Used before v4: 0..31 (original 0..23 and v2 SEL), 100..163 (v2 CONF/LONG), 1000..1063 (v3 TUNE), 2000..2255 (v3 CONF), 9001 (v3 timing), 9100..9163 (v4 designer pilot).
v4 fresh: TUNE 3000..3063 (64), CONF 4000..4255 (256), CONF64 = 4000..4063 (curves).
v4 reproduction only (no inference): SANITY 0..23 (S-ORIG), 0..3 (S-PI); REF 2000..2015 (v3 CONF seeds, S-REF, reproduces published v3 values).
Graph seeds 7919s+13, dynamics seeds 1000003s+101ci+7 (ci 0..6), null seeds 9000011s+17: no collision among all used seeds [VERIFIED, design/make_ref_log.txt].

## 3. Delta selection [DESIGN]
Grid G4 = [1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0] for both B and B_fixed. math.pi is excluded: at pi the gate accepts everything and is OPEN by construction (v3 S-PI), so selecting it would make H2/H5 identically 0 and V1 inactive; "no gate is best" is instead what a FALSIFIED H2/H5 would say. 3.0 still rejects (pilot: n_fail > 0 on 64/64 seeds for B(3.0) and B_fixed(3.0)).
On TUNE seeds 3000..3063 at T_cap: J(delta) = math.fsum(ln tau*_0.99(s) for s ascending) / 64. m = min J. Tie set = {delta : J(delta) - m <= 1e-9}. delta* = the smallest delta in the tie set (strictest gate). Absolute tolerance 1e-9: J is a mean of logs of integers <= 300000, so real differences between deltas are >= ~1e-6 in practice (smallest pilot gap between any two deltas of one variant: 0.017), while float effects are ~1e-15.
delta*_B and delta*_Bf are chosen separately, written to delta_star.json with sha256 before Stage 2, and never recomputed. If delta* is 1.4 or 3.0 the claim is labelled EDGE-SELECTED (reported; does not change the verdict).
Pilot [VERIFIED, design seeds, same rule]: delta*_B = 2.4 (J 9.7695; next 2.2 at 9.8444); delta*_Bf = 2.0 (J 9.7948; next 2.4 at 9.8125). Bootstrap stability over pilot seeds: B 2.4 in 98.5%; B_fixed 2.0 in 66%, 2.4 in 28%.

## 4. Sanity gates (must all pass, in both implementations, before Stage 1; SPEC s5 Stage 0)
S-ORIG (original reproduced exactly), S-REF (96 published v3 rows reproduced: floats within 1e-9, integers exact, including the designer's tau_0.99), S-PI (B(pi), B_fixed(pi), all-ones null equal OPEN), S-STOP (early-stopped runs give the same tau as full runs), S-DET, S-DISJ. Failure of any: STOP, report both values, ask the designer.

## 5. Power (pilot effects, normal approximation, n = 256, theta = ln 1.5; design/power_theta_log.txt)
Pilot D (sd of l_s): B(2.4) vs open 0.725 (0.462), vs null 0.714 (0.447), vs control 2.842 (0.287); B(2.2) vs open 0.650 (0.511); B(2.0) vs open 0.507 (0.642); B_fixed(2.0) vs open 0.700 (0.509), vs null 0.767 (0.462); B_fixed(2.4) vs open 0.682 (0.459).
P(SUPPORTED) >= 0.994 for every listed gate/comparator; minimal effect detectable with 80% power about 0.43-0.44 (= theta + 0.84 SE). If the true effect is half the pilot's with 1.5x the SD (0.25, sd 0.96), P(SUPPORTED) = 0.006 and P(FALSIFIED) = 0.71: the design can produce a clean negative.
NI: pilot level difference B - open at 2.4: 0.00000 (min 0.0000); at 2.2: -0.00016 (min -0.0100); at 2.0: -0.00136 (min -0.0297). The -0.01 margin is far from those means.
n = 256 is kept although n = 128 would also be powered, because it costs about 5 single-core minutes and protects against heavier tails on fresh seeds.

## 6. Decision rules (applied per claim; evaluated in this order)
0. STOPPED: any sanity gate failed, or the budget stop fired. No outcome.
1. VOID: V1 = FAIL (gate is not agreement-dependent beyond timing). H verdicts are reported without meaning for the claim.
2. ADOPTED: H_ctrl, H_open and H_null all SUPPORTED, NI PASS, V1 PASS. For the ledger also: S5 agreement STRONG or STATISTICAL and both implementations give ADOPTED.
3. PARTIAL: H_open and H_null SUPPORTED, V1 PASS, and H_ctrl not SUPPORTED or NI FAIL. Meaning: the gate speeds consensus given the same update rule, but either does not beat noisy exchange or costs level.
4. NOT ADOPTED, with every reason that applies: GATE INACTIVE (V1 = GATE-INACTIVE); VALIDITY NOT ESTABLISHED (V1 = NOT EVALUABLE); NO SPEED GAIN OVER OPEN (H_open not SUPPORTED); THROTTLING NOT EXCLUDED (H_open SUPPORTED, H_null not SUPPORTED: the speed-up is matched by phase-blind throttling); FALSIFIED (any of H_ctrl, H_open, H_null FALSIFIED); INCONCLUSIVE (any of them INCONCLUSIVE or INCONCLUSIVE-CENSORED); LEVEL COST (NI FAIL).
(H_ctrl, H_open, H_null = H1, H2, H3 for Claim_B; H4, H5, H6 for Claim_Bf.)
What counts as falsification of the lead "the gate speeds consensus": for gate X, H_open FALSIFIED on CONF with delta* from TUNE, V1 PASS, G-CENS not triggered, both implementations agreeing. Results at other deltas, other thresholds (0.9), CONF64 curves and exploratory tests do not count either way.
Adoption never rests on one implementation or one hypothesis.

## 7. Exploratory (no adoption weight; SPEC s7 items 11+)
tau_0.9 log-ratios (X vs control and open: expected negative vs control), throttling alone (N vs open), level vs control, v3's delta 2.4 on CONF64 if delta* differs, full curves over G4 on CONF64, selection robustness, censoring counts.

## 8. Compute budget [VERIFIED rates, ESTIMATED totals]
Rate: v3 A measured 1.02-1.18 us/step single core; designer pilot 441.6 M steps in 104 s wall on 6 processes (~1.41 us/step incl. contention).
- Stage 0: S-ORIG 5.0 M steps, S-REF 28.8 M (96 rows, gate re-run inside N_B job counted once), S-PI/S-STOP/S-DET ~3 M: ~50 s.
- Stage 1 TUNE (early stop at tau_0.99 mandatory): 64 seeds x 18 cells, pilot average 0.934 M steps per seed: 59.8 M steps, ~85 s.
- Stage 2 CONF (full runs): 256 x 6 runs x 300000 = 460.8 M steps, ~650 s.
- Stage 3 CURVE (CONF64, 16 non-delta* cells, early stop): ~57 M steps, ~80 s.
Total ~865 s, about 14-15 min single-core; with 4 worker processes about 4-5 min wall plus analysis (< 1 min). Stop rule: if projected single-core total exceeds 1.5 h, STOP and ask (SPEC s0.7). Implementer writing/debugging time (30-60 min) is extra.

## 9. Stated beliefs before running (all [SPECULATION]; scored afterwards; none enters a rule)
Informed by the designer's 64-seed pilot (s0.3), so these are confident; the main residual risks are implementation/sanity failures and fresh-seed tails.
- All sanity gates pass at first full attempt in both implementations: 85%. Some STOPPED-then-fixed episode in at least one implementation: 15%. STOPPED as final outcome: 3%.
- delta*_B = 2.4: 75%; in {2.2, 2.4, 2.6}: 95%. delta*_Bf = 2.0: 55%; in {1.8, 2.0, 2.2, 2.4}: 92%. Any edge selection: 3%.
- H1 SUPPORTED 98%; H2 SUPPORTED 93%; H3 SUPPORTED 92%; NI_B PASS 96%; V1_B PASS 97%.
- H4 SUPPORTED 98%; H5 SUPPORTED 93%; H6 SUPPORTED 93%; NI_Bf PASS 98%; V1_Bf PASS 95%.
- Claim_B outcome: ADOPTED 82%, PARTIAL 4%, NOT ADOPTED 9%, VOID 2%, STOPPED 3%.
- Claim_Bf outcome: ADOPTED 82%, PARTIAL 3%, NOT ADOPTED 9%, VOID 3%, STOPPED 3%.
- Exploratory X1 (tau_0.9, B* vs control): control faster (D < 0) 95%.
- Reconciler S5 STRONG: 90%.

## 10. Design risks, stated plainly
R1. The designer has seen pilot outcomes for this exact model and these deltas; the confirmation is a replication on fresh seeds, not a discovery. An ADOPTED outcome is model-internal: one N, one topology family, one noise level, no faulty or adversarial nodes (v3 R2, R9 still apply).
R2. The threshold choice decides the vs-control result. At 0.99 control never arrives; at 0.9 control wins. H1/H4 therefore mean "reaches high consensus, which noisy exchange cannot"; they are not a pure speed comparison. X1/X3 report the 0.9 result with equal prominence.
R3. The restricted (capped) time makes D a lower bound when the comparator is censored and a penalty when the gate is censored. G-CENS blocks negative verdicts from comparator censoring; gate censoring (stuck seeds) is a real cost and is counted.
R4. V1's null is matched on 1000-step pass-rate blocks, not on phase-conditional pass rates (v3 R5); the 0.5 rad bar is a judgment.
R5. B_fixed's delta* is less stable (pilot bootstrap 66% for 2.0); a different delta*_Bf on TUNE is plausible and not an error.
R6. theta = ln(1.5) is a convention; pilot effects (0.5-0.77) leave room but a true effect near 0.4-0.45 would likely end INCONCLUSIVE.
R7. Two implementers sharing a spec agree on mechanics, not on whether the spec is right.

## Clarifications (dated, appended by the designer in answer to implementer questions; text above is never rewritten)
(none at freeze)

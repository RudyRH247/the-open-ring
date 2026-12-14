# Exp 1 v5 — PREREGISTRATION (selection-free band test of the gate's speed gain)

Frozen: 2026-12-14 (America/Chicago), written by the v5 designer before any v5 confirmation run. No CONF seed (5000..5255) has been run by anyone.
Normative algorithms: SPEC.md (same folder). Where the two differ, SPEC governs algorithms and this file governs hypotheses and decisions.
Labels: [VERIFIED] read or computed from a named file this session; [DESIGN] chosen here and fixed; [SPECULATION] belief, not established; [LEAD] unconfirmed observation.
Constitution: CONSTITUTION-v2 Art. 8 (adoption gate, preregistered). Owner go-ahead: Rudy, 2026-12-14 ("Keep going"), relayed by the coordinating agent.
Predecessor: Exp 1 v4 (cycle7/exp1v4/), ledger L-20261213-0045 (ADOPTED both claims) and L-20261213-0046 (negatives).

## 0. Designer disclosures (read before trusting anything below)

1. [VERIFIED] The designer read, in full: cycle7/exp1v4/PREREG.md, SPEC.md, RECONCILE.md, A/REPORT.md, A/ambiguities.md, B/ambiguities.md, A/tune_J.json, A/sim.py, A/common.py, A/stage2.py, A/analysis.json (tests, v1), B/analysis.json (tests, for equality only), and ledger.jsonl records L-20261213-0042..0046. All v4 outcomes, including the v4 CONF64 curves at every delta, are therefore known to the designer. The band rule (s3) uses v4 TUNE rows only; v4 CONF/CONF64 were used only for power (s7) and REF (s5).
2. [VERIFIED] The designer copied v4 implementer A's sim.py into design/sim5.py (adding tau at extra thresholds) and validated it against published v4 CONF rows: seeds 4000 and 4175, all 6 v4 cells, max float difference 0.0, 0 integer/blank mismatches (design/validate_log.txt; repeated after the threshold extension, design/validate2_log.txt).
3. DESIGN RUNS. Every run the designer made, all on design seeds 900..963 (64 seeds, in no v1-v5 inference set; derived seed integers collide with nothing, design/disjoint_log.txt, 3,507 integers, 0 duplicates):
   - Run D1 (2026-12-14 08:21-08:23 CT): per seed: control, open, B(delta) + N_B(delta) for delta in {2.0, 2.2, 2.4, 2.6}, B_fixed(delta) + N_Bf(delta) for delta in {1.8, 2.0, 2.2, 2.4, 2.6}; L = 300000 full length; 1,280 runs, 384.0 M steps, 541.9 s CPU, 139.1 s wall on 4 processes (design/design_runs_log.txt).
   - Run D2 (08:26-08:28 CT): identical run list after adding tau_0.995 to the designer simulator; 1,280 runs, 555.2 s CPU, 139.6 s wall. Fields shared with D1 identical (0 mismatches, design/analyze_design2_log.txt).
   - REF regeneration (08:25 and again ~08:30 CT): seeds 4000..4003, 4026, 4175 (v4 CONF seeds, already public), 6 cells each, only to add designer tau columns to REF rows (s5).
   - Orphan diagnosis: seed 4026, B(2.2), one run (design/orphan_check_log.txt).
   The band (s3) was written to design/BAND_DECISION.md at 08:21 CT BEFORE runs D1/D2 and was not changed afterwards. D1/D2 were used for: censoring rates, the orphan finding, the tau_0.995 decision (s2.3), power (s7) and predictions (s10). The designer has SEEN the D1/D2 outcomes.
4. No v5 CONF seed (5000..5255) was run, read or simulated by the designer.
5. Implementers must not read design/ (SPEC s0.2).

## 1. Problems found in v4's files (equal prominence; none changes a v4 verdict) [VERIFIED unless labelled]

P1. v4 PREREG s2.2/s2.3 says open "reaches it [0.99] on every seed within the cap". FALSE on v4 CONF: seed 4175 open censored at 0.99 (R_last10 0.7330; the designer's re-run shows it first reaches R >= 0.5 only at step 246,468). Design seeds also have 1/64 open censored (D1). Already in ledger 0046; v5 handles censored comparators explicitly (s2.5) and predicts open censoring (s10).
P2. v4's SUPPORTED rule (D >= theta AND CI lower bound > 0) is NOT a margin test. If the true effect equals theta exactly, D >= theta happens about 50% of the time while the lower bound is far above 0, so P(SUPPORTED | true effect = theta) is about 0.50, not 0.025 (normal approximation, sd 0.5, n 256; design/power_v4calib_log.txt). v4 PREREG s2.7's sentence "each claim's false-adoption rate is bounded by one test's one-sided 2.5%" holds against a null of 0, not against the margin theta. v4's verdicts are unaffected: all four relevant lower bounds exceed theta (H2 0.6508, H3 0.7313, H5 0.6464, H6 0.7391 > 0.4055; cycle7/exp1v4/RECONCILE.md). v5 uses lower bound > theta (s2.6).
P3. ORPHAN STATES are credited as "reached 0.99". v4 CONF seed 4026, B(2.2): tau_0.99 = 34,153 but R_last10 = 0.99000009. The designer's re-run shows node 183 sits 3.1355 rad from all four of its neighbours for the rest of the run; the adaptive gate shrinks sigma on those edges and then rejects every report (|err| ~ 3.14 > delta = 2.2), so the node is permanently excluded. With 199 nodes synchronized and one orphan at angle Delta, R = |199 + e^{i Delta}| / 200 >= 198/200 = 0.99 for ANY Delta, so the 0.99 threshold cannot distinguish full consensus from "consensus minus one excluded node". A second seed (4225, R_last10 0.99020) has the same signature [LEAD: phases not inspected]. Impact on v4 H2 if the two seeds are counted as censored: D 0.7107 -> 0.6924, CI [0.6259, 0.7584] (design/orphan_impact_log.txt); verdict unchanged. v4's NI worst seed (-0.0099999) is this orphan: one orphan costs exactly 0.01 = the NI margin. Design seeds: B(2.2) 1/64 orphan, B(2.0) 3/64; B_fixed 0 (fixed noise 0.6 eventually lets a report through). v5 adds the orphan-proof threshold 0.995 as a required co-endpoint (s2.3).
P4. v4 PREREG R3 calls the capped time "a penalty when the gate is censored". It is a BOUNDED penalty: the restricted log-ratio for a censored gate is ln(tau_comp) - ln(300000), which is larger (more favourable to the gate) than the true value, and much larger when the gate never arrives (orphans: true time infinite). Restriction is conservative only for comparator censoring. v5 adds a gate-censoring guard (s2.5).
P5. [VERIFIED] Throttling sign is unstable across seed sets: timing-matched null minus open at the v4 delta* is -0.0849 on v4 CONF (X5, throttling slower than open) but +0.066 on design seeds 900..963 for N_B(2.2) (D1). This is the largest source of uncertainty in v5's power for the null comparisons (s7). Not an error in v4.
P6. [VERIFIED] Both designer-seed sets (v4 pilot 9100..9163 and v5 design 900..963) show larger gate-vs-open effects than v4 CONF64 at the same deltas (v5 design minus v4 CONF64: -0.058 to -0.160 log units, design/power_v4calib_log.txt). v5's power is calibrated to v4 CONF64, not to the design seeds.
P7. [VERIFIED] Not a problem, recorded for the reconciler: A's and B's analysis.json use different test key names for exploratory tests (e.g. A "11_X1"); REF/v4_expected_tests.json keys by A's names and was checked equal in B by test number k.

## 2. Design [DESIGN]

### 2.1 Model and conditions (unchanged from v4)
v4 model exactly (SPEC s1, s3): N = 200, random 4-regular graph, asynchronous pairwise gossip, ALPHA 0.3, SIGMA0 0.6, SIGMA_MIN 0.02, same RNG streams, T_cap = L = 300000, full-length runs only (no early stop anywhere in v5). Conditions: control, open, B(delta), B_fixed(delta), N_B(delta), N_Bf(delta). Reason for no change: no flaw was found in the model; reusing it lets Stage 0 reproduce v4 rows exactly.

### 2.2 What is removed: delta selection
There is no TUNE stage and no delta*. Each claim is tested at every delta of a band fixed now (s3). Adoption requires all band deltas to pass (intersection-union, s6). No argmin over deltas enters any rule; a per-delta argmin is reported descriptively only.

### 2.3 Endpoints (one change, stated)
- tau_c = first (t + 1) with R_t >= c; 0 if R_init >= c; CENSORED if no step in [0, 300000) reaches c. Restricted time tau*_c = 300000 if censored else max(1, tau_c). Per seed s, gate X, comparator Y: l_s(c) = ln tau*_c(Y, s) - ln tau*_c(X, s). Statistic D = mean over the 256 seeds (ln of the restricted geometric-mean speed-up). Identical to v4 for c = 0.99.
- PRIMARY thresholds: c = 0.99 (v4 endpoint, kept for continuity) AND c = 0.995 (NEW). Both are required for adoption.
- Why 0.995 is added (P3): with 199 nodes in phase and one node at offset Delta, (200 R)^2 = 199^2 + 398 cos Delta + 1, so R >= 0.995 iff 39602 + 398 cos Delta >= 39601 iff cos Delta >= -1/398, i.e. Delta <= 1.5733 rad (just above pi/2). Every band delta is >= 1.8 > pi/2, and a node is only orphaned if its offset exceeds delta, so an orphaned run cannot reach 0.995. Under 0.995 an orphan run is censored, as it should be. Requiring both thresholds keeps the v4 endpoint and closes the loophole; under intersection-union adding tests cannot raise the false-adoption rate (s6.2). Cost: power (s7). Design D2 shows 0.995 effects about 0.03 smaller than 0.99 effects at band deltas, correlation of per-seed l_s 0.80-1.00.
- Level endpoint for NI: R_last10 = fsum of R_t over steps 270000..299999 / 30000 (v4).

### 2.4 Band and seeds
B band = {2.2, 2.4, 2.6}; B_fixed band = {1.8, 2.0, 2.2, 2.4} (s3). CONF seeds 5000..5255 (n = 256), fresh. Per seed: control, open, B(delta)+N_B(delta) for delta in {2.0, 2.2, 2.4, 2.6}, B_fixed(delta)+N_Bf(delta) for delta in {1.8, 2.0, 2.2, 2.4, 2.6}: 20 runs. B(2.0) and B_fixed(2.6) are EXPLORATORY cells (they complete the proposed band {2.0, 2.2, 2.4, 2.6} for both variants) and never enter a claim.

### 2.5 Censoring rules (explicit, addresses P1 and P4)
For a gate X, comparator Y (open or the matched null), threshold c, seed s:
| X | Y | l_s(c) | what the restricted value does |
|---|---|---|---|
| reached | reached | ln tau_Y - ln tau_X | exact |
| reached | censored | ln 300000 - ln tau_X | lower bound on the true gain (conservative for X) |
| censored | reached | ln tau_Y - ln 300000 | upper bound on the true (negative) value (favourable to X) |
| censored | censored | 0 | tie |
Guards, applied per test (c and comparator specific):
- G-CENS (comparator, from v4): if Y is censored at c on more than 25 of 256 seeds, a FALSIFIED verdict becomes INCONCLUSIVE-CENSORED (comparator restriction biases D toward 0, so a negative is not trustworthy). SUPPORTED stands (conservative).
- G-GATE (new): if X is censored at c on more than 25 of 256 seeds, a SUPPORTED verdict becomes INCONCLUSIVE-CENSORED (the restricted mean is favourable to a gate that fails to arrive, and a gate that misses the target on >10% of seeds is not "faster").
- If both guards fire, the verdict is INCONCLUSIVE-CENSORED.
- Counts reported per test: n_X_cens, n_Y_cens, n_both_cens.
- Exploratory sensitivity (s8): D recomputed over seeds where neither is censored.
- The prediction that open is never censored is NOT made; s10 gives a probability.

### 2.6 Hypotheses (theta = ln 1.5 = 0.4054651081081644; n = 256 paired by seed)
Claim_B5: "B speeds high consensus by at least 1.5x over open and over its timing-matched null at every delta in {2.2, 2.4, 2.6}, without lowering the final level by more than 0.01, and its gate is agreement-dependent."
For each delta in the B band, gate X = B(delta), null N = N_B(delta):
- HO99(delta): X vs open at c = 0.99. SUPPORTED iff CI lower bound > theta.
- HN99(delta): X vs N at c = 0.99. SUPPORTED iff CI lower bound > theta.
- HO995(delta), HN995(delta): the same at c = 0.995.
- NI(delta): x_s = R_last10(X) - R_last10(open). PASS iff CI lower bound > -0.01.
- V1(delta): validity, v4 definition (SPEC s7): a = #seeds with n_fail(X) = 0; GATE-INACTIVE if a > 51; else E = seeds where n_pass, n_fail > 0 for both X and N; NOT EVALUABLE if |E| < 205; else PASS iff CI lower bound of dg_s = g_X - g_N exceeds 0.5 rad, else FAIL.
Claim_Bf5: the same for B_fixed at every delta in {1.8, 2.0, 2.2, 2.4} with N = N_Bf(delta).
H verdict: SUPPORTED iff ci_lo > theta; FALSIFIED iff ci_hi < theta; otherwise INCONCLUSIVE; then guards (s2.5). "CI" = bootstrap percentile interval [2.5, 97.5]; ci_lo is the one-sided 97.5% lower bound.
Why ci_lo > theta (change from v4's "D >= theta and ci_lo > 0"): see P2. It is a superiority-by-margin test with one-sided alpha 0.025 at the margin.
Why theta = ln 1.5 (kept from v4): a gate must make high consensus at least 1.5x faster in geometric mean to be worth its rejections and its added mechanism; it is the v4 margin, so v4 and v5 answer the same question with a sharper test. Under the margin test, a true effect has to be about theta + 2.8 SE (~0.49 at SE 0.031) for 80% power at a single delta.
Dropped from adoption: gate vs control at 0.99 (v4 H1/H4). Control never reaches 0.99 (v4 CONF 256/256 censored; D1 64/64), so the test only says "control never gets there". It is kept as descriptive/exploratory (s8).

### 2.7 Statistics (v4 method)
Per test k (numbering SPEC s7): x = per-seed values ordered by ascending seed, n = len(x), D = np.mean(x). rng = np.random.default_rng(505000 + k); idx = rng.integers(0, n, size=(10000, n)); boots = x[idx].mean(axis=1); ci = np.percentile(boots, [2.5, 97.5]) (numpy default linear). One generator per test. If n = 0: no generator, D and CI null, verdict by rule. Only the generator base changes (404000 -> 505000) so v5 bootstrap draws are fresh; Stage 0 S-STAT reproduces v4's CIs with v4's base 404000 to prove the method is identical.

## 3. Band choice [DESIGN; v4 TUNE data only]
Proposal received: B and B_fixed at delta in {2.0, 2.2, 2.4, 2.6}.
Rule (fixed 08:21 CT before any design run, design/BAND_DECISION.md): band_V = the maximal contiguous run of v4's grid G4 containing v4's TUNE argmin delta*_V such that each member has 0/64 TUNE seeds censored at 0.99 and J_V(delta) - min J_V <= theta/2 = 0.2027.
v4 TUNE (seeds 3000..3063, A/tune_J.json; recomputed from A/results.csv, design/band_from_tune_log.txt) [VERIFIED]:
| delta | 1.4 | 1.6 | 1.8 | 2.0 | 2.2 | 2.4 | 2.6 | 2.8 | 3.0 |
|---|---|---|---|---|---|---|---|---|---|
| B: J - m | 2.117 | 1.729 | 0.891 | 0.349 | 0 | 0.017 | 0.144 | 0.351 | 0.585 |
| B: censored/64 | 41 | 34 | 16 | 7 | 0 | 0 | 0 | 0 | 0 |
| B_fixed: J - m | 0.510 | 0.267 | 0.144 | 0 | 0.008 | 0.074 | 0.218 | 0.382 | 0.620 |
| B_fixed: censored/64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
Result: B band {2.2, 2.4, 2.6}; B_fixed band {1.8, 2.0, 2.2, 2.4}.
Why theta/2: J differences estimate how much speed a delta loses relative to the best delta. A band delta may lose at most half the margin, so that if the best delta beats open by about theta + theta/2 or more, every band delta is expected to clear theta. It is a plateau definition that uses only TUNE.
Why the proposal was adjusted:
- B(2.0) out: 7/64 TUNE seeds censored at 0.99 and J gap 0.349 (> theta/2). Including it would make Claim_B5 a test of a delta already known to be slow and to strand seeds; the design runs (not used for the choice) agree: 5/64 censored, 3/64 orphans, D vs open +0.42 with sd 0.96.
- B_fixed(2.6) out: J gap 0.218 (> 0.2027). Marginal; its v4 CONF64 effect 0.472 would give ~56% single-test power.
- B_fixed(1.8) in: J gap 0.144, 0/64 censored.
- Both bands contain the v4 TUNE pick (2.2 / 2.0) and the v4 CONF64 best (2.4 / 2.2), i.e. both deltas the v4 selection-robustness failure disagreed about. This is the direct test of whether that disagreement matters.
- Bands differ between variants because the variants' TUNE curves differ (B fails low, B_fixed degrades slowly). The proposed band is still fully run and reported as EXPLORATORY X-PROP (s8).

## 4. Seeds [DESIGN; disjointness VERIFIED, design/disjoint_log.txt]
Used before v5: 0..31, 100..163, 1000..1063, 2000..2255, 9001, 9100..9163, 3000..3063, 4000..4255; v5 design: 900..963.
v5 CONF: 5000..5255 (fresh). v5 reproduction only (no inference): REF 4000..4003, 4026, 4175 (v4 CONF rows); SANITY 0..3 (S-PI), 2000 (S-DET).
Derived integers 7919s+13, 1000003s+101ci+7 (ci 0..6 for s <= 23, else 0), 9000011s+17 over all used, design and CONF seeds: 3,507 integers, 0 duplicates.

## 5. Stage 0 sanity gates (all must pass in each implementation before any CONF run; SPEC s5)
S-DISJ; S-REF (36 v4 CONF rows from REF/v4_ref_rows.csv reproduced: floats within 1e-9, integers exact, tau_0.9/tau_0.99 exact, designer tau_0.5/0.8/0.95/0.995 exact; includes the censored-open seed 4175 and the orphan seed 4026); S-ORPH (seed 4026 B(2.2): reaches 0.99, censored at 0.995, R_last10 in [0.985, 0.995)); S-STAT (v4 tests 1..11 and 15 recomputed from REF/v4_conf_rows.csv with v4 rules and v4 generator base 404000 equal REF/v4_expected_tests.json to 1e-12, verdicts equal; and v5's verdict function gives SUPPORTED on v4 tests 2, 3, 7, 8); S-PI; S-DET. Any failure: STOP, report both values, ask the designer.

## 6. Decision rules (per claim; evaluated in this order)
Notation: T(delta) = {HO99, HN99, HO995, HN995, NI, V1} at delta. "delta passes" iff its four H tests are SUPPORTED, NI PASS and V1 PASS.
0. STOPPED: any Stage 0 gate failed, or the budget stop fired (SPEC s0.7). No outcome.
1. VOID: V1 = FAIL at any band delta. (The gate is not agreement-dependent beyond timing there; H verdicts are reported without meaning for the claim.)
2. ADOPTED: every band delta passes. For the ledger additionally: S5 agreement STRONG or STATISTICAL and both implementations report ADOPTED.
3. PARTIAL: not ADOPTED, not VOID, and at least one band delta passes. The report lists the passing deltas and, for each failing delta, every failed test. Meaning: the gain holds on part of the band only. A passing delta under PARTIAL is NOT an adopted result for that delta (picking it afterwards would reintroduce selection); it is descriptive.
4. NOT ADOPTED: no band delta passes. Reasons (all that apply, with deltas): GATE INACTIVE (V1 GATE-INACTIVE), VALIDITY NOT ESTABLISHED (V1 NOT EVALUABLE), NO SPEED GAIN OVER OPEN (an HO test not SUPPORTED), THROTTLING NOT EXCLUDED (HO SUPPORTED but HN not, same delta and c), ORPHAN/THRESHOLD SENSITIVE (a 0.99 test SUPPORTED and its 0.995 twin not), FALSIFIED (any H FALSIFIED), INCONCLUSIVE (any H INCONCLUSIVE or INCONCLUSIVE-CENSORED), LEVEL COST (NI FAIL).
PARTIAL and NOT ADOPTED also carry these reason labels.
6.1 Falsification of the v4 lead "the gate speeds consensus at the deltas it works at": for a band delta, HO99 or HO995 FALSIFIED with V1 PASS, no guard fired, both implementations agreeing.
6.2 Multiplicity. Each claim is an intersection-union test (Berger 1982): it is adopted only if all 4|band| + 2|band| component tests reject their own nulls (24 tests for Claim_Bf5, 18 for Claim_B5). The false-adoption probability is bounded by the largest component size, i.e. one-sided 0.025 at the margin, so no multiplicity correction is applied or needed; the price is that power is the joint probability of all passes (s7). The two claims are reported separately and never pooled; no correction across them. PARTIAL makes no family-wise claim. Exploratory tests carry no weight.

## 7. Power [VERIFIED computations, SPECULATION as forecasts]
Inputs: per-seed paired values from design runs D1/D2 (seeds 900..963) resampled to n = 256 with the full cross-test correlation, normal-approximation lower bounds (design/power_final.py, power_final_log.txt). Because design-seed effects run high (P6), speed tests were shifted to the v4 CONF64 mean gate-vs-open effect at each delta. The null comparisons have no v4 data off delta*, so three assumptions were run for the null-minus-open offset.
| scenario | P(ADOPTED) Claim_B5 | P(ADOPTED) Claim_Bf5 | weakest test |
|---|---|---|---|
| raw design seeds (optimistic) | 1.00 | 1.00 | — |
| v4-calibrated, null-open as on design seeds (pessimistic) | 0.002 | 0.045 | HN at B(2.6) / Bf(1.8) |
| v4-calibrated, null = open | 0.67 | 0.65 | HO995 at the band edge |
| v4-calibrated, null-open = v4 offset (+0.085 / +0.090) | 0.76 | 0.79 | HO995 at the band edge |
Single-test reference (v4 CONF64, n=64 -> 256, c = 0.99, gate vs open): B 2.2: 1.00, 2.4: 1.00, 2.6: 0.92; B_fixed 1.8: 0.92, 2.0: 1.00, 2.2: 1.00, 2.4: 1.00; excluded cells B(2.0) 0.001, B_fixed(2.6) 0.56.
Plain reading: the design can adopt both claims, but the band edges (B 2.6, B_fixed 1.8) sit near theta + 2-3 SE, so a PARTIAL outcome is a realistic result and would be informative ("the 1.5x gain holds on part of the band"). n = 512 would raise power at the edges; it was not chosen because the brief fixed CONF at 5000..5255.
Size: under the v5 rule P(SUPPORTED | true effect = theta) = 0.025 per test; under v4's rule it was 0.50 (P2).
NI: design-seed mean NI differences +0.004 to +0.006 (min per seed -0.0093 at B(2.2), an orphan); single-test power > 0.99 at every band delta.
V1: design-seed dg 1.76-1.84 (B), 1.04-1.54 (B_fixed) vs the 0.5 bar.

## 8. Exploratory and descriptive (preregistered, no adoption weight; SPEC s7 k >= 101)
X-PROP (proposed band): full T(delta) for B(2.0) and B_fixed(2.6), and the mechanical outcome of the proposed band {2.0, 2.2, 2.4, 2.6} for each variant under the s6 rules.
X-CTRL: every gate cell vs control at 0.99 and 0.995 (expected: control censored on nearly all seeds; a lower bound, not a speed comparison).
X-0.9 (the 0.9 trade-off; ledger 0046: control reaches 0.9 sooner): every gate cell vs control and vs open at c = 0.9. Descriptive table for every condition at c in {0.5, 0.8, 0.9, 0.95, 0.99, 0.995}: censored count, median tau* (censored = 300000), mean ln tau*; and for each gate cell and c, the fraction of seeds on which control reaches c strictly before the gate. Expected [SPECULATION]: control faster at 0.5-0.9, the order flips between 0.95 and 0.99 because control plateaus near R ~ 0.95 (v4 control R_last10 mean 0.950).
X-THROT: N(delta) vs open at 0.99 per cell (sign was unstable, P5).
X-LEVEL: R_last10 gate - control per cell (D, CI only).
X-SENS: HO99 recomputed over seeds where neither gate nor open is censored.
Descriptives: censoring per cell and threshold; orphan-signature count per cell (full-length run with 0.985 <= R_last10 < 0.995); per-variant argmin of mean ln tau*_0.99 over the 9 gate cells (descriptive only; no rule uses it); NI min per-seed difference and number of seeds below -0.01.

## 9. Compute budget [VERIFIED rates, ESTIMATED totals]
Rates: v4 A Stage 2 1.198 us/step single core; designer D1/D2 1.41-1.45 us/step on 4 processes (box shared).
- Stage 0: S-REF 6 seeds x 6 runs x 300000 = 10.8 M steps; S-PI 0.48 M; S-DET 0.06 M; S-STAT negligible: ~15-20 s CPU.
- Stage 1 CONF: 256 seeds x 20 runs x 300000 = 1,536 M steps: ~1,840-2,230 s CPU (31-37 min single core); ~8-10 min wall at 4 processes.
- Analysis: < 1 min (60-odd tests x 10000 x 256 bootstrap).
Total per implementer: ~32-38 min single-core CPU, ~9-11 min wall at NPROC 4 (v4 was 793 s CPU / 203 s wall: v5 is ~2.5-3x). Stop rule: projected single-core total > 1.5 h -> STOP and ask (SPEC s0.7). Implementer coding time is extra.

## 10. Stated beliefs before running (all [SPECULATION]; scored afterwards; none enters a rule)
Informed by design runs D1/D2 and all v4 data.
- Stage 0 passes at first full attempt in both implementations: 85%. STOPPED as final outcome: 4%.
- Per delta, "delta passes" (all six tests): B 2.2: 90%; B 2.4: 93%; B 2.6: 70%. B_fixed 1.8: 70%; 2.0: 92%; 2.2: 93%; 2.4: 90%.
- Claim_B5: ADOPTED 58%, PARTIAL 30%, NOT ADOPTED 6%, VOID 2%, STOPPED 4%.
- Claim_Bf5: ADOPTED 55%, PARTIAL 33%, NOT ADOPTED 6%, VOID 2%, STOPPED 4%.
- Both claims ADOPTED: 42%. At least one ADOPTED: 70%.
- The failing test, if a band delta fails: HO995 or HN995 at the edge delta (more likely than any 0.99 test): 65%.
- Open censored at 0.99 on >= 1 CONF seed: 80%; on > 25 seeds (G-CENS): 1%.
- B(2.2) orphan signature on >= 1 CONF seed: 85%; any B_fixed band cell with an orphan signature: 10%.
- NI PASS at every band delta for both claims: 95%. V1 PASS at every band delta: 96%.
- X-PROP: B(2.0) HO99 SUPPORTED: 3%; B_fixed(2.6) passes all six: 35%. Proposed-band mechanical outcome for B: not ADOPTED 97%.
- X-0.9: control faster than every gate cell at 0.9 (D < 0 vs control): 97%.
- Reconciler S5 STRONG: 90%.

## 11. Design risks, stated plainly
R1. Model-internal: one N, one topology family, one noise level, no faulty nodes. ADOPTED would not generalize beyond this simulator.
R2. The designer has seen v4 CONF64 curves and the design-seed outcomes; v5 is a confirmation on fresh seeds of a pattern the designer already believes, not a discovery.
R3. The band rule's theta/2 is a judgment; a different tolerance gives a different band (0.15 gives the same bands; 0.25 adds B_fixed 2.6).
R4. Requiring 0.995 (P3) is a change to the v4 endpoint. If 0.99 tests pass and 0.995 tests fail, the outcome will say ORPHAN/THRESHOLD SENSITIVE; the 0.99-only results are fully reported.
R5. Edge-delta power is moderate (s7); a PARTIAL is not evidence against the gate at the passing deltas, and not evidence for it either beyond description.
R6. V1's null matches 1000-step pass-rate blocks, not phase-conditional rates; the 0.5 rad bar is a judgment (v3 R5, v4 R4).
R7. Two implementers sharing a SPEC agree on mechanics, not on whether the SPEC is right.

## Clarifications (dated, appended by the designer in answer to implementer questions; text above is never rewritten)
(none at freeze)

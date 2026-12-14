# AMBIGUITIES (implementer A) — written BEFORE any run

Frozen docs verified: PREREG.md sha256 c69293497ba97f0cbcf4732d9ae45e176c656af982835603dce11268376631aa OK; SPEC.md a3f9df5320fc1959e644a068389cd5be92b7a4d4fea32afaccea16a53fb94678 OK (sha256sum -c FROZEN.sha256).

Choices where SPEC/PREREG are silent or inconsistent (most literal reading of ORIG chosen):

1. File names: PREREG s8 lists lowercase names (ambiguities.md, code.sha256, REPORT.md); the brief from the launcher asks for AMBIGUITIES.md, CODE.sha256, RESULTS.md. I write both sets (identical content copies).
2. Shared control on seeds 0..23: simulated once (stream ci=0). Written to results.csv twice: once with set=SANITY and once with set=SEL (identical values), so every (set, seed, condition, delta) key exists.
3. All metrics (final_R, R_last10, time_to_09, largest_component_frac, pass_rate, mean_absdiff_pass/fail) are recorded for every run including SANITY noise_gate runs (S3 needs absdiff for noise_gate). absdiff uses |circ_diff(phi_i, phi_j)| on PRE-step true phases.
4. Simulation uses full-precision phi0 (as ORIG); S0 compares phi0 rounded to 6 d.p. and edges as lists of [u,v] pairs.
5. numpy arrays (edge_idx, flip, z) are converted to Python lists with .tolist() for speed. float64 -> Python float is exact, and Python float % and numpy % implement the same fmod-with-sign-fix rule, so arithmetic is identical IEEE double. Verified only via the sanity gate (per-run diff reported).
6. R_last10 window: t >= T - T//10 (3000 values at T=30000; 15000 at T=150000). time_to_09 as ORIG (t+1, 0 if R0>=0.9, blank if never).
7. largest_component_frac computed on the final stored phases (mod 2pi), tol 0.1, ORIG function verbatim.
8. pass_rate = passes/T. control: blank. open: 1.0 (all pass) and mean_absdiff_fail blank. C and B variants: as defined.
9. V1: per-run mean_absdiff_pass and mean_absdiff_fail for B at delta*_B on CONF seeds; averaged over seeds (runs with a blank value excluded from that column's average; count reported). diff = mean_fail - mean_pass. V1 passes iff diff >= 0.05.
10. analysis.json "tests" keys: PREREG writes "H1,H2,H3,D2..D10" which double-names D2/D3. I use keys H1 (=D1), H2 (=D2), H3 (=D3), D4, D5, D6, D7, D8, D9, D10. 
11. Bootstrap call order (one rng default_rng(20261213) for everything, consumed in this order): H1, H2, D3, D4, D5, D6, D7, then S-5 curve: for variant in [control, open, B, B_fixed, C], for delta in grid (single cell for control/open): (a) CI of mean R_last10, (b) CI of paired diff to control (skipped for control), (c) CI of paired diff to open (skipped for open); then D8, D9, D10 (LONG, n=32). Only H1/H2 order is normative-relevant for agreement; the rest is my fixed choice.
12. Verdict rule for exploratory D4..D10: same as H1 (SUPPORTED iff D>=0.02 and lo>0; FALSIFIED iff hi<0.02; else INCONCLUSIVE). Labelled exploratory; for D7 "SUPPORTED" would mean open > control.
13. S-8 counts: number of CONF seeds where (variant R_last10 - control R_last10) < -0.1 for B(delta*_B) and open; for control itself, the count is defined as 0 by construction; I also report seeds with control R_last10 < 0.9 - nothing else.
14. S4: control seed 100 (CONF) is run twice in the same process and R_last10 compared for exact equality; run after the sanity gate passes.
15. Selection: delta*_V = argmax over grid of mean R_last10 on SEL seeds 0..31 (numpy mean in seed order); exact ties -> smaller delta. Computed by code; I print only delta* before CONF runs, not the SEL means (they appear in analysis.json).
16. LONG runs start after delta* is known; LONG uses stream ci=0, T=150000, draws arrays of length 150000 (so its first 30000 steps differ from the T=30000 run's schedule? No: rng.integers(0,E,size=150000) yields a different draw layout than size=30000 for flip/z since edge_idx consumes more; LONG is therefore NOT a continuation of the CONF run). Literal reading of SPEC s3 layout; noted.
17. Floats in CSV written with repr(); blanks as empty fields.
18. Process parallelism (multiprocessing, 4 workers) does not affect results (each run has its own rng).

19. Sign convention in S2 (PREREG s6): text says "(control mean minus delta=0.8 mean) lies in [-0.1691, -0.1591] (reference -0.1641)". control minus gate is POSITIVE (+0.1641); the negative reference equals gate minus control (the "margin" as the page states it). I evaluate the interval on (gate mean - control mean), i.e. magnitude 0.1641 +/- 0.005, and report both signs. Equivalent to |control - gate| within 0.005 of the reference magnitude.

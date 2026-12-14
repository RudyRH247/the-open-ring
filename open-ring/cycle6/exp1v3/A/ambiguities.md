# Ambiguities and resolutions (implementer A), written before Stage 0

Forbidden-file disclosure: I have not read cycle6/exp1v3/design/, cycle5/exp1v2/A or /B, the other implementer's folder, ledger.jsonl, cycle3/ or cycle4/. I read PREREG.md, SPEC.md, REF/v2_reference.csv (header and first rows, then in code), ORIG and exp1_raw.json, and v2 SPEC.md (sections 0-3). Before writing this file I ran four smoke simulations on sanity/REPV2 seeds only (seed 0 control and noise_gate(1.6); seed 5 noise_gate(0.05); seed 100 B(1.6) at T=30000) to check timing and the reproduction path. No TUNE or CONF seed was run.

1. Window means (R_last10, R_prev10, R_w30k, R_w150k): computed as numpy .mean() (pairwise summation) over the stored per-step R_t array. Summation order is unspecified; differences are at the 1e-16 level (S-REP shows the effect against v2's own values; tolerance 1e-9).
2. Initial sx, sy: python built-in sum() over cos/sin of phi0 in index order (SPEC s1). On Python 3.13 sum() of floats is compensated; ORIG may have been run on an older python. R does not feed back into the dynamics, so this can only shift R by ~1e-16.
3. phi0 is converted to python float before the run (ORIG keeps numpy float64 scalars). IEEE results of +,*,%,cos,sin are the same; S-ORIG checks it.
4. cos(old phase) in set_phi is reused from the value computed for the pass-move mean (same float input, same result). Inlined circ_diff is the identical expression d=(a-b)%2pi; d-2pi if d>pi.
5. mean_absdiff_pass/fail are accumulated as plain python float sums divided by counts. Open runs report mean_absdiff_pass (all steps pass) and blank fail stats; control has all pass statistics blank.
6. N_B / N_Bf: the matched gate is run inside the same job at the same seed/T/ci=0 (deterministic). In Stage 2 the B(delta*_B) and B_fixed(delta*_Bf) runs of the same job are reused as the matched gate rather than re-run a second time (identical by determinism). p[b] = passes_in_block/1000 as python float.
7. S-PI nulls "with all-ones p": implemented as N_B(math.pi) and N_Bf(math.pi), whose matched gates pass every step so p is all ones; I additionally assert p == 1.0 for every block.
8. S-DET runs (control, seed 2000, T=30000, twice) are NOT written to results.csv: that key (2000, 30000, control) belongs to S30 in Stage 3 and SPEC s6 writes each run once; S-DET values are in sanity_log.md / sanity.json.
9. results.csv set label for S-ORIG and S-PI rows: SANITY; S-REP rows: REPV2. CURVE runs at the delta* cell are not re-run: those keys are the CONF rows (SPEC s5 allows reuse; SPEC s6 "written once with the first matching set").
10. Exploratory full-curve test order (SPEC s7 26+): read as for variant in (B, B_fixed): for delta ascending over G3: for comparator in (control, open): first the T_P/CONF64 test, then the T_30/256-seed test. Only exploratory tests' bootstrap streams depend on this; primary tests 1-10 come first.
11. V1 bootstrap n = number of seeds where both g are defined; if n were 0 the test is recorded NOT EVALUABLE and the rng is still advanced by one call of rng.integers(0, 1, size=(10000, 1)) (degenerate case, not expected).
12. delta* argmax ties: exact float ties go to the smaller delta (SPEC); selection uses ">= m_best - se" with SE = std(ddof=1)/sqrt(64) of the best delta.
13. Budget projection: single-core time is estimated as wall time x 4 workers (upper bound, since other load is on the box). Stop if the projection exceeds 2 h.
14. The spec names the report REPORT.md; the task also asks for RESULTS.md. analyze.py writes REPORT.md; RESULTS.md is the same content plus runtime, deviations and ambiguities summary.
15. time_to_09 for runs whose R0 >= 0.9 is 0; never reached is blank. largest_component_frac uses ORIG:50-72 verbatim on the final stored (wrapped) phases.
16. The V1 "mean g" for noise_gate(delta*_B) is computed over seeds where its g is defined, descriptive only, no bootstrap (to keep the rng sequence of SPEC s7 tests).

## Post-run note (added after Stage 3 and analyze.py; no rule or code changed)
17. The one-SE delta* rule degenerates at the R = 1 ceiling: SE of the best delta was 1.94e-15 (B) and 1.83e-15 (B_fixed), i.e. float accumulation noise in sx/sy. delta*_B = 2.4 (margin +6.7e-16 over threshold) and delta*_Bf = math.pi (all of 1.4..2.8 within 4e-15 below threshold) were therefore decided by rounding. SPEC only fixes exact-float tie-breaks. Applied as written; flagged for the reconciler (PREREG s5: m_delta within 1e-9 of the selection boundary).

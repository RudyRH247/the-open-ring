# Ambiguities — implementer A (written before any non-sanity run)

Forbidden-file disclosure: I did not open any forbidden file (design/, B/, cycle5/, cycle6/ implementations, open-ring-publish, ledger, task notes). The brief I was given by the coordinating agent arrived with a parent-conversation summary that quotes public v3 outcomes (e.g. v3 NOT ADOPTED, v3 delta* 2.4/pi, v3 exploratory numbers); PREREG itself also discloses the designer's pilot results. Nothing beyond that.

Choices where SPEC is silent or open to more than one reading (most literal reading chosen):

1. final_R for early-stopped runs: blank. SPEC s2 lists final_R inside "Window metrics (full-length runs only)" and says window metrics are blank for early-stopped runs. For censored early-stop runs (full length) all window metrics incl. final_R are written (SPEC s11.3).
2. Early stop when R_init >= 0.99: tau_0.99 = 0 and zero steps are run (steps_run = 0; pass_rate blank). Never expected to occur.
3. S-PI runs written as SANITY rows: open, B(math.pi), B_fixed(math.pi) and N_B(delta = math.pi) on seeds 0..3, L = 30000. The S-PI null uses the literal p = 1.0 vector (30 blocks), null stream default_rng(9000011*s+17).random(size=30000), dynamics ci = 0; no gate run precedes it.
4. S-ORIG noise_gate rows carry pass statistics (n_pass, n_fail, pass_rate, mean_absdiff_pass/fail) computed per SPEC s3 "every gated and null run".
5. results.csv sort within a set: seed ascending, condition as string ascending, delta numeric ascending with blank first, then early_stop.
6. Descriptive median tau_0.9 uses censored = 300000 (same rule as stated for tau_0.99); medians are numpy.median (mean of the two middle values for even n). Descriptives also report the number censored at 0.9.
7. V1 when the verdict is GATE-INACTIVE or NOT EVALUABLE: D and CI are still computed over E (generator 404000+k) when |E| > 0, for reporting only; the verdict is the rule's.
8. G-CENS counts the comparator's censoring at 0.99 on the CONF seeds of that test.
9. Null pass probabilities p[b] = (int passes in block)/1000 as a Python float; the gate run is full length in the same job and written once (its CONF/REF row).
10. S-STOP compares early-stop runs against my own S-REF full runs (seeds 2000..2003), as SPEC s5 says; S-STOP and S-DET rows are not written.
11. open: mean_absdiff_pass is computed over all steps (all pass), mean_absdiff_fail blank, n_fail = 0, pass_rate = 1.0.
12. Exploratory curve tests are keyed "<k>_curve_<variant>_<delta>"; X9/X10 use the CONF64 rows (CONF row for a delta* cell, CURVE row otherwise).
13. Level tests (NI, X7, X8) additionally report the minimum per-seed difference (descriptive). X7/X8 have no verdict (D/CI only).
14. Budget projection: cumulative measured single-core us/step x PREREG s8 step estimates for the remaining stages (59.8 M, 460.8 M, 57 M), plus CPU already used.
15. Report file: REPORT.md only (SPEC s10 "A14 ... REPORT.md only"); the coordinating brief also mentioned RESULTS.md, but SPEC governs, so no RESULTS.md is written.
16. REPORT section 2 adds the gap between the best and second-best J per variant (descriptive).
17. Claim decision "STOPPED" cannot arise inside analyze.py: the stage scripts refuse to run if Stage 0 failed or the budget stop fired.
18. Python built-in sum for initial sx, sy (Python 3.13.5 compensated summation), per SPEC s0.10.

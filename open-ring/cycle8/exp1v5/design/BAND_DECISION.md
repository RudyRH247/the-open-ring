# Band decision (designer, written 2026-12-14 08:21 CT, BEFORE any v5 design run)

Source: cycle7/exp1v4/A/results.csv TUNE rows only (seeds 3000..3063), script band_from_tune.py, log band_from_tune_log.txt.
Rule [DESIGN]: band_V = maximal contiguous run of the v4 grid G4 containing the v4 TUNE argmin delta*_V, such that every member has 0/64 TUNE seeds censored at 0.99 and J_V(delta) - min J_V <= theta/2 = ln(1.5)/2 = 0.2027.
Result: B band = [2.2, 2.4, 2.6]; B_fixed band = [1.8, 2.0, 2.2, 2.4].
Excluded from the proposed {2.0,2.2,2.4,2.6}: B(2.0) (7/64 TUNE censored; J gap 0.349 > 0.203) and B_fixed(2.6) (J gap 0.218 > 0.203). Both are kept as preregistered exploratory cells so the proposed band is fully reported.
Design runs (seeds 900..963) are used ONLY for power, censoring rates and predictions; they do not change the band.

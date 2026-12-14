# Exp 1 v4 — designer rationale (OFF-LIMITS to implementers)

Written 2026-12-13 ~22:40 CT by the designer. Everything here is also summarised in PREREG s0, s2.3, s3, s5, s9; this file keeps the working.

## Files
- sim_design.py: private simulator from v3 SPEC s1-s3. validate_v3.py / validate_v3_log.txt: seeds 2000-2001 reproduce v3 A exactly (max diff 0).
- make_ref.py / make_ref_log.txt: builds REF/v3_reference.csv (96 rows; seeds 2000..2015; control, open, B(2.4), N_B(2.4), B(1.6), B_fixed(2.0) at L=300000) from v3 A/results.csv, checks v3 A vs B on those rows (max 4.4e-16; integer columns equal, treating open n_fail blank (A) vs 0 (B) as equal), re-simulates every row (max |designer - A| = 0, time_to_09 equal) and adds designer_tau_099. Also checks seed-set disjointness and RNG seed value collisions (0).
- pilot.py / pilot_runs.json / pilot_log.txt: design seeds 9100..9163, L=300000, full runs: control, open, B and B_fixed at [1.4..3.0], N_B(2.0), N_B(2.4), N_Bf(2.0). 1472 runs, 104 s wall on 6 processes.
- pilot_analyze.py / pilot_analysis_log.txt: per-cell censoring, medians, log-ratios, V1 gaps.
- power.py / power_log.txt (theta ln 1.25, selection stability), power_theta.py / power_theta_log.txt (theta ln 1.5, used).

## Key pilot numbers (design seeds; [VERIFIED] from the logs)
- control: 64/64 censored at 0.99; max R_t anywhere 0.9755; median tau_0.9 6,557.
- open: tau_0.99 median 36,153, max 169,890, 0 censored; mean ln tau* 10.494.
- B: J (mean ln tau*): 1.4 12.132 (47 cens), 1.6 11.885 (43), 1.8 10.962 (22), 2.0 9.987 (3), 2.2 9.844, 2.4 9.7695, 2.6 9.900, 2.8 10.053, 3.0 10.317.
- B_fixed: 1.4 10.268, 1.6 9.962, 1.8 9.852, 2.0 9.795, 2.2 9.835, 2.4 9.8125, 2.6 9.894, 2.8 10.080, 3.0 10.309 (no censoring).
- vs open D (sd): B2.4 0.725 (0.462); B2.2 0.650 (0.511); B2.0 0.507 (0.642); B2.6 0.594; B3.0 0.177; Bf2.0 0.700 (0.509); Bf2.4 0.682.
- vs null: B2.4 0.714 (0.447); B2.0 0.575 (0.711); Bf2.0 0.767 (0.462). Null vs open: -0.068, +0.011, -0.067 (throttling alone does nothing).
- Level B - open at L=300000: 2.4 0.00000; 2.2 -0.00016 (min -0.0100); 2.0 -0.00136 (min -0.0297).
- V1 dg: B2.4 1.775 (sd 0.111), B2.0 1.770, Bf2.0 1.241; 64/64 evaluable.

## Choices and why
- Endpoint tau_0.99 with cap 300000 (= v3 T_P so RNG streams are identical to v3 and REF can be exact). Log-ratio of restricted times: scale-free, tails tamed, no n = 0 case.
- theta ln(1.5) rather than ln(1.25): both are passed by the pilot by a wide margin; the stricter bar makes ADOPTED mean something practical. Risk: a true effect around 0.4-0.45 would be INCONCLUSIVE.
- H3/H6 (vs timing-matched null) added as a required attribution test: V1 shows the gate is phase-dependent; H_null shows the SPEED comes from that and not from throttling.
- pi excluded from G4; 3.0 added as the upper edge (still rejects).
- V2 (level stability) dropped: the level is at the ceiling by T_cap; NI replaces it for the "not level" half.
- Early stop for TUNE/CURVE to keep compute ~15 min single core.

## Predictions draft
As PREREG s9. Basis: pilot P(SUPPORTED) >= 0.994 per test; residual mass on fresh-seed tails, a different delta*_Bf, sanity/implementation trouble (STOPPED 3%), and V1/NI surprises.

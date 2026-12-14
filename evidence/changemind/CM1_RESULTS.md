# CM1 pilot — results (2026-11-28)

Three chains, bip4 (bipartite 4-regular, exact Ollivier action), beta=10, N=1024,
random starts, seeds 101/102/103, 3000 sweeps each (1500 equil + 1500 measurement).
Jobs: changemind/results/jobs/cm1_bip4_N1024_b10_s10{1,2,3}.json.

## Equilibration (preregistered criteria)
- split-Rhat on S/E over measurement half: **2.362** (criterion < 1.1) — FAIL
- drift over measurement half: **-3.39 sigma** in all three chains (criterion |drift| < 1) — FAIL
- tau_int: ~215 sweeps (gen-11 hold: ~87) — autocorrelation GREW as action fell
- S/E trace: 0.88 -> 0.18 (500) -> 0.14 (1000) -> 0.12 (1500) -> 0.10 (3000), still falling

## Verdict (per preregistration)
**NOT EQUILIBRATED. No dimension verdict is drawn.** The chains are still descending
in action after 3000 sweeps; longer fixed-beta runs alone may not fix this (tau_int
growing is a glassy/barrier signature). Next step per prereg: parallel tempering.

## Final-state numbers (reported, NOT a verdict)
- S/E final: 0.094-0.102 (gen-11 quench at N=1024: 0.125-0.137) — lower action reached
- d_vol_extrap: 3.35-3.51 (gen-11: ~4.5) — moved DOWN toward 2
- d_Weyl: 2.05-2.30 (gen-11: ~2.5-2.8) — moved DOWN toward 2
- kappa flat fraction: 0.81-0.83; giant fraction 0.986-1.000; mean distance 10.4-10.9
- Direction of movement is toward the mind-changing signal, but with EQ failed these
  numbers are a hint about the trajectory, not evidence of an equilibrated phase.

## Correction
Muse's earlier claim (2026-11-28) that the Ollivier-curvature action was "never sampled"
was wrong. Gen 11 sampled it (bip4/bip6/reg4/free4). CM1 was an equilibration test of
an already-sampled model, not a first test.

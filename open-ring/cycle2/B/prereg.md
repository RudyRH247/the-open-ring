# Q-02 preregistration (Producer B)
Written 2026-12-13 18:08:37 CST, BEFORE any residual / RAR / Newtonian computation was run.

## What I had looked at before writing this (disclosure)
Only sample sizes (number of galaxies passing each cut), never any residuals. Data: SPARC Rotmod_LTG.zip (175 files) and SPARC_Lelli2016c.mrt, downloaded from astroweb.cwru.edu/SPARC (sha256 of both in data_sha256.txt).
Counts seen: Q<3 (Q<=2) & Inc>=30 -> 153 galaxies (standard, matches Lelli+2017's 153). Q<=3 (all 175) -> 175.
I also scanned a grid of cuts to find which give n = 141. Two do (both are NOT natural/standard, found by tuning to n, so they are post-hoc w.r.t. the 141 target):
 - C141a: all Q, any inclination, point-level errV/Vobs < 0.10, galaxy keeps >= 5 such points
 - C141b: all Q, Inc >= 40 deg, point-level errV/Vobs < 0.10, galaxy keeps >= 1 such point
Neither is endorsed by the paper; the original selection that gave 141 is unknown to me.

## Method (fixed)
- Per point: R [kpc], Vobs, errV, Vgas, Vdisk, Vbul [km/s] from the Rotmod file.
- g_bar = (Vgas*|Vgas| + 0.5*Vdisk*|Vdisk| + 0.7*Vbul*|Vbul|)/R  (Y_disk=0.5, Y_bul=0.7; sign preserved so counter-rotating gas is handled as in SPARC convention)
- g_obs = Vobs^2/R
- Unit conversion: 1 (km/s)^2/kpc = 1e6/3.0856775814913673e19 m/s^2.
- Point validity: R>0, Vobs>0, g_bar>0 (otherwise log undefined). No other point cut unless the named cut says so.
- RAR: g_RAR = g_bar/(1-exp(-sqrt(g_bar/g_dagger))), g_dagger = 1.2e-10 m/s^2.
- Residuals: RAR: log10(g_obs) - log10(g_RAR). Newtonian baryons-only: log10(g_obs) - log10(g_bar).
- Per-galaxy error = median over its valid points of |residual| (dex), separately for RAR and Newton.
- No inclination/distance/Y refit; values exactly as in SPARC files.
- Outputs per cut: N galaxies, count where err_RAR < err_Newton, median over galaxies of err_RAR and of err_Newton.

## Cuts (all reported, none dropped)
- PRIMARY (verdict is judged on this): Q<3 and Inc>=30 deg and >=5 valid points. (Expected N~153, which is not ~141.)
- Pre-declared secondaries: (S1) Q<3,Inc>=30,>=1 valid point; (S2) Q<3, Inc>=30, errV/Vobs<0.10, >=5 pts; (S3) all 175 with >=1 valid point; (S4) C141a; (S5) C141b; (S6) Q<3,Inc>=40; (S7) Q<3, Inc>=45.
- Also reported as a non-headline robustness check: pooled all-point median instead of median-of-galaxy-medians.

## Verdict rule (as given by the requester)
REPRODUCED iff count within +-3 of 137 (134..140) AND sample is about 141 AND both overall medians within 10% of 0.080755 and 0.484675 (0.0727..0.0888 and 0.4362..0.5331).
Headline verdict = PRIMARY cut. I will separately state the verdict on each other cut, but a pass on a cut that I found by tuning N to 141 is labeled "post-hoc cut-dependent lead", not verified reproduction.

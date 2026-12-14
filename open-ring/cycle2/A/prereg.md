# Q-02 preregistration (Producer A) — written BEFORE any residual was computed

Timestamp: 2026-12-13 18:07 CST (box, America/Chicago)

What I looked at before writing this: ONLY galaxy counts per cut (main table Q and Inc columns; no velocities, no residuals).
Count facts (verified, from SPARC_Lelli2016c.mrt, 175 galaxies, 175 Rotmod files):
- Q<3 (Q<=2) & Inc>=30: 153 galaxies  (this equals the McGaugh+2016 sample size of 153)
- Q<=3 & Inc>=30: 163; Q<=2 & Inc>=40: 138; Q<=3 & Inc>=40: 147; Q<=3 & Inc>=45: 136
- No simple (Q, Inc) cut I tabulated gives exactly 141. I did not find a justified galaxy-level cut that yields 141 before computing.

## PRIMARY (the one the verdict is based on)
Cut: quality flag Q<3 (i.e., Q in {1,2}) AND inclination >= 30 deg. Expected n = 153 galaxies (before point-level filtering; galaxies with no valid points are dropped and reported).
Justification: the suggested standard cut and the McGaugh, Lelli & Schombert 2016 sample. I have no independent justification for any 141-galaxy cut, so I do not pick the primary cut by hunting for 141.

## Method (all cuts)
- Data: Rotmod_LTG.zip files (R kpc, Vobs, errV, Vgas, Vdisk, Vbul km/s; Vdisk and Vbul are for Upsilon=1 at 3.6um), main table SPARC_Lelli2016c.mrt.
- Upsilon_disk = 0.5, Upsilon_bulge = 0.7, gas as tabulated (the files already include the 1.33 He factor).
- g_bar = (Vgas*|Vgas| + 0.5*Vdisk*|Vdisk| + 0.7*Vbul*|Vbul|) / R  (signed sum so negative gas velocities are handled).
- g_obs = Vobs^2 / R.  Unit conversion: 1 (km/s)^2/kpc = 1e6 / 3.0856776e19 m/s^2.
- Point filter (primary): keep points with R>0, Vobs>0, g_bar>0. NO error-based cut, no minimum number of points per galaxy (>=1 valid point required).
- RAR prediction: g_RAR = g_bar / (1 - exp(-sqrt(g_bar/g_dagger))), g_dagger = 1.2e-10 m/s^2.
- Newtonian baryons-only prediction: g_N = g_bar.
- Per-galaxy error: median over that galaxy's points of |log10(g_obs / g_pred)| in dex, for RAR and for Newtonian.
- Count = number of galaxies with RAR error < Newtonian error (strict).
- Overall medians = median over galaxies of the per-galaxy errors (RAR and Newtonian separately).

## Verdict rule (as given)
REPRODUCED iff |count - 137| <= 3 AND the RAR median is within 10% of 0.080755 AND the Newtonian median is within 10% of 0.484675. (The "about 141" sample size is not itself a pass criterion; I report n.) Otherwise NOT REPRODUCED.
Verdict is evaluated on the PRIMARY cut only.

## SECONDARY (exploratory, reported in full, do NOT drive the verdict)
Grid, fixed now: Q in {<=2, <=3} x Inc_min in {30, 35, 40, 45, 50} x point filter in {none, errV/Vobs<0.10 (McGaugh 2016 style)} x min points per galaxy in {1, 5}. Every row will be reported, whether or not it gives n=141. Any cut that happens to give n=141 is flagged post-hoc/exploratory.
Also pre-declared sensitivity: the distance/inclination are taken as tabulated (no re-scaling); Q/inc taken from the main table.

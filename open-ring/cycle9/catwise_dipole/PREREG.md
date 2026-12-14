# Cycle 9 — CatWISE quasar dipole re-analysis — PREREGISTRATION

Status: DRAFT FOR FREEZE, written 2026-12-14 ~16:00 CST (America/Chicago) by the preregistration designer. Not frozen until the coordinator pushes it unchanged (CONSTITUTION-v2 Art. 8; house rule: a preregistered experiment is frozen and pushed before any confirmation run). No confirmation analysis has been run. No dipole has been computed on the catalog by the designer.
Normative algorithms: SPEC.md (same folder). Where they differ, SPEC governs algorithms; this file governs hypotheses, tolerances and verdicts.
Labels: [VERIFIED] read or computed from a named file or page this session; [DESIGN] chosen here and fixed; [LEAD] observed but not independently checked; [SPECULATION] belief only.
Owner go-ahead: Rudy, 2026-12-14 ("Do it all", relayed by the coordinating agent). Scope: outside research problem, shortlist cand. 3 (cycle9/scouting/SHORTLIST.md).
Third-party data: Zenodo 8303800 v3, CC BY 4.0, held at /workspace/open-ring-data/catwise/zenodo_8303800/. Never committed to git. Nothing from it (FITS, tarballs, unpacked code, paper copies) goes in the repo; only our own code, logs and numbers do.

## 0. Designer disclosures

1. [VERIFIED] Read in full: CONSTITUTION-v2.md, LEDGER-FORMAT.md, cycle8/exp1v5/PREREG.md (house style), SHORTLIST.md cand. 3. Unpacked the three Zenodo tarballs to /workspace/catwise_scratch/ (outside the repo) and read: Generatecode/export/README, mk_hpx.py, hpx_vs_direction.py; Resultscode/CatWISEdipole/README.md, dipolefunctions_CatWISE.py, helperfunctions.py, runsimulations_CatWISE.py, and all code cells and text outputs of CatWISE_Dipole_Results.ipynb (secrest+21_extra listed, not read: it builds the catalog from scratch, outside scope).
2. [VERIFIED] Read the methods and results of: Secrest et al. 2021 (arXiv 2009.14826v2, "S21"); Bashir, Chingangbam & Appleby, "The CatWISE2020 Quasar Dipole: A Reassessment of the Cosmic Dipole Anomaly", ApJ 1003:162 (2026), doi 10.3847/1538-4357/ae6588 = arXiv 2511.00822 ("B26"; INSPIRE record 3076191; I read the arXiv v2 HTML; the published abstract on INSPIRE gives the same 3.63/3.44/3.27σ); Oayda & Lewis, arXiv 2602.05070v1 ("OL26").
3. [VERIFIED] Data checks done by the designer (design/CHECKSUMS.md, design/smoke_log.txt): MD5 of all 5 files against the Zenodo API (5/5 match); a source count, column list, and the flux-cut count; timing probes on synthetic data. The designer did NOT fit a dipole, did not fit the ecliptic trend, did not build the HEALPix mask, and did not run any mock against the catalog. So no outcome of any H-test below is known to the designer.
4. [VERIFIED] The designer knows the published numbers of all three papers (they are the targets). Analysts will know them too; that is unavoidable for a reproduction. Blinding here is between analysts A and B (neither sees the other's code or numbers until both submit), and of the calibration key (coordinator only).

## 1. The dispute, exactly as published

S21 (arXiv 2009.14826v2) [VERIFIED from text and from the notebook outputs]:
- Sample: 1,355,352 CatWISE2020 quasars, W1−W2 ≥ 0.8 (extinction-corrected), 9 < W1 < 16.4 (Vega), |b| > 30°, point-source/ellipse masks, w1cov ≥ 80.
- Estimator: least-squares monopole+dipole fit of the nside-64 density map (healpy fit_dipole), mask = nside-1024 mask downgraded to 64 with every non-1 pixel set to 0 (Galactic cut 30°, "onesided" masks, circles with pa ≤ 2 and r < 15° plus 3 ellipses).
- Ecliptic correction: linear fit of density vs |ecliptic latitude| (slope −0.0513 deg⁻² per deg, intercept 68.8913 deg⁻²), applied ADDITIVELY to the map in deg⁻² units.
- Result: D = 0.01554 toward (l, b) = (238.2°, 28.8°) (notebook: lon −121.78°, lat 28.80°), 27.8° (notebook 27.78°) from the CMB dipole (264.021°, 48.253°).
- Kinematic expectation: D = [2 + x(1+α)] v/c with x ≈ 1.7 ("measured to be ~1.7", notebook cell 47; method of measuring x not given in the code) and mean α = 1.26; v = 369.82 km/s; gives ≈ 0.0072 [VERIFIED computation: 0.0072066].
- Null and p-value: 10⁷ mock skies (isotropic sources, aberrated, masked, fluxes and α resampled from the catalog, Doppler-boosted, flux-cut, thinned to 1,355,352). p = fraction of mocks with D_sim > D_obs AND angular distance to the CMB direction smaller than observed: 5/10⁷ = 5×10⁻⁷, "4.9σ one-sided".
- No clustering or ℓ ≥ 2 power in the mocks; clustering dipole estimated as 0.00024 (b = 1) and called negligible.

B26 (arXiv 2511.00822v2) [VERIFIED from text]:
- Same catalog, same mask (f_sky ≈ 0.474), same S21 ecliptic correction, same healpy M+D least squares, w_p = 1. Reproduces D_obs = 15.54×10⁻³.
- Key change: the null distribution. Pixel-space mocks: kinematic map m_i = δ_i^(2+x(1+α)) N₀ with x = 1.7, α = 1.26 (ℓ ≤ 1 kept), plus FLASK lognormal ℓ ≥ 2 clustering + shot noise (35 shells, z 0–3.5, CLASS C_ℓ, b(z) = 1.54 + 0.53z + 0.50z², n(z) ∝ z^0.86 exp[−(z/1.48)^2.36]), plus a clustering dipole D_clus = 0.81×10⁻³ (C₁ = 0.91×10⁻⁶, Tiwari et al.) drawn with cosmic variance.
- p = fraction of mocks with D_sim ≥ D_obs (amplitude only; no direction criterion).
- Table 1: S0 (S21 assumptions) 9/10⁷ → 4.82σ; S1 (+ℓ≥2, no clustering dipole) 13/10⁵ → 3.63σ; S2 (+random clustering dipole) 27/10⁵ → 3.44σ; S3 (aligned with CMB, cosmic-variance amplitude) 58/10⁵ → 3.27σ. S4 2σ-high random 53/10⁵ → 3.27σ; S5 2σ-high aligned constant 175/10⁵ → 2.93σ.
- Table 2 (data, sequential LS multipole fits): M+D 0.01554 (238.22, 28.80); M+D+Q 0.01545 (237.86, 29.18); M+D+Q+O 0.01971 (237.22, 24.04); +ℓ=4 0.01970 (236.57, 24.38).
- Table 3 (null estimator changed): S1 M+D+Q 3.53σ, M+D+Q+O 2.41σ; S2 3.41/2.40σ; S3 3.19/2.28σ.

OL26 (arXiv 2602.05070v1) [VERIFIED from text]:
- Different method entirely: forward simulator ("CatSIM") of W1/W2 magnitudes with coverage-dependent photometric errors (Eddington bias makes the ecliptic trend), S21 mask plus 5° around the north ecliptic pole, neural likelihood/posterior estimators, Bayesian evidence by nested sampling. No ecliptic "correction".
- Claims: v_obs/v_CMB = 2.00 (+0.25 −0.26) (≈ 740 km/s), direction ≈ 3σ from the CMB direction (the fiducial (l, b) is in their Fig. 5 only; the text gives (221 ± 11, 40.8 +7.1 −6.4) for the NEP-unmasked run); photometric errors must be inflated (η_extra = 3.99 ± 0.35); CMB-consistent dipole disfavoured, ln B = −9.9 ± 1.2.
- This paper does NOT give a 3.27–3.63σ figure; that range is B26 only. [VERIFIED; the task brief grouped them.]

## 2. Problems found while reading (equal prominence)

P1 [VERIFIED computation] B26's σ conversions do not exactly match one-sided normal tails of their own p-values: 9×10⁻⁷ → 4.775 (they print 4.82); 1.30×10⁻⁴ → 3.652 (3.63); 2.70×10⁻⁴ → 3.460 (3.44); 5.80×10⁻⁴ → 3.249 (3.27). Differences 0.02–0.05σ. S21's 5×10⁻⁷ → 4.892, consistent with "4.9σ". All our tests use z = Φ⁻¹(1 − p), one-sided, and compare against a band wide enough to contain both conventions (§4).
P2 [VERIFIED] S21 and B26 use different p-value definitions (joint amplitude+direction vs amplitude only). Part of the 4.9 → 4.82 difference is definitional. We compute both for every null (V0 and V0a).
P3 [VERIFIED code reading] The published code needs patches to run on current libraries: hp.remove_dipole(..., verbose=...) — the verbose keyword is gone in healpy 1.20 [LEAD: from healpy API, not executed]; lmfit is imported at module top level but used only by the quadratic estimator. Analysts must re-implement, not run, the authors' code (SPEC §0).
P4 [VERIFIED code reading] Mask quirks that a faithful reproduction must copy, not fix: (a) evaluateEllipse is called with the axis ratio ba in the eccentricity slot e; (b) ellipse position angles are given in equatorial coordinates but used unchanged after converting centres to Galactic; (c) the notebook's makeMask uses circles with r < 15°, helperfunctions.py uses r < 30°; these select the same 288 circles because no mask radius lies in [15°, 30°) (only 'GC', r = 30°, excluded by both) [VERIFIED count]. Impact expected small (3 small ellipses) [SPECULATION].
P5 [VERIFIED code reading] The ecliptic fit in the notebook uses polyfit weights w = sqrt(num) (it writes 1/(1/sqrt(num))), not the inverse-σ weights unmasked/sqrt(num) of the plotted error bars, and fits bin-averaged density from the nside-1024 mask in 20 bins of 4.5° per hemisphere. The correction is additive (adds |slope|·|β| deg⁻² to every pixel), which also raises the monopole. Reproduction copies this exactly; additive vs multiplicative is an exploratory sensitivity (V5).
P6 [VERIFIED code reading] In the mocks the Galactic cut and only LMC/SMC are applied to source vectors; all other masks are applied at map level through the nside-64 mask; the mocks carry no ecliptic trend and get no ecliptic correction, while the data do. Our S0 copies this.
P7 [VERIFIED] The FITS file is the W1 < 16.5 "extended" sample (1,604,392 rows); the analysis sample is flux > 8.52707×10⁻²⁸ (W1 ≤ 16.4), 1,355,352 rows — exactly S21's N. The notebook resamples flux and α for mocks from the EXTENDED sample (alpha_w1_extended, flux_w1_extended). We copy that.
P8 [LEAD] S21 never states how x ≈ 1.7 was measured. B26 also uses x = 1.7, α = 1.26 as fixed inputs. The kinematic expectation therefore rests on an unstated estimator; we fix the published values for all verdicts (K1) and report a measured x only as exploratory (K2).
P9 [VERIFIED] OL26's SBI pipeline (simulator + neural estimators + nested sampling) cannot be re-run from public material in a CPU-light cycle. We do not claim to reproduce it. We run a preregistered likelihood proxy (V6) and label its result a lead.

## 3. Questions

Q-PRIMARY: Under S21's own pipeline choices, re-implemented independently, do we reproduce S21's dipole amplitude, direction and significance within the tolerances in §4?
Q-SECONDARY: Applying B26's methodological changes (the null with ℓ ≥ 2 clustering and a clustering dipole; amplitude-only p-value; higher-multipole estimators) to the same catalog, what significance results, and does it reproduce B26's numbers? And (proxy only) does a likelihood fit that models the ecliptic trend instead of subtracting it give OL26's amplitude ≈ 2× CMB and a ≥ 2σ misalignment?

## 4. Hypotheses and tolerances [DESIGN]

Notation: D, (l, b) = dipole amplitude and direction from the data; z = Φ⁻¹(1 − p) one-sided; "band" = target ± tolerance; CI = 95% interval defined in SPEC §6. For deterministic data quantities (D, l, b) there is no sampling CI; the A–B difference stands in for implementation uncertainty and must pass reconciliation (§6).

Equivalence rule (reproduction tests, "R-rule"): REPRODUCED iff the value (or its whole CI) lies inside the band, for BOTH analysts; NOT_REPRODUCED iff the value (or its whole CI) lies outside the "fail band" (given per test), for both analysts; otherwise INCONCLUSIVE. This is the equivalence analogue of the house rule "SUPPORTED requires the CI lower bound above θ".
Margin rule (substantive tests, "M-rule", house rule from exp1v5): SUPPORTED iff CI lower bound > θ; FALSIFIED iff CI upper bound < θ; else INCONCLUSIVE.

### 4.1 Primary — S21 pipeline (variant V0)
- H-P1 amplitude: target 0.01554. Band ±2% (±0.00031). Fail band: outside ±5% (±0.00078). Why: 2% ≈ 0.2 of the null scatter of D (σ_D ≈ 0.0015–0.002 [SPECULATION from the S21/B26 PDF plots]), tight enough that only a genuinely identical pipeline passes; the published value is rounded to 1×10⁻⁵.
- H-P2 direction: target (238.22°, 28.80°) (notebook values). Band: great-circle offset ≤ 1.0°. Fail: > 3.0°.
- H-P3 significance (S21 joint criterion): target z = 4.9 (p = 5×10⁻⁷). Band [4.60, 5.20]. Fail band: CI entirely outside [4.40, 5.40]. Why: S21's own MC count 5/10⁷ has a Garwood 95% interval giving z ∈ [4.72, 5.11] [VERIFIED computation]; ±0.30 covers that plus the P1 conversion spread.
- H-P4 ecliptic fit (diagnostic, enters the V0 verdict only through H-P1): slope −0.0513 ± 0.0010 deg⁻²/deg, intercept 68.891 ± 0.05 deg⁻².
- H-P5 sample: N = 1,355,352 exactly after the flux cut [already VERIFIED by the designer; analysts re-check].

### 4.2 Secondary — B26
- H-B0 S0 null, amplitude-only p (V0a): target 4.82, band [4.52, 5.12], fail outside [4.32, 5.32].
- H-B1 S1 null (V1): target 3.63, band [3.33, 3.93], fail outside [3.13, 4.13].
- H-B2 S2 (V2): target 3.44, band [3.14, 3.74], fail outside [2.94, 3.94].
- H-B3 S3 (V3): target 3.27, band [2.97, 3.57], fail outside [2.77, 3.77].
- H-B4 data multipole fits (V4-data): M+D+Q target 0.01545 (237.86, 29.18); M+D+Q+O target 0.01971 (237.22, 24.04). Bands ±2% and ≤ 1.0°, fail ±5% and > 3.0°.
- H-B5 null with M+D+Q+O estimator on S1 maps (V4-null): target 2.41, band [2.11, 2.71], fail outside [1.91, 2.91]. Also M+D+Q on S1: target 3.53, same ±0.30 rule.
Why ±0.30 for B26 targets: their 10⁵-mock counts have Garwood intervals of ±0.11 to ±0.15 in z (13/10⁵ → [3.51, 3.81]) [VERIFIED computation], our 10⁵ mocks add the same again, and our clustering model differs from FLASK (SPEC §4.3: Gaussian not lognormal, CAMB not CLASS); ±0.30 allows these, and a larger miss is a real disagreement.

### 4.3 Substantive excess tests (all variants; M-rule, θ = 3σ)
- H-EXC(v): "the observed D exceeds the kinematic-null distribution at ≥ 3σ under variant v". SUPPORTED iff z CI lower bound > 3.0. FALSIFIED iff CI upper bound < 3.0. Else INCONCLUSIVE. Evaluated for V0, V0a, V1, V2, V3, V4-null (each estimator). θ = 3σ is the conventional evidence threshold and the level at which B26 frames "remains significant".

### 4.4 Proxy — OL26 (V6; never counted as a reproduction)
- H-O1: amplitude ratio R = D_V6 / D_kin(K1) with D_kin(K1) = 0.0072066. PROXY-CONSISTENT iff R ∈ [1.49, 2.51] (≈ their ±2σ) AND H-O2 passes; PROXY-INCONSISTENT iff R ∉ [1.24, 2.76] (≈ ±3σ) or misalignment < 1σ; else INCONCLUSIVE.
- H-O2: misalignment of the V6 direction from the CMB direction ≥ 2.0σ under the V6 null covariance (SPEC §5.6).

## 5. Variants (fixed now) [DESIGN]

V0 S21 replica (primary). Data: M+D LS on the additively ecliptic-corrected nside-64 map, S21 mask. Null: S0 (kinematic + shot noise), joint criterion.
V0a Same data and null, amplitude-only p (B26 S0 definition).
V1 B26 S1: null = kinematic + Gaussian ℓ = 2..191 clustering field (CAMB C_ℓ from B26's n(z), b(z)) + Poisson; amplitude-only p.
V2 B26 S2: V1 + clustering dipole, C₁ = 0.91×10⁻⁶, a_1m Gaussian (cosmic variance), random direction.
V3 B26 S3: V1 + clustering dipole along the CMB direction, amplitude D_clus·sqrt(χ²₃/3), D_clus = 0.81×10⁻³ (= 3·sqrt(C₁/4π) [VERIFIED computation 0.000807]).
V4 Estimator models M+D+Q and M+D+Q+O (LS with real spherical-harmonic templates on unmasked pixels), on data and on the V1–V3 null maps.
Exploratory only (no verdict weight; results labelled lead): X-S4, X-S5 (B26 S4/S5); V5 ecliptic sensitivity (V5a no correction, V5b multiplicative weight 68.8913/(68.8913 + slope·|β|), V5c simultaneous LS of monopole + dipole + |β| template); K2 measured kinematic inputs (x from the W1 16.30–16.50 counts slope, α mean of 16.3 < W1 ≤ 16.4 sources) and z of V0/V0a/V1 recomputed with D_kin(K2); V6c (coverage template, below).
V6 OL26 proxy: Poisson maximum likelihood on nside-64 counts with λ_p = N̄ (1 + d·n̂_p)(1 + η·(|β_p| − 45°)/45°), S21 mask plus a 5° disc at the north ecliptic pole; d and η free; null covariance from 2,000 S0-type mocks generated with the fitted η. V6c: same with template log10(median w1cov in pixel) replacing |β|.

## 6. Blind-duplicate protocol [DESIGN]

Analyst A: healpy-based. Masks with hp.query_disc on nside 1024 (copying the authors' quirks), map with hp.ang2pix, fits with hp.fit_dipole for M+D and an explicit design matrix for V4; S0 mocks at SOURCE level exactly as runsimulations (4,000 mocks) AND at pixel level (10⁵); clustering via hp.synalm/alm2map.
Analyst B: direct implementation. Masks from own spherical geometry on nside-1024 pixel centres (healpy allowed only for pix2vec/vec2pix/ud_grade); LS via numpy.linalg.lstsq on own design matrix; also a Poisson MLE (scipy) for every data fit as a cross-check; S0 at pixel level (2×10⁵ multinomial mocks); clustering via own Gaussian alm draws (healpy alm2map allowed).
Isolation: separate folders A/ and B/, separate seeds (A 7100000+, B 7200000+), neither reads the other's folder, chat or numbers until both have submitted REPORT.json. Both read only PREREG.md, SPEC.md and the Zenodo data. Neither reads design/.
Reconciliation (by the coordinator, who did not write either analysis):
- Data quantities: |D_A − D_B| ≤ 1×10⁻⁵ and offset ≤ 0.1° → STRONG; ≤ 1×10⁻⁴ and ≤ 0.5° → ACCEPTABLE (both values reported); else DISAGREE.
- z values: |z_A − z_B| ≤ 0.10 → STRONG; ≤ 0.20, or both CIs overlap → STATISTICAL; else DISAGREE.
- Verdicts: must match per test. A verdict counts only when both analysts give it.
- Any DISAGREE: recorded, both values published, then a third independent check (analyst C or the coordinator writing fresh code for the disputed quantity only). Nothing is erased (Art. 2).
- The coordinator checks that both reproduce the data sha256 before any run.

## 7. Calibration (coordinator injects; key in task notes only until both analysts finish) [DESIGN]

Mocks: 18 synthetic catalogs built with the same mask, N = 1,355,352 each, source level (positions + W1 flux + α resampled from the real extended sample), seeds 7300000+ (coordinator only). Columns identical to the real file's l, b, elat, k, alpha_W1, nu_W1_iso, w1 (others filled with the real file's medians).
- C1–C12: injected dipole D_inj ∈ {0 (isotropic), 0.0072, 0.0155, 0.0233} × 3 directions (random uniform, drawn by the coordinator), each with an injected multiplicative ecliptic trend of slope −0.0513/68.89 per degree of |β|.
- C13–C15: D_inj = 0.0155, no ecliptic trend.
- C16–C18 (diagnostic only): D_inj = 0.0072 along the CMB plus a Gaussian ℓ = 3 component with C₃ = 0.1·C₁,kin (B26 App. C test).
Analysts process every mock with their full V0 data pipeline (ecliptic fit and correction included) and report D, l, b and the Mahalanobis distance to the null mean.
Recovery criteria (per mock, C1–C15): χ² = (d_rec − d_inj)ᵀ Σ₀⁻¹ (d_rec − d_inj) ≤ 14.16 (3σ, 3 dof), Σ₀ = analyst's own S0 null covariance. Null mocks (D_inj = 0): additionally |d_rec| below the 0.9987 quantile of the S0 null scaled to zero mean. Batch PASS iff ≥ 14/15 mocks pass AND the mean signed amplitude error over C1–C12 (non-null) is within ±2σ_D/√9. C16–C18: report the amplitude shift; B26 predicts a positive shift for odd ℓ; no pass/fail.
Consequence: an analyst whose batch FAILS has every verdict for that analysis downgraded to INCONCLUSIVE until a re-check; both values reported (Art. 6). Planted-error rule Q-08 applies to any written packet: no plant may be contradicted elsewhere in the same packet.

## 8. Verdicts per paper [DESIGN]

S21 (claim: D = 0.01554 toward (238.2, 28.8), rejecting the kinematic null at p = 5×10⁻⁷, 4.9σ):
- REPRODUCED iff H-P1, H-P2 and H-P3 are each REPRODUCED by both analysts, calibration PASS for both, reconciliation not DISAGREE.
- NOT_REPRODUCED iff any of H-P1–P3 is NOT_REPRODUCED by both analysts with calibration PASS.
- INCONCLUSIVE otherwise (including any DISAGREE pending the third check, or calibration FAIL).
- Reported alongside, never merged: H-EXC(V0) and H-EXC(V0a).
B26 (claims: S0 reproduces S21 at 4.82σ; adding ℓ ≥ 2 clustering and a clustering dipole lowers it to 3.63/3.44/3.27σ; the M+D+Q+O estimator lowers it further, to 2.41σ for S1):
- REPRODUCED iff H-B1, H-B2, H-B3 are each REPRODUCED (both analysts, calibration PASS). Sub-claims H-B0, H-B4, H-B5 each get their own R/NR/I line.
- NOT_REPRODUCED iff any of H-B1–B3 is NOT_REPRODUCED by both.
- INCONCLUSIVE otherwise.
- The direction of the effect is reported separately: does z fall from V0a to V1 to V2 to V3? (descriptive).
OL26 (claims: D ≈ 2× CMB expectation, ≈ 3σ misaligned, when the ecliptic bias is modelled):
- Verdict: NOT TESTED AS A REPRODUCTION (method not replicated, P9). Proxy line: PROXY-CONSISTENT / PROXY-INCONSISTENT / INCONCLUSIVE per H-O1, H-O2. Always labelled lead.

## 9. Outside-claim rules [DESIGN; standing house rules]
- Results on S21 and B26 count as OUTSIDE confirmations or refutations, reported in a separate count from internal Open Ring claims, never summed with them.
- Ledger: each verdict is added via python3 ledger.py add as label "lead" until both analysts' attestations are in and reconciled; only then a superseding record may carry "verified" (trust L2). The OL26 proxy stays "lead" permanently. Exploratory variants are "lead".
- No contact with any author (Secrest, von Hausegger, Rameez, Mohayaee, Sarkar, Colin, Bashir, Chingangbam, Appleby, Oayda, Lewis) and no comment, issue or post on any outside repo or forum. Anything public (GitHub push of results, posts, the site) needs Rudy's approval and happens only after reconciliation.
- Negative results (NOT_REPRODUCED, FALSIFIED, calibration failures, A–B disagreements) are reported at the same prominence as positives, with both values.

## 10. Compute budget [VERIFIED rates from design/smoke_log.txt; totals ESTIMATED]
Rates: multinomial nside-64 mock 12.2 ms; Gaussian field + Poisson mock 50 ms; LS fit 0.07 ms; 3.3M-vector binning 0.8 s (source-level mock estimated 2–3 s with aberration, flux resampling and masking [SPECULATION]).
Per analyst:
- Data fits (V0, V4, V5, V6) incl. nside-1024 masks: < 10 min.
- S0 pixel mocks: A 10⁵ × ~13 ms ≈ 22 min CPU; B 2×10⁵ ≈ 45 min CPU.
- S0 source-level (A only): 4,000 × 2–3 s ≈ 2.2–3.3 h CPU.
- V1, V2, V3: 3 × 10⁵ × ~55 ms ≈ 4.6 h CPU (V4 null fits ride on the same maps).
- Gaussian-tail importance sampling + 1,000 bootstrap resamples: ~10–20 min.
- V6: 2,000 mocks + MLE ≈ 30 min.
- Calibration: 18 mock catalogs × full V0 pipeline ≈ 15 min.
Total ≈ 6–9 CPU-h (A), 6–7 CPU-h (B); ≈ 1.5–2.5 h wall each at 4 processes. Box: 8 cores, 15 GB RAM shared; run A and B at ≤ 4 processes each. Stop rule: if a projected total exceeds 12 CPU-h for one analyst, STOP and ask the coordinator; do not cut mock counts silently.
Coordinator: calibration catalog generation ≈ 18 × 3 s, negligible; reconciliation < 1 h.

## 11. Stated beliefs before running (all [SPECULATION]; scored afterwards; none enters a rule)
- H-P1 REPRODUCED: 88%. H-P2 REPRODUCED: 90%. H-P3 REPRODUCED: 70% (most likely miss: the Gaussian-tail model vs the authors' direct count). S21 overall REPRODUCED: 65%.
- H-B0 REPRODUCED: 75%. H-B1: 50%; H-B2: 50%; H-B3: 45% (our Gaussian CAMB field vs FLASK lognormal is the main risk). B26 overall REPRODUCED: 35%; NOT_REPRODUCED: 20%; INCONCLUSIVE: 45%.
- H-B4 (data multipole fits) REPRODUCED: 80%.
- z falls monotonically V0a > V1 > V2 > V3 in both analyses: 85%.
- H-EXC SUPPORTED for V0, V0a, V1, V2, V3: 95%, 95%, 75%, 70%, 60%; for V4-null M+D+Q+O: 15%.
- OL26 proxy: PROXY-CONSISTENT 35%, INCONCLUSIVE 45%, INCONSISTENT 20%.
- Calibration PASS for both analysts: 85%. Any A–B DISAGREE needing a third check: 30%.

## 12. Design risks, stated plainly
R1. A reproduction tests mechanics, not truth: reproducing S21's number says the pipeline was implemented as written, not that the dipole is cosmological (Art. 10).
R2. Our B26 nulls are an approximation of theirs (Gaussian, CAMB, our n(z)/b(z) normalization). A miss on H-B1–B3 can mean our model differs, not that B26 erred; the report must say which.
R3. Gaussian-tail p-values at p ~ 10⁻⁷ extrapolate far beyond any mock count; G-GAUSS (SPEC §6.3) checks the model where counts exist, not in the far tail.
R4. Everything uses the authors' processed catalog; selection, extinction correction and α lookup are inherited, not re-derived (secrest+21_extra not used).
R5. The designer chose tolerances knowing the targets but not our outcomes; the 2%/1°/±0.3σ choices are judgments.
R6. OL26 is only approached by proxy; the proxy cannot confirm or refute their SBI result.

## Clarifications (dated, appended by the designer in answer to analyst questions; text above is never rewritten)
(none at freeze)

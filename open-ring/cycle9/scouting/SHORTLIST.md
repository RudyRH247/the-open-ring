# SHORTLIST — Open Ring outside-research program, scouting pass (cycle 9)

Scout run: 2026-12-14, ~3:40–5:00 PM CT. No experiments run, nothing pushed, nobody contacted, GitHub untouched.
Scratch (third-party data, NOT for publication): `cycle9/scouting/scratch/` (teorth problems.yaml copy; do not commit).

Label convention (CONSTITUTION-v2 Art. 1, applied to status statements):
- **[V]** verified = I opened the cited source this session and it says this.
- **[L]** lead = comes from a secondary source/aggregator/search snippet, or from my inference; not checked at the primary.
Scores are 1–5 (5 best). Priority = 2×value + feasibility + checkability (max 20).

---------------------------------------------------------------------------------------------------

## 0. Headline findings (positives and negatives with equal weight)

1. **The easy computational Erdős targets are crowded or already beaten.** [V] cyborgmathematics.com reports every tree up to 32 vertices checked for Erdős #993 (tree independent-set unimodality; the Ring's n≤29 idea is moot). [V] teorth/erdosproblems#342 reports no n>24 for #647 up to 1.0011e12 (a "logs-only" 1e14 claim also exists, [L]). [V] [L, search snippet, arXiv 2609.04686 not opened] Erdős-Gyárfás (#64) now has a SAT-based exhaustive bound on small graphs. Do not spend a cycle extending these ranges.
2. **Where the Ring can still add something is independent checking of claims nobody has digested.** [V] teorth/erdosproblems data lists 63 problems in state "open (Lean)", i.e. a Lean proof is linked but "not yet digested by a human reader" (includes #3, the $5000 Erdős–Turán problem). [V] Anthropic's formal-math repo says its own README: Lean "checks the proofs, but no machine checks that Statement.lean says what the paper says".
3. **One candidate source was withdrawn by its own author.** [V] Boufourou arXiv:2608.24556 (wide-binary estimator forensics) was corrected on 2026-09-08 in its GitHub repo: the 81,088-pair "Gaia" file was numerically identical to Chae's Newtonian mock number 5 (CORRECTION.md), and the real-sky claims were withdrawn. arXiv v1 (25 Aug 2026) still carries the old abstract [V, the abs page loads and shows it]. Candidate 4 is reframed accordingly.
4. **Source discrepancy to flag.** [V] erdosproblems.com/510 (edited 27 Nov 2026) says Chowla's cosine problem is answered "no" with a formal proof; [V] the teorth/erdosproblems problems.yaml I downloaded today still lists #510 as "open" (last_update 2025-08-31). One of the two is lagging.
5. **Our own pending item.** [V on the box] /workspace/physics_open/conjecture/results/summary.json exists (D = −0.0005 ± 0.0058, H1 PASS, H2 PASS, H3 "inconclusive at our precision", H4 "Fisch theta not excluded") but REPORT.md in that folder still says "CHECKPOINT … no estimates computed". It was never reconciled or blind-duplicated, so it is an unreported **lead**, not a result. See candidate 9.
   - **Correction (2026-12-14):** the `D = −0.0005 ± 0.0058 unreconciled lead` was a stale 11-28 interim check (about 5% of the data, 100 bootstrap replicas). The reconciled all-data value is D = −0.00085 ± 0.00539, H3 inconclusive (label: lead); see physics_open/conjecture/RECONCILE.md. The original wording of item 5 above is superseded and kept visible.
6. **Access problems.** zenodo.org returned HTTP 403 to curl from the box and a webFetch timed out, so I could not verify Zenodo-hosted data records (Secrest et al. code 8303800; Chae wide-binary records 10652994 and 10986733; Boufourou 22073431). publisher pages (OUP MNRAS stag342, AMS Math. Comp. doi 10.1090/mcom/4243) also returned 403. These are not verified, and I make no claim they are blocked or missing.

---------------------------------------------------------------------------------------------------

## 1. What the Ring has already done (do not repeat; how each candidate builds on it)

| Item | What exists [V = read on the box] | Build-on |
|---|---|---|
| SPARC RAR (Q-02) | [V] ledger L-20261213-0023 (NEGATIVE: page figures not reproduced under preregistered cut), 0024 (RAR beats baryons in ~90–95% under every cut), 0036 (correction: 137/141 and 0.080755 vs 0.484675 reproduce exactly under the bundle's locked rule). | Same two-implementer + correction-record pattern for any empirical-data candidate (cand. 3). |
| Erdős #7 covering maxima (Q-03) | [V] ledger 0002–0005, 0021, 0022, 0038: exact maxima for E1–E4, S5, S6; CP-SAT + CRT reduction. | Tooling (CP-SAT, exact Fraction arithmetic) reusable for cand. 6 and 8. #7 is still "verifiable"/open on teorth data [V]. |
| Lean RH proof status (Q-06) | [V] ledger 0027: machine-checked per Sutherland/Lean FRO but NOT refereed (as of 2026-12-13); 0018 earlier lead. Status only; nobody read the Lean statement. | Cand. 1 and 2 extend this from "status" to "statement fidelity + rebuild". |
| cycle8/outside | [V] RECONCILE.md: 12 outside bounty-claim issues (#13–#24), A/B both CONFIRMED 12/12; all finite computations on pinned data; says nothing about novelty. | Those were trivially checkable. This program aims at claims with real research stakes. Bounty matters remain Muse/Rudy's; this scout touched none of it. |
| physics_open/conjecture | [V] spin-glass d_f vs θ test (KW 2018 vs AHHM 2006). Raw data 468 files; summary.json present; REPORT still CHECKPOINT. | Cand. 9. |
| physics_open/critical | [V] 5-state clock upper BKT point; analysis.json present, REPORT still "CHECKPOINT (interim, L ≤ 64)". Not examined further here. | Same finalization gap as cand. 9; mention to Rudy. |
| planet9 | [V] v5 REPORT_v5_phase1: pooled-60 ϖ clustering fails locked rule (p 0.034); pole offset inconclusive; A11 collapse is a code bug (no COM shift). Inconclusive overall. | Not repeated. Style template for negative-result reporting. |

---------------------------------------------------------------------------------------------------

## 2. Ranking summary

| Rank | # | Candidate | Value | Feas. | Check. | Priority |
|---|---|---|---|---|---|---|
| 1 | 1 | Invariant subspace counterexample on ℓ² (Anthropic, 2 Dec 2026): Lean rebuild + statement-fidelity audit | 5 | 4 | 4 | 18 |
| 2 | 2 | Erdős "open (Lean)" statement-fidelity audit (63 undigested Lean claims; pilot on ≤10) | 5 | 4 | 3 | 17 |
| 3 | 5 | Chowla cosine counterexample (#510): Lean rebuild + fidelity | 4 | 3 | 4 | 15 |
| 4 | 6 | Lonely runner 8–10 runners: independent re-implementation (partial scope) | 4 | 2 | 5 | 15 |
| 5 | 4 | Wide-binary gravity test: provenance audit + frozen-cut re-analysis | 5 | 2 | 2 | 14 |
| 6 | 3 | CatWISE quasar dipole: independent reproduction and robustness test | 4 | 3 | 3 | 14 |
| 7 | 9 | Finish and blind-duplicate the Ring's own SLE d_f spin-glass test | 3 | 4 | 4 | 14 |
| 8 | 7 | OEIS new-term second implementations (123 terms, 7 sequences) | 2 | 5 | 5 | 14 |
| 9 | 10 | AlphaEvolve construction re-verification (exact arithmetic) | 2 | 5 | 5 | 14 |
| 10 | 8 | Erdős #647 bound reproduction to 1e12 | 2 | 4 | 5 | 13 |

(Sorted by priority, ties broken by value. Candidate numbers in section 3 follow topic order, not rank.)

**Recommended top 3.** By formula the third place is cand. 5 (Chowla). I recommend cand. 3 (CatWISE) instead, a deliberate deviation from the score for diversity, so that one Lean-toolchain failure cannot sink the whole program; cand. 5 is the first alternate and should be promoted if cand. 3's data-access check fails.
1. **Cand. 1, ISP counterexample audit**: highest value, short Mathlib-only statement, pinned toolchain, comparator already scripted; the project's own README asks for exactly this check.
2. **Cand. 2, Erdős "open (Lean)" fidelity audit, pilot on ≤10 problems**: needs reading, not compute; fits blind duplicates and planted-error calibration (plant mismatched statements); can start immediately and does not depend on a Lean build.
3. **Cand. 3, CatWISE dipole reproduction** (priority 14, not 15): the one empirical-data candidate (like SPARC), active dispute with numbers on both sides (4.9σ vs 3.27–3.63σ), CPU-light. Caveat: data access path untested (see cand. 3 risks). If its access check fails, promote cand. 5 (Chowla), which shares cand. 1's toolchain.

---------------------------------------------------------------------------------------------------

## 3. Candidates

### Cand. 1 — Invariant subspace counterexample on ℓ² (Anthropic / Claude, 2 Dec 2026)
- **Primary:** https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces (HTTP 200 [V]); paper.pdf and paper.tex in the same folder [V by API listing]. Secondary tracker: https://cairn-commons.com/guides/invariant-subspace-problem-counterexample-december-2026 (200 [V]).
- **Claim:** there is a bounded operator T on ℓ²(ℕ,ℂ) whose only closed invariant subspaces are {0} and ℓ², so the invariant subspace problem on separable infinite-dimensional complex Hilbert space has a negative answer. Lean theorems `onL2`, `not_ISP`, `hilbert_space_form` in Solution.lean, statements in Statement.lean (Mathlib only).
- **Status:** [V, repo README] found by an internal Claude model; "Anthropic researchers read and confirmed the paper's argument"; README: "no machine checks that Statement.lean says what the paper says"; DEVIATIONS.md lists where the Lean route differs from the paper. [L, Cairn guide 13 Dec 2026] no independent expert has confirmed in writing; Tao "surprisingly elementary", still working through it; contradicts two 2023 positive-answer preprints (Enflo arXiv 2305.15442, Neville 2307.08176). The ISP statement text in Statement.lean was read by me [V]; I did not run the build, so build success is **not verified**.
- **Why it matters:** ~90-year-old problem; a fidelity-checked, independently rebuilt result is useful to anyone deciding how much to trust the claim.
- **Data/code:** repo 7,587 entries overall [V]; the isp folder is ~200 KB of Lean + 411 KB paper.pdf [V]. Toolchain Lean v4.34.1, Mathlib v4.34.1, pinned in lake-manifest.json [V]. Needs elan, Mathlib cache download (~5–8 GB, [L] typical size) and comparator tools (lean4export, nanoda, landrun) via ../.github/scripts/comparator-check.sh [V, named in README].
- **Compute:** ~1–3 h wall on 8 cores, 10–15 GB disk [speculation; cache-hit builds are fast, a from-scratch Mathlib build would not fit "a few hours"].
- **Draft falsifier (preregister before running):** CONFIRM if (a) lake build succeeds on the pinned toolchain with no sorry outside Challenge.lean, (b) PrintAxioms lists only propext, Classical.choice, Quot.sound, (c) comparator prints "Your solution is okay!", AND (d) two blind readers, each given only Statement.lean + Mathlib docs, independently translate OnL2 and ISP into English and both match the standard statement (bounded operator, closed subspaces, ⊥/⊤, separable infinite-dimensional complex Hilbert space) with zero listed divergence. REFUTE the Lean artefact if any of (a)–(c) fails or either reader finds a definitional mismatch (e.g. a vacuous hypothesis). Scope of any positive: "Lean statement and proof check"; says nothing about whether the mathematics is novel or refereed.
- **Risks:** (i) Lean/Mathlib cache download or comparator tooling may fail on the box [lead]; (ii) fidelity reading is judgment, so agreement between two readers is weaker evidence than a numeric match; (iii) a positive result only repeats Anthropic's own CI, the new content is the statement audit; (iv) no one on the Ring can judge the mathematics of the 5-page paper beyond the DEVIATIONS review.
- **Scores:** value 5, feasibility 4, checkability 4.

### Cand. 2 — Erdős "open (Lean)" statement-fidelity audit
- **Primary:** https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml (200 [V], I downloaded it, 1,221 problems); problem pages at https://www.erdosproblems.com/<n>; formal statements at https://github.com/google-deepmind/formal-conjectures (200 [V]). Context: https://vibemathlab.com/news/erdos-problems-openai-2026-10 (200 [V]) quoting Bloom that he had not checked whether OpenAI's Lean files compile or state the right problems.
- **Claim/problem:** for each of the 63 problems with status "open (Lean)" [V, computed from yaml today], a Lean proof is linked (hosts: openai/math ×9, williamjblair/lean-proofs ×9, linrock/math-proofs ×5, plby/lean-proofs ×4, Palomar registry entries, others [V]). The question per problem: does the formal-conjectures Lean statement say what the erdosproblems.com text says, and is it non-vacuous?
- **Status:** [V] the yaml notes say "Not yet digested by a human reader, so the informal status remains open" for several (e.g. #3, #138, #184, #289). Examples [V from yaml]: #3 ($5000, arithmetic progressions, openai/math Lean), #138 ($500), #181, #172, #173, #289 (LEAP prover, arXiv 2606.03303 per the formal-conjectures PR [V]). I did not read any of the 63 Lean files.
- **Why it matters:** Bloom's own caveat, and the Cairn guide [L], both say a Lean proof settles only the formal statement; faithful-statement checks are the bottleneck.
- **Data/code:** problems.yaml 510 KB [V]; each problem page a few KB; openai/math is 53,774 files / 308 MB of Lean [V via API, tree truncated], so clone only needed subfolders. Compile checking per problem is optional and needs the Lean toolchain of cand. 1.
- **Compute:** fidelity reading is hours of agent time, ~0 CPU; optional compile checks 0.5–2 h each [speculation].
- **Draft falsifier (per problem, preregistered with a fixed rubric):** statement FAITHFUL if two blind readers, given the page text and the Lean statement only, both mark it equivalent (same quantifiers, same ranges, same direction of inequality, no vacuous hypotheses). UNFAITHFUL if either finds a concrete counterexample structure that satisfies the Lean statement but not the page (or vice versa). Calibrate with planted-mismatch statements (Art. 6) before trusting catch rates. Pilot of ≤10 problems, chosen before reading, e.g. the 10 with shortest Lean statements.
- **Risks:** semantic ambiguity (11 problems have ambiguous statements per the DB stats [V]); readers can be wrong in the same direction; a "faithful" verdict says nothing about the proof's correctness unless we also compile it; risk of being read as accusing named authors; any public comment goes through Rudy (this scout drafted none).
- **Scores:** value 5, feasibility 4, checkability 3.

### Cand. 3 — CatWISE2020 quasar dipole: reproduction and robustness
- **Primary sources:** Secrest et al. 2021, https://arxiv.org/abs/2009.14826 (200 [V]; 1.36 M quasars from WISE); Secrest et al. 2022, https://arxiv.org/abs/2206.05624 (200 [V]); reassessment https://doi.org/10.3847/1538-4357/ae6588 (200 [V]); Oayda & Lewis https://arxiv.org/abs/2602.05070 (200 [V]).
- **Claim/problem:** the number-count dipole in CatWISE2020 quasars exceeds the kinematic (CMB-implied) expectation. [V from the ApJ reassessment abstract] D_obs = 15.54e-3 reproduced; significance revised from 4.9σ (Secrest) to 3.63σ (no clustering dipole), 3.44σ (random clustering dipole), 3.27σ (aligned). [V from Oayda & Lewis abstract] SBI analysis finds a dipole about twice the CMB expectation, misaligned ≈3σ, and errors in W1/W2 appear underestimated.
- **Status:** [V] actively disputed in the literature, not settled; no independent consensus. I found no claim of an independent public-data reproduction of D_obs by a third party outside these groups [L, absence from a few searches].
- **Why it matters:** a test of the cosmological principle; ties directly to the Hubble/ΛCDM tension debate.
- **Data/code:** CatWISE2020 catalogue at IRSA (HTTP 200 on the IRSA data dir and TAP capabilities [V]). Secrest's correction script is cited as zenodo.org/records/8303800 (**403 from box, not verified**). The cut (W1−W2 ≥ 0.8, W1 < 16.4, other masks) is documented in the papers [L until I read the methods]. Sample ~1.4 M rows ≈ 0.3–0.6 GB [speculation]; full catalogue is far larger and should not be downloaded.
- **Compute:** counts on HEALPix, weighted least-squares/Poisson fit: minutes. Mock lognormal skies for the null: 1–3 h on 8 cores [speculation].
- **Draft falsifier:** under the preregistered Secrest cuts, CONFIRM reproduction if the M+D fit gives D within ±5% of 15.54e-3 and direction within 10° of the published one. The substantive claim, "dipole exceeds the kinematic expectation at ≥3σ", is REFUTED if, with a fixed ecliptic-latitude systematics cut and an Eddington-bias correction specified in advance, D falls below kinematic+2σ_mock. Report both numbers whatever happens (Art. 4).
- **Risks:** data access/cuts may not reproduce exactly (the SPARC experience: 0023 then 0036); mock-sky machinery (FLASK) is nontrivial; a "partial reproduction" result is likely; heavy analyst degrees of freedom; Zenodo 403 may block the correction script, then we would rewrite it from the paper.
- **Scores:** value 4, feasibility 3, checkability 3.

### Cand. 4 — Wide-binary gravity test (Chae & Yoon 2026 vs Banik et al. / Pittordis et al.), plus provenance audit of a withdrawn preprint
- **Primary:** Chae & Yoon https://arxiv.org/abs/2607.14450 (200 [V]; claims MOND-type boost γ ≈ 1.3–1.6); Boufourou https://arxiv.org/abs/2608.24556 (200 [V]); repo https://github.com/HBoufourou/paperI-wide-binaries (200 [V], 67.7 MB, MIT); CORRECTION.md https://github.com/HBoufourou/paperI-wide-binaries/blob/main/CORRECTION.md (200 [V]); Banik et al. quality framework https://academic.oup.com/mnras/article/547/2/stag342/8497444 (403 from box, listed only via search [L]).
- **Claim/problem:** [V from Chae & Yoon abstract and the Boufourou intro] Gaia DR3 wide binaries are read as a MOND-like anomaly by Chae/Hernandez and as Newtonian by Banik/Pittordis, from the same El-Badry catalogue; disagreement is methodological (data quality control, multiple-star modelling). **Withdrawn:** Boufourou's v1 claim γ = 1.05 [1.04,1.07] and "γ = 1.4 rejected at 16σ" rested on the Newtonian mock, not real data [V, CORRECTION.md: all 36 non-ID columns agree to rel 1e-9 with Newton_dr3_MSMS_d200pc_5.csv in Chae's Zenodo 10652994; I did not recompute that match].
- **Sub-tasks:** (4a) provenance audit: recompute the claimed column-identity between the two public files (needs the Zenodo files, **403 from box**), cheap and exactly checkable; (4b) frozen-cut independent median-ṽ analysis on the real 81,880-pair file (Chae Zenodo 10986733 per CORRECTION.md [V text], file not fetched).
- **Why it matters:** if the anomaly is real, it bears on dark matter vs modified gravity; if it is an estimator artefact, that is equally publishable. 4a is also a clean, quickly closable negative-result record.
- **Data/code:** real catalogue 81,880 pairs (size [L] ~50 MB CSV given the repo's 27 MB and 21 MB legacy files [V sizes]); Gaia DR3 + El-Badry catalogue if rebuilt from scratch is larger (GBs) [speculation]. Everything third-party is local-use only.
- **Compute:** 4a minutes; 4b hours of CPU with mock calibration [speculation].
- **Draft falsifier (4b):** preregister cuts and the estimator before opening the data; CONFIRM the anomaly if the median-ṽ boost in the >5 kAU, g_N < 0.3 a0 bin exceeds 1.2 with 2σ lower bound > 1.1 under both (a) triple-fraction calibrated on the Newtonian regime and (b) tail-truncated estimator; REFUTE the anomaly (in this sample, under these cuts) if both estimators give a 2σ upper bound on γ below 1.2. Anything in between is reported as inconclusive, with both estimators' numbers side by side. For 4a: CONFIRM if all 36 columns agree to rel 1e-9; REFUTE any column mismatch.
- **Risks:** analyst degrees of freedom are exactly what is in dispute; field experts disagree on contamination modelling; the Ring is likely to land on "inconclusive"; Zenodo access unverified; the corrected Boufourou paper now makes no sky verdict, so there is no single clean claim to confirm. Politically/personally sensitive (a named author's retraction) so do not publicize without Rudy.
- **Scores:** value 5, feasibility 2, checkability 2.

### Cand. 5 — Chowla's cosine conjecture counterexample (Erdős #510)
- **Primary:** https://github.com/shengtongz/chowla-cosine-counterexample (200 [V]); Palomar entry https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000032&version=1 (200 [V]); https://www.erdosproblems.com/510 (200 [V]); formal statement https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/510.lean (200 [V]); Epoch page https://epoch.ai/frontiermath/open-problems/chowla-cosine (200 [V]).
- **Claim:** for every ε > 0 there are arbitrarily large finite sets A of positive integers with f_A(t) = Σ cos(2πat) > −ε√|A| for all t (README [V]: manuscript by "Astra 6.2" prompted by S. Zhang; Lean formalization by Claude Opus 5.5 agents). Main Lean theorem is the negation of Erdos510.erdos_510, "copied verbatim … at commit 7db2ea3" [V, README].
- **Status:** [V] erdosproblems.com/510 (edited 27 Nov 2026) states the answer is no and links the formal proof; Epoch marks it "solved by AI" but says its verifier cannot feasibly check it [V]. [V] the teorth yaml I downloaded still says open (see headline 4). [L, Cairn guide] mathematics and statement fidelity still need review. Nobody has publicly reported a human reading of the 253 KB manuscript [L, absence].
- **Why it matters:** Chowla 1965 conjecture; polynomial lower bounds by Bedert and Jin et al. are cited on the problem page [V]; a counterexample is a big deal if right.
- **Data/code:** repo 48 files, ~800 KB incl. 253 KB manuscript PDF [V]; Mathlib toolchain pinned in lean-toolchain/lakefile.toml [V]. Existence argument, so **no explicit set**, hence no numeric spot check is possible [V, README and Epoch limit: max(A) ≤ 1e6 verifier ceiling].
- **Compute:** build 1–3 h, ~10 GB [speculation].
- **Draft falsifier:** same four-part test as cand. 1, plus (e) textual diff of Challenge.lean's main theorem against 510.lean@7db2ea3 negated (confirm "verbatim" claim). REFUTE if any build/axiom/comparator/diff check fails or if the two readers find that cosine_counterexample's ℕ+ coercion or quantifier order differs from the stated theorem. Noted fidelity subtlety from the README itself: the Lean negation (∀ᶠ N) is stronger than negating the all-A statement, which both readers should confirm is intended.
- **Risks:** negative-numerics impossibility (no way to detect a mathematical error beyond Lean); same toolchain risk as cand. 1; novelty claim is not ours to judge; the proof uses Spencer discrepancy and Poisson summation formalized from scratch (long proofs; could be slow to build).
- **Scores:** value 4, feasibility 3, checkability 4.

### Cand. 6 — Lonely runner conjecture for 8, 9 and 10 runners: independent re-implementation
- **Primary:** Rosenfeld https://arxiv.org/abs/2509.14111 (200 [V]); code https://gite.lirmm.fr/mrosenfeld/the-lonely-runner-conjecture (200 [V]; main.cpp, run.sh); nine/ten runners https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i2p46 (200 [V], published 2026-06-05) and code https://github.com/t-tanupat/nine-and-ten-lonely-runners (200 [V]); Math. Comp. version doi 10.1090/mcom/4243 (403 from box, title seen in search results [L]).
- **Claim:** the lonely runner conjecture holds for 8 runners (k = 7), and by a sieve refinement for 9 and 10 runners, each by computer verification of an interval-emptiness condition I(k, k+1, p) for a list of primes p, combined with bounds on minimal counterexamples [V, abstracts].
- **Status:** [V] published (ELJC 2026; Math. Comp. per search listing [L]); [V] the nine/ten repo README thanks "Jaan Allikvere for pointing out a bug in an earlier version of lrc_for_ten_runners.cpp", i.e. earlier code had a bug that was found. [V] Rosenfeld's README: the worst case (k=7, p=163) takes "up to a couple of days" (paper: ~32 h single core). I found no independent from-scratch reimplementation [L, absence].
- **Why it matters:** the conjecture is a headline open problem; computer-assisted proofs are only as good as their code.
- **Data/code:** C++ only; no data; <1 MB.
- **Compute:** full verification is **not** within a few hours: k=7, p=163 alone is ~32 core-hours [V paper], single-threaded per (k,p). Feasible scope: all k ≤ 6 (4–7 runners; known results, serves as validation) plus k=7 for small p (≈ p ≤ 100) [speculation on the cutoff], i.e. hours on 8 cores.
- **Draft falsifier:** CONFIRM the partial check if two blind implementers' own interval-emptiness code agrees with the authors' on every (k,p) in scope AND reproduces the authors' ledger/receipt file for those pairs (results_nine.txt exists in the t-tanupat repo [V listing]); REFUTE (the code, not the conjecture) if any pair in scope yields a nonempty interval. Any result must be stated as "pairs checked: X of Y", never as verification of the 8-runner theorem.
- **Risks:** the lemma is subtle (sieve + lemma 6/7 conditions), so reimplementation needs careful reading of the paper; the heaviest cases out of reach; a positive on small p is weak evidence; value depends on getting far enough into k=7.
- **Scores:** value 4, feasibility 2, checkability 5.

### Cand. 7 — OEIS new terms: second implementations of 123 accepted terms
- **Primary:** https://github.com/Leo-Y-Zhang/OEISHeadroom (200 [V]); OEIS page https://oeis.org/A319381 (200 [V]).
- **Claim:** [V from repo README] seven sequences extended by 123 new terms in total (A319381 +28, A323586 +27, A325556 +17, A325555 +16, A347414 +13, A337114 +12, A353403 +10), "all 123 new terms have since been accepted into the OEIS". [V] OEIS A319381 shows a(23)–a(50) credited to Leo Y. Zhang, Aug 30 2026, status approved, so at least that sequence's acceptance is confirmed. The repo's gate only checks that each program reproduces *published* terms; no claim of a second independent implementation for the *new* terms [L, from README wording].
- **Why it matters:** modest. OEIS entries get used as ground truth in later papers and benchmarks (e.g. OEIS Open, arXiv 2608.11941 [L]).
- **Data/code:** counting sequences, tiny; the repo's programs are public but the Ring should not look at them (blind implementation from OEIS definitions only).
- **Compute:** minutes to a couple of hours each [speculation].
- **Draft falsifier:** per sequence, two blind implementers compute terms from the OEIS definition alone; CONFIRM if both match all new terms exactly; REFUTE if any term differs (then three-way resolution per Art. 2).
- **Risks:** definitions in OEIS can be ambiguous (e.g. "membership-chain" in A319381); low research value; any correction submission to OEIS is an external post and needs Rudy's explicit approval (not requested here). Bulk pool is much bigger: the repo says 26,751 sequences carry the "more" keyword and 1,765 are plausibly attackable [V quote], so this can scale.
- **Scores:** value 2, feasibility 5, checkability 5.

### Cand. 8 — Erdős #647 computational bound (1.0011e12): reproduction
- **Primary:** https://www.erdosproblems.com/647 (200 [V]); https://github.com/teorth/erdosproblems/issues/342 (200 [V]); code https://github.com/Sanexxxx777/erdos-computational-bounds (200 [V]).
- **Claim:** no n > 24 with max_{m<n}(m + τ(m)) ≤ n + 2 for n ≤ 1.0011×10^12, via a numpy segmented τ-sieve, ~18 core-hours on an Apple M3 shared with the companion #385 run [V, issue text]. [L] A separate "no example up to 10^14" result exists on gocheckyourself.org with the program not published.
- **Status:** [V] problem is open ("verifiable" in teorth yaml; Erdős offered £25). [V] teorth closed the issue as a routing matter, "not a judgement"; the database does not record verified ranges. So the bound is an unrefereed community claim; I found no independent reproduction [L].
- **Why it matters:** small. A reproduction mostly adds a second pair of eyes to a bound that is unlikely to be wrong (heuristically no solutions exist) [speculation].
- **Compute:** a C/C++ segmented sieve could do ~1e12 in roughly 6–10 core-hours, i.e. 1–2 h on 8 cores [speculation, based on the author's 18 core-hours for two problems in numpy]. Anchor: R(24) = 26 reproduced as the author did.
- **Draft falsifier:** REFUTE the bound if any n in (24, 1.0011e12] satisfies the condition; CONFIRM if none, with block checksums of the record sequence matching between two blind implementers.
- **Risks:** extremely likely a boring confirmation; the crowded #993 lesson applies (many people compute here); don't confuse with the prize question.
- **Scores:** value 2, feasibility 4, checkability 5.

### Cand. 9 — SLE relation in the 2D Gaussian Ising spin glass: finalize and blind-duplicate the Ring's own test (builds on physics_open/conjecture)
- **Primary:** Khoshbakht & Weigel, PRB 97, 064410 (2018), https://arxiv.org/abs/1710.01670 (200 [V]); Amoruso–Hartmann–Hastings–Moore PRL 97, 267202 (2006) [citation from LITERATURE.md, not re-opened].
- **Claim:** KW report d_f = 1.27319(9), θ = −0.2793(3), D = d_f − 1 − 3/[4(3+θ)] = −0.00247(9), a ≈27σ violation of the SLE relation [V from /workspace/physics_open/conjecture/REPORT.md, quoting KW]. 
- **Status:** the Ring's own run [V on box, but unreconciled]: summary.json D = −0.0005 ± 0.0058 (total), θ = −0.278 ± 0.024, d_f = 1.2750 ± 0.0071; H1 PASS, H2 PASS, H3 "inconclusive at our precision", H4 "Fisch theta not excluded". Our precision is ~60× looser than KW's, so we **cannot** confirm or refute the 27σ claim at L ≤ 128; counts: 2000 samples per small L, 800 at L = 128, 50 at L = 192. REPORT.md still says CHECKPOINT. These numbers are a lead.
  - **Correction (2026-12-14):** the `D = −0.0005 ± 0.0058 unreconciled lead` was a stale 11-28 interim check (about 5% of the data, 100 bootstrap replicas). The reconciled all-data value is D = −0.00085 ± 0.00539, H3 inconclusive (label: lead); see physics_open/conjecture/RECONCILE.md. The status text above is superseded on this point and kept visible.
- **Why it matters:** an independent reproduction of a decade-old 27σ claim was not found in the literature by the earlier Ring search [L, LITERATURE.md]; but a low-precision test adds little unless extended.
- **Data/code:** /workspace/physics_open/conjecture (1.1 GB incl. raw, venv); PyMatching 2.4.0; HANDOFF says L = 192/256 would need about 1 more CPU-day [V].
- **Compute:** re-analysis minutes; extension 1–2 days on 2 cores or ~6–12 h on 8 [speculation from the HANDOFF figure].
- **Draft falsifier:** from the existing PREREGISTRATION.md (not re-read in this pass): refute SLE relation if D ≠ 0 at ≥5σ with L_max = 256; confirm if |D| < 3σ_stat with σ_stat ≤ 0.001. Preregister the stopping rule before extension.
- **Risks:** high chance of "inconclusive" again (value limited); the earlier REPORT's "CHECKPOINT" status is stale, so someone must first reconcile what was actually preregistered vs done; box resets lost workers before.
- **Scores:** value 3, feasibility 4, checkability 4.

### Cand. 10 — AlphaEvolve mathematical constructions: independent exact-arithmetic re-verification
- **Primary:** https://github.com/google-deepmind/alphaevolve_results (200 [V]; Colab notebook mathematical_results.ipynb); paper https://arxiv.org/abs/2506.13131 [cited in repo README V; not fetched]. Issue https://github.com/google-deepmind/alphaevolve_results/issues/2 (200 [V]).
- **Claim:** constructions beating prior records (e.g. kissing number in dimension 11, and others in the notebook), verified by the notebook's own checks [V, README].
- **Status:** [V] issue #2 (May 2025): a user flagged a possibly wrong verification condition for the dim-11 kissing configuration; DeepMind replied the check was redundant and updated the notebook and paper appendix; the user's equivalence argument shows the core check suffices. So the verifier had one bug-report cycle. [L, Math Release Atlas] "constructions checked by notebook"; the atlas did not run the notebooks.
- **Why it matters:** low, but cheap and a good calibration set: constructions are exact objects.
- **Data/code:** notebook only, small. Each construction is an explicit finite object.
- **Compute:** minutes.
- **Draft falsifier:** two blind implementers write verifiers from the problem definition alone (no copy of the notebook's checks), using exact integer/rational arithmetic; CONFIRM if both accept each construction with the claimed value; REFUTE if any check fails.
- **Risks:** novelty near zero (the notebook is already a verifier and community follow-ups exist); only worthwhile as a cheap warm-up/calibration, or to extend with later-posted improvements [lead, not searched].
- **Scores:** value 2, feasibility 5, checkability 5.

---------------------------------------------------------------------------------------------------

## 4. Considered and set aside (so nobody re-scouts them)

| Item | Why not | Evidence |
|---|---|---|
| Erdős #993 extension (trees, unimodal independent-set sequence) | Already checked to n = 32, claimed proofs exist | [V] cyborgmathematics.com/results/erdos-993-tree-check; [L] Zenodo 19100781 reports 8,691,747,673 trees n ≤ 29 |
| Erdős #647 to 1e14 | Already claimed (logs only) | [L] gocheckyourself.org; [V] issue #342 for 1e12 |
| Erdős #1160, #699, #375, #398 etc. (finite-check problems) | Previously searched by the community or too hard to extend usefully (e.g. #375 verified to n ≤ 1.9e10 by Laishram–Shorey; #398 no solutions < 1e9 per page) | [V] erdosproblems.com pages |
| Jacobian conjecture (dim 3), Köthe counterexample | Settled: explicit counterexamples, multiple independent checks | [L] Cairn "Open problems solved by AI" list |
| Matrix multiplication exponent ω = 9/4 (OpenAI, Nov 2026) | 111-page proof; not tractable on this box; upper half has several independent reproofs | [L] Cairn guide |
| abc, Schanuel, extended RH, VP≠VNP, ETH-refutation Lean claims | Huge; Sutherland and others already running machine checks; Ring already did RH status (Q-06). A *statement-fidelity* look at the shortest of these could slot into cand. 2's method | [L] Cairn guides; [V] anthropics/formal-math README lists zeta23, 3sum-apsp, eth, vp-vnp, lattices, isp |
| DESI/DES-Dovekie dark-energy reanalysis | Public data (SNe, DESI BAO) and cheap CPU, but many groups already did it (EPJC 2026 papers, MNRAS stag632); no unreproduced numeric claim identified | [L] search snippets |
| Social-science replication packages (SCORE failures; Xu & Yang's 254-paper audit; Borjas–Breznau vs Auspurg–Brüderl) | Violates the "no human-subjects/private data" filter for most underlying data; reputational-harm risk when naming authors; also politically charged | [L] search snippets |
| GRIM/statcheck-style audits of recent preprints | Same naming/harm concern; not a falsifier-friendly claim | n/a |
| OEIS bulk conjectures (lefttosolve 6,974 open, Lean-stated; OEIS Open benchmark 492 conjectures) | Large pool with finite checks, but unvetted per-item; better as a later scale-up of cand. 7 | [L] lefttosolve.com, arXiv 2608.11941 |

---------------------------------------------------------------------------------------------------

## 5. What I could not verify

- Whether any of the Lean builds (cands 1, 2, 5) succeed on this box: not tried (no Lean installed; scout rules). Mathlib cache size and build times are estimates.
- Zenodo-hosted records (8303800, 10652994, 10986733, 22073431, 19100781): fetch returned 403 (curl) or timed out (webFetch). Not verified, content known only through other pages' text.
- MNRAS stag342 (Banik et al. quality framework) and the Math. Comp. page: 403 from the box; only seen in search listings.
- Zenodo audit report "Independent audit of OpenAI's math release (547 manuscripts reviewed)" (doi 10.5281/zenodo.23422994): found by search, fetch timed out. If it covers the Erdős manuscripts, cand. 2's pool may overlap and should be checked first (lead).
- Cairn Commons, vibemathlab, cyborgmathematics, gocheckyourself, lefttosolve are secondary aggregators; their statements are labelled [L] unless a primary page also shows it.
- Whether the Secrest dipole sample can be rebuilt from IRSA with the stated cuts and match 1.36 M objects (cand. 3).
- I did not run, and so did not verify, any claim that code in these repos works as described.
- Compute and disk estimates are estimates (labelled speculation).

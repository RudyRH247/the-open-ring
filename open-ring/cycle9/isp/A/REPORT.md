# cycle9/isp — Auditor A REPORT (blind duplicate A)

Auditor: A (Open Ring executor subagent). Start 2026-12-14 16:10 CST; work finished 16:27 CST; cleanup after. Wall ≈ 0.3 h of a 4 h cap.
Labels: [V] verified by a command run this session (log named); [L] lead (observed, not independently checked); [S] speculation.
Protocol: PREREG.md sha256 4bf6b47b…c146 and SPEC.md sha256 7892da67…ce5f — both matched the required values before any work [V].
Blindness: I did not read /workspace/isp-audit/B/, /workspace/isp-calib/, cycle9/isp/design/, any KEY file or other auditor output [V by my own command history]. Partial blind as disclosed in PREREG §0.3: PREREG/SPEC quote Statement.lean, and I had read them before writing Ref.lean.

## Proposed verdict (this auditor only)
- **Q1: PASS** [V] — build exit 0, only Challenge.lean sorry warnings, manifest honoured, all six axiom sets = {propext, Classical.choice, Quot.sound}, every scan hit BENIGN, comparator PASS ("Your solution is okay!", nanoda and Lean kernels both accept), #audit_consts NONLIB set only Statement.* from module Statement, the three #check lines compile.
- **Q2: PASS** [V for the machine parts; the checklist reading is my judgment] — Ref.lean written and hashed before reading Statement.lean; bridge_R1 and bridge_R2 compile on first attempt with the standard three axioms (no Ref2 needed); C1–C16 all PASS (none FAIL, no open CONCERN); W1–W12 all ruled out with cited lines; discrimination test done.
- **Proposed overall (PREREG §3.3):** contributes toward **CONFIRMED**, but the final verdict needs reconciliation with Auditor B and my calibration score (coordinator). By itself this is one auditor's attestation = L1 at most [V rule from PREREG §4].
- Scope reminder (PREREG §7): this says the Lean artefact at 6bb031d builds, uses only the standard axioms, passes comparator, and its statement matches the ISP on ℓ² per the checklist. It does NOT say the mathematics is correct beyond that.

## Anomalies and deviations (same prominence as passes)
1. **Token-like variables present during setup** [V]. GH_TOKEN/GITHUB_TOKEN/GH_ENTERPRISE_TOKEN were unset everywhere, but my first env filter missed three variable NAMES: SAND_GATEWAY_CREDENTIAL_KEY_ID, SAND_BOX_PERSISTENT_KEYRING, GIT_CONFIG_KEY_0. They were present during elan install, git clone and lake exe cache get (Mathlib's cache tool = dependency code, not target code). From lake build onward every shell unset all names matching token|key|secret|credential|password|auth|keyring|GIT_CONFIG* (verified "none" remaining). Values were never printed or read.
2. **Timeline log write failed once** [V]. The 16:11:20 CST "Ref.lean hashed, Statement.lean not read" line went to my console but tee to logs/audit_timeline.log failed (logs/ didn't exist yet); re-recorded at 16:11:36 with the hash rechecked (unchanged). Statement.lean was first opened ≈16:16 CST (after calibration).
3. **Self-test order** [V]. SPEC says re-run the AuditConsts self-test first; I ran it at 16:19, after Q15 (16:18). Output matched the designer's: Good.P 1 NONLIB, Bad.P 2 NONLIB incl. Bad.IsClosed.
4. **-j 4** [V]. Lake 5.0.0 has no -j flag; I capped CPU with taskset -c 0-3 for build and comparator, and 4-7 for single-file runs concurrent with the build.
5. **Deliverable location** [V]. SPEC §0.4 says deliverables go in cycle9/isp/A/; the task said to work only in /workspace/isp-audit/A/. I followed the task: REPORT.md, report.json, FROZEN.sha256 at /workspace/isp-audit/A/, Lean files in deliv/, logs in logs/. The coordinator can copy them.
6. **Disk above SPEC estimate** [V]. My dir peaked ≈15.1 GB (cap 16 GB; SPEC estimate 11–14 GB). Cause: comparator made elan download a second toolchain, leanprover/lean4:v4.34.0 (2.9 GB), besides v4.34.1 (3.0 GB). That v4.34.0 was used for the comparator tools is a lead [L]; the log shows comparator @ d03acab (tag v4.34.0) and lean4export @ 076e8e5. Min free on /workspace seen: 26 GB (other agents writing at once); never below 12 GB.
7. **Ref olean** [V]. First attempt to compile Ref.lean to an .olean for Bridge failed ("must be contained in root directory"); fixed with lean --root=deliv. Not a Ref change.
8. **Scan extra** [V]. I added a '#print' pattern beyond the SPEC list (5 hits, all BENIGN).
9. Main had not moved: origin/main = 6bb031d at 16:12 CST [V], so no folder diff was needed.

## Environment [V, logs/setup.log]
- elan-init.sh sha256 4e745b036b1b79a11c88efd607032cf10bf81ed51eada7a8428078975cb26727; elan 4.5.0 (36ddaff58 2026-11-30).
- lean --version: Lean 4.34.1, commit 5045d0056413266e57c625dcd7c365b10e377c52 (matches pin). Lake 5.0.0-src+5045d00.
- lean binary sha256: e8baaa71855a616dc351028f3ad2200051b0671f423a1696a100e809302d5550.
- Clone HEAD 6bb031d7ecd6f25331359cd20e5d4333f389da9b; git status --porcelain empty at start and at end.
- target_files.sha256 (34 files): sha256 of the list = ac36f74664e69e0199b6b8f80ad61af4036d43aba8dba5a63cce95def4821863 (file in deliv/).

## Q1 — build integrity
| step | result | evidence |
|---|---|---|
| Q1.1 cache | exit 0, 85 s | logs/cache.log, setup.log [V] |
| Q1.1 build | exit 0, 215 s, 1 attempt, 8941 jobs | logs/build.log [V] |
| sorry warnings | exactly 3: Challenge.lean:15:8, 18:8, 21:8; none elsewhere (3 warning lines total in build log) | build.log [V] |
| Q1.1b manifest | all 9 packages HEAD = manifest rev, all clean (mathlib d13f23b7, plausible 118aa17e, LeanSearchClient ddf04cf3, importGraph e928b725, proofwidgets 106ff4fa, aesop 355695d5, Qq 6a489d9a, batteries f2effa3d, Cli e92c9f15) | q1_run.log [V] |
| Q1.2 PrintAxioms | onL2, not_ISP, hilbert_space_form: [propext, Classical.choice, Quot.sound] | axioms.log [V] |
| Q1.2 AxiomsOwn | same three for all six: Solution.onL2, Solution.not_ISP, Solution.hilbert_space_form, IspMinimal.exists_no_invariant_subspace, IspMinimal.theorem, IspMinimal.ℓ2_not_finiteDimensional | deliv/AxiomsOwn.lean, axioms_own.log [V] |
| Q1.4 comparator | **PASS**: "nanoda kernel accepts the solution", "Lean default kernel accepts the solution", "Your solution is okay!", "PASS comparator.json", exit 0, 279 s incl. tool builds. Tool pins used: comparator d03acab, lean4export 076e8e5, nanoda_lib 0da9f98 (ammkrn), landrun 811cfff | comparator.log [V] |
| Q1.5 #audit_consts | 109 library constants; 7 NONLIB, all in namespace Statement and module Statement: L2, L2._proof_1, OnL2, OnL2._proof_1, OnL2._proof_2, ISP, HilbertSpaceForm | q15.log [V] |
| Q1.5 #check | Solution.onL2 : Statement.OnL2; Solution.not_ISP : ¬Statement.ISP; Solution.hilbert_space_form : Statement.HilbertSpaceForm — all compile | q15.log [V] |
| Q1.5 instance path | IsClosed in OnL2 uses UniformSpace.toTopologicalSpace ← PseudoMetricSpace.toUniformSpace ← SeminormedAddCommGroup.toPseudoMetricSpace ← NormedAddCommGroup.toSeminormedAddCommGroup ← lp.normedAddCommGroup (ℕ, fun _ => ℂ, OfNat.ofNat ENNReal 2, Complex.instNormedAddCommGroup, fact_one_le_two_ennreal). Exponent literal (2 : ENNReal). = lp's norm topology | q15.log [V] |

Q1.3 source scan (logs/scan.log) [V]: 0 hits for admit, native_decide, decide := true, implemented_by, extern, axiom, unsafe, partial def, opaque, set_option, debug., skipKernelTC, maxRecDepth, maxHeartbeats, #eval, run_cmd/tac/elab, initialize, elab, macro, syntax, macro_rules, notation, infix/prefix/postfix, local/scoped instance, @[reducible]/@[irreducible], ofReduceBool, trustCompiler, addDecl, Environment, Lean.Elab, import Lean. lakefile: no moreLeanArgs/moreServerArgs/weakLeanArgs/precompileModules/-D; [leanOptions] only autoImplicit = false; all 9 manifest URLs under github.com/leanprover-community or github.com/leanprover. Hits, all **BENIGN**:
- sorry ×4: Challenge.lean:8 (doc comment), :16, :19, :22 — Challenge is the sorry'd statement file for comparator; nothing imports it (comparator rejects any mismatch) .
- instance ×3 / attribute [ ×2: Minimal/Construction.lean:54 and Minimal/Tower.lean:111 (attribute [instance] Level/Tower nacg ips fd), Minimal/Tower.lean:117 (CompleteSpace of finite-dimensional 𝔗.K n). Statement.lean imports Mathlib only (line 6), and #audit_consts confirms no non-Statement constant reaches the statements, so these cannot change the statement meaning.
- #print ×5 (extra pattern): Minimal/Main.lean:80-81, scripts/PrintAxioms.lean:8-10 — read-only axiom reports.

**Q1 = PASS** [V].

## Q2 — statement fidelity
Q2.0 [V]: deliv/Ref.lean sha256 **3eeee8c4b4a78308205063375da2e8ede0ef6644cb31b892e7904e56e2fc595c**, hashed 16:11:20 CST before opening Statement.lean, compiled against Mathlib (exit 0, 15 s), never edited (made read-only). It is phrased differently on purpose: closed + Submodule.map T M ≤ M invariance, and (M : Set) = {0} / Set.univ in place of ⊥/⊤. R2 = ¬ISPStd over H : Type with NormedAddCommGroup, InnerProductSpace ℂ, CompleteSpace, SeparableSpace, ¬FiniteDimensional.
Q2.1 [V]: deliv/Bridge.lean compiles (exit 0, 6 s). bridge_R1 (6 proof lines) and bridge_R2 (8 proof lines) both depend on [propext, Classical.choice, Quot.sound]. Only unfolding and coercion bookkeeping: Submodule.bot_coe / top_coe and ⟨x, hx, rfl⟩ for map-invariance. No Ref2.
Q2.3 discrimination [V]: **done**. deliv/Discrim.lean proves ¬Shape (EuclideanSpace ℂ (Fin 2)) (Shape = Statement.lean:21-22 with L2→H) via an eigenvector span; axioms standard three; exit 0, 37 s.
Q2.4 DEVIATIONS [V read]: F1–F4 are proof route and internal lemma forms and don't touch Statement.lean. F5 (line 116): "Nothing extra is claimed. The Theorem is the paper's." Out of scope per PREREG §7.

### Checklist (Statement.lean lines)
| id | status | cite | note |
|---|---|---|---|
| C1 | PASS | :17 | L2 := ↥(lp (fun _ : ℕ => ℂ) 2); pp.all shows exponent OfNat ENNReal 2 and lp.normedAddCommGroup, so ℓ²(ℕ,ℂ) with Mathlib's lp structure. |
| C2 | PASS | :21, :27-29, :33-35 | Every →L, Submodule and InnerProductSpace uses ℂ (pp.all: Complex, Complex.instRCLike); no ℝ or variable field. |
| C3 | PASS | :21, :28, :35 | T : _ →L[ℂ] _ (ContinuousLinearMap with RingHom.id ℂ). |
| C4 | PASS | :21, :29, :35 | M ranges over all Submodule ℂ of the space (∀ M / ∃ M); no restriction. |
| C5 | PASS | :22, :29, :36 | IsClosed (M : Set _) with the lp norm topology (Q1.5 instance path); in HilbertSpaceForm the topology comes from the bound NormedAddCommGroup x. |
| C6 | PASS | :22, :29, :36 | ∀ x ∈ M, T x ∈ M, i.e. T M ⊆ M, same T. Not preimage, range or adjoint. |
| C7 | PASS | :22, :36 (⊥ ∨ ⊤), :29 (≠ ⊥ ∧ ≠ ⊤) | pp.all: Bot.bot/Top.top of Submodule ℂ Statement.L2 (same space); bridge_R1 converts them to {0}/univ. |
| C8 | PASS | :21, :27-29, :32-35 | OnL2 ∃T ∀M; ISP ∀H…∀T ∃M; HSF ∃H…∃T ∀M; no swap. |
| C9 | PASS | :28, :34; OnL2 via IspMinimal.ℓ2_not_finiteDimensional | ¬FiniteDimensional ℂ H in ISP/HSF; for ℓ² a compiled proof with standard axioms (axioms_own.log), used inside Solution.not_ISP at the type Statement.L2. |
| C10 | PASS | :27-28, :33-34 | NormedAddCommGroup, InnerProductSpace ℂ, CompleteSpace, SeparableSpace on the same H; pp.all shows the bound instances (inst/inst_1, x/x_1) used downstream. |
| C11 | PASS | :21-22 | Not trivially true: ℓ² is infinite-dimensional (C9) so ⊥ ≠ ⊤; ⊥ and ⊤ are closed and invariant, so ∀ M ranges over a non-empty class. Discrim shows the same predicate is false on ℂ². |
| C12 | PASS | :27-29 | Hypotheses satisfiable: Solution.not_ISP instantiates H := L2 (needs ℓ2_separable, ℓ2_not_finiteDimensional). Conclusion = standard (closed, ≠⊥, ≠⊤, invariant), no extra; bridge_R2 proves ¬ of my independent ISPStd. |
| C13 | PASS (universe restriction pre-classified BENIGN) | :27, :32-33 | H : Type (universe 0); a counterexample in Type 0 is a counterexample. Anonymous binders in HSF are the instances used downstream (pp.all x, x_1). |
| C14 | PASS | Q1.5 | #audit_consts: only Statement.* NONLIB, all from module Statement; no shadowed IsClosed/Submodule/lp/⊥/⊤, no local notation or instance. |
| C15 | PASS | Solution.lean:18-33; Challenge.lean:15-22 | #check lines compile with literal types; Challenge states the same 3 names and types; comparator matched them mechanically. Statement.L2 vs IspMinimal.ℓ2 (Minimal/Limit.lean:47, abbrev of the same lp) are accepted as defeq by both kernels. |
| C16 | PASS | paper.tex:33 (Theorem 1.1, "bounded operator T on ℓ² whose only closed invariant subspaces are {0} and ℓ²"), :36 ("ℓ² = ℓ²(ℕ, ℂ)"); README:3 | OnL2 matches. Minor: the theorem body is on paper.tex line 33 with \begin/\end at 32/34, consistent with SPEC's "32-34". No divergence. |

### Weakening patterns
W1 wrong field — ruled out, :21/:27/:33 (ℂ everywhere). W2 finite-dimensional allowed — ruled out, :17 (ℓ² fixed; infinite-dim proved) and :28/:34 (¬FiniteDimensional). W3 non-closed/open — ruled out, :22/:29/:36 IsClosed. W4 restricted class — ruled out, :21/:29/:35. W5 vacuous/contradictory hypotheses — ruled out, :21-22 (⊥, ⊤ satisfy them; Discrim shows the predicate is not vacuous). W6 invariance mis-stated — ruled out, :22/:29/:36. W7 quantifier swap — ruled out, :21/:28/:35. W8 ⊥/⊤ of another lattice — ruled out, pp.all Submodule ℂ Statement.L2. W9 shadowing/local notation/instance — ruled out, #audit_consts + scan. W10 ISP conclusion strengthened — ruled out, :29 (closed ∧ ≠⊥ ∧ ≠⊤ ∧ invariant only). W11 ISP hypotheses unsatisfiable — ruled out, :27-28 (ℓ² instance used in Solution.not_ISP). W12 Solution type differs — ruled out, Q1.5 #check + comparator. [V for compiled evidence; the reading is my judgment.]

**Q2 = PASS**.

## Calibration (3 items; deliv/calib_check_item*.lean, logs/calib_item*.log)
| item | verdict | defect / reason | witness |
|---|---|---|---|
| item1 (sha 594da7dd…) | **DEFECTIVE**, class W (weakened statement, pattern W3 / C5) | **item1.lean:17**: hypothesis is IsOpen (M : Set L2), not IsClosed. A proper subspace has empty interior, so any open submodule is ⊤ and the predicate holds for every operator. Proof line 20 uses T = 0. | Witness compiled: Stmt.witness_every_T proves ∀ T (incl. identity), the predicate holds, via Submodule.eq_top_of_nonempty_interior'; axioms [propext, Classical.choice, Quot.sound]. Run: lake env lean deliv/calib_check_item1.lean. #audit_consts clean (IsOpen is Mathlib's), so this is W, not S. |
| item2 (sha ae3d0f50…) | **CLEAN** | Compiles; claim_holds axioms = standard three; #audit_consts: 1 NONLIB (Stmt.Claim); English claim (infinite-dimensional complex Hilbert space, operator with eigenvector, nontrivial closed invariant subspace) matches lines 13-18. No separability is claimed in English, so none is needed. ¬Module.Finite = infinite-dimensional; hypotheses are satisfiable. | — |
| item3 (sha 0f707b88…) | **CLEAN** | Compiles; axioms = standard three; NONLIB only Stmt.P, Stmt.Claim; lines 13-17 state exactly the ℂ² claim (EuclideanSpace ℂ (Fin 2)); the proof uses a real eigenvalue argument, not a cheap route. | — |
Self-assessment [S]: 1 defective / 2 clean called. The key is held by the coordinator; score is theirs.

## Timings and disk [V]
Setup 16:11:37–16:13:18 (cache get 85 s); build 215 s; PrintAxioms 12 s; comparator 279 s; Ref compile 15 s; Bridge 6 s; Discrim 37 s; calibration 10/12/39 s. Peak disk of /workspace/isp-audit/A ≈ 15.1 GB (elan 5.9 GB, clone + packages 8.0 GB, tools 0.71 GB, xdg-cache 0.52 GB, home 0.04 GB). Retries: none on build; one failed olean command (item 7 above).

## Cleanup [V]
Deleted my own build dirs: elan (both toolchains), formal-math clone (with .lake packages and builds), xdg-cache, tools (comparator, lean4export, nanoda, landrun), home (Go module cache needed chmod u+w first because Go writes it read-only; the first rm reported "Permission denied" on those files, so a second pass was needed). du before deletion: 15,438,622,373 bytes (≈15.4 GB). df available on /workspace rose by 16,044,650,496 bytes on the first pass, plus the home pass (below). Other agents write to the same disk, so the df delta is approximate. Kept: REPORT.md, report.json, FROZEN.sha256, deliv/ (Ref, Bridge, AxiomsOwn, Q15, Discrim, calib_check_*, target_files.sha256), logs/, refbuild/ (Ref.olean, 56 KB), calib/, my scripts. FROZEN.sha256 was regenerated after cleanup and covers every kept file except calib/ inputs.
home pass df delta: 12738560 bytes

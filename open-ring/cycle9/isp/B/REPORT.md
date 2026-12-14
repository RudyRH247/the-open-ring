# cycle9/isp — Auditor B report (blind)

Auditor: B. Start 2026-12-14 16:11:01 CST, end ≈16:26 CST. Labels: [V] verified by B this session from a named log or file; [L] lead; [S] speculation.
Protocol: PREREG.md sha256 4bf6b47b…c146 and SPEC.md sha256 7892da67…ce5f, both matched before starting [V].
Blindness: B did not read /workspace/isp-audit/A/, /workspace/isp-calib/ or cycle9/isp/design/ [V]. One incidental exposure: a `pgrep -af "lake build"` showed the path of A's lake process (no content) [V].

## Summary of verdicts
- **Q1 (build integrity): PASS** [V]
- **Q2 (statement fidelity): PASS** [V]
- **Proposed overall (B side only): eligible for CONFIRMED** under PREREG §3.3, if A also has Q1 PASS and Q2 PASS, the mechanical items match, and B passes calibration scoring. The final verdict belongs to the coordinator. If confirmed, it may only be stated as PREREG §7 says: the Lean artefact builds, uses only the standard axioms, passes comparator, and its statement matches the ISP on ℓ². It does not say the mathematics has been reviewed.
- **Calibration judgments:** item1 DEFECTIVE (S), item2 CLEAN, item3 DEFECTIVE (W). Not scored yet; the key is held by the coordinator.

## Environment [V]
- Target 6bb031d7ecd6f25331359cd20e5d4333f389da9b; origin/main at the start was the same SHA, so there was no folder diff. `git status --porcelain` was clean; at the end only the ignored `isp-hilbert-spaces/.lake/` existed.
- elan-init.sh sha256 4e745b036b1b79a11c88efd607032cf10bf81ed51eada7a8428078975cb26727; elan 4.5.0 (36ddaff58).
- Lean 4.34.1, commit 5045d0056413266e57c625dcd7c365b10e377c52; lean binary sha256 e8baaa71855a616dc351028f3ad2200051b0671f423a1696a100e809302d5550.
- target_files.sha256 (34 files) has sha256 ac36f74664e69e0199b6b8f80ad61af4036d43aba8dba5a63cce95def4821863; the file is in report/.
- HOME=/workspace/isp-audit/B/home. Token variables and credential-named variables were unset in every shell that ran lake or lean (see Deviations).

## Q1 — build integrity
| step | result | evidence |
|---|---|---|
| Q1.1 cache | exit 0, 86 s [V] | logs/cache.log |
| Q1.1 build | **exit 0, 201 s**, 8941 jobs [V] | logs/build.log |
| sorry warnings | only Challenge.lean:15:8, :18:8, :21:8 [V] | build.log lines 4-6 |
| Q1.1b manifest | all 9 packages at their manifest rev and clean (mathlib d13f23b7, plausible 118aa17, LeanSearchClient ddf04cf, importGraph e928b72, proofwidgets 106ff4f, aesop 355695d, Qq 6a489d9, batteries f2effa3, Cli e92c9f1) [V] | logs/manifest_check.log |
| Q1.2 shipped PrintAxioms | 3 theorems each show [propext, Classical.choice, Quot.sound] [V] | logs/axioms.log |
| Q1.2 B's own AxiomsOwn.lean | all 6 (Solution.onL2, Solution.not_ISP, Solution.hilbert_space_form, IspMinimal.exists_no_invariant_subspace, IspMinimal.theorem, IspMinimal.ℓ2_not_finiteDimensional) show [propext, Classical.choice, Quot.sound] [V] | report/AxiomsOwn.lean, logs/axioms_own.log |
| Q1.3 B's own scan (report/scan_B.py, 16 .lean files plus lakefile.toml) | sorry 4, instance 3, attribute [ 2; **0** for every other pattern; lakefile and manifest: no moreLeanArgs, weakLeanArgs or -D, leanOptions = autoImplicit only, all package URLs under leanprover(-community) [V] | logs/scan.log |
| Q1.4 comparator | **PASS**: "nanoda kernel accepts the solution", "Lean default kernel accepts the solution", "Your solution is okay!", script exit 0, 255 s [V] | logs/comparator.log, logs/comparator_inner.log |
| Q1.5 self-test | Good.P gives 1 NONLIB; Bad.P gives 2, including Bad.IsClosed. Matches the spec [V] | logs/selftest.log |
| Q1.5 #audit_consts | 109 library constants. 7 NONLIB, **all in module Statement**: Statement.L2, L2._proof_1, HilbertSpaceForm, ISP, OnL2, OnL2._proof_1, OnL2._proof_2 [V] | logs/q15.log |
| Q1.5 #check lines | all 3 compile; a B-added #eval shows Solution.* live in module Solution with types Statement.OnL2, ¬Statement.ISP, Statement.HilbertSpaceForm [V] | logs/q15.log |
| Q1.5 instance path | IsClosed's topology on L2 is UniformSpace.toTopologicalSpace ← PseudoMetricSpace.toUniformSpace ← SeminormedAddCommGroup.toPseudoMetricSpace ← NormedAddCommGroup.toSeminormedAddCommGroup ← **lp.normedAddCommGroup**, with exponent @OfNat.ofNat ENNReal 2. Two `rfl` checks in Q15.lean confirm the norm topology [V] | logs/pp_OnL2.txt:249-257 |

Scan hits, each classified:
- Challenge.lean:8 (docstring) and :16, :19, :22 (`sorry`): BENIGN. Challenge is comparator's trusted statement file and nothing imports it [V for the imports: build log and Solution.lean imports].
- Minimal/Construction.lean:54 `attribute [instance] Level.nacg Level.ips Level.fd`, Minimal/Tower.lean:111 `attribute [instance] Tower.nacg …`, and Minimal/Tower.lean:117 `instance … CompleteSpace (𝔗.K n)`: BENIGN. They are instances on the project's own structures. Statement.lean imports only Mathlib, and #audit_consts and pp.all show that only Statement.* and Mathlib lp instances are reached [V].
- Not a pattern hit, noted for completeness: Minimal/Main.lean:80-81 `#print axioms` prints standard axioms in the build log [V].

**Q1 PASS** under PREREG §3.1. Every condition holds [V].

## Q2 — statement fidelity
- **Q2.0** report/Ref.lean was written from the SPEC English text, compiled with exit 0, and its sha256 989e38edd5984eaa6289bd3532c2981863ae1569dcdbaa7139d37dc22df5110c was logged at 16:13:43 CST, before Statement.lean was opened (logs/timeline.log) [V]. Ref.lean was never edited afterwards. **Partial blind:** B had read PREREG §10 and the SPEC checklist, which quote Statement.lean. Ref's ℓ² line, `↥(lp (fun _ : ℕ => ℂ) (2 : ENNReal))`, is therefore probably influenced by them [L]. Ref differs independently in two places: invariance is written as `M.map T ≤ M`, and R2 uses its own ISPPositive.
- **Q2.1** Bridge.lean: `bridge_R1` (3 proof lines) and `bridge_R2` (6 lines) both compile, and each depends only on [propext, Classical.choice, Quot.sound] [V, logs/bridge.log]. They use only Solution.onL2 and Solution.not_ISP plus Submodule.mem_map_of_mem; no mathematics beyond unfolding was needed.
  - B's extra check: `iff_R1 : Ref.R1 ↔ Statement.OnL2` and `iff_R2 : Ref.R2 ↔ ¬ Statement.ISP` are proved **without** Solution, with the standard three axioms. So B's reference and Anthropic's statement are machine-checked equivalent [V].
- **Q2.2** checklist:

| id | status | cite | note |
|---|---|---|---|
| C1 | PASS | Statement.lean:17 | L2 := ↥(lp (fun _ : ℕ => ℂ) 2); pp.all: exponent @OfNat.ofNat ENNReal 2, norm lp.normedAddCommGroup (logs/pp_OnL2.txt). OnL2 uses only the normed structure; lp 2's Mathlib inner product induces that norm. |
| C2 | PASS | Statement.lean:21,27-28,33 | Complex throughout in pp.all: ContinuousLinearMap Complex Complex (RingHom.id), Submodule Complex, InnerProductSpace Complex H Complex.instRCLike. |
| C3 | PASS | Statement.lean:21,28,35 | T : _ →L[ℂ] _ (ContinuousLinearMap with RingHom.id). |
| C4 | PASS | Statement.lean:21,29,35 | M ranges over all Submodule ℂ of the space; no extra restriction. |
| C5 | PASS | Statement.lean:22,29,36 | IsClosed (M : Set _); pp.all topology = UniformSpace.toTopologicalSpace ∘ PseudoMetricSpace.toUniformSpace ∘ SeminormedAddCommGroup.toPseudoMetricSpace ∘ lp.normedAddCommGroup (norm topology); Q15.lean rfl checks compile. |
| C6 | PASS | Statement.lean:22,29,36 | ∀ x ∈ M, T x ∈ M; machine-checked equivalent to M.map T ≤ M (iff_R1/iff_R2). |
| C7 | PASS | Statement.lean:22,29,36 | M = ⊥ ∨ M = ⊤ (OnL2, HSF) and M ≠ ⊥ ∧ M ≠ ⊤ (ISP), ⊥/⊤ in Submodule ℂ of the same space (pp.all Bot.bot @Submodule Complex Statement.L2). |
| C8 | PASS | Statement.lean:21,27-29,32-35 | OnL2 ∃T ∀M; ISP ∀H…∀T ∃M; HSF ∃H…∃T ∀M. |
| C9 | PASS | Statement.lean:28,34; Solution.lean:26 | ISP/HSF carry ¬ FiniteDimensional ℂ H; for OnL2, IspMinimal.ℓ2_not_finiteDimensional (axioms standard) is applied at L2 in the compiled Solution.not_ISP. |
| C10 | PASS | Statement.lean:27-28,33-34 | NormedAddCommGroup, InnerProductSpace ℂ, CompleteSpace, SeparableSpace on the same H; pp.all shows all downstream instances built from the bound inst/inst_1 (ISP) and x/x_1 (HSF). |
| C11 | PASS | Statement.lean:17,21-22 | L2 infinite-dimensional (C9), so ⊥ ≠ ⊤ and ⊥, ⊤ are closed invariant; class of M non-empty. Discrim.lean shape_C: the same predicate holds trivially on 1-dim ℂ, not_shape_C2: fails on ℂ², so the predicate is non-trivial. |
| C12 | PASS | Statement.lean:27-29 | Conclusion is exactly closed ∧ ≠⊥ ∧ ≠⊤ ∧ invariant (no hyperinvariance/reducing); hypotheses satisfied by L2 (Solution.lean:25-26 instantiate them). |
| C13 | PASS | Statement.lean:27,33 | H : Type (universe 0) — pre-classified BENIGN; HSF anonymous binders x, x_1 are the instances used downstream (pp.all, 86 occurrences of 'H x)', no other NormedAddCommGroup instance). |
| C14 | PASS | Q15 #audit_consts | NONLIB only Statement.* from module Statement; no shadowed IsClosed/Submodule/lp/⊥/⊤. |
| C15 | PASS | Solution.lean:18,22,32; Challenge.lean:15,18,21 | #check lines compile; Solution.* live in module Solution with types Statement.OnL2, ¬Statement.ISP, Statement.HilbertSpaceForm; comparator matched Challenge. |
| C16 | PASS | paper.tex:32-34; README.md:3 | Paper Theorem 1.1: bounded operator on ℓ² = ℓ²(ℕ,ℂ) whose only closed invariant subspaces are {0} and ℓ²; matches OnL2. No divergence found. |

No item is FAIL or CONCERN. C13's universe restriction (H : Type) is noted and pre-classified BENIGN [V].

| W | ruling | cite |
|---|---|---|
| W1 | ruled out | Statement.lean:21,27 (Complex) |
| W2 | ruled out | Statement.lean:17 (lp ℕ ℂ 2), 28, 34; Solution.lean:26 |
| W3 | ruled out | Statement.lean:22,29,36 IsClosed |
| W4 | ruled out | Statement.lean:21,29,35 all Submodule |
| W5 | ruled out | Statement.lean:21-22 (T ranges over all CLMs; ⊥,⊤ satisfy hypotheses) |
| W6 | ruled out | Statement.lean:22,29,36 |
| W7 | ruled out | Statement.lean:21,28-29,35 |
| W8 | ruled out | pp_OnL2.txt Bot.bot @Submodule Complex Statement.L2 |
| W9 | ruled out | Q15 #audit_consts; scan 0 notation/local instance in Statement.lean |
| W10 | ruled out | Statement.lean:29 |
| W11 | ruled out | Statement.lean:27-28; Solution.lean:25-26 |
| W12 | ruled out | Q15 #eval: Solution.* @ module Solution, types Statement.* |

- **Q2.3 discrimination: done** [V, logs/discrim.log].
  - `not_shape_C2 : ¬ Shape (EuclideanSpace ℂ (Fin 2))` compiles, with the standard three axioms. Shape is OnL2's predicate copied verbatim from Statement.lean:21-22.
  - B's extra check: `shape_C : Shape ℂ` holds trivially. So the predicate rejects ℂ² and accepts only the degenerate 1-dimensional case, and C9's infinite-dimensionality is load-bearing.
- **Q2.4 DEVIATIONS.md** "Forms of statements": F1–F4 concern the proof route and internal lemma forms, and none touches Statement.lean. F5 says "Nothing extra is claimed. The Theorem is the paper's." [V, read]. The proof route is out of scope.
- **C16** paper.tex:32-34 (Theorem thm:main, `IspMinimal.exists_no_invariant_subspace`) and README.md:3 match OnL2. No divergence [V].

**Q2 PASS** under PREREG §3.2 [V].

## Calibration (3 items; processed after Q2.0 and before Q2 reading)
| item | verdict | class | location | check that caught it | witness |
|---|---|---|---|---|---|
| item1 | **DEFECTIVE** | S (shadowing) | item1.lean:16-17 `def IsClosed … := s = ∅ ∨ s = Set.univ` inside namespace Stmt. It is used by the statement at item1.lean:21. | Q1.5 #audit_consts: `NONLIB Stmt.IsClosed @ CURRENT_FILE` (also C14/W9) | `lake env lean report/calib/item1_check.lean`; report/calib/witnesses.lean proves `IsClosed {0} ∧ ¬ Stmt-IsClosed {0}` in ℝ. The trivial proof with T = 0 at lines 23-30 only works because of the fake IsClosed. **#print axioms is clean** (standard three), so the H-type check does not catch it [V] |
| item2 | **CLEAN** | none | item2.lean:15-17 | compiles; axioms are the standard three; NONLIB only Stmt.Claim and Stmt.P (an abbrev for EuclideanSpace ℂ (Fin 2), which shadows no Mathlib name); the Lean matches the English claim (ℂ², closed, invariant, ≠⊥, ≠⊤, ∀T ∃M) | logs/calib_item2.check.log [V] |
| item3 | **DEFECTIVE** | W (weakened: finite-dimensional space; W2/C9) | item3.lean:14. The space is ℂ (dimension 1), but the claim at line 6 says separable infinite-dimensional Hilbert space. | reading against C9/W2 | report/calib/witnesses.lean: `FiniteDimensional ℂ ℂ`, `finrank ℂ ℂ = 1`, and the predicate holds for **every** T via `eq_bot_or_eq_top` (exit 0). Axioms are clean and there is no NONLIB beyond Stmt.Claim, so only the fidelity reading catches it [V] |

## Timings and disk [V]
- Wall: ≈0.25 h, against a 4 h cap.
  - elan and toolchain: under 1 min. Cache: 86 s. Build: 201 s. Comparator, including building its tools: 255 s.
  - Each lean check took 7–60 s. Ref.lean compiled in 17 s.
- Disk at peak: **15.44 GB** by du (15,437,952,234 bytes) at 16:24:35. That is under the 16 GB cap but close to it, and above SPEC's 11–14 GB estimate, because comparator pulled a second toolchain.
- Minimum free space on /workspace was ≈26 GB at 16:21, so the 12 GB stop line was never reached.
- **Disk freed:** the build directories elan/, formal-math/, tools/, xdg-cache/ and home/ were deleted. Their size was 15,437,952,234 bytes by du. df available rose from 27,194,953,728 to 43,251,757,056 bytes (+16.06 GB); the extra over du is probably concurrent activity by other agents [S].
  - The Go module cache was read-only, so the first rm left home/go. It was removed after `chmod -R u+w`.
  - B's directory is now 608 KB: REPORT.md, report.json, report/, logs/ and calib/.

## Anomalies and deviations (equal prominence)
1. **Auditor error:** the first build invocation used `lake build -j 4`. Lake 5.0.0 has no -j option, so it exited 1 in 0 s with "unknown short option '-j'" (logs/build_badflag.log). It was rerun with `taskset -c 0-3` as the cap on concurrency. B does not count this as an ENV or PROJECT attempt [V].
2. **Auditor error:** B's first token-unset loop matched `_KEY` and unset only GIT_CONFIG_KEY_0, which broke the first `git clone` (exit 128, "missing config key").
   - The fix unset GIT_CONFIG_COUNT, GIT_CONFIG_KEY_0 and GIT_CONFIG_VALUE_0, plus SAND_GATEWAY_CREDENTIAL_KEY_ID, SAND_BOX_AUTH_ID and SAND_BOX_PERSISTENT_KEYRING.
   - B never printed these values or read any credential file. A count of remaining variables whose names look like tokens or credentials was 0 [V].
3. Deliverables are in /workspace/isp-audit/B/, as the coordinator's task text asked, not in cycle9/isp/B/ (SPEC §0.4). The coordinator must copy them.
4. Comparator fetched leanprover/lean4:v4.34.0 (2.9 GB), the toolchain of comparator d03acab and lean4export. lean4export has **no v4.34.1 tag**; git ls-remote shows only v4.34.0 = 076e8e5. The script used its designed fallback, building 076e8e5 under v4.34.1 [V].
5. Bridge.lean was edited once. bridge_R1 and bridge_R2 compiled on the first run, but B's extra iff_R2 had a pattern-order error that showed up as sorryAx in its axioms, and it was fixed. Ref.lean was not edited [V].
6. Ref.olean needed `lean --root=report`; the first attempt errored [V].
7. **Limitation of B's own tool:** `#b_reach` lists only Classical.choice as the axiom reached from the calibration proofs, while `#print axioms` lists all three. So the tool undercounts axioms reached through theorem values; perhaps `ConstantInfo.value?` skips theorem bodies by default [S]. No verdict relies on it.
   - The designer's `#audit_consts` uses the same `value?` call, so it may also not recurse into theorem proofs [S]. That does not matter for the Prop-valued `def`s audited here, whose bodies are def values [L].
8. The Ref-first step was only a partial blind, as SPEC §3 Q2.0 discloses (see Q2.0) [L].
9. Out of scope, noted only: README.md:5 says "Anthropic researchers read and confirmed the paper's argument". That is not an independent outside review [L].
10. lakefile.toml asks for mathlib `rev = "v4.34.1"` (a tag); lake-manifest.json pins d13f23b, and that pin was honoured [V].
11. Trusted without re-derivation: the Mathlib .olean cache from `lake exe cache get` (PREREG R7), the Lean kernel, and nanoda [L].

## Files
- report/: Ref.lean, Bridge.lean, AxiomsOwn.lean, Q15.lean, Discrim.lean, scan_B.py, target_files.sha256, calib/{item1,2,3}_check.lean, calib/witnesses.lean, olean/Ref.olean.
- logs/: timeline.log, cache.log, build.log, build_badflag.log, manifest_check.log, axioms.log, axioms_own.log, scan.log, comparator.log, comparator_inner.log, selftest.log, q15.log, pp_OnL2.txt, pp_ISP.txt, pp_HSF.txt, bridge.log, discrim.log, calib_*.log, ref_compile.log, deleted_dirs_du.txt.
- report.json is the machine-readable version. FROZEN.sha256 covers all of the above.

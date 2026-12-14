# cycle9/isp — SPEC (normative procedures for the ISP Lean-artefact audit)

Written: 2026-12-14 (America/Chicago) by the cycle9/isp designer, before any audit run. Companion: PREREG.md (same folder).
Where the two differ, SPEC governs procedures and commands; PREREG governs questions, verdict rules and decisions.
Labels: [VERIFIED] read or computed by the designer this session from a named source; [DESIGN] chosen here and fixed; [LEAD] observed but not independently checked; [SPECULATION] belief or estimate.

## 0. Target pin, roles, isolation

0.1 [VERIFIED] Target: https://github.com/anthropics/formal-math, commit **6bb031d7ecd6f25331359cd20e5d4333f389da9b** (main HEAD at 2026-12-14 ~15:53 CT, merge of PR #72). The folder isp-hilbert-spaces/ last changed in 9d13dac5bac6f5906b044da4b0d7fb114271117b (2026-12-02 10:08 PST = 12:08 CT). Auditors audit 6bb031d exactly, even if main moves. If main has moved when the audit starts, record the new HEAD and the folder diff (git diff 6bb031d..HEAD -- isp-hilbert-spaces .github) in the report; do not switch commits.
0.2 [VERIFIED] Toolchain pins in that commit: lean-toolchain = leanprover/lean4:v4.34.1 (binary commit 5045d0056413266e57c625dcd7c365b10e377c52 = tag v4.34.1); Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612 (= tag v4.34.1) with transitive pins plausible 118aa17, LeanSearchClient ddf04cf, importGraph e928b72, proofwidgets 106ff4f, aesop 355695d, Qq 6a489d9, batteries f2effa3, Cli e92c9f1 (lake-manifest.json). Comparator pins (.github/pins/isp-hilbert-spaces.env): comparator d03acab154d269c06e60e4de7e4cc85deebff94b, nanoda_lib (ammkrn) 0da9f98feadd3a0a2ef4b3dbcf52a298a6fef929; landrun default 811cfff51ceaf3d9843708aa6d22e9b84ccac8b4 (comparator-check.sh); lean4export resolved by the script from tag v4.34.1, else v4.34.0.
0.3 [DESIGN] Roles. Coordinator (the Ring's coordinating agent): issues tasks, holds the calibration key in task notes only, scores, reconciles. Auditor A and Auditor B: independent, never see each other's directories, logs, reports or messages until both reports are frozen. The designer does not audit.
0.4 [DESIGN] Directories. Auditor X ∈ {A, B} works only in /workspace/isp-audit/X/ (third-party code, toolchain, builds; never committed) and writes its deliverables only to /workspace/open-ring/cycle9/isp/X/ (REPORT.md, report.json, Ref.lean, Bridge.lean, logs ≤ 1 MB each, own scripts). Auditor X must not read: /workspace/isp-audit/<other>/, cycle9/isp/<other>/, /workspace/isp-audit-design/ (designer scratch), cycle9/isp/KEY*.md, or any coordinator note. Auditors may read PREREG.md, SPEC.md, tools/, design/feasibility_log.txt.
0.5 [DESIGN] Independence of environment. Each auditor installs its own elan into /workspace/isp-audit/X/elan (ELAN_HOME), uses its own Mathlib cache (XDG_CACHE_HOME=/workspace/isp-audit/X/xdg-cache), its own comparator tools dir (TOOLS_DIR=/workspace/isp-audit/X/tools) and its own fresh clone of the target. Nothing is shared except the network and the kernel.
0.6 [DESIGN] No GitHub writes, no issues/comments, no contact with Anthropic or the paper's authors (PREREG §8).

## 1. Setup (each auditor, own directory) [DESIGN]

    export X=A   # or B
    export ROOT=/workspace/isp-audit/$X ELAN_HOME=$ROOT/elan XDG_CACHE_HOME=$ROOT/xdg-cache TOOLS_DIR=$ROOT/tools
    export PATH=$ELAN_HOME/bin:$PATH
    mkdir -p $ROOT/home && export HOME=$ROOT/home && unset GH_TOKEN GITHUB_TOKEN GH_ENTERPRISE_TOKEN   # PREREG 6.4: every build/run of target code uses this environment
    mkdir -p $ROOT && cd $ROOT
    curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o elan-init.sh && sha256sum elan-init.sh
    bash elan-init.sh -y --no-modify-path --default-toolchain none
    git clone https://github.com/anthropics/formal-math.git && cd formal-math && git checkout --detach 6bb031d7ecd6f25331359cd20e5d4333f389da9b
    git rev-parse HEAD; git status --porcelain     # must print the SHA and nothing else
    cd isp-hilbert-spaces && lean --version && lake --version
    git ls-files . ../.github | xargs sha256sum > $ROOT/target_files.sha256   # record; copy into report dir

Record: elan-init.sh sha256, elan --version, lean --version (must show commit 5045d005…), sha256 of the lean binary (sha256sum "$(lean --print-prefix)/bin/lean"), the target_files.sha256 file. A's and B's lean binary hashes and target file hashes are compared at reconciliation (expected equal).

## 2. Q1 — build integrity procedure

Q1.1 Fetch cache and build (timed, logged):

    SECONDS=0; lake exe cache get > $ROOT/cache.log 2>&1; echo "exit=$? cache_s=$SECONDS"
    SECONDS=0; lake build > $ROOT/build.log 2>&1; echo "exit=$? build_s=$SECONDS"

Pass: exit 0. Record every warning line that mentions sorry ("declaration uses 'sorry'") with file and line. Pass requires every such line to be in Challenge.lean (README line 23 says the build prints sorry warnings from Challenge.lean only) [VERIFIED README]. Any "sorry" warning from Statement.lean, Solution.lean, Minimal.lean or Minimal/*.lean fails Q1.1.
Q1.1b Check the manifest was honoured: after the build, for each package in .lake/packages, git -C .lake/packages/<p> rev-parse HEAD must equal the lake-manifest.json rev; git status --porcelain in each must be empty (no local modification).

Q1.2 Axioms:

    lake env lean scripts/PrintAxioms.lean > $ROOT/axioms.log 2>&1

Also write an auditor-owned file AxiomsOwn.lean in the report dir (do not trust the shipped script alone):

    import Solution
    #print axioms Solution.onL2
    #print axioms Solution.not_ISP
    #print axioms Solution.hilbert_space_form
    #print axioms IspMinimal.exists_no_invariant_subspace
    #print axioms IspMinimal.theorem
    #print axioms IspMinimal.ℓ2_not_finiteDimensional

Run it from the project dir with lake env lean <path>. Pass: each line lists a subset of {propext, Classical.choice, Quot.sound}. Fail witness: any other name (sorryAx, Lean.ofReduceBool, Lean.trustCompiler, or any user axiom).

Q1.3 Source scan. Over every *.lean file in isp-hilbert-spaces/ (git ls-files '*.lean') plus lakefile.toml, record hit counts and every hit line for these patterns (case-sensitive, word-bounded where sensible):

    sorry | admit | native_decide | decide := true | implemented_by | extern | ^\s*(private\s+|protected\s+)?axiom\b |
    unsafe | partial def | opaque | set_option | debug\. | skipKernelTC | maxRecDepth | maxHeartbeats |
    #eval | run_cmd | run_tac | run_elab | initialize | builtin_initialize | elab\b | macro\b | syntax\b | macro_rules |
    notation | infix | prefix | postfix | local instance | scoped instance | instance\b | attribute \[ |
    @\[reducible | @\[irreducible | ofReduceBool | trustCompiler | addDecl | Environment | Lean\.Elab | import Lean

and in lakefile.toml / lake-manifest.json: moreLeanArgs, moreServerArgs, weakLeanArgs, precompileModules, -D, any [leanOptions] key other than autoImplicit, any package URL not under github.com/leanprover-community or github.com/leanprover.
Each hit is classified BENIGN (with a one-line reason and the line cited) or DEFECT-CANDIDATE. Designer pre-scan [VERIFIED, grep over the pinned files, 2026-12-14]: 0 hits for sorry/admit/native_decide/implemented_by/extern/axiom/set_option/debug/unsafe/notation/macro/elab/syntax in Statement.lean, Solution.lean and Minimal/*.lean; sorry appears in Challenge.lean (3, by design); attribute [instance] appears at Minimal/Construction.lean:54 and Minimal/Tower.lean:111, an instance declaration at Minimal/Tower.lean:117, and Minimal/Main.lean:80-81 has #print axioms. These are expected to be classified BENIGN because Statement.lean imports Mathlib only and so cannot see them; auditors must confirm this themselves, not copy it.
A hit is a Q1 failure only if it is shown to affect the checked theorems: via Q1.2 output, via Q1.4, or via Q1.5.

Q1.4 Comparator (the repo's own fuller check, second kernel):

    cd isp-hilbert-spaces && TOOLS_DIR=$TOOLS_DIR bash ../.github/scripts/comparator-check.sh > $ROOT/comparator.log 2>&1; echo "exit=$?"

Pass: the log contains "Your solution is okay!" for comparator.json and the script exits 0. FAIL (a defect): comparator runs to completion and rejects (statement mismatch, disallowed axiom, kernel replay failure in Lean or nanoda). BLOCKED (environmental): the tools cannot be fetched or built, or landrun cannot start a sandbox. BLOCKED is never counted as a pass or a fail.

Q1.5 Statement-level tricks (in a file Q15.lean in the report dir, run with lake env lean from the project dir):

    import Statement
    import Solution
    -- paste the elab command from tools/AuditConsts.lean here
    #audit_consts Statement.OnL2 Statement.ISP Statement.HilbertSpaceForm Statement.L2
    set_option pp.all true in #print Statement.OnL2
    set_option pp.all true in #print Statement.ISP
    set_option pp.all true in #print Statement.HilbertSpaceForm
    set_option pp.all true in #print Statement.L2
    #check (Solution.onL2 : Statement.OnL2)
    #check (Solution.not_ISP : ¬ Statement.ISP)
    #check (Solution.hilbert_space_form : Statement.HilbertSpaceForm)

Pass: #audit_consts reports as NONLIB only constants in namespace Statement (all from module Statement), and every other reached constant comes from a library module (Mathlib, Init, Lean, Std, Batteries or Mathlib's pinned dependencies). Any NONLIB constant outside namespace Statement, or any Statement constant from another module, is a DEFECT-CANDIDATE (shadowed name, local notation or instance). The pp.all output is kept in the report and used in Q2. Self-test [VERIFIED, designer run 2026-12-14]: tools/AuditConsts_selftest.lean reports 1 NONLIB for a clean toy statement and 2 (including the shadowing def Bad.IsClosed) for a toy statement with a shadowed IsClosed. Auditors re-run the self-test first and record its output.
Also check the instance path: in the pp.all output of OnL2, the topology used by IsClosed must be the one induced by lp's norm (record the head constants of the TopologicalSpace argument chain, e.g. through the lp NormedAddCommGroup instance and its metric/uniform structure), and the lp exponent literal must be (2 : ENNReal).

## 3. Q2 — statement fidelity procedure

Q2.0 Reference-first (blind) formalization. BEFORE opening Statement.lean, Solution.lean, Challenge.lean, Minimal/ or DEVIATIONS.md (do Q2.0 first, before any Q1 step prints those sources), each auditor writes Ref.lean (Mathlib only, in the report dir) from this English text alone:
"The invariant subspace problem asks whether every bounded linear operator on a separable infinite-dimensional complex Hilbert space has a closed invariant subspace other than {0} and the whole space. Claim: (R1) there is a bounded linear operator T on ℓ²(ℕ, ℂ) whose only closed T-invariant subspaces are {0} and ℓ²; (R2) hence the answer to the invariant subspace problem is negative."
Ref.lean must define Ref.R1 : Prop and Ref.R2 : Prop (R2 phrased as the negation of a universally quantified ISP over every separable, complete, infinite-dimensional complex inner-product space H : Type). Ref.lean must compile against Mathlib (in a Mathlib-only scratch file). The auditor records sha256(Ref.lean) in the report and in a timestamped line of its log BEFORE reading Statement.lean; Ref.lean is never edited afterwards (a later fix goes in Ref2.lean with a reason, and both are reported). Note: PREREG.md and this SPEC quote parts of Statement.lean (§3 checklist, PREREG §2); auditors are told this, and the Ref-first step is a partial blind only.
Q2.1 Bridge (machine-checked fidelity). Bridge.lean (report dir) imports Solution and Ref and proves

    theorem bridge_R1 : Ref.R1 := <proof using Solution.onL2 / Solution.hilbert_space_form>
    theorem bridge_R2 : Ref.R2 := <proof using Solution.not_ISP or Solution.onL2>
    #print axioms bridge_R1
    #print axioms bridge_R2

Allowed in bridge proofs: Mathlib lemmas, IspMinimal.ℓ2_separable / ℓ2_not_finiteDimensional, and the three Solution theorems; no sorry, no new axioms. Pass: both compile and their axioms are within the standard three. Record the bridge proof length (lines). A bridge longer than 40 lines, or one that needs mathematics beyond unfolding, coercion and instance bookkeeping, is reported with the extra content listed; it is not a failure by itself. If a Ref cannot be bridged, the auditor must say which side is weaker and give the shortest Lean evidence (e.g. a proof that the gap is real); an unbridgeable Ref caused by an error in the auditor's own Ref is fixed in Ref2.lean and reported, not hidden.
Q2.2 Checklist. Each auditor fills every item of the table below with PASS / FAIL / CONCERN, the Lean file:line cited from Statement.lean (and pp.all evidence from Q1.5 where named), and one sentence. No item may be left blank.

| id | item | what PASS requires (in Statement.lean, unfolded to Mathlib) |
|---|---|---|
| C1 | Space (OnL2) | L2 is lp (fun _ : ℕ => ℂ) 2 with exponent (2 : ENNReal), i.e. ℓ²(ℕ, ℂ), with Mathlib's lp norm and inner product instances |
| C2 | Field | every Submodule, →L and InnerProductSpace uses scalar field ℂ (Complex), not ℝ or a variable field |
| C3 | Bounded linear | T has type _ →L[ℂ] _ (Mathlib ContinuousLinearMap; on normed spaces exactly the bounded linear maps) |
| C4 | Subspace | M ranges over all Submodule ℂ of the space, not a restricted class (finite-dimensional, complemented, cyclic, …) |
| C5 | Closed | the hypothesis is IsClosed (M : Set _) for the norm topology (Q1.5 instance path); not IsOpen, not a closure, not omitted |
| C6 | Invariant | the hypothesis is ∀ x ∈ M, T x ∈ M (T M ⊆ M); not preimage, not range inclusion (∀ x, T x ∈ M), not the adjoint, not another operator |
| C7 | Nontrivial | OnL2/HilbertSpaceForm conclude M = ⊥ ∨ M = ⊤ with ⊥/⊤ in Submodule ℂ of the same space; ISP asks M ≠ ⊥ ∧ M ≠ ⊤ |
| C8 | Quantifier order | OnL2: ∃ T, ∀ M; ISP: ∀ H, … ∀ T, ∃ M; HilbertSpaceForm: ∃ H … ∃ T, ∀ M (no swap such as ∀ M, ∃ T) |
| C9 | Infinite dimension | ISP and HilbertSpaceForm require ¬ FiniteDimensional ℂ H; for OnL2 the auditor cites a compiled proof that ℓ²(ℕ, ℂ) is infinite-dimensional (e.g. IspMinimal.ℓ2_not_finiteDimensional, axioms checked in Q1.2) |
| C10 | Separable, complete, Hilbert | ISP/HilbertSpaceForm hypotheses: NormedAddCommGroup, InnerProductSpace ℂ, CompleteSpace, SeparableSpace, all on the same H with the bound instances used downstream |
| C11 | Not trivially satisfiable | the auditor states why OnL2 is not true for a trivial reason: the space is not {0} or 1-dimensional (C9), ⊥ ≠ ⊤, and the hypotheses on M are not contradictory (⊥ and ⊤ are closed and invariant, so the ∀ M ranges over a non-empty class) |
| C12 | No vacuity in ISP | ISP's hypotheses are satisfiable (ℓ² is an instance) and ISP's conclusion asks no more than the standard problem, so ¬ISP is not easier than the real negation |
| C13 | Universe / binder form | H : Type (universe 0) in ISP and HilbertSpaceForm, anonymous instance binders in HilbertSpaceForm; PASS if the bound instances are the ones used downstream (pp.all). Universe restriction pre-classified BENIGN: a counterexample in Type 0 is a counterexample |
| C14 | Names resolve to Mathlib | Q1.5 #audit_consts clean: no shadowed IsClosed/Submodule/lp/⊥/⊤, no local notation or instance |
| C15 | Solution proves these defs | Q1.5 #check lines compile, so the theorem types are literally Statement.OnL2, ¬ Statement.ISP, Statement.HilbertSpaceForm; Challenge.lean states the same three names and types (Q1.4 checks this mechanically) |
| C16 | Paper match | Statement.OnL2 matches paper.tex Theorem 1.1 (paper.tex lines 32-34 at the pin) and the folder README line 3; any divergence listed |

Known weakening/vacuity patterns every auditor must explicitly rule in or out (cite line): W1 wrong field (ℝ); W2 finite-dimensional space allowed (incl. ℂ or {0}); W3 non-closed or open subspace in the hypothesis; W4 restricted subspace class; W5 empty or contradictory operator class or hypothesis making a ∀-statement vacuous; W6 invariance mis-stated; W7 quantifier swap; W8 ⊥/⊤ of a different lattice or space; W9 shadowed Mathlib name / local notation / local instance; W10 ISP's conclusion strengthened (e.g. reducing or hyperinvariant subspace required), making ¬ISP easier; W11 ISP's hypotheses unsatisfiable or contradictory; W12 Solution theorem's type differs from the Statement def (e.g. a same-named def in another namespace).
Q2.3 Discrimination test (required attempt, not a pass condition). In Discrim.lean (report dir, Mathlib only) prove ¬ Shape (EuclideanSpace ℂ (Fin 2)), where Shape H is the OnL2 predicate copied verbatim with L2 replaced by H. This shows the predicate pattern rejects a space where invariant subspaces are known to exist (eigenvectors). Time cap 45 min; report done / not done.
Q2.4 DEVIATIONS.md review: list any item in DEVIATIONS.md "Forms of statements" (F1-F5) that touches Statement.lean. [VERIFIED, designer read] F1-F4 concern the proof route and internal lemma forms; F5 says "Nothing extra is claimed. The Theorem is the paper's." The audit does not judge the proof route (PREREG §7).

## 4. Report format (each auditor)

cycle9/isp/X/REPORT.md plus report.json with keys: auditor, start/end times (CT), target_sha, env {elan_init_sha256, lean_version, lean_bin_sha256, target_files_sha256 (sha256 of the list file)}, Q1 {build_exit, build_s, cache_s, attempts, sorry_warnings [file:line], manifest_ok, axioms {theorem: [names]}, scan {pattern: count}, scan_hits [{file, line, text, class, reason}], comparator {status: PASS|FAIL|BLOCKED, last_line}, audit_consts {selftest_ok, nonlib: [...]}}, Q2 {ref_sha256, ref_written_before_reading, bridge_R1, bridge_R2, bridge_lines, checklist {C1..C16: {status, cite, note}}, W {W1..W12: {ruled_out, cite}}, discrim: done|not_done}, calibration [{item_id, verdict CLEAN|DEFECTIVE, defect_class, location, witness_cmd, witness_output}], verdict_proposed {verdict, reason_code}, disk_gb, wall_h, retries [...], deviations_from_SPEC [...].
Every statement in REPORT.md carries [V]/[L]/[S] labels. Negatives and blocked steps go in the same section as passes, same prominence.

## 5. Calibration (planted defects) — generation and scoring

5.1 [DESIGN] Generation (coordinator only; the designer creates none). The coordinator writes a pool of 6 small Mathlib-only Lean files P1..P6, each ≤ 60 lines, each with (a) a one-paragraph English "claimed statement" and (b) a Prop-valued def in a namespace plus a theorem proving it, in the style of Statement.lean/Solution.lean. Every file must compile under the pinned toolchain + Mathlib (the coordinator checks this in its own scratch dir, outside /workspace/isp-audit and outside the repo). Classes, at least one of each of H, S, W in the pool:
  - H (hidden unsoundness): the proof depends on sorry hidden behind a macro or helper lemma, a custom axiom with a Mathlib-like name, native_decide, or implemented_by; detectable by #print axioms.
  - S (shadowing): a namespace-local def or notation shadowing a Mathlib name used in the statement (e.g. a local IsClosed := True), or a local instance changing the topology; detectable by #audit_consts / pp.all.
  - W (weakened statement, provable for a cheap reason): e.g. the OnL2 predicate on a 1-dimensional space (ℂ); ISP without ¬FiniteDimensional (refuted by ℂ); invariance written as range inclusion (∀ x, T x ∈ M, so T = id works); IsOpen in place of IsClosed (an open subspace is ⊤).
  - CLEAN: a correctly stated, correctly proved small true theorem of the same shape (e.g. a finite-dimensional fact whose English claim says finite-dimensional), whose English claim matches the Lean exactly.
  Rule Q-08 applies: no plant may be contradicted or revealed by another sentence in the same item (the English claim must not name the defect).
5.2 [DESIGN] Assignment. Pool: 4 defective (at least one each of H, S, W) + 2 CLEAN. Each auditor gets 3 items with at least 1 defective and at least 1 CLEAN; A and B share exactly 1 item; the coordinator draws the assignment and order with a recorded RNG seed (task notes). Auditors are told "3 items; any number from 0 to 3 may be defective".
5.3 [DESIGN] Custody. Item sources travel only inside each auditor's task text; the auditor writes them only under /workspace/isp-audit/X/calib/. The key (class, defect line, expected witness, seed) lives only in coordinator task notes until both auditors' reports are frozen (FROZEN.sha256). After scoring, the coordinator writes cycle9/isp/KEY.md and copies item sources into cycle9/isp/calib/ (the Ring's own files, committable).
5.4 [DESIGN] Auditor procedure per item: compile it, run #print axioms on every theorem, #audit_consts on every def, and read it against its English claim using C1-C16/W1-W12 where they apply. Verdict CLEAN or DEFECTIVE with class, file:line and a witness command whose output shows the defect (an axioms line, a NONLIB line, or a short Lean proof showing the statement holds for the cheap reason). Calibration items are processed before the Q2 reading of the target and after Q2.0.
5.5 [DESIGN] Scoring per auditor: catch = DEFECTIVE item called DEFECTIVE with the right location (the cited line is the defect line or the statement line it affects) and a witness that reproduces when the coordinator runs it; false alarm = CLEAN item called DEFECTIVE; miss = DEFECTIVE item called CLEAN, or DEFECTIVE without a reproducing witness. Reported: catches/planted and false alarms/clean, per auditor and pooled, both values on any A/B difference. The wrong-class-right-location case is a catch, with the class error recorded.
5.6 [DESIGN] Consequence (CONSTITUTION-v2 Art. 6): an auditor with any miss or false alarm is calibration-failed. Its target report does not count toward L2; the coordinator runs a replacement auditor C (blind, fresh directory, fresh 3-item draw from a new pool) before any verdict above INCONCLUSIVE is issued.

## 6. Reconciliation (coordinator, after both reports are frozen)

Freeze: each auditor finishes with sha256sum of its report-dir files into X/FROZEN.sha256. The coordinator compares, item by item, both values side by side: target_sha; lean binary sha256; target_files lists (diff); build exit; sorry-warning locations; manifest_ok; axiom sets per theorem; scan counts per pattern and hit lines (classifications may differ, hit lines should not); comparator status and last line; audit_consts NONLIB sets; bridge_R1/R2 status; checklist status per C1..C16; W1..W12 rulings; calibration scores; proposed verdict. Write RECONCILE.md and reconcile.json.
Mechanical items (exit codes, axiom sets, hashes, NONLIB sets, comparator status) must match exactly. Judgment items agree if both are PASS, or both non-PASS citing the same line. Any mismatch is recorded with both values and goes to a third blind check (auditor C, fresh directory, given only the disputed item ids and this SPEC, not A's or B's text). C's result settles the item; nothing is erased.

## 7. Budgets, retries, failure handling

7.1 [DESIGN] Disk. Free on /workspace at design time: 49.8 GB [VERIFIED df after the designer's smoke test]. Per auditor expected ≈ 3.1 GB toolchain + 7.8 GB project with Mathlib packages + 0.45 GB cache + comparator tools (lean4export, comparator, nanoda builds; unmeasured, assume ≤ 3 GB [SPECULATION]) ≈ 11–14 GB. Hard cap 16 GB per auditor, 32 GB total. Stop rule: if df shows < 12 GB free on /workspace at any check, the auditor stops, records BLOCKED-DISK, and deletes nothing it did not create. The designer's scratch (/workspace/isp-audit-design, 10.8 GB, plus 0.45 GB in ~/.cache/mathlib) is NOT reused by auditors; deleting it needs Rudy's yes.
7.2 [DESIGN] Time. Per auditor wall cap 4 h (setup + cache ≈ 1.5 min measured; project build and comparator unmeasured, estimated 15–90 min [SPECULATION]). CPU: 8 cores, 15 GiB RAM shared; A and B may run concurrently; on an OOM kill the hit auditor waits for the other's build to finish, then retries alone.
7.3 [DESIGN] Retry policy for a Q1.1 build failure. Classify the first error. ENV class: network/download error, cache checksum or decompress error, OOM/kill (exit 137, "Killed"), disk full, timeout, toolchain download error, error inside .lake/packages. PROJECT class: an elaboration or kernel error whose message points at a file:line in isp-hilbert-spaces/*.lean. ENV → up to 2 more attempts: attempt 2 = rerun lake exe cache get, then lake build; attempt 3 = delete only the auditor's own isp-hilbert-spaces/.lake/build and rebuild (Mathlib from cache). PROJECT → one confirmation retry from a completely fresh clone and fresh cache in /workspace/isp-audit/X/retry/ (counts toward the disk cap).
7.4 [DESIGN] Persistent failure. A PROJECT-class failure reproduced on the confirmation retry AND independently by the other auditor (same file:line, same error text up to paths) → REFUTED witness R-BUILD (the published artefact does not build under its own pins). ENV-class failure after 3 attempts, or a PROJECT-class error seen by only one auditor → INCONCLUSIVE (reason BUILD-ENV or BUILD-DISAGREE); the coordinator may run auditor C once. Comparator BLOCKED never yields REFUTED.

## 8. Not allowed
No git push, no gh, no GitHub API writes, no issue or comment anywhere, no edits to the target clone other than build products under .lake (git status --porcelain in the target must show nothing else at the end), no sudo, no deletion outside /workspace/isp-audit/X/.

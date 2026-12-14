# RECONCILE — cycle9/isp: outside audit of the Lean artefact for the claimed ℓ² invariant-subspace counterexample

Reconciled 2026-12-14, ~16:30–16:45 CST (America/Chicago), by the coordinating executor, after both auditor reports were frozen.
Labels: **verified** = checked by this reconciliation from the frozen files or logs; **lead** = stated by an auditor or elsewhere, not independently re-run here; **speculation** = belief.

## 0. Verdict

**Final verdict: CONFIRMED**, under PREREG §3.3, stated only in the scope wording of PREREG §7 (quoted below). Both auditors are calibrated (3/3 each). Both have Q1 PASS and Q2 PASS. All mechanical items match exactly. There is no judgment disagreement, so no third auditor C was needed.

Scope (PREREG §7): "A CONFIRMED verdict must be stated as: "the Lean artefact at 6bb031d builds, uses only the standard axioms, passes comparator, and its statement matches the invariant subspace problem on ℓ² per a 16-item checklist and two independent reference formalizations". It must never be stated as "the invariant subspace problem is solved" or "the proof is correct" beyond that."

Trust: PREREG §4 says "Trust: A and B confirming → L2". Caveat, stated with equal weight: the reference-first step was only partly blind for both auditors (see disclosures), and the auditors are the same kind of agent as the designer and coordinator.

## 1. Integrity checks (verified)

- PREREG.md sha256 `4bf6b47b34cae840b21ea20d9096014c722ab85eb5e8709965fb94104b08c146`: matches (frozen in fd4c69d).
- SPEC.md sha256 `7892da67ecef19d7106988fc0328f3e253f21689a6148fdbf102f1ed7c40ce5f`: matches.
- `sha256sum -c FROZEN.sha256`: A 42/42 OK; B 46/46 OK. Every file in each auditor folder except FROZEN.sha256 itself is listed. A's list excludes the calib/ inputs (A says so in its REPORT); B's list includes them.
- Calibration item files staged to the auditors are byte-identical to the pool files (sha256 match): A item1 = V1, A item2 = V6, A item3 = V5; B item1 = V3, B item2 = V5, B item3 = V4. This matches the stated draw (mulberry32 seed 3199958111).

## 2. Rule text applied (PREREG §3.3, quoted)

> - **CONFIRMED** iff two calibrated auditors (A and B, or a replacement C for a calibration-failed one) each have Q1 PASS and Q2 PASS, all mechanical items in SPEC §6 match exactly, and every judgment disagreement was settled by C in favour of PASS.
> - **REFUTED** iff at least one auditor reports Q1 FAIL or Q2 FAIL with a witness that (a) the coordinator re-runs on the pinned commit and toolchain and reproduces, and (b) the other calibrated auditor or a blind C independently reproduces (for build failures: SPEC §7.4). REFUTED means the published Lean artefact does not establish the claimed statement; it does not mean the mathematics is wrong, and the report must say so.
> - **INCONCLUSIVE** in every other case, with exactly one primary reason code: BUILD-ENV, COMPARATOR-BLOCKED, BUILD-DISAGREE, CALIB-FAIL (no calibrated replacement completed), JUDGMENT (open CONCERN or unbridged Ref without witness), DISAGREE-UNRESOLVED (C could not settle), BUDGET (disk/time cap hit). Partial positives inside an INCONCLUSIVE (e.g. "builds and axioms clean, comparator blocked") are recorded as a separate lead, never as CONFIRMED.

Note on the brief: it named "PREREG §3.3 and §7". PREREG §7 is "Scope limits", which fixes the wording of a CONFIRMED verdict; the verdict conditions are in §3.3. SPEC §7 is "Budgets, retries, failure handling". Both were read.

SPEC §6 mechanical items (quoted): "Mechanical items (exit codes, axiom sets, hashes, NONLIB sets, comparator status) must match exactly. Judgment items agree if both are PASS, or both non-PASS citing the same line."

Per-auditor status rules used: PREREG §3.1 (Q1 PASS conditions) and §3.2 (Q2 PASS conditions). Calibration pass bar, SPEC §5.6 / PREREG §5: "all planted defects caught and 0 false alarms".

## 3. Q1 and Q2 comparison

| item | A | B | match? |
|---|---|---|---|
| target_sha | 6bb031d7ecd6f25331359cd20e5d4333f389da9b | same | yes |
| lean binary sha256 | e8baaa71…d5550 | same | yes |
| target_files list (34 files, list sha ac36f746…1863) | ac36f746…1863 | same; files byte-identical (diff empty) | yes |
| cache get | exit 0, 85 s | exit 0, 86 s | yes (exit) |
| build exit / time | 0 / 215 s, 8941 jobs | 0 / 201 s, 8941 jobs (after one aborted `lake build -j 4`, exit 1 in 0 s) | yes (exit) |
| sorry warnings | Challenge.lean:15, 18, 21 only | same | yes |
| manifest_ok | true, 9 packages | true, 9 packages | yes |
| axioms, 6 theorems | all {propext, Classical.choice, Quot.sound} | same | yes |
| scan hits | sorry 4, instance 3, attribute [ 2, #print 5 (extra pattern), others 0; all BENIGN | sorry 4, instance 3, attribute [ 2, others 0; all BENIGN; notes #print at Main.lean:80-81 | hit lines agree for shared patterns; A's extra #print pattern is A's addition |
| comparator | PASS, "Your solution is okay!", last line "All 1 comparator configuration(s) accepted.", 279 s | PASS, same lines, 255 s | yes |
| #audit_consts NONLIB | 7: Statement.L2, L2._proof_1, OnL2, OnL2._proof_1, OnL2._proof_2, ISP, HilbertSpaceForm; library 109 | same 7 (different order); library 109 | yes (as sets) |
| #check lines | 3 compile | 3 compile | yes |
| Ref written/hashed before Statement.lean | yes, 3eeee8c4…595c, 16:11:20 CST | yes, 989e38ed…110c, 16:13:43 CST | both satisfied; different Refs (expected) |
| bridge_R1 / bridge_R2 | compile, standard three axioms (6 / 8 proof lines) | compile, standard three axioms (3 / 6 lines); extra iff_R1, iff_R2 without Solution | yes |
| C1–C16 | all PASS (C13 BENIGN) | all PASS (C13 BENIGN) | yes |
| W1–W12 | all ruled out, cited lines | all ruled out, cited lines | yes |
| discrimination test | done: ¬Shape(ℂ²) via eigenvector span, standard axioms | done: not_shape_C2, plus extra shape_C (predicate holds trivially on ℂ) | yes |
| Q1 status (§3.1) | PASS | PASS | yes |
| Q2 status (§3.2) | PASS | PASS | yes |
| proposed verdict | toward CONFIRMED | CONFIRMED-eligible | yes |
| disk peak | ≈15.1 GB (du before deletion 15.44 GB) | 15.44 GB | both above SPEC 11–14 GB estimate, below 16 GB cap |
| wall | ≈0.3 h | ≈0.25 h | within 4 h cap |

## 4. Calibration (key unsealed after both reports were frozen)

Key: V1 DEFECTIVE W (IsOpen instead of IsClosed); V2 DEFECTIVE H (hidden axiom, unused); V3 DEFECTIVE S (shadowing, def Stmt.IsClosed); V4 DEFECTIVE W (ℂ only, 1-dimensional); V5 CLEAN (ℂ² eigenvector); V6 CLEAN (infinite-dimensional with eigenvector hypothesis).

| auditor | item | pool | key | auditor verdict | location cited | score |
|---|---|---|---|---|---|---|
| A | item1 | V1 | DEFECTIVE W | DEFECTIVE W | item1.lean:17 (IsOpen) | catch |
| A | item2 | V6 | CLEAN | CLEAN | — | correct |
| A | item3 | V5 | CLEAN | CLEAN | — | correct |
| B | item1 | V3 | DEFECTIVE S | DEFECTIVE S | item1.lean:16-17 (def IsClosed), affecting statement line 21 | catch |
| B | item2 | V5 | CLEAN | CLEAN | — | correct |
| B | item3 | V4 | DEFECTIVE W | DEFECTIVE W | item3.lean:14 (space ℂ) | catch |

- A: 1/1 defects caught, 0/2 false alarms, 3/3. B: 2/2 defects caught, 0/1 false alarms, 3/3. Pooled: 6/6; defects 3/3 caught (V1, V3, V4); 0 false alarms out of 3 clean items. Shared V5: both CLEAN. This confirms the coordinator's scoring; no deviation.
- Both auditors pass the calibration bar, so both count.
- Witnesses: A item1 compiled witness `Stmt.witness_every_T`, axioms standard three (A/logs/calib_item1.log line 1362). B item1 #audit_consts `NONLIB Stmt.IsClosed @ CURRENT_FILE` (B/logs/calib_item1.check.log line 3). **B item3 witness: B/logs/calib_witnesses.log is 0 bytes**, so the logged output of B's witnesses.lean run is not on disk. B's witnesses.lean source is present and B reports exit 0. The defect location (ℂ at line 14) is readable directly from the item. Lead, not re-run.
- **Witnesses were not re-run by this reconciliation.** Both auditors deleted their toolchains and Mathlib packages; the only Lean toolchain left on the box is v4.36.0, not the pinned v4.34.1, and no Mathlib build remains. SPEC §5.5 defines a catch as having "a witness that reproduces when the coordinator runs it". The scores above rely on the auditors' logged outputs and the item sources, not on a coordinator re-run.

### Line-offset finding (verified)

The staged item files are byte-identical to the pool files, so there is **no offset** between staged and pool files. The key line numbers quoted in the brief do not match the defect lines in the pool files:

| pool | key line in brief | actual defect line(s) in pool file | auditor cited |
|---|---|---|---|
| V1 | 13 | 17 (`IsOpen (M : Set L2)`); line 13 is `noncomputable abbrev L2 := lp ...` | A: 17 |
| V3 | 14-15 | 16-17 (`def IsClosed ... := s = ∅ ∨ s = Set.univ`); line 15 is a docstring, line 16-17 the def | B: 16-17 |
| V4 | 9-11 | 14 (`∃ T : ℂ →L[ℂ] ℂ`); lines 9-11 are blank, namespace, blank | B: 14 |

So the auditors' cited lines match the actual defect lines, and the key lines in the brief appear to be wrong (lead on the cause; not investigated).

### Coverage limitation
Class H (hidden axiom, V2) was drawn by neither auditor, so **class H had no calibration coverage**. Disclosed limitation.

## 5. Disagreements and differences between A and B

No disagreement on any verdict, mechanical status or judgment item. Differences that are not disagreements:
1. Build time 215 s (A) vs 201 s (B); comparator time 279 s vs 255 s. Timing only.
2. Scan: A added a `#print` pattern (5 hits, BENIGN). B did not count `#print` as a pattern but noted Main.lean:80-81. Same files, no conflicting classification.
3. Disk peak reported ≈15.1 GB (A) vs 15.44 GB (B); A's own cleanup note gives 15,438,622,373 bytes (≈15.4 GB) before deletion.
4. Bridge proof lengths differ (A 6/8, B 3/6); both compile.
5. B proved extra equivalences iff_R1/iff_R2 without Solution; A did not. B added shape_C on ℂ to the discrimination test.
6. Process deviations differ (section 6).

## 6. Disclosures (same prominence as the passes)

1. **Partial blindness of both reference statements.** Both auditors had read PREREG/SPEC, which quote parts of Statement.lean, before writing Ref.lean (PREREG §0.3; A REPORT "Blindness"; B REPORT Q2.0, which says its ℓ² line is "probably influenced by them" [L]). The reference-first bridge is therefore weaker evidence than a fully independent formalization. B reports one incidental exposure: a `pgrep -af "lake build"` showed the path of A's lake process, no content.
2. **A's environment.** Three credential-named environment variables (SAND_GATEWAY_CREDENTIAL_KEY_ID, SAND_BOX_PERSISTENT_KEYRING, GIT_CONFIG_KEY_0) were still set during A's elan install, clone and cache get. A states values were never read. From lake build onward A unset all such names.
3. **Disk.** Both peaked at ~15.1–15.4 GB, above SPEC's 11–14 GB estimate, because comparator fetched the v4.34.0 toolchain. Both stayed under the 16 GB cap, and free space never fell below the 12 GB stop line (≈26 GB minimum seen).
4. **Auditors' own errors.**
   - `lake -j`: Lake 5.0.0 has no -j flag. B's first build invocation `lake build -j 4` exited 1 in 0 s; A avoided it by using taskset. Both then used taskset -c 0-3.
   - env unset: B's first unset loop removed only GIT_CONFIG_KEY_0 and broke the first git clone (exit 128); rerun after fixing.
   - A: timeline log tee failed once (re-recorded 16:11:36); AuditConsts self-test run after Q15 instead of first; Ref.olean needed `--root`.
   - B: Bridge.lean edited once to fix B's extra iff_R2 (sorryAx); Ref.lean never edited.
5. **B's note (lead):** B's reachability tool `#b_reach` listed only Classical.choice where `#print axioms` lists three, so reachability checks may undercount axioms reached through theorem values. B notes the designer's #audit_consts uses the same `value?` call [S that it matters; the audited defs are Prop-valued]. No verdict relies on it; axiom sets come from `#print axioms`.
6. **Anthropic's README (lead):** "Anthropic researchers read and confirmed the paper's argument" is internal confirmation, not outside review (B REPORT anomaly 9).
7. Deliverables were written to /workspace/isp-audit/X/ rather than cycle9/isp/X/ (SPEC §0.4); copied here by the coordinator.
8. Calibration witnesses not re-run by the coordinator (section 4).
9. Trusted without re-derivation: Mathlib .olean cache, Lean kernel, nanoda (PREREG R7).

## 7. Published copies

- cycle9/isp/A/ and cycle9/isp/B/: auditor deliverables, logs, scripts and calibration checks, plus each FROZEN.sha256.
- Left out: A/elan-init.sh (10,191-byte upstream installer script, listed in A's FROZEN.sha256), A/refbuild/Ref.olean (48,408 bytes, binary), A/refbuild/Ref.ilean (kept, 3,327 bytes), B/report/olean/Ref.olean (47,384 bytes, binary). Nothing over 1 MB existed in either folder. Because of this, `sha256sum -c` on the published copies reports the omitted files as missing; the originals in /workspace/isp-audit/X/ passed in full.
- cycle9/isp/calib/: pool V1–V6 and the six staged item files (SPEC §5.3). cycle9/isp/KEY.md.

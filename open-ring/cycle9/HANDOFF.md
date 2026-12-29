# Open Ring — HANDOFF (cycle 9)

Written: Monday 2026-12-14, ~4:05 PM CT (America/Chicago), so that other people or agents can continue the Ring's work if usage runs out.
Usage context: 76% of the weekly limit used; it resets Sunday, Dec 20, 2026.

Labels used below: **verified** = checked on the box or at the source while writing this file; **lead** = reported by another file or agent, not re-checked here; **speculation** = belief or estimate.

## 1. Purpose

Rudy's new direction for the Ring (2026-12-14): **audit unverified outside research claims**, using preregistration, blind duplicates and planted-error calibration. The goal is to add independent checking to claims that nobody has digested yet, and to report negatives as prominently as positives. Earlier internal work (calibration batches calib4–calib7, exp1v5, cycle8/outside) stays as it is and is the calibration baseline for the checkers.

## 2. Scout shortlist (cycle 9)

Full file: `cycle9/scouting/SHORTLIST.md` (committed with this handoff; sha256 `6f70854e366b4130478e3e694097487a49feebcf984df9e169f5ca87445e25a3`, verified).
`cycle9/scouting/scratch/` is third-party data (a copy of teorth problems.yaml) and is **not** committed.

Priority = 2×value + feasibility + checkability (max 20), from the scout. Scores are the scout's, not audited.

| Rank | Cand. | Candidate | Priority | Primary links |
|---|---|---|---|---|
| 1 | 1 | Invariant subspace counterexample on ℓ² (Anthropic, 2 Dec 2026): Lean rebuild + statement-fidelity audit | 18 | https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces |
| 2 | 2 | Erdős "open (Lean)" statement-fidelity audit (63 undigested Lean claims; pilot on ≤10) | 17 | https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml · https://github.com/google-deepmind/formal-conjectures · https://www.erdosproblems.com/ |
| 3 | 5 | Chowla cosine counterexample (Erdős #510): Lean rebuild + fidelity | 15 | https://github.com/shengtongz/chowla-cosine-counterexample · https://www.erdosproblems.com/510 |
| 4 | 6 | Lonely runner, 8–10 runners: independent re-implementation (partial scope) | 15 | https://arxiv.org/abs/2509.14111 · https://gite.lirmm.fr/mrosenfeld/the-lonely-runner-conjecture · https://github.com/t-tanupat/nine-and-ten-lonely-runners |
| 5 | 4 | Wide-binary gravity test: provenance audit + frozen-cut re-analysis | 14 | https://arxiv.org/abs/2607.14450 · https://arxiv.org/abs/2608.24556 · https://github.com/HBoufourou/paperI-wide-binaries/blob/main/CORRECTION.md |
| 6 | 3 | CatWISE quasar dipole: independent reproduction and robustness test | 14 | https://arxiv.org/abs/2009.14826 · https://doi.org/10.3847/1538-4357/ae6588 · https://arxiv.org/abs/2602.05070 |
| 7 | 9 | Finish and blind-duplicate the Ring's own SLE d_f spin-glass test (physics_open/conjecture) | 14 | https://arxiv.org/abs/1710.01670 · local: `/workspace/physics_open/conjecture/` |
| 8 | 7 | OEIS new-term second implementations (123 terms, 7 sequences) | 14 | https://github.com/Leo-Y-Zhang/OEISHeadroom · https://oeis.org/A319381 |
| 9 | 10 | AlphaEvolve construction re-verification (exact arithmetic) | 14 | https://github.com/google-deepmind/alphaevolve_results · https://arxiv.org/abs/2506.13131 |
| 10 | 8 | Erdős #647 bound reproduction to 1e12 | 13 | https://www.erdosproblems.com/647 · https://github.com/teorth/erdosproblems/issues/342 · https://github.com/Sanexxxx777/erdos-computational-bounds |

Scout's recommended top 3 (lead, scout's judgement): cand. 1 (ISP), cand. 2 (Erdős fidelity pilot), cand. 3 (CatWISE), choosing CatWISE over Chowla for diversity so one Lean-toolchain failure cannot sink the whole program; Chowla is the first alternate.
Scout caveats (lead): the scout got HTTP 403 from zenodo.org with curl and a webFetch timeout, but the CatWISE designer later fetched the Zenodo API and all 5 files (see item 4). The scout also flags that erdosproblems.com/510 says #510 is answered "no" while the teorth problems.yaml still lists it "open".

## 3. Five active work items

Paths are relative to the repo's `open-ring/` folder (in the working copy, `/workspace/open-ring/`).

### 3.1 ISP Lean audit — DONE: verdict CONFIRMED (PREREG §7 scope only), ledger L-20261214-0013 (lead, L2), published in the commit that adds cycle9/isp/RECONCILE.md
- Superseded heading (kept visible): `3.1 ISP Lean audit — PREREG frozen at sha256 4bf6b47b34cae840b21ea20d9096014c722ab85eb5e8709965fb94104b08c146; auditors not yet started`
- Result: both blind auditors calibrated 3/3; A and B both Q1 PASS and Q2 PASS; mechanical items match; no judgment disagreement. Reconciliation: `cycle9/isp/RECONCILE.md`; key: `cycle9/isp/KEY.md`. Limits: class H had no calibration coverage; both reference statements only partly blind; calibration witnesses not re-run by the coordinator.
- Target: https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces
- Questions: does it build with only the standard axioms and no `sorry`, and is the statement faithful to the problem?
- Output directory: `cycle9/isp/`
- State on the box (verified by file listing): `PREREG.md` (sha256 4bf6b47b…c146), `SPEC.md` (sha256 7892da67…ce5f), `tools/AuditConsts.lean`, `tools/AuditConsts_selftest.lean`, `design/feasibility_log.txt`. These are committed in freeze commit fd4c69d ("cycle9/isp: freeze PREREG"), which follows this handoff. The designer's own scratch `/workspace/isp-audit-design/` is not committed.
- Next steps: launch two blind auditors A and B (auditor directories `/workspace/isp-audit/X/` and `cycle9/isp/X/`, per SPEC 0.4); they follow SPEC commands, including running target builds with tokens unset (PREREG 6.4). No results and no verdicts exist yet.

### 3.2 Erdős "open (Lean)" statement-fidelity pilot (RIN-24) — FINAL, outcome LEAD: 0 of 10 real items reconciled FAITHFUL at L2 under the coordinator Ring's literal rule; ledger L-20261229-0002 (correction of L-20261214-0015, itself an update of L-20261214-0014)
- Superseded heading (2026-12-29, kept visible; wrong attribution): 3.2 Erdős "open (Lean)" statement-fidelity pilot (RIN-24) — FINAL, outcome LEAD: 0 of 10 real items reconciled FAITHFUL at L2 under the owner's literal rule; ledger L-20261214-0015 (update of L-20261214-0014)
- Superseded heading (kept visible): `3.2 Erdős "open (Lean)" statement-fidelity pilot (RIN-24) — DONE, outcome LEAD (no final headline; third auditor C required, not run), ledger L-20261214-0014, published in the commit that adds cycle9/erdos_fidelity/RECONCILE.md`
- Final result (RECONCILE.md, appended section "UPDATE 2026-12-14", corrected 2026-12-29): the coordinator Ring chose to count the 973 plant as valid (Rudy has not ruled on it). A, B and C each caught 2/3 plants (970, 486) and missed 973, which is mathematically invalid as a plant (equivalent to its original). Under PREREG s7 the FAITHFUL votes of A and B are not counted; the rules do not say what a miss by C does, and I treated C's FAITHFUL votes as not counted. Third auditor C ran: 655 is A UNCLEAR, B FAITHFUL, C FAITHFUL, and stays unresolved (no majority of counted votes). 604: C said UNFAITHFUL because the page's second question is not in the packet, but the pinned file formalises it as `erdos_604.variants.sqrt_log`, which SPEC s2.3d deleted: a packet-construction error, not a formal-conjectures defect. The other 8 items (172, 254, 394, 520, 550, 689, 769, 1150) were FAITHFUL for A, B and C but have no counted vote. H1 = 0/10 reconciled FAITHFUL at L2. Stage 2 (linkage) was not run.
- Superseded final-result line (2026-12-29, kept visible; wrong attribution): Final result (RECONCILE.md, appended section "UPDATE 2026-12-14"): the owner ruled that the 973 plant counts as valid. A, B and C each caught 2/3 plants (970, 486) and missed 973, which is mathematically invalid as a plant (equivalent to its original). Under PREREG s7 the FAITHFUL votes of A and B are not counted; the rules do not say what a miss by C does, and I treated C's FAITHFUL votes as not counted. Third auditor C ran: 655 is A UNCLEAR, B FAITHFUL, C FAITHFUL, and stays unresolved (no majority of counted votes). 604: C said UNFAITHFUL because the page's second question is not in the packet, but the pinned file formalises it as `erdos_604.variants.sqrt_log`, which SPEC s2.3d deleted: a packet-construction error, not a formal-conjectures defect. The other 8 items (172, 254, 394, 520, 550, 689, 769, 1150) were FAITHFUL for A, B and C but have no counted vote. H1 = 0/10 reconciled FAITHFUL at L2. Stage 2 (linkage) was not run.
- Superseded heading (kept visible): `3.2 Erdős "open (Lean)" statement-fidelity pilot (RIN-24) — NEXT; PREREG frozen; auditors not yet started; still queued, not started`
- Result: 10 real items audited by blind A and B (reading only, no Lean compiled, about 0.7 minutes per item): 9 AGREED FAITHFUL (172, 254, 394, 520, 550, 604, 689, 769, 1150), 0 UNFAITHFUL, 1 DISPUTED (655: A UNCLEAR, B FAITHFUL; C required, not run). Calibration: both auditors caught 970 and 486 and missed 973; the 973 plant is mathematically equivalent to its original (the n=2 case is absorbed by a smaller C, verified), so the scores are 2/3 each if it counts and 2/2 each if it is void; the PREREG/SPEC do not say how to score an invalid plant, so the outcome is a lead. Under the literal scoring both auditors' FAITHFUL votes would not count and C must re-audit all 10. Reconciliation: `cycle9/erdos_fidelity/RECONCILE.md`; key: `cycle9/erdos_fidelity/KEY.md`; data: `reconcile.json`.
- Limits: both auditors saw the PREREG (plant types, 655 flag, sample list) so the five calibration packets were identifiable; the 973 plant was not verified to change truth conditions; no MANIFEST.sha256 was found by the coordinator; the calibration pool and packets are not published (third-party text, PREREG s9).
- Target: the 63 problems in state "open (Lean)" in https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml, compared with the formal statements in https://github.com/google-deepmind/formal-conjectures; pilot n ≤ 10, seeded sample (seed 20261214 in `select_sample.py`).
- Output directory: `cycle9/erdos_fidelity/`
- State on the box (verified): `select_sample.py` and a `work/` folder of downloaded pages, Lean files and pins. `work/` holds third-party copies and is not committed (`.gitignore` ignores `work/`).
- Frozen files: `PREREG.md` (sha256 38fec8c9167680c5bf6b9d9ae60870af8ff0ef946dfcee0831c18d293a8b1b9b), `SPEC.md` (sha256 d4183974dadd547ad0e558e134f588c4ad441e737c1c754c9dc352db61f310a5), `select_sample.py` (sha256 fe62f2d03c083438c606b0f9499e1834a1817457ca7ca7675d6c036c907f4143) and `.gitignore`, listed in `cycle9/erdos_fidelity/FROZEN.sha256`, committed in "cycle9/erdos_fidelity: freeze PREREG".
- Superseded next-steps line (kept visible): `Next steps: run two blind readers under the frozen PREREG and SPEC. No results and no verdicts exist yet.`
- Superseded next-steps line (kept visible): `Next steps for this item: a third auditor C is required for 655 (and, under the literal calibration scoring, for all 10 items) and was not run; the owner must rule how to score the invalid 973 plant (RECONCILE.md section 3.2). Stage 2 (linkage) was not run.`
- Corrections 2026-12-29 (ledger L-20261229-0002, lead; appended CORRECTION section in `cycle9/erdos_fidelity/RECONCILE.md`):
  - The earlier text called the literal-rule choice the "owner's ruling" or "owner's choice". That is wrong. The coordinator, Ring, made it; Rudy has not ruled on it (lead, coordinator's report). The same old wording remains in the historical Erdős RECONCILE text, in the `owner_ruling` field of `reconcile.json`, and in the unedited ledger line L-20261214-0015 (verified that these texts exist); all are superseded by this correction.
  - Auditor C was not fully blind (lead, coordinator's report). C started with the coordinator's earlier chat messages, including the 2026-12-14 4:38 PM CT message saying 3 of the 5 calibration items carried planted defects and that one planted item is stated in Lean as "no such constant exists" while the page only asks (this describes 973). C still marked 973 FAITHFUL (verified from the Erdős record), so the hint did not produce a catch, but C's blindness attestation is weaker than recorded.
  - Update 2026-12-29: the coordinator has now read these. No text identifying planted items was found in the readable opening context of Erdős auditor B or either calib5 checker, but both calib5 checkers were told that recomputation-only plants existed. See the update at the end of `erdos_fidelity/RECONCILE.md`. Superseded wording follows.
  - Not checked: the publisher could not read the transcripts of the three calib5 workers (sand-subagent-c2f4e8a3-ac20-c89b-1791-dfed7cea7f98, sand-subagent-a51aa275-77e9-34c4-b0b7-cc36b6665544, sand-subagent-6f13a583-f119-39ab-0c2d-809a4e9a0f37; one is the designer) or of Erdős auditor B (sand-subagent-ab23b77f-f48c-1d8f-f61b-feca7f3000d7). Whether their opening context revealed planted items is unknown.
  - No outcome changes: the Erdős pilot stays lead, 0 of 10 at L2.
- Next steps for this item: none pending for Stage 1 except the owner's decision on whether C's FAITHFUL votes count (RECONCILE.md, update section U2/U4). Stage 2 (linkage) was not run.

### 3.3 Chowla #510 status discrepancy (RIN-26) — NEXT (Erdős is final), not started — PREREG frozen (sha256 bd0e66a3…); note the claim is a non-constructive Lean proof with no explicit set, so Q1 is a certificate check, not a recomputation; auditors not yet started
- Target: https://github.com/shengtongz/chowla-cosine-counterexample
- Discrepancy: erdosproblems.com/510 says answered "no" with a formal proof; the teorth problems.yaml still lists #510 as "open" (scout, lead).
- Output directory: `cycle9/chowla510/`
- Frozen files: `PREREG.md` (sha256 bd0e66a35cf21985deac6f7e8b74b7f81c6681dfd550cfd4426cb18ae81eedc3) and `SPEC.md` (sha256 1880b666b717e1f86ca9bbbce9432208820c583eb9714b91ad48cbb6fc4e1bf4), listed in `cycle9/chowla510/FROZEN.sha256`, committed in the freeze commit "cycle9/chowla510: freeze PREREG". The designer's scratch `/workspace/chowla510_scratch/` is not committed.
- Earlier state: `PREREG.md` was labelled "DRAFT-FOR-FREEZE". It notes a premise correction: the claim is a pure existence theorem, so there is no explicit set and no numeric value to recompute.
- Next steps: run two blind auditors under the frozen PREREG and SPEC. No results and no verdicts exist yet.

### 3.4 CatWISE dipole re-analysis (RIN-25) — queued after Chowla, not started — PREREG frozen; auditors not yet started
- Dispute: 4.9σ (Secrest et al., https://arxiv.org/abs/2009.14826) vs 3.27–3.63σ (https://doi.org/10.3847/1538-4357/ae6588).
- **Correction:** the 3.27–3.63σ range comes from Bashir et al. 2026 (doi 10.3847/1538-4357/ae6588 = arXiv 2511.00822) only. Oayda & Lewis (arXiv 2602.05070) uses a different method and reports about 2× the CMB expectation, misaligned by about 3σ. Correction: the earlier HANDOFF.md dispute line (written by the coordinator) cited both papers next to the range; the scout's SHORTLIST.md correctly credited the range to the ApJ reassessment only. (Correction history: commit 40ed9d2 ended this note with "The scout's shortlist attributed the range to both papers." That sentence was wrong and is replaced by the sentence above.)
- Data: Zenodo 10.5281/zenodo.8303800 v3, CC BY 4.0, 5 files, 396.6 MB. **Do not commit the data.** Fetch it with curl from the zenodo.org file URLs:
  ```
  mkdir -p /workspace/open-ring-data/catwise/zenodo_8303800 && cd /workspace/open-ring-data/catwise/zenodo_8303800
  for f in catwise_agns_masked_final_w1lt16p5_alpha.fits MASKS_exclude_master_final.fits Generatecode.tar.gz Resultscode.tar.gz secrest+21_extra.tar.gz; do
    curl -L -o "$f" "https://zenodo.org/api/records/8303800/files/$f/content"
  done
  ```
  (The URL pattern is the standard Zenodo file API; lead, not re-tested while writing this.) Local copies already exist at that path (verified by listing). `design/CHECKSUMS.md` records md5 and sha256 for all 5 files, 5/5 md5 match with the Zenodo API (lead, designer's record).
- Output directory: `cycle9/catwise_dipole/`
- Frozen files: `PREREG.md` (sha256 936a511177637d0a204fc211958d3337b35405109cab821bb39deb82d922666c), `SPEC.md` (sha256 69497f3440124a9d989575ea56a4dd9ac657c18a53a698019fc29a5d13f151a8), `design/CHECKSUMS.md`, `design/smoke_test.py` and `design/smoke_log.txt`, listed in `cycle9/catwise_dipole/FROZEN.sha256`, committed in "cycle9/catwise_dipole: freeze PREREG". The smoke log says no catalog dipole was computed. Data files, tarballs and `/workspace/catwise_scratch` are not committed.
- Next steps: run two blind analysts under the frozen PREREG and SPEC. No results and no verdicts exist yet.

### 3.5 Reconciling the Ring's own physics_open conjecture result — published as lead in 5182940, with the 467-file data freeze
- Superseded heading (kept visible): `3.5 Reconciling the Ring's own physics_open conjecture result — IN PROGRESS: preregistration being designed, no results, no verdicts`
- Target: `/workspace/physics_open/conjecture/` (local). The unreconciled value is **D = −0.0005 ± 0.0058, labelled lead** (`results/summary.json`). REPORT.md in that folder still says "CHECKPOINT … no estimates computed", so the two disagree.
- **Correction (2026-12-14):** the `D = −0.0005 ± 0.0058 unreconciled lead` was a stale 11-28 interim check (about 5% of the data, 100 bootstrap replicas). The reconciled all-data value is D = −0.00085 ± 0.00539, H3 inconclusive (label: lead); see physics_open/conjecture/RECONCILE.md.
- Superseded original wording (kept visible): `The unreconciled value is **D = −0.0005 ± 0.0058, labelled lead**`. The original target line of this item (above the correction) is superseded by the correction; the item's heading and next steps were written before the reconciliation.
- Output directory: a cycle9 reconciliation folder to be chosen by the coordinator (none exists yet on the box).
- Next steps: compare what was preregistered (`PREREGISTRATION.md` there) with what was run, then blind-duplicate the analysis, reconcile, and record it in the ledger with the right label. Until then it is a lead, not a result.

### 3.6 calib8 internal calibration (Q-18) — DONE: calibration batches stop; catch rate treated as saturated AT THE CURRENT DIFFICULTY; ledger L-20261229-0001 (lead, L1)
- Published 2026-12-29 in `cycle9/calib8/`: packet, A/ and B/ outputs, SCORING.md, SHA256SUMS, KEY.md and RECONCILE.md.
- Result (verified): A caught 9/9 plants with 0/15 false alarms; B caught 9/9 with 0/15 false alarms. Each had 3/3 in each of the three classes. A and B agree on 24/24 verdicts. Missed plants: 0 for each checker. All hashes matched, and all 10 checker scripts reproduced their outputs byte for byte in a scratch copy. Every catch cites the actual error, so the rule fixed beforehand stops calibration batches at the current difficulty.
- Negative, C21 (verified): stated 50 infected node-steps, correct value 42. Both the designer's explanation (newly infected nodes transmit within the same step) and the checkers' explanation (counting before recovery) give 50 with the same stated final states. The designer's explanation is consistent with the data but not unique.
- Blindness, update 2026-12-29: checked by the coordinator from both full transcripts, no breach found. L-20261229-0003 (verified, L2) supersedes L-20261229-0001. Superseded wording follows.
- Negative, blindness: not checked. The publisher could not read the transcripts of calib8 checkers A or B. Their blindness rests on the coordinator's report (lead). Because of this, the ledger record is lead, L1, whereas calib7's L-20261214-0010 is verified, L2. If a later transcript check finds a breach, revisit the stopping decision with a new ledger record.
- Negative, designer (lead, coordinator's report): the designer deleted its own build and verification scripts, so the designer's build can't be re-run. Its report contained a truncated hash list with a placeholder; the on-disk SHA256SUMS was complete and matched 49/49 (verified).
- Limits: internal designer from the same agent family; fresh synthetic data, not project claims; 24 claims, not 30; per checker, one-sided 95% lower bound on catch rate 0.717 and upper bound on false-alarm rate 0.181; no pooled rate as headline; checkers took about 5 minutes each and are not independent of each other's model family; saturation says nothing about harder errors or real claims.
- Rule from 2026-12-29: blind checkers must be started without the coordinator's chat history.
- Still not started (2026-12-29): Chowla (RIN-26) and CatWISE (RIN-25).

## 4. Protocol every item follows

1. **Freeze and push the PREREG** before any run.
2. **Two blind auditors** (A and B) who never see each other's output. **From 2026-12-29, blind checkers must be started without the coordinator's chat history.**
3. **Planted calibration items**, with the key kept off disk until scoring.
4. **Reconcile** A and B (and the calibration score); report mismatches and negatives as prominently as agreements.
5. **Append to the ledger** with `python3 ledger.py add '<json>'` (from the `open-ring/` folder). The ledger is append-only. Labels: `lead`, `speculation` or `verified`. Outside confirmations are counted separately from internal ones.
6. **Push** (pull first, normal commit, never force-push).
7. **Report.**

Rules:
- No contacting outside authors and no commenting on outside repos without Rudy's approval.
- Don't touch the bounty files (`BOUNTY.md`, `bounty_packet/`); they belong to Muse.
- Don't commit third-party data: binaries, large JSONs, `sources/`, `scratch/`, `__pycache__`, downloaded catalogues.

## 5. Current state (verified 2026-12-14 ~4:05 PM CT)

- Ledger: **56 lines**, chain intact, head `3ab6c39612e2ffb1b28c454e58eb71d929772c4d688d8ce682b9c6b0bd71fe7f` (`python3 ledger.py verify`). Last record: L-20261214-0010 (calibration batch 7, verified, L2). The stage copy and `/workspace/open-ring/ledger.jsonl` were identical.
- Latest commits on `main` before this handoff:
  - `d6ebd0e` Cycle 8: calibration batch 7 (Q-17) scored: both blind checkers caught 9/9 plants, 0 false alarms, A=B 30/30; ledger L-20261214-0010; Q-17 done, Q-18 ready
  - `6c63a2b` Cycle 8: calibration batch 6 scored (L-20261214-0009)
  - (commits between them are marketing/site work by other agents)
- Calibration so far (2026-12-29, verified scores): calib6 10/10, calib7 9/9 and calib8 9/9 catches per checker, 0 false alarms; the miss threshold has not been found. Calibration batches stop; the catch rate is treated as saturated at the current difficulty only (see 3.6 for limits).
- Superseded calibration line (2026-12-29, kept visible): Calibration so far: calib6 10/10 and calib7 9/9 catches per checker, 0 false alarms; the miss threshold has not been found.
- QUEUE.md: Q-18 (calib8, adversarial limits test) is DONE (2026-12-29, L-20261229-0001). Calibration batches are stopped under Q-18.
- Superseded queue line (2026-12-29, kept visible): QUEUE.md: Q-18 (calib8, adversarial limits test) is READY. The daily cycle routine runs calib8 (Q-18) at about 8:12 AM CT.
- The five cycle 9 items have no results and no verdicts. None of them has a ledger record yet.

> Later update 2026-12-29: L-20261229-0003 was added, so the ledger has **64 lines**; run `python3 ledger.py verify` for the head. Superseded count follows.
>
> Update 2026-12-29: the ledger state above is the 2026-12-14 snapshot, kept as history. After the calib8 record and the Erdős correction, the ledger has **63 lines**, chain intact, head `62a9439cfb865d46ae177d60d24f8e9cc7fcf25521a7fb2bcceee34d8d80ef8b` (verified). Chowla (RIN-26) and CatWISE (RIN-25) are still not started.

## 6. How to resume

```
# 1. Get the repo (publish clone) and update it
cd /workspace/open-ring-publish/stage
git pull --rebase
cd open-ring

# 2. Check the ledger
python3 ledger.py verify          # expect: OK: N lines, chain intact, head <sha>
python3 ledger.py count
python3 ledger.py heads

# 3. See what is queued
cat QUEUE.md                      # Q-18 = calib8
cat cycle9/HANDOFF.md
cat cycle9/scouting/SHORTLIST.md

# 4. Per item: read the prereg and spec, check whether it is frozen (committed and pushed)
ls cycle9/isp cycle9/erdos_fidelity cycle9/chowla510 cycle9/catwise_dipole
git log --oneline -- cycle9/
sha256sum cycle9/isp/PREREG.md cycle9/isp/SPEC.md   # expect 4bf6b47b…c146 and 7892da67…ce5f

# 5. Working copy on the box (may be ahead of the published repo for in-progress drafts)
ls /workspace/open-ring/cycle9/

# 6. Append a ledger record (append-only; see LEDGER-FORMAT.md for fields)
python3 ledger.py add '<json record>'
python3 ledger.py verify

# 7. Publish
git add <files>                   # never bounty files, data, scratch/, sources/, __pycache__
git -c user.name=RudyRH247 -c user.email=RudyRH247@users.noreply.github.com commit -m "<message>"
git pull --rebase && git push     # never force-push
git rev-parse HEAD origin/main    # must match
```

Key files: `CONSTITUTION-v2.md` (rules), `LEDGER-FORMAT.md` (record format), `QUEUE.md`, `ledger.jsonl`, `cycle8/calib6/` and `cycle8/calib7/` (calibration examples with KEY.md and SCORE.md).

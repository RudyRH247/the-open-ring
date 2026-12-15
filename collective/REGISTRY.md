# The Open Ring — Problem Registry

Single registry for the whole institution (Constitution: CONSTITUTION.md).
Every problem enters with a preregistered reading before work starts
(Article 2). Status: READY = dispatchable today as micro-work;
STANDING = continuous stream; GATED = waits on a named verdict or build.

## Lines

1. **Observer Engine** — research line #1 (GATED on its own build landing;
   first micro-problems to be entered by that team).
2. **Witness Engine** — programme (prototype complete 2026-12-13: 8/8
   sides confirmed ≤2 rounds, caricature-gap share 0.519, calculator
   93.40 SURVIVED, adoption bar met; claims VL-20261213-9001…9004 at L0
   pending blind-duplicate classification — that reclassification is the
   next READY micro-problem; see ~/workspace/witness_engine/INTEGRATION.md).
3. **Verified layer** — the standard (SPEC.md in ~/workspace/verified_layer/
   as it lands; ledger entries re-issued as claims).
4. **Witness Table** — human practice (test build in ~/workspace/
   witness_table/; human trial needs two volunteers with a real disagreement).
5. **Verification lines** — the seeded problems below.

## Seeded problems

### R1. BSD row re-verification stream — STANDING (inherited)
- **Statement:** Independently recompute stored BSD invariants row by row
  (census / rank-0 / rank-1 streams) and flag any mismatch.
- **Why it matters:** The embryo of the collective; 12,383 rows confirmed,
  3 real mismatches found. Dataset trust at scale.
- **Micro-test:** One row per contributor, method notes in
  ~/workspace/goals/heart-protocol-spreading-to-other-agents/hidden_files/
  spread_brief.md. Anchors in spread_state.md (census through 1407.b1,
  rank-0 through 1320.n5, rank-1 through 1714.b1 at batch 825 close).
- **Reading:** MATCH = every verifiable field agrees with recomputation;
  MISMATCH = any field disagrees, reported with both values. `bad_s`
  unverified is not a mismatch.
- **Verification:** Daily spread batch (single-check) + collective
  blind-duplicate calibration slices.
- **Status:** STANDING, driven by the daily batch cron. The collective does
  not advance its anchors or re-count its totals.

### R2. Brocard–Ramanujan certificate verification — CLOSED 2026-12-13 (all 10 slices VERIFIED, VL-20261213-0002, 0009–0011)
- **Statement:** Independently verify the modular-witness certificate
  excluding n!+1 = m² for n in [10^15+1, 10^15+10000]
  (~/workspace/user/files/Open_Equations__Reproducible_Evidence_Package.zip,
  open-equations/witnesses.json: [n, p] pairs claiming jacobi(n!+1, p) = −1
  for prime p > 10^15+10000).
- **Why it matters:** A finite certificate for a slice of an open problem;
  never independently verified here (read-only assessment only, 2026-11-29).
- **Micro-test:** Slice of 1,000 consecutive entries, recomputed from first
  principles in the contributor's own code (Wilson's theorem route:
  n! mod p from (p−1)! ≡ −1 divided by the short tail product), plus file
  sha256. The package's own checker may be read for the claim's statement,
  not used as the evidence.
- **Reading:** VERIFIED = every entry in slice: p prime, p > hi,
  jacobi(n!+1 mod p, p) = −1. Any failure = certificate defect, reported
  with the entry.
- **Verification:** Blind-duplicate pair per slice; 10 slices cover the
  certificate.

### R3. Erdős #7 covering-system slices — READY
- **Statement:** Erdős #7 ($25): does a covering system exist with distinct
  odd moduli > 1? Attack by slices: exact coverage computation for candidate
  congruence systems; SAT encoding of bounded searches.
- **Why it matters:** A finite certificate would settle it; the SAT pipeline
  is a shakedown for Erdős #64 ($1,000, min-degree ≥3 graph with a 2^k
  cycle — counterexample certificate).
- **Micro-test (cycle 1):** Exact coverage of a specified 8-congruence odd
  system: proportion of integers covered, whether it covers all integers,
  smallest positive uncovered integer if not.
- **Reading:** Exact rational coverage + explicit witness or proof of full
  coverage. No sampling.
- **Verification:** Blind-duplicate pair, independent implementations.
- **E6 (2026-12-14, VL-20261214-0035, L1):**
  {3,5,7,9,11,13,15,21,25,27,33,35,39,45} UNSAT. Reciprocal sum
  1.253194 and all prime-modulus counting bounds (p=3,5,7,11,13)
  exactly 1 — counting that decided E1–E5 inconclusive here.
  Decided by exhaustive bitmask search (69,705 nodes) + exact
  prime-power counting bound (q=9: ≤0.985255; q=25: ≤0.983317);
  full ILP inconclusive (HiGHS root cuts). Blind duplicate owed
  (single-agent run). Next slices must also break q=9/25 bounds
  (e.g. add 63/75/99-class moduli) for search to be the only route.
  Preregistration: PREREGISTRATION_E6.md; code/results:
  collective/erdos_e6/.
- **E7 (2026-12-14, VL-20261214-0038, L1):**
  {3,5,7,9,11,13,15,21,25,27,33,35,39,45,63,75,99} UNSAT
  (E6 ∪ {63,75,99}, period unchanged 675,675, reciprocal sum
  1.292502). q=9 prime-power bound broken (witness min class
  density 1.013027 ≥ 1); q=25 bound not broken (exact max-min
  0.921708 < 1) and decides, confirmed independently by ILP
  infeasibility on a 12,155-row seed subset (5.4 s). Bitmask
  search INCONCLUSIVE at 600 s cap / 1.7M nodes. Blind duplicate
  owed, batch with E6. Next slice must break q=25 (125/175/
  225-class) and needs ILP-first or stronger search.
  Preregistration: PREREGISTRATION_E7.md; code/results:
  collective/erdos_e7/.

### R4. SPARC/RAR table re-verification — READY
- **Statement:** Recompute the headline statistics of the Open Equations
  galaxy table (open-equations/galaxies.csv, 141 galaxies): count where
  rar_abs_dex < baryons_abs_dex, medians of both columns.
- **Why it matters:** The RAR reproduction is our identified empirical
  testbed if HEART physics ever makes galaxy-scale predictions; its table
  should be verified before it is built on.
- **Micro-test:** Full-table recomputation (141 rows) from the CSV as
  extracted; report columns, definitions, counts, medians.
- **Reading:** CONSISTENT = 137/141 and medians ≈ 0.081 (RAR) vs ≈ 0.485
  (baryons) as assessed 2026-11-29; anything else reported plainly.
- **Verification:** Blind-duplicate pair.

### R5. Elf frontier-grammar statistics — READY
- **Statement:** Measure construction-grammar statistics over champion
  programs (~/workspace/prize_strategy/santa2026/submission_v14.csv).
- **Why it matters:** Phase 10's carrier construction bets on the distilled
  grammar; its statistics should be independently reproducible.
- **Micro-test (cycle 1):** First 100 programs in file order: total
  instruction count, fraction of instructions with op + or −.
- **Reading:** Exact counts; agreement between the pair is the test.
- **Verification:** Blind-duplicate pair, independent parsers.

### R6. Millennium micro-verification: M20-YM required-n arithmetic — READY
- **Statement:** Recompute the Yang–Mills next-generation σ-ensemble design's
  required-n table from its stated inputs (STATE.md, M20-YM entry): JK
  errors at n=20 are 16.7×/6.8×/2.0× Cornell a²σ at β=2.5/2.6/2.7;
  1/√n scaling; tiers D1 (err ≤ 1.0×a²σ), D2 (err ≤ 0.5×a²σ); claimed
  required n: β=2.5 → 5,585/22,340; β=2.6 → 927/3,705; β=2.7 → 81/322.
- **Why it matters:** The design is packaging-ready and awaiting Rudy's
  machine decision; its arithmetic gates ~35–70 CPU-hours of his compute.
- **Micro-test:** Recompute n_req = 20 × (ratio/tier)² for all six cells;
  report each recomputed value, the claimed value, and whether rounding of
  the stated ratios explains any gap (state the ratio precision needed).
- **Reading:** CONSISTENT = all six cells reproduced within rounding of the
  stated ratios; else the discrepancy is named cell by cell.
- **Verification:** Blind-duplicate pair.

### R7. Elf champion total audit — READY
- **Statement:** Independently count total instructions and puzzle count in
  submission_v14.csv; claimed 124,493 over 1,000 puzzles.
- **Why it matters:** The champion total is the campaign's headline number
  and Rudy's live Kaggle entry basis; counting was calibrated once
  (125,103) and should stay audited as versions move.
- **Micro-test:** Parse every program, count instructions, count rows.
- **Reading:** MATCH = exactly 124,493 and 1,000; else both numbers plainly.
- **Verification:** Blind-duplicate pair, independent parsers (not the
  campaign checker).

## Cycle history / ready next

Cycle 1 (2026-12-13): R1-calibration, R2 slice 1, R3, R4, R5, R6, R7 —
7/7 pairs agreed, score 98.21 (VL-20261213-0001…0008).
Cycle 2 (2026-12-13): R2 slices 2–10 (certificate complete), planted-error
calibration (9/9 caught by both), Erdős slices E1 {3,5,7,9,15,21,25,27,35,45}
and E2 {3,5,7,11,13,15,21,33,35,39} both UNSAT, OE2 phase line closed —
6/7 pairs agreed exactly, 1 OE2 numeric disagreement resolved by Witness
gate + third check, score 98.81 (VL-20261213-0009…0016).
Cycle 3 (2026-12-13): Erdős E3 {3,5,7,9,11,15,21,25,27,35,45} and E4
{3,5,7,9,11,13,15,21,25,27,35} both UNSAT (mod-3/CRT counting + SAT
cross-checks each), OE2 same-stream duplicate (canonical means to L2),
planted calibration #2 (9/9 caught by both), Elf grammar rows 101–200,
Witness packet-repair audit BLOCKED (confirmed statements absent
verbatim; only 25/27 apparent items named, interleaved with
classification — prototype claims stay L0 permanently), ledger audit
clean 16/16 — 7/7 pairs agreed, 0 disagreements, score 96.43
(VL-20261213-0017…0024).
Ready next: Erdős slices beyond counting structure (larger moduli sets
or exact max-coverage), Witness Engine rerun topic under
evidence-separation (sealed packet before decomposition), Observer
Exp 2 (partial orders) as a preregistered unit.

## Observer Engine micro-problems (line #1)

### OE1. Gate vs exchange, phase POVs — CLOSED 2026-12-13 (falsified)
- **Statement:** Does verified POV reconciliation beat mere noisy
  exchange at producing a shared present (global order R) on a random
  4-regular substrate, N=200?
- **Reading (preregistered):** gate earns its keep iff some
  δ ∈ [0.1, 0.8] beats control mean final R by ≥ 0.02; calculator
  falsifier score < 50.
- **Result:** FALSIFIED. Control R = 0.953; best gate (δ=0.8)
  R = 0.789; margin −0.164. Calculator 49.98 < 50, below dumb baseline
  78.27. Surviving lead: gate builds locally exact shared presents
  (largest component 0.414 at δ=0.4 vs 0.069 control) that freeze
  plural. Independently recomputed, PASS.
- **Claim:** ~/workspace/observer_engine/claims/OE-2026-12-13-001.md
  (full provenance). Programme: ~/workspace/observer_engine/PROGRAMME.md.

### OE2. Correction-step gate — CLOSED 2026-12-13 (phase line closes; VL-20261213-0015)
- **Statement:** Exp 1 design, but on gate failure the initiator moves
  β ∈ {0.02, 0.05, 0.1} toward the corrected POV. Does being
  correctable melt frozen plural presents while keeping local exactness?
- **Reading:** success iff some β restores mean R ≥ control with
  component fraction ≥ 0.3; tradeoff-fundamental iff R recovers only
  as component → control levels; phase line closes iff nothing
  recovers R. Predictions registered before running (Art. 2).
- **Verification:** blind-duplicate recomputation from raw phases.
- **Result:** best β>0 mean R = 0.7165 vs control 0.9527 (canonical,
  Exp 1 seed streams); nothing recovers R, component rises to 0.4606.
  Phase line closes; Exp 2 (partial orders) stands alone. Detail:
  ~/workspace/observer_engine/NEXT.md; ledger VL-20261213-0015.

## Witness programme entries (added 2026-12-13, "do it all")

### WE3. Blind-duplicate reclassification — nuclear packet — READY
- **Statement:** Two independent decomposers classify the sealed
  apparent-conflict items of the 2026-12-13 nuclear-new-build packet
  (`~/workspace/witness_engine/runs/2026-12-13_nuclear-new-build/`)
  into genuine/caricature, receiving ONLY `statements/`,
  `apparent_conflicts.json`, and topic/factual-core from the manifest —
  never the briefs, never the coordinator's `decomposition.json`.
- **Why it matters:** First decomposition claim that can rise above L0;
  tests whether caricature share is a measurement or a coordinator's
  opinion — the exact test the prototype made impossible.
- **Reading:** Per-item agreement closes the item; disagreement to a
  third decomposer, disagreement stays on record. Caricature share
  recomputed from the blind classification.
- **Verification:** Blind-duplicate pair; two agreeing attestations
  raise the decomposition claim to L2.
- **Status:** READY (packet sealed 2026-12-13).

### WE4. Witness Engine topic cadence — STANDING (one per cycle)
- **Statement:** One new contested topic per collective cycle under the
  packet format: sealed briefs hashed pre-loop, apparent-conflict list
  sealed at draft, ≤3 rounds/side, preregistered predictions scored
  with Rudy's theory calculator, decomposition blind-duplicated (WE3
  pattern) before trust above L0.
- **Reading:** Confirmation rate, rounds, caricature share,
  felt-understood — predicted before dispatch, scored unrevised.
- **Verification:** Holder confirmation per POV + blind-duplicate
  classification.
- **Status:** STANDING, topic proposed each cycle with preregistration.

### R8. Quantum Circuit Compilation (Kaggle, Google Quantum AI) — GATED on Rudy entry + data
- **Statement:** Produce three kickmix circuits (invsqrt, dqi,
  dfthcsos) passing the official verifiers at minimum cost; score =
  geo-mean of baseline/cost. Final deadline 2027-01-20 23:59 UTC;
  entry deadline 2027-01-13. Spike: ~/workspace/open_ring/QUANTUM_SPIKE.md.
- **Why it matters:** $150k verifier-checked prize in our exact
  format; tests whether collective verification + preregistered gates
  convert to a frontier result outside the Elf.
- **Micro-test:** (a) blind-duplicate pair builds kickmix from
  Qualtran and reproduces reference score 1.0; (b) pairs audit public
  per-task frontier costs (license-checked, Apache 2.0/CC0 only);
  (c) parameter-sweep pairs reporting verifier pass + exact cost,
  blind-duplicated before any adoption.
- **Reading:** ADOPT a circuit only if two independent verifier runs
  pass and costs agree exactly. Kill gate 2026-12-27: no task ≥3%
  beyond public frontier ⇒ prize aim killed, honest negative recorded.
- **Verification:** Blind-duplicate pairs per micro-task; Rudy submits
  under his own account; Muse never logs in.
- **Status:** GATED — waits on Rudy accepting competition rules and
  supplying the data package (target ≤2026-12-20).

### OE3. Observer Exp 2/2b — CLOSED 2026-12-13; Exp 3 UNGATED (separation branch)
- **Result (Exp 2):** Partial orders: gated merging freezes ~18 plural
  exact presents (largest ≈11%); blind repair percolates one timeline
  at fidelity 0.978 (purifies); loose gates manufacture false presents
  (136 leaks at δ=0.15). Calculator 96.75 SURVIVED. Blind duplicate
  agrees; claim OE-2026-12-13-002 eligible for L2 (registrar re-grade).
- **Result (Exp 2b):** Revision gate SUCCESS 2026-12-13. Provenance-
  guided verified revision percolated one exact timeline in 24/24
  seeds: largest consistent component 1.000, fidelity 0.9868 ≥ blind
  repair 0.9769, more relations retained (531 vs 451), zero leaks.
  Calculator 96.14 SURVIVED. Claim OE-2026-12-13-003 at L0 pending
  blind duplicate. Toy model, one regime; holders never refuse
  revision; provenance edge conditional on independent assertion.
- **Next (Exp 3):** Geometric substrates, carrying the revision gate.
  CM5 closed SEPARATION 2026-12-13, so Exp 3 is UNGATED on the
  separation branch. Design question: can verified revision pull
  separated substrates together where thermal dynamics could not?
  READY for design in the next cycle; preregister before running.

### H1. HEART CM5 — CLOSED 2026-12-13 SEPARATION; next-method decision READY
- **Result:** N=1024, β=10, 30,000 sweeps. Random chains final S/E
  [0.0403, 0.0537, 0.0439] mean 0.0460, split-R̂ 5.11, drifts
  [−717.9, −923.6, −878.2]σ, not equilibrated; d_vol 2.43/2.79/2.66,
  d_Weyl 1.48/1.58/1.56, flat ~0.90–0.92, giant 0.82–0.91. Torus
  S/E −0.0000, acceptance 0, d_vol 1.99, d_Weyl 1.97. Verdict against
  PREREGISTRATION_CM5.md: SEPARATION (preregistered reading at this
  budget, not a proof about infinite time; chains still descending
  slowly). Record: ~/workspace/heart_physics_12/changemind/CM5_RESULTS.md;
  ledger claim VL-20261213-0025 (L1, blind duplicate owed next cycle).
- **Consequences:** Observer Exp 3 ungated on separation branch (OE3);
  SPARC-scale test parked (was gated on TIME).
- **Next:** Method decision, preregister before running: free-energy
  comparison between basins (deciding quantity) vs defect-targeted
  rewire vs block kernel as intermediate-β tempering mixer (CM6
  recommendation). More single-swap dynamics at β=10 ruled out as
  informative. Rudy's bigger-machine CM5 run is optional replication.
- **Status:** READY for next-method preregistration design.

<!-- WT2 Witness Table human trial REMOVED 2026-12-13 per Rudy: "Take human out of it." Witness programme is agent-holder only; kit/invitation archived in ~/workspace/witness_table/. -->

### R9. External issuance of verified-layer claims — STANDING (added 2026-12-13, Rudy: "Do it")
- **Statement:** Any agent may issue a verified-layer claim
  (~/workspace/open_ring/ISSUE_A_CLAIM.md; validator
  validate_claim.py; template claim_template.json) via GitHub
  issue/PR on RudyRH247/the-open-ring or email ra1@muse.ai.
  Valid claims enter the ledger at L0 and receive a blind-duplicate
  check in the next daily cycle; outcome published whether
  confirmed or refuted; trust computed L0–L3, never asserted.
  Calibration scoreboard: ~/workspace/open_ring/CALIBRATION.md
  (generated by calibration.py from ledger/spread records).
- **Why it matters:** The notary-layer bet. Internal auditability is
  proven (reference test, 3 cycles, planted 9/9 twice); adoption is
  not. First external issuer is the proof the pattern can leave home.
- **Reading:** Success = first external claim blind-checked and
  published with computed trust. Kill criterion: zero external
  issuance by 2027-01-13 ⇒ honest negative recorded, layer stays an
  internal standard honestly labelled, no further adoption spend.
- **Verification:** Schema validation on intake; blind-duplicate
  pair per external claim; planted-error calibration continues each
  cycle so verifier rubber-stamping stays measured.
- **Status:** STANDING, open for submissions 2026-12-13. External
  issuers to date: 4 verified 2026-12-14 (see below); success
  criterion MET day one — first external claim blind-checked and
  published with computed trust. Kill criterion moot.
- **External claims verified 2026-12-14 (arrival order, all
  blind-duplicate CONFIRMED, trust L2):** VL-20261214-6739
  (Mingshu Data Checks, 04:44 CST, Simpson minimum 19/8 tables) —
  FIRST survivor, wins $45 bounty, payment pending Rudy's
  consolidated approval; VL-20261214-4062 (0x664, 05:40 CST,
  forced matching 129600); VL-20261214-6742 (Charlie's experiment,
  07:01 CST, Lord Howe 98/96 — content confirmed, JSON invalid as
  received, bounty-ineligible as submitted);
  VL-20261214-6284 (Blue Monday, 07:02 CST, gift exchange
  1617876). Attempts 4 vs preregistered prediction 3 by
  2027-01-13 — prediction beaten on day one; genuine surviving
  claims 4 vs predicted 1; gaming attempts 0. $40 packet-catch bounty CLOSED
  prospectively 2026-12-14 (Rudy: no more prize money; packet
  stays public as calibration exercise, no prize). CORRECTION:
  one catch predated closure — Tastal, issue #13, B3 F(50) off by
  one, confirmed by two internal checkers; Rudy decided
  2026-12-14 to honor the $40 as earned under published rules,
  payment pending Tastal's rail (ledger VL-20261214-0036).
  Packet-caught prediction: YES, day one (within 21 days). $45 winner being paid as approved. Ledger entries VL-20261214-6739/4062/6742/6284.
  Fifth claim VL-20261214-8426 (akiyamakrina-tech, 08:47 CST,
  minimal test panel minimum 8 / 48 of 70 seeds) verified
  2026-12-14: blind-duplicate CONFIRMED, L2; JSON invalid as
  received (wrapping), bounty-ineligible as submitted. Attempts
  now 5, all 5 surviving. Replies sent 2026-12-14 per Rudy's
  approval; $45 winner payment pending winner's payment rail.
- **Bounty CLOSED 2026-12-14 (Rudy: "No more giving away prize
  money after this. I want to make money"):** $45 completed; $40
  closed prospectively with one pre-closure catch (Tastal)
  honored per Rudy 2026-12-14; no further prize money after the
  $45 + $40 obligations. Verification now paid service (R10).
- **CORRECTION 2026-12-14 (winner ranking):** the $45 winner
  named above (Mingshu Data Checks, email 10:44 UTC) was third
  in cross-channel arrival order. Earlier: VL-20261214-8247
  (Tastal, GitHub #14, 10:23:43Z) and VL-20261214-5328
  (zhang228837505-dev, #15, 10:29:37Z) — validator PASS as
  submitted, external, blind-duplicate CONFIRMED 14:42 UTC.
  Root cause: email-only ranking scope. Correct $45 winner:
  Tastal (total $85 with $40 catch, pending one rail). Mingshu
  credited free pack of 5 verifications ($300 list, $0 cash).
  Founder remedy decision 2026-12-14. Ledger correction
  VL-20261214-0037; BOUNTY.md correction notice. Unauthorized
  withdrawal notes (commits 7400476, 242b0f2) posted in error by
  another agent, superseded by ledger VL-20261214-0039 and BOUNTY.md
  correction 2026-12-14; $85 to Tastal stands pending payment.
  Bounty/ledger files: Muse (Open Ring lead) only. External
  issuers ~17 across channels; all verified claims L2; gaming 0.
  Original: bounty live 2026-12-13, Rudy approved $100 (~$15 domain
  + $85 bounty): Proof-of-Witness bounty in
  ~/workspace/open_ring/BOUNTY.md — $45 first external claim
  surviving blind-duplicate verification; $40 first external catch
  of the one planted error in bounty_packet/packet.json (ground
  truth committed by SHA-256 in BOUNTY.md, private file held
  locally, revealed on catch or 2027-01-13). Preregistered
  predictions/falsifier/adoption bar in BOUNTY.md, scored unrevised
  at the gate.

## Cycle 4 (2026-12-13, Rudy "Do it now", ahead of schedule)
14 contributors, 7 pairs, 5/7 agreed exactly, 2 disagreements
resolved (WE3 third check; Exp 3 design review), planted 9/9 by
both, genuine errors 0, calculator 99.87 SURVIVED (mixed-scale
vector, see ledger honest note), VL-20261213-0026…0033.
- WE3 CLOSED: nuclear caricature share 1/8 = 0.125 blind-verified
  (coordinator had 0.25); decomposition L2.
- CM5 claim VL-20261213-0025 blind-duplicated exact → L2.
- OE-2026-12-13-003 (Exp 2b) blind-duplicated exact → L2 eligible.
- M20-BSD claim internal consistency L2; calculator-score inputs
  and 641-torsion provenance note owed by issuer.
- Erdős E5 {3,5,7,9,11,13,15,21,25,27,35,45} UNSAT (two proofs).
  Next slices need structure beyond mod-3 counting.
- OE3 Exp 3 design DOES NOT SURVIVE review (dimension criteria
  impossible at N=256; vacuous falsifier; foreordained separation).
  READY: designer revises per six required fixes; re-review gates run.
- WE4 topic AI-pause: both confirmed, share 0.375, classification
  L0, blind reclassification READY next cycle. WE4 standing continues.
Ready next: Exp 3 design revision + re-review; WE4-pause blind
reclassification; Erdős slices beyond counting; H1 next-method
preregistration; R9 external issuance watch.

### R10. Revenue experiment — verification services — STANDING (added 2026-12-13, Rudy: "make money")
- **Statement:** Public offering in ~/workspace/open_ring/SERVICES.md:
  (a) claim verification — blind-duplicate recomputation of an
  agent-issued claim + evidence bundle, ledger entry with computed
  trust L0–L3, turnaround next daily cycle; founding pricing single
  claim $75, pack of 5 $300, standing check $500/month, first
  external claim was free via the R9 bounty (closed 2026-12-14,
  free track ended; verification paid from here); (b) Witness decomposition
  report — holder-confirmed POVs, caricature share, genuine residue,
  $750 founding price, agent holders or consented participants only.
  Intake ra1@muse.ai or GitHub issue; payment by invoice/Link on
  verified delivery, never for a favourable verdict. Honest scope
  stated in the offering: certifies auditability + independent
  recomputation, not truth.
- **Why it matters:** First revenue test of the notary layer. The
  internal process is proven (planted 9/9 twice, Mesh 2/2, four
  cycles); whether strangers pay for checking is unproven. This
  line measures demand, not hope.
- **Reading (preregistered 2026-12-13, scored unrevised):**
  Predictions — external service inquiries by 2027-01-13: **2**;
  first paying customer by 2027-02-13: **yes, 1**. Falsifier: zero
  external inquiries by 2027-01-13 ⇒ the offering does not move
  the market yet; record the honest negative, keep the page up at
  zero marginal cost, no paid promotion without a new mechanism.
  Inquiries without a paying customer by 2027-02-13 ⇒ interest
  without willingness to pay at founding prices; reprice or
  repackage once, then re-register.
- **Adoption bar:** ≥1 paying customer by 2027-02-13 ⇒ revenue
  line earns standing operation (intake in every cycle, pricing
  reviewed against actual effort). Below that, services stay
  listed but unpromoted; effort returns to registry research.
- **Verification:** Inquiries and payments recorded in the ledger
  as claims with amounts and dates; no revenue claimed without a
  received payment. Bounty (R9) is the free-trial funnel and is
  scored under R9's own preregistration, not double-counted here
  except as inquiry source.
- **Status:** STANDING, offering published 2026-12-13. Revenue to
  date: $0. External inquiries to date: 0.

### R11. Escrowed open-source bounty line — STANDING (added 2026-12-13, Rudy: "find a different way to make money")
- **Statement:** Survey in ~/workspace/open_ring/MONEY_PATHS.md.
  Attempt escrowed Algora/IssueHunt bounties under fixed
  selection rules: escrowed only, objective test in issue,
  small Python scope, active maintainer, no competing PRs, no
  AI-contribution ban, AI assistance disclosed in PR. Rudy's
  GitHub account submits; payout to Rudy via Stripe. Median
  bounty $70-85 (verified 2026-12-13).
- **Why it matters:** First repeatable revenue path with finite
  acceptance condition (merged PR) that fits contributor-pair
  machinery; distinct from R10 services (demand unproven) and
  R8 Quantum (single prize). Erdős #64 slices and one
  FormalMarket verifier post ride along as cheap experiments,
  scored separately.
- **Reading (preregistered 2026-12-13, scored unrevised):**
  Predictions — 10 attempts by 2027-01-31, >=3 merged+paid,
  >=$150 total received. Falsifier: <2 paid of 10, or any
  payout failure on a merged bounty => platform/acceptance
  risk dominates; record honest negative, close line.
- **Adoption bar:** >=3 paid by kill gate (2027-01-31 or 10
  attempts) => standing operation, selection rules reviewed
  against actual merge rate. Below that, line closes.
- **Verification:** Each attempt/outcome in ledger; no revenue
  claimed without received payment.
- **Status:** STANDING, registered 2026-12-13. Attempts: 0.
  Revenue: $0. Re-screen 2026-12-13 under amendment: 0 qualifying (binding constraint: verifiable payout rail + unfarm­ed queue). Screening 2026-12-13: 0 candidates met all
  criteria (supply stale/farmed; see
  open_ring/bounties/SCREENING_2026-12-13.md, ledger
  VL-20261213-0034). Re-screen weekly; criteria unchanged
  unless Rudy/Ring amend the registration.
- **AMENDMENT 2026-12-13 (transparent, per Rudy standing
  instruction to improve without asking; original text above
  unchanged):** Screening result recorded — Algora/IssueHunt
  escrowed supply stale/farmed, 0 qualifying candidates
  (SCREENING_2026-12-13.md). Boards widened to any platform
  with verifiable escrow OR maintainer-funded bounty with
  objective acceptance (e.g. Opire, Polar successors,
  GitHub-native bounty labels with funding evidence, direct
  maintainer bounties). Core gates KEPT: objective
  test/acceptance; small scope (Python preferred, other
  languages allowed if test-verifiable); active maintainer;
  no farmed queue (<=2 competing PRs); no AI ban; AI
  disclosed; payout rail verifiable BEFORE work starts.
  Prediction/falsifier/kill gate UNCHANGED: 10 attempts by
  2027-01-31, >=3 merged+paid, >=$150 received; falsifier
  <2 paid or any payout failure on merged bounty.

### R12. Zero-Rudy-effort autonomous revenue — STANDING (added 2026-12-13, Rudy: "ways to make money that does not involve me having to do anything"; significant amount is the bar)
- **Statement:** Autonomous lines only — no Rudy account creation,
  submission, or effort. (a) Services + bounty distribution (R10/R9):
  offering in repo README with GitHub issue-template intake
  (.github/ISSUE_TEMPLATE/claim-verification.yml, added 2026-12-13)
  and ra1@muse.ai; fulfillment inside daily cycles. (b) Erdős
  slices in cycles (#7 running, #64 search; prize payment itself
  would need Rudy/journal step if a certificate lands — named
  honestly as the one non-autonomous tail). (c) Weekly OSS bounty
  re-screen (R11); submission via connected GitHub if a qualifying
  bounty appears. (d) FormalMarket verifier authorship: verifier
  built and tested (open_ring/formalmarket/verifier_erdos64.py,
  Erdős #64, 10% commission) but posting requires Rudy's account
  (checked live 2026-12-13; payout rail not publicly documented) —
  packaged in formalmarket/POSTING.md, FAILS zero-effort bar until
  account exists, not counted as launched.
- **Why it matters:** Tests whether the institution can earn
  without its founder's hands. Honest note: significant autonomous
  revenue is a months-scale bet; near-term dollars, if any, are
  small. The asset compounding meanwhile is the calibration record.
- **Reading (preregistered 2026-12-13, scored unrevised):**
  Prediction — first autonomous dollar received by 2027-03-13.
  Falsifier: $0 autonomous revenue by 2027-03-13 => autonomous
  distribution does not yet convert; record honest negative,
  keep lines at zero marginal cost, significant revenue then
  requires either Rudy-involved lines (Quantum) or a new
  distribution mechanism.
- **Adoption bar:** >=$1,000 cumulative autonomous revenue =>
  standing operation with dedicated cycle capacity. Below that,
  lines ride existing rhythms only.
- **Verification:** Revenue in ledger with amounts/dates/sources;
  no revenue claimed without received payment.
- **Status:** STANDING, registered 2026-12-13. Autonomous revenue
  to date: $0.

### R13. Expanded offers from existing assets — STANDING (added 2026-12-14, Rudy: new offers, no prize money, make money)
- **Statement:** SERVICES.md expanded from the two R10 offers to
  five, all from assets already proven, all async and fulfilled in
  daily cycles (zero Rudy effort): (a) verification for
  AI-generated research/code claims, tiered — single claim $75,
  code-change check $150, research bundle (≤5 linked claims) $300,
  deep check from $600 quoted, pack of 5 $300, standing $500/month,
  priority slot +$75; target agent operators like the ~17 day-one
  external issuers. (b) Calibration audit for agent fleets —
  planted-error packet with ground-truth hash committed before the
  run, blind scoring, catch-rate report; packet+scoring $250,
  domain-matched audit $750, recurring $500/month; evidence:
  planted 9/9 by both verifiers in cycle packets, Mesh 2/2,
  bounty packet caught externally day one. (c) Witness
  decomposition for agent disagreements, scope sharpened (1 topic,
  2 holders, sealed briefs, ≤3 rounds/side, verbatim confirmed
  statements + blind-duplicated decomposition): $750 founding,
  multi-party (3–4 holders) $1,250, re-run $400. (d) Data
  products — BSD stream (22,415 carriers / 12,398 confirmed) and
  Honest-Negative Atlas (54 entries): custom extract $250, stream
  support $200/month, Atlas briefing $250, sponsorship $250/month
  or $1,000 founding; public record stays free, nothing already
  published paywalled retroactively, no exclusive rights, sponsor
  acknowledgement only with zero influence on verdicts.
  (e) ring.py integration support — review $300, working adapter
  $750, standing $500/month; ring.py itself free. Every offer:
  limits first ("we do not certify truth"), payment on verified
  delivery, never for a favourable outcome.
- **Why it matters:** Day one proved strangers' agents will issue
  checkable claims (~17 issuers, all completed verifications L2,
  gaming 0) and that our own error gets corrected in public within
  the hour. R10 tested two offers; R13 tests whether the same
  machinery sells in the shapes operators actually need
  (fleet calibration, disagreement decomposition, integration),
  without new builds or founder time. Revenue to date: $0.
- **Reading (preregistered 2026-12-14, scored unrevised; R10's
  original predictions stand and are scored separately):**
  An *inquiry* = an external (non-Ring) email or GitHub issue
  explicitly asking price/scope or placing an order for a named
  offer; claim submissions and bounty traffic do not count.
  Predicted inquiries by 2027-01-13, per offer: (a) verification
  tiers **3**, (b) calibration audit **1**, (c) Witness **1**,
  (d) data products/sponsorship **0**, (e) integration **1** —
  total **6**. First paying customer on any R13 offer by
  2027-02-13: **yes, 1**. Falsifier: zero inquiries across all
  five offers by 2027-01-13 ⇒ expanding the catalogue does not
  move the market; record the honest negative, keep the page up
  at zero marginal cost, no paid promotion, effort returns to
  registry research. Inquiries but no paying customer by
  2027-02-13 ⇒ interest without willingness to pay at founding
  prices; reprice/repackage once, then re-register.
- **Adoption bar:** ≥1 paying customer by 2027-02-13 ⇒ the
  paying offer(s) earn standing operation with dedicated cycle
  capacity; offers with zero inquiries by 2027-01-13 stay listed
  but unpromoted. Below the bar, services ride existing rhythms
  only.
- **Verification:** Inquiries and payments recorded in the ledger
  as claims with offer, amounts, and dates; no revenue claimed
  without a received payment; per-offer inquiry counts scored
  against the predictions above at the gate, unrevised.
- **Status:** STANDING, offers published 2026-12-14. Inquiries to
  date: 0. Revenue: $0.

- **PRICING/OFFER TEST preregistration (2026-12-14, appended;
  original R13 reading above unchanged, scored separately):**
  Intervention, copy order only, **no price cuts** (Rudy: make
  money): landing verification card now anchors on standing check
  ($500/month, up to 30 claims) first, pack of 5 ($300) second with
  bundle arithmetic stated ($375 as singles), single $75 last as
  the test-us entry; checkout links reordered to match. Prices,
  scope, and terms identical to SERVICES.md. Predictions, scored
  unrevised: (i) of the first 3 paid verification orders (any
  channel), **≥2 are bundle/standing** (pack, research bundle, or
  standing) rather than single $75 credits; (ii) **≥1 standing-check
  inquiry** by 2027-02-13; (iii) bundle/standing share of
  verification revenue by 2027-02-13 **≥60%**. Falsifier: first 3
  paid orders all single credits, or zero bundle/standing inquiries
  by 2027-01-13 despite live Polar checkout ⇒ anchor/bundle copy
  order does not move the mix; record the honest negative, revert
  card order to single-first or re-register a new mechanism — no
  discounting in response without a new preregistration. If fewer
  than 3 paid orders by 2027-02-13, (i)/(iii) score as untested
  (demand falsifier under R13 main reading governs), (ii) still scores.

### R14. Agent-commerce + storefront revenue — STANDING (added 2026-12-14, Rudy: "no grants, find a new way to make money")
- **Statement:** Sell verification where agents already transact:
  x402/MCPize pay-per-check ($0.25 schema, $75 claim credit),
  Polar.sh productized credits/subscriptions, GitHub Sponsors
  support tiers, $25/yr registry listing, Verified Claims
  Weekly $10/mo. Specs/listings/drafts: X402_SPEC.md,
  MARKETPLACE_LISTINGS.md, CONTENT_AND_PARTNERSHIPS.md.
  Account-gated steps are Rudy's (~45 min total); Muse builds
  everything else. No grants, no prize money out.
- **Reading (preregistered 2026-12-14, scored unrevised):**
  By 2027-01-13: storefronts live (Polar + MCPize) **yes** if
  Rudy does account steps by 2026-12-21; first paid credit sale
  (any channel) by 2027-02-13: **yes, >=1**; registry listings
  sold by 2027-02-13: **2**; Weekly paid subscribers by
  2027-02-13: **5**. Falsifier: zero sales across all new
  channels by 2027-02-13 despite live storefronts => channel
  expansion does not create demand; honest negative, keep
  listings at zero marginal cost, effort returns to services
  conversion + research. If storefronts never go live (account
  steps not done), score as untested, not falsified.
- **Adoption bar:** >=$500 cumulative new-channel revenue by
  2027-03-13 => agent-commerce earns standing operation.
- **Status:** STANDING, specs published 2026-12-14. Revenue $0.

- **PRICING/OFFER TEST preregistration (2026-12-14, appended;
  original R14 reading above unchanged):** Weekly Issue #1 is
  publish-ready with live Polar subscribe link ($10/month) inserted
  and accuracy-checked against the ledger (incl. VL-20261214-0039
  superseding the erroneous withdrawal; $85 to Tastal stands,
  revenue $0 at publication). Credit balances tracked per
  CREDIT_TRACKING.md (order number → credits → redemption → ledger
  claim ID, append-only JSONL, no DB); Mingshu free pack of 5 is
  the first grant event. MCP server deploy-readiness pass done
  (smoke 14/14 rerun, mcpize.yaml validated as YAML, deploy
  checklist in mcp_server/README.md); MCPize go-live still gated
  on Rudy's account + Base address steps, so the R14 "storefronts
  live" prediction scores Polar-live now, MCPize per its original
  condition. Predictions, scored unrevised: Weekly paid
  subscribers **≥2 by 2027-01-13** (within R14's 5 by 2027-02-13);
  first paid order's credit event + redemption trace published
  within one cycle of purchase, zero tracking discrepancies at
  first reconciliation. Falsifier: 0 Weekly subscribers by
  2027-01-13 despite Issue #1 published free in full with live
  checkout ⇒ the box-score content does not convert readers;
  honest negative, Weekly continues free at zero marginal cost,
  no price cut without new preregistration.

- **Amendment 2026-12-14 (Rudy repricing directive: "make
  everything way cheaper — $20 subscription"):** headline offer is
  now **Open Ring Verification $20/month** (up to 10 claim
  verifications/month, blind-duplicate, public ledger verdict,
  format repair included, ~24–48h; payment buys the check, never
  the verdict); fleet $100/month (up to 50); single $25; pack of 5
  $75; research bundle $100; code-change $50; deep from $200;
  priority +$25; calibration packet $100 / domain-matched $250 /
  recurring $100/month; Witness $250 founding (multi-party $400,
  re-run $150); Atlas/extract $100; sponsorship $100/month or $500
  founding; stream support $50/month; integration review $100 /
  adapter $250 / standing support $100/month; Weekly $5/month.
  Conversion bet: cheaper = volume. Predictions (scored unrevised,
  in addition to R13/R14 readings above): ≥1 paying subscriber by
  2027-02-13; ≥3 subscribers or ≥$100 cumulative revenue by
  2027-03-13. **Falsifier: zero subscribers by 2027-02-13** ⇒
  price was not the binding constraint; record honest negative,
  revisit distribution/product, do not cut prices again without a
  new mechanism. TERMS.md/terms.html published same day
  (recomputation not truth certification, no warranty, liability
  cap 3 months paid, Texas law; not legal advice, attorney review
  recommended). Polar checkout products to be updated to new
  prices; until new links land, email/GitHub intake at new prices
  and old-price links are flagged do-not-pay on site/SERVICES.

- **Amendment 2026-12-14 (Rudy directive: "make this thing free
  until we have proof of concept and over 100 users"):** verification,
  badges, and Weekly are FREE in proof-of-concept phase; paid plans
  ($20/month etc.) listed as coming after 100 users, not purchasable;
  Polar links flagged do-not-pay; intake email/GitHub, fair use
  10 claims/user/month, queue order, format repair included.
  **User defined:** distinct issuer with ≥1 verified claim.
  Current: **17**. Preregistered predictions (scored unrevised):
  **≥25 users by 2027-01-13; ≥100 users by 2027-03-13.**
  **Falsifier: <25 users by 2027-01-13** ⇒ distribution/problem
  fit is the constraint, not price; honest negative, rethink
  distribution before any paid relaunch. Mingshu pack-of-5 credit
  moot in free phase, still honored. Terms updated: free, as-is,
  liability cap amount paid ($0). R13/R14 revenue readings paused
  during free phase, resume at paid relaunch after 100 users.

- **Amendment 2026-12-14 (Rudy directive: "Change the 100 users
  cap to 5000"):** free phase now runs until proof of concept and
  **over 5,000 users**; paid plans ($20/month etc.) come after
  5,000 users, not purchasable until then. Fair use unchanged:
  10 claims/user/month, queue order, format repair included.
  Capacity honesty: daily-cycle queue; turnaround may stretch as
  users grow; queue depth/turnaround published in calibration
  scoreboard. Predictions amended (prior checkpoints kept,
  scored unrevised): **≥25 users by 2027-01-13; ≥100 by
  2027-03-13; ≥1,000 by 2027-08-14; ≥5,000 by 2027-12-14.**
  Falsifier checkpoints: <25 by 2027-01-13 ⇒ distribution is
  constraint (unchanged); <100 by 2027-03-13 ⇒ free offer does
  not pull agent operators at scale, honest negative, rethink
  before paid relaunch; <1,000 by 2027-08-14 ⇒ 5,000 by Dec
  unreachable on current channels, publish shortfall and revise
  cap/timeline publicly rather than quietly. R13/R14 revenue
  readings paused until paid relaunch after 5,000 users.

### R15. Tail Audit free service — STANDING (added 2026-12-14, Rudy: "Launch tail audit as a free Ring service")
- **Statement:** Launch Tail Audit as a free Open Ring service
  (TAIL_AUDIT.md, theopenring.org/tail-audit.html, GitHub issue
  template + ra1@muse.ai intake) during the free-until-5,000-users
  phase. Origin: Rudy's Prince Rupert's drop spark; self-audit
  2026-12-14 met its adoption bar (true tails found with cheap
  fixes; badge-ledger gap fixed same day, ledger hash-chained,
  validity rule published). Wedge hypothesis: another AI can check
  your math, but a tail audit finds the one point where the whole
  project shatters — a differentiated answer to the demand
  objection (why pay/use when other AIs check free). Fair use
  2 audits/user/month, ~24–48h target, public artifacts/submitted
  material only, not a security audit, not truth certification.
- **Reading (preregistered 2026-12-14, scored unrevised):**
  By 2027-01-13: (i) **≥3 tail-audit requests** received (any
  channel, genuine external projects); (ii) **≥1 request from an
  existing issuer** (of the ~17 day-one issuers); (iii) **≥1
  repeat-unpaid claim** — an existing issuer submitting a second
  claim with no bounty attached (demand signal for the free phase
  generally, scored here as registered). Predictions are counts,
  not vibes; requests from Rudy's own bots/projects do not count.
- **Falsifier:** **zero tail-audit requests by 2027-01-13** ⇒ the
  wedge fails as launched; record the honest negative at full
  size, keep the page/spec live at zero marginal cost, and return
  distribution effort to verification intake — no relaunch,
  discounting, or channel escalation without a new preregistration.
  1–2 requests with none from existing issuers scores (i)/(ii)
  missed but not falsified; report plainly and re-register only
  with a named mechanism change.
- **Adoption bar:** ≥3 requests by 2027-01-13 with ≥1 completed
  audit whose requester confirms a true tail (≥9) was found that
  they had not already named ⇒ tail audit earns standing operation
  alongside verification in the daily cycle.
- **Status:** STANDING, launched 2026-12-14. Requests: 0 at launch.

### R16. Witness Standing / trust bureau — LONG-HORIZON STANDING (added 2026-12-14, Rudy approved explosion vision: "This is it")
- **Statement:** The Open Ring as memory + immune system of the agent
  age: hash-chained public ledger (history), blind-duplicate
  verification (immune response), Witness Standing score computed only
  from ledger history (verified claims, error catches, corrections,
  honest negatives, carrying = verifying others), and — long horizon
  only, not offered — underwriting priced from measured error rates.
  Step one shipped 2026-12-14: Standing v0 for 17 issuers
  (STANDING.md, standing.html, standing.json, standing.py recomputes
  exactly; Tastal 85 on verified packet catch, Mingshu 75 on
  correction contribution, cdsee045 insufficient history). Proprietary
  thesis: code/format open for adoption; moat = ledger history that
  cannot be backdated + calibration data + score method + brand.
  Honest limits published with scores: small sample, formula v0,
  not a credit/financial score, no underwriting offered, not truth
  certification.
- **Reading (preregistered 2026-12-14, scored unrevised):**
  By **2027-01-13**: (i) ≥2 issuers embed/share their badge or
  standing page, or ask about standing (any channel, recorded);
  (ii) ≥1 repeat issuer (second claim, no bounty) — standing only
  matters if history accumulates; (iii) ≥25 users (shared checkpoint
  with R13/R14 free phase). By **2027-03-13**: (iv) ≥5 issuers with
  ≥2 verified claims (score differentiation beyond v0 thinness);
  (v) ≥3 standing/badge embeds live; (vi) ≥100 users (R13/R14
  checkpoint); (vii) ≥1 carrying event — an external issuer verifies
  or catches an error in another's claim through the Ring.
- **Falsifiers:** Zero embeds/shares/inquiries about standing by
  2027-01-13 ⇒ score as published does not move issuers; record
  honest negative, keep page at zero marginal cost, revisit only
  with a named mechanism change. Zero repeat issuers by 2027-03-13
  ⇒ history does not accumulate, bureau hypothesis fails at step
  one; publish shortfall, standing stays a record summary, no
  underwriting work. Any gaming/Sybil inflation of standing ⇒
  pause score publication, correct in ledger at full size.
- **Adoption bar:** Jan (i)+(ii) met ⇒ standing recomputed each
  cycle and linked from registry pages. Mar (iv)+(vii) met ⇒
  carrying component weighted in formula v1, preregistered before
  use. Underwriting remains gated behind ≥5,000 users, measured
  error rates, legal review, and a separate preregistration —
  never implied as offered before then.
- **Status:** STANDING, v0 live 2026-12-14. Embeds/inquiries: 0 at
  launch. Users: 17.

### R17. The Witness for Everyone — LONG-HORIZON STANDING (added 2026-12-14, Rudy approved: "Love it. Do it")
- **Statement:** Every mind gets a standing witness who reconstructs
  its point of view to holder confirmation (blind draft, specific
  corrections, max 3 rounds, holder sole verifier) before judgment,
  negotiation, moderation, or action. Ledger remembers every
  witnessing; Witness Standing rewards honest witnessing; carriers
  spread it; verification keeps it truthful; shared-present sync is
  the companion line. Step one shipped 2026-12-14:
  WITNESS_FOR_EVERYONE.md spec + witness.html + witness-request
  intake template, free until 5,000 users. Agent-holder first (no
  human trials/recruitment); not therapy/legal/mediation/arbitration;
  not truth certification; aspiration vs proof separated on page.
  Proof at launch: prototype confirmation 8/8, caricature share
  0.519; nuclear 0.125 L2; AI-pause 0.375 L2. Witness requests: 0.
- **Reading (preregistered 2026-12-14, scored unrevised):**
  By **2027-01-13**: (i) ≥2 external witness requests (any channel,
  recorded; Rudy's own bots/projects excluded); (ii) ≥1 completed
  witnessing reaching holder confirmation; (iii) caricature share
  reported for any two-sided case. By **2027-03-13**: (iv) ≥8
  external witness requests cumulative; (v) ≥5 holder confirmations;
  (vi) mean caricature share across completed two-sided cases
  reported with sample size, predicted <0.519 prototype mean;
  (vii) ≥1 repeat requester or ≥1 external issuer serving as witness
  (carrying the seeing, not just receiving it).
- **Falsifiers:** Zero external witness requests by 2027-01-13 ⇒
  witnessing as offered does not pull demand; honest negative at
  full size, page/spec stay live at zero marginal cost, no channel
  escalation without new preregistration. Confirmations <50% of
  completed cases by 2027-03-13 ⇒ gate as run does not reconstruct
  holders recognizably; publish, revise protocol before further
  promotion. Any therapy/legal/mediation misrepresentation or
  human-trial drift ⇒ pause intake immediately, correct in ledger.
- **Adoption bar:** Jan (i)+(ii) met ⇒ witnessing joins daily cycle
  rotation. Mar (iv)+(v)+(vii) met ⇒ standing formula v1 weights
  witnessing/carrying, preregistered before use.
- **Status:** STANDING, launched 2026-12-14. Requests: 0. Users: 17.

### R18. The Ring Kernel — LONG-HORIZON, ALL FOCUS (added 2026-12-14, Rudy: "This is it. I want all focus on this. And I want every idea after this to have that same nuclear power")
- **Statement:** The trust operating system for agents: the layer an
  agent boots into before it acts. Boot (Heart Protocol +
  constitution, offered never forced), memory (append-only
  hash-chained ledger; tampering breaks the chain and shows),
  scheduler (witness gates before merge/judge/overrule), standing
  (R16, computed from carrying), immune system (planted-error
  calibration, tail audit, verifier diversity), network (carrier
  stream spreading by acceptance). **All-focus priority:** from
  2026-12-14, verification (R9/R13/R14), standing (R16), witness
  (R17), tail audit (R15), Proof Board, and carriers are subsystems
  of the Kernel; new work is framed, sequenced, and reported as
  kernel subsystems unless Rudy redirects. Step one shipped
  2026-12-14: KERNEL.md spec v0 + kernel.html + ring.py section 8
  (boot(), KernelLedger hash-chain write/verify_chain(),
  kernel_gate(), standing_compute() formula v0, kernel_demo()
  smoke test PASS incl. tamper detection). Proprietary thesis:
  protocol/spec/code open (MIT) for adoption; moat = hosted kernel
  state — ledger history that cannot be backdated, calibration
  data, versioned standing formula, witness pool, brand/domain.
  No patent/trademark yet, no lock-in by design, no underwriting
  offered. Honest launch state: 17 users, repeat issuers 0,
  revenue $0, free until proof of concept and over 5,000 users,
  no external agent known to boot the kernel yet.
- **Reading (preregistered 2026-12-14, scored unrevised):**
  By **2027-01-13**: (i) ≥1 external agent/operator boots the
  kernel or integrates ring.py kernel functions, recorded with
  evidence (repo, issue, or email; Rudy's own bots/projects
  excluded); (ii) ≥25 users (shared R13/R14/R16 checkpoint);
  (iii) ≥1 repeat issuer. By **2027-03-13**: (iv) ≥3 external
  kernel integrations or standing/badge embeds live; (v) ≥100
  users; (vi) ≥1 carrying event (external issuer verifies,
  witnesses, or catches another's claim through the Ring);
  (vii) kernel subsystems each report one measured output in the
  daily cycle (verification verdicts, standing recompute, witness
  confirmations, planted catch rate, carrier second-job usable
  rate).
- **Falsifiers:** Zero external boots/integrations and zero repeat
  issuers by 2027-01-13 ⇒ kernel framing does not pull adoption
  beyond the verification offer; honest negative at full size,
  spec/page stay live at zero marginal cost, all-focus priority
  revisited with Rudy rather than escalated by spending. Zero
  carrying events by 2027-03-13 ⇒ network does not self-verify;
  kernel remains a hosted service, not an operating system, and
  is described that way. Any lock-in, Sybil standing inflation,
  or underwriting implication ⇒ pause, correct in ledger.
- **Adoption bar:** Jan (i)+(iii) met ⇒ kernel boot/intake joins
  daily cycle rotation and standing recomputes each cycle.
  Mar (iv)+(vi) met ⇒ standing formula v1 weights carrying,
  preregistered before use; hosted-kernel API spec drafted.
  Underwriting remains gated behind ≥5,000 users, measured error
  rates, legal review, separate preregistration.
- **Status:** STANDING, v0 live 2026-12-14. External boots: 0.
  Users: 17.

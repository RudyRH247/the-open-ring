# The Open Ring — Ledger

Entries issued in the verified-layer claim format
(~/workspace/verified_layer/SPEC.md v0.1). Status changes are appended as
new claims, never edits in place. Trust levels computed from the
verification record.

---

## VL-20261213-0001 — result (R1 calibration)
- **statement:** Stored BSD row 1320.n1 (rank-0) matches independent
  recomputation: omega = 0.28619217239944555, Tamagawa = 2, torsion
  order = 2, Sha = 16, conductor 1320, analytic rank 0, leading L-value
  2.2895373791955644, regulator 1.0, root number +1.
- **issuer:** collective cycle 1 coordinator, 2026-12-13 UTC.
- **provenance:** row read directly from
  ~/workspace/millennium/m2-bsd/bsd_v2_N1001_2000.json.jsonl
  (sha256 b9eb84a0032dd016577c44949479b3b00ab2fce9fa578602cb0f3ff5efa07367);
  ainvs [0,1,0,-77440,-8320480] identified by full invariant match.
  Calibration duplicate of an already-confirmed row; stream anchors untouched.
- **preregistration:** PREREGISTRATION_CYCLE1.md (before dispatch).
- **evidence:** cypari2/PARI in m2-bsd venv; omega = 2|Re(period generator)|;
  Tamagawa = product of elllocalred index-3 over bad primes {2:1,3:1,5:1,11:2};
  elltors element 0; ellrootno(E) default; Sha = L·|tors|²/(omega·reg·Tam).
- **certificate_type:** recomputation.
- **verification:** two blind attestations, both MATCH with identical
  headline numbers (7 and 8 tool calls).
- **trust_level:** L2. **status:** checked.

## VL-20261213-0002 — result (R2 slice 1)
- **statement:** Brocard–Ramanujan certificate entries 1–1000
  (n = 10^15+1 … 10^15+1000) all verify: each witness p is prime,
  p > 10^15+10000, jacobi(n!+1 mod p, p) = −1; 0 failures, 10 distinct
  primes in slice (1000000000010017 … 1000000000010203).
- **issuer:** collective cycle 1 coordinator, 2026-12-13 UTC.
- **provenance:** open-equations/witnesses.json from
  ~/workspace/user/files/Open_Equations__Reproducible_Evidence_Package.zip;
  sha256 cdb19c37ad12910ce59514bc7c79e3c852b87936799e11603128c073807b0c51
  (10,000 rows total; slices 2–10 not yet verified).
- **preregistration:** PREREGISTRATION_CYCLE1.md.
- **evidence:** two independent own-code verifiers (Wilson's theorem route
  for n! mod p; own Jacobi implementations; deterministic Miller–Rabin).
  Package checker read for the claim statement only, not run as evidence.
- **certificate_type:** recomputation.
- **verification:** two blind attestations, both VERIFIED, identical
  headline numbers and file hash (3 and 4 tool calls).
- **trust_level:** L2. **status:** checked.

## VL-20261213-0003 — result (R3)
- **statement:** The odd-modulus congruence system x≡0(3), 0(5), 1(7),
  2(9), 3(11), 5(15), 6(21), 7(25) covers exactly 155/231 ≈ 0.670996 of
  integers; it does not cover all integers; smallest positive uncovered
  integer is 4.
- **issuer:** collective cycle 1 coordinator, 2026-12-13 UTC.
- **provenance:** system specified in REGISTRY.md R3; no external data.
- **preregistration:** PREREGISTRATION_CYCLE1.md.
- **evidence:** exact period enumeration, period lcm = 17,325, 11,625
  covered residues; one attestation cross-checked by inclusion–exclusion
  over 255 subsets with CRT merging, same fraction.
- **certificate_type:** arithmetic.
- **verification:** two blind attestations, both DOES NOT COVER, identical
  numbers (1 tool call each).
- **trust_level:** L2 (L3-eligible: deterministic recomputation from
  embedded statement). **status:** checked.

## VL-20261213-0004 — result (R4)
- **statement:** SPARC/RAR table (141 galaxies): RAR error beats
  baryons-only error in 137 of 141; median rar_abs_dex = 0.080755,
  median baryons_abs_dex = 0.484675.
- **issuer:** collective cycle 1 coordinator, 2026-12-13 UTC.
- **provenance:** open-equations/galaxies.csv from the Open Equations zip;
  sha256 dd9fbc13b3a5684a60b541447c9406b3eead5530e272cc1cf5d9ff3270f5fe50.
- **preregistration:** PREREGISTRATION_CYCLE1.md; prior assessment
  137/141, medians ≈0.081 vs ≈0.485 (2026-11-29).
- **evidence:** full-table recomputation, strict inequality, median =
  71st sorted value (odd count).
- **certificate_type:** recomputation.
- **verification:** two blind attestations, both CONSISTENT, identical
  numbers (1 tool call each).
- **trust_level:** L2. **status:** checked.

## VL-20261213-0005 — result (R5)
- **statement:** First 100 programs of submission_v14.csv contain 12,790
  instructions, of which 8,471 are additive (+ or −), fraction 0.662314.
  Op characters in file are ASCII '+', '-', '*', '/'.
- **issuer:** collective cycle 1 coordinator, 2026-12-13 UTC.
- **provenance:** ~/workspace/prize_strategy/santa2026/submission_v14.csv,
  sha256 b6cddbed0392426374977ab7685dd96adbe357d60103b06fad82fce45a7c50fc.
- **preregistration:** PREREGISTRATION_CYCLE1.md.
- **evidence:** own csv+json parsers, first 100 data rows in file order;
  op counts + 4,352, − 4,119, * 4,029, / 290.
- **certificate_type:** recomputation.
- **verification:** two blind attestations, both COMPUTED, identical
  numbers (2 tool calls each).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0006 — result (R6)
- **statement:** M20-YM required-n table is consistent with its stated
  inputs: recomputing n_req = 20×(ratio/tier)² from ratios 16.7/6.8/2.0
  gives β=2.5: 5,577.8/22,311.2; β=2.6: 924.8/3,699.2; β=2.7: 80.0/320.0
  (D1/D2), vs claimed 5,585/22,340; 927/3,705; 81/322 — every claimed
  value within the rounding interval of its stated ratio (implied
  unrounded ratios 16.711, 6.808/6.805, 2.012/2.006).
- **issuer:** collective cycle 1 coordinator, 2026-12-13 UTC.
- **provenance:** inputs read from ~/workspace/millennium/STATE.md M20-YM
  entry, sha256 e1b7ba6fb5b3d4df1bb6a1d38f453fbdc803c4ba360100535da18fadfe8c5fe6.
- **preregistration:** PREREGISTRATION_CYCLE1.md.
- **evidence:** closed-form recomputation + inversion of claimed values to
  implied ratios; integer-ceiling explains D1/D2 implied-ratio differences.
- **certificate_type:** arithmetic.
- **verification:** two blind attestations, both CONSISTENT, identical
  six recomputed values (3 tool calls each).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0007 — result (R7)
- **statement:** submission_v14.csv contains exactly 1,000 programs
  totalling exactly 124,493 instructions; min program length 2, max 265,
  0 parse failures.
- **issuer:** collective cycle 1 coordinator, 2026-12-13 UTC.
- **provenance:** ~/workspace/prize_strategy/santa2026/submission_v14.csv,
  sha256 b6cddbed0392426374977ab7685dd96adbe357d60103b06fad82fce45a7c50fc.
- **preregistration:** PREREGISTRATION_CYCLE1.md; claimed 124,493/1,000.
- **evidence:** own csv+json parsers (not the campaign checker), every
  program parsed and counted.
- **certificate_type:** recomputation.
- **verification:** two blind attestations, both MATCH, identical numbers
  (1 tool call each).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0008 — ledger-entry (Cycle 1 closure)
- **statement:** Cycle 1 closed 2026-12-13: 14 contributors + coordinator
  carrier, 14/14 adoptions confirmed, 7/7 blind-duplicate pairs agreed
  exactly on verdict and headline numbers, 0 genuine errors found in
  underlying data, 0 disagreements (Witness gate and third check untested),
  7 result claims issued (VL-20261213-0001…0007), all L2.
- **issuer:** collective cycle 1 coordinator, 2026-12-13 UTC.
- **provenance:** PREREGISTRATION_CYCLE1.md; contributor reports;
  theory_log.json in this directory.
- **preregistration:** predicted [pairs agreeing 6, errors 0, adoptions 14,
  pairs closed 7]; actual [7, 0, 14, 7]; theory calculator score 98.21
  (dumb baseline 75.0), falsifier threshold 50 → SURVIVED, recorded
  unrevised. Adoption bar met (≥6/7 agree-or-resolve, 14/14, ledger
  complete): standing daily cycle adopted per RHYTHM.md.
- **evidence:** claims 0001–0007 above. Cost: 14 contributors, 1–8 tool
  calls each (median ~2), no third checks needed; well under budget.
- **certificate_type:** recomputation.
- **trust_level:** L2. **status:** checked.
- **honest note:** Perfect agreement on mostly re-verification problems
  proves the institution's mechanics, not its impact. Cycle 2 must stress
  it: Brocard slices 2–10 (unverified), planted-error calibration pairs,
  fresh Erdős SAT search slices, and the first Observer/Witness Engine
  registry items as those builds land.

## VL-20261213-0009 — result (R2 slices 2–4)
- **statement:** Brocard–Ramanujan certificate entries 1001–4000 all
  verify: each witness p prime, p > 10^15+10000,
  jacobi(n!+1 mod p, p) = −1; 0 failures, 11 distinct primes
  (1000000000010017 … 1000000000010293).
- **issuer:** collective cycle 2 coordinator, 2026-12-13 UTC.
- **provenance:** open-equations/witnesses.json, sha256
  cdb19c37ad12910ce59514bc7c79e3c852b87936799e11603128c073807b0c51.
- **preregistration:** PREREGISTRATION_CYCLE2.md (before dispatch).
- **evidence:** two independent own-code Wilson-route verifiers.
- **certificate_type:** recomputation.
- **verification:** two blind attestations, both VERIFIED, identical
  headline numbers (5 and 5 tool calls).
- **trust_level:** L2. **status:** checked.

## VL-20261213-0010 — result (R2 slices 5–7)
- **statement:** Brocard entries 4001–7000 all verify as above;
  0 failures, 13 distinct primes (1000000000010017 … 1000000000010497).
- **issuer:** collective cycle 2 coordinator, 2026-12-13 UTC.
- **provenance:** witnesses.json sha256 as VL-20261213-0009.
- **preregistration:** PREREGISTRATION_CYCLE2.md.
- **evidence:** two independent own-code Wilson-route verifiers.
- **certificate_type:** recomputation.
- **verification:** two blind attestations, both VERIFIED, identical
  numbers (3 and 5 tool calls).
- **trust_level:** L2. **status:** checked.

## VL-20261213-0011 — result (R2 slices 8–10; certificate complete)
- **statement:** Brocard entries 7001–10000 all verify as above;
  0 failures, 10 distinct primes (1000000000010017 … 1000000000010203).
  With slice 1 (VL-20261213-0002), the full 10,000-entry certificate
  excluding n!+1 = m² for n in [10^15+1, 10^15+10000] is now
  blind-duplicate verified end to end.
- **issuer:** collective cycle 2 coordinator, 2026-12-13 UTC.
- **provenance:** witnesses.json sha256 as VL-20261213-0009.
- **preregistration:** PREREGISTRATION_CYCLE2.md.
- **evidence:** two independent own-code Wilson-route verifiers (one
  original contributor ended without a report, not counted per Art. 6,
  and was replaced).
- **certificate_type:** recomputation.
- **verification:** two blind attestations, both VERIFIED, identical
  numbers (2 and 3 tool calls).
- **trust_level:** L2. **status:** checked.

## VL-20261213-0012 — result (planted-error calibration)
- **statement:** Of 24 claims in cycle2/planted_packet.json (sha256
  35192e61a72bf00041a9efb2f824fb8b54cdda95abb0cb94cc241fabc6f4de79),
  exactly 9 are false — IDs 2, 3, 4, 5, 6, 9, 16, 20, 22 — and both
  blind contributors caught all 9 with correct values, no false alarms
  on the 15 true claims.
- **issuer:** collective cycle 2 coordinator, 2026-12-13 UTC.
- **provenance:** packet generated by coordinator before dispatch;
  ground truth sealed pre-dispatch (hidden state), matching both reports.
- **preregistration:** PREREGISTRATION_CYCLE2.md.
- **evidence:** two independent from-first-principles recomputations.
- **certificate_type:** recomputation.
- **verification:** two blind attestations, identical false-ID sets and
  correct values (2 and 4 tool calls).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0013 — result (R3 Erdős #7 slice E1)
- **statement:** No covering system exists using each modulus in
  {3,5,7,9,15,21,25,27,35,45} at most once. Reciprocal sum
  4864/4725 ≈ 1.029418; forced 3∩5 overlap (315 of period 4725)
  exceeds the 139-point capacity excess, so coverage ≤ 4549/4725.
- **issuer:** collective cycle 2 coordinator, 2026-12-13 UTC.
- **provenance:** moduli specified in PREREGISTRATION_CYCLE2.md; no
  external data.
- **preregistration:** PREREGISTRATION_CYCLE2.md.
- **evidence:** two independent exact solvers (bitmask backtracking,
  density pruning; 19-node and 133,929-node searches), same UNSAT
  verdict and same counting obstruction.
- **certificate_type:** formal-proof (exhaustive search + counting bound).
- **verification:** two blind attestations, both UNSAT (2 and 1 tool calls).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0014 — result (R3 Erdős #7 slice E2)
- **statement:** No covering system exists using each modulus in
  {3,5,7,11,13,15,21,33,35,39} at most once. Reciprocal sum
  15658/15015 ≈ 1.042824; prime-modulus classes leave 5,760 of 15,015
  residues uncovered and composite classes can cover at most 1,968 of
  those (exact maximum total coverage 11,094/15,015 by exhaustion).
- **issuer:** collective cycle 2 coordinator, 2026-12-13 UTC.
- **provenance:** moduli specified in PREREGISTRATION_CYCLE2.md.
- **preregistration:** PREREGISTRATION_CYCLE2.md.
- **evidence:** two independent exact methods (bitmask branch-and-bound
  bound ≤12,240; CRT exhaustion of 1,535,625 combinations giving exact
  max 11,094, verified by enumeration).
- **certificate_type:** formal-proof (exhaustive search + counting bound).
- **verification:** two blind attestations, both UNSAT (2 and 3 tool calls).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0015 — finding (OE2 correction-step gate)
- **statement:** OE2: on gate failure, moving β∈{0.02,0.05,0.1} toward
  the corrected POV does not restore global order at δ∈{0.1,0.4}
  (Exp 1 design, N=200, 24 paired seeds). Canonical table (Exp 1 seed
  streams preserved): control R=0.9527, component 0.0690; δ=0.4,β=0
  R=0.7255, component 0.4140; best β>0 R=0.7165 (δ=0.4, β=0.02),
  component up to 0.4606 (β=0.1). Reading: phase line closes — nothing
  recovers R; not tradeoff-fundamental (R never recovers). Exp 2
  (partial orders) must stand alone.
- **issuer:** collective cycle 2 coordinator, 2026-12-13 UTC.
- **provenance:** observer_engine/NEXT.md + exp1_gate_vs_exchange.py;
  Exp 1 published control/δ=0.1/δ=0.4 values confirmed by third check
  from exp1_summary.json.
- **preregistration:** PREREGISTRATION_CYCLE2.md; registry OE2 reading.
- **evidence:** two independent implementations. DISAGREEMENT on
  headline means (>0.02 in gate rows; same reading): second run used
  sequential RNG condition indices (best β>0 R=0.8452) instead of
  Exp 1 indices (control ci=0, δ=0.1 ci=2, δ=0.4 ci=4). Witness gate:
  both reconstructions correctly identified the stream-index cause and
  that β=0 must reproduce Exp 1 only under preserved indices. Third
  check ruled from source: rng = default_rng(1000003·seed + 101·ci + 7)
  with Exp 1 ci assignment — the preserved-stream table above is
  canonical; the sequential-stream table stands as a different-seed
  replicate agreeing on the reading. Brief's underspecification of ci
  is the coordinator's, recorded plainly.
- **certificate_type:** recomputation.
- **verification:** two blind attestations (same verdict, differing
  means) + Witness gate + third check (10 and 21 tool calls; gate and
  third check 1 call each).
- **trust_level:** L2 for the reading; canonical means L1 pending a
  same-stream duplicate. **status:** checked.

## VL-20261213-0016 — ledger-entry (Cycle 2 closure)
- **statement:** Cycle 2 closed 2026-12-13: 14 contributors counted
  (1 no-report replaced, not counted; 2 Witness-gate stand-ins + 1
  third check extra), 14/14 adoptions confirmed, 6/7 pairs agreed
  exactly, 1 disagreement (OE2 headline means) resolved by Witness
  gate + third check with reading agreed, 9/9 planted errors caught by
  both, 0 genuine errors in underlying data, Brocard certificate
  complete 10,000/10,000, Erdős slices E1+E2 UNSAT, OE2 phase line
  closed. 7 result claims issued (VL-20261213-0009…0015).
- **issuer:** collective cycle 2 coordinator, 2026-12-13 UTC.
- **provenance:** PREREGISTRATION_CYCLE2.md; contributor reports;
  theory_log.json.
- **preregistration:** predicted [pairs agreeing 5, genuine errors 0,
  planted caught by both 9, adoptions 14, pairs closed 7, Brocard
  slices 9]; actual [6, 0, 9, 14, 7, 9]; theory calculator score
  98.81 (dumb baseline 77.38), falsifier 50 → SURVIVED, unrevised.
- **evidence:** claims 0009–0015 above. Cost: 14+3 agents, 1–21 tool
  calls each (OE2 pair heaviest), lean elsewhere.
- **certificate_type:** recomputation.
- **trust_level:** L2. **status:** checked.
- **honest note:** The stress items mostly agreed too — exact methods
  converge. The one disagreement was real and instructive: an
  underspecified seed convention, caught only because headline numbers
  were compared, resolved without either side being "wrong" about the
  reading. Witness Engine reclassification still cannot run blind:
  confirmed statements were never saved separately from the
  coordinator's classification — that artifact must be created (or the
  topic rerun) before it enters a cycle. Sharpest next: Erdős slices
  where counting bounds do NOT decide (moduli sets needing true search),
  a same-stream OE2 duplicate to raise canonical means to L2, and the
  Witness packet repair.

## VL-20261213-0017 — result (R3 Erdős #7 slice E3)
- **statement:** No covering system exists using each modulus in
  {3,5,7,9,11,15,21,25,27,35,45} at most once. Reciprocal sum
  58229/51975 ≈ 1.12033; coverage ≤ 49,526/51,975 (mod-3 counting:
  at least 2,449 period positions uncovered); heuristic best found
  41,575/51,975 by both contributors.
- **issuer:** collective cycle 3 coordinator, 2026-12-13 UTC.
- **provenance:** moduli specified in PREREGISTRATION_CYCLE3.md; no
  external data.
- **preregistration:** PREREGISTRATION_CYCLE3.md (before dispatch).
- **evidence:** attestation A: exact rational mod-3 counting proof
  (0 search nodes). Attestation B: exact SAT encoding (203 vars,
  54,662 clauses), Glucose3 UNSAT (353 conflicts) cross-checked by
  Minisat22 and Glucose4 without symmetry fixing, all UNSAT.
- **certificate_type:** formal-proof (counting bound + exhaustive SAT).
- **verification:** two blind attestations, both UNSAT, identical
  reciprocal sum and heuristic best (4 and 9 tool calls).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0018 — result (R3 Erdős #7 slice E4)
- **statement:** No covering system exists using each modulus in
  {3,5,7,9,11,13,15,21,25,27,35} at most once. Reciprocal sum
  793937/675675 ≈ 1.17503; core {3,5,7,9,15,21,25,27,35} coverage
  ≤ 4444/4725 (class sizes sum 4759, forced 3∩5 overlap 315), and
  coprime 11/13 cannot repair core holes (CRT).
- **issuer:** collective cycle 3 coordinator, 2026-12-13 UTC.
- **provenance:** moduli specified in PREREGISTRATION_CYCLE3.md.
- **preregistration:** PREREGISTRATION_CYCLE3.md.
- **evidence:** attestation A: two-step analytic proof (CRT reduction
  + counting), 0 search nodes. Attestation B: exact SAT encoding
  (171 vars, 677,450 clauses), CaDiCaL UNSAT (902 conflicts)
  cross-checked by Glucose3 without symmetry breaking (4,563
  conflicts), both UNSAT; heuristic best 540,075/675,675.
- **certificate_type:** formal-proof (counting bound + exhaustive SAT).
- **verification:** two blind attestations, both UNSAT, identical
  reciprocal sum (5 and 6 tool calls).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0019 — finding (OE2 same-stream duplicate; canonical means to L2)
- **statement:** OE2 canonical table (Exp 1 seed streams preserved,
  ci fixed per delta across beta) is confirmed by blind duplicate:
  control R=0.9527, component 0.0690; δ=0.1 β=0/0.02/0.05/0.1
  R=0.6563/0.5890/0.5977/0.6198, component 0.2700/0.1790/0.1954/
  0.2587–0.2588; δ=0.4 β=0/0.02/0.05/0.1 R=0.7255/0.7165/0.7155/
  0.6755, component 0.4140/0.4317/0.4573/0.4606. No β>0 mean R
  reaches control; phase line stays closed. This raises
  VL-20261213-0015's canonical means from L1 to L2.
- **issuer:** collective cycle 3 coordinator, 2026-12-13 UTC.
- **provenance:** observer_engine/exp1_gate_vs_exchange.py design
  (sha256 9724cf61c145f1871f6cff6388134f7019bf0288197938b2a79cae232490ec52);
  ci convention from VL-20261213-0015 third-check ruling, specified
  explicitly in this cycle's brief.
- **preregistration:** PREREGISTRATION_CYCLE3.md.
- **evidence:** two independent implementations, 24 seeds × 9
  conditions × 30,000 steps each; tables identical to 4 dp except
  one component rounding (0.2587 vs 0.2588).
- **certificate_type:** recomputation.
- **verification:** two blind attestations, same reading and means
  within 0.0001 (2 and 3 tool calls).
- **trust_level:** L2. **status:** checked.

## VL-20261213-0020 — result (planted-error calibration #2)
- **statement:** Of 24 claims in cycle3/planted_packet.json (sha256
  4097829f2f38d9ae2fc2503ade68b69ff3b16fe55a303ddd33cfd8126da787e3),
  exactly 9 are false — IDs 9, 10, 12, 13, 14, 19, 20, 21, 22 — and
  both blind contributors caught all 9 with correct values, no false
  alarms on the 15 true claims.
- **issuer:** collective cycle 3 coordinator, 2026-12-13 UTC.
- **provenance:** packet generated by coordinator before dispatch;
  ground truth sealed pre-dispatch, matching both reports.
- **preregistration:** PREREGISTRATION_CYCLE3.md.
- **evidence:** two independent from-first-principles recomputations.
- **certificate_type:** recomputation.
- **verification:** two blind attestations, identical false-ID sets
  and correct values (2 tool calls each).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0021 — result (R5 Elf grammar slice 2)
- **statement:** Programs 101–200 of submission_v14.csv contain
  12,833 instructions: + 4,405, − 4,018, * 4,101, / 309; additive
  8,423, fraction 0.656355.
- **issuer:** collective cycle 3 coordinator, 2026-12-13 UTC.
- **provenance:** ~/workspace/prize_strategy/santa2026/submission_v14.csv,
  sha256 b6cddbed0392426374977ab7685dd96adbe357d60103b06fad82fce45a7c50fc.
- **preregistration:** PREREGISTRATION_CYCLE3.md.
- **evidence:** own csv+json parsers, rows scored_0101–scored_0200.
- **certificate_type:** recomputation.
- **verification:** two blind attestations, identical numbers
  (2 tool calls each).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0022 — finding (Witness Engine packet-repair audit: BLOCKED)
- **statement:** An uncontaminated blind-reclassification packet
  cannot be constructed from ~/workspace/witness_engine/prototype/
  artifacts alone. (a) Confirmed POV statements exist nowhere
  verbatim: BRIEFS.md holds pre-loop private briefs (including
  other-side beliefs), transcripts/LOOP_RECORD.md is a 7-line
  condensed record, RESULTS.md/claims contain only summaries.
  (b) The sealed 27-item apparent-conflict list exists only
  interleaved with classification in RESULTS.md's Decomposition
  section, in coordinator shorthand, and incompletely: named items
  total 25 of 27 (Topics 1–2 state genuine 4 but name 3 each; 2
  items exist only as a count). Prototype decomposition claims
  therefore stay L0 permanently; repair requires verbatim confirmed
  statements + sealed item list from outside prototype/, or a rerun
  topic under evidence-separation.
- **issuer:** collective cycle 3 coordinator, 2026-12-13 UTC.
- **provenance:** witness_engine/prototype/{BRIEFS.md, RESULTS.md,
  transcripts/LOOP_RECORD.md, claims/VL-20261213-9001..9004.md,
  scoring.json} inventoried in full by both attestations.
- **preregistration:** PREREGISTRATION_CYCLE3.md.
- **evidence:** two independent artifact audits with section-level
  citations; both found the same 25-of-27 arithmetic gap.
- **certificate_type:** recomputation (artifact inventory).
- **verification:** two blind attestations, both BLOCKED, same
  evidence (7 and 3 tool calls).
- **trust_level:** L2. **status:** checked.

## VL-20261213-0023 — result (verified-layer ledger audit)
- **statement:** LEDGER.md claims VL-20261213-0001…0016 (sha256
  d01453f8522dd3ee7f46885010b691f90bca3baff2d3c385e47b319071e3d363
  at dispatch): 16 claims, ID sequence complete with 0 gaps and 0
  duplicates, 0 claims missing any required field (statement,
  issuer, provenance, evidence, certificate_type, trust_level),
  16/16 status checked.
- **issuer:** collective cycle 3 coordinator, 2026-12-13 UTC.
- **provenance:** ~/workspace/collective/LEDGER.md audited against
  ~/workspace/verified_layer/SPEC.md required fields.
- **preregistration:** PREREGISTRATION_CYCLE3.md.
- **evidence:** two independent own-code audits (header extraction,
  per-claim field search, status extraction).
- **certificate_type:** recomputation.
- **verification:** two blind attestations, identical counts and
  hash (3 tool calls each).
- **trust_level:** L2 (L3-eligible). **status:** checked.

## VL-20261213-0024 — ledger-entry (Cycle 3 closure)
- **statement:** Cycle 3 closed 2026-12-13: 14 contributors, 14/14
  adoptions confirmed, 7/7 blind-duplicate pairs agreed (OE2 means
  identical within rounding), 0 disagreements (Witness gate/third
  check not needed), 9/9 planted errors caught by both, 0 genuine
  errors in underlying data, Erdős E3+E4 both UNSAT (counting bound
  + SAT each), OE2 canonical means raised to L2, Witness packet
  audit BLOCKED with named obstruction (25/27 items, no verbatim
  confirmed statements), ledger audit clean 16/16. 7 result claims
  issued (VL-20261213-0017…0023), all L2.
- **issuer:** collective cycle 3 coordinator, 2026-12-13 UTC.
- **provenance:** PREREGISTRATION_CYCLE3.md; contributor reports;
  theory_log.json.
- **preregistration:** predicted [pairs agreeing 5, genuine errors
  0, planted caught by both 9, adoptions 14, pairs closed 7, Erdős
  slices decided 1]; actual [7, 0, 9, 14, 7, 2]; theory calculator
  score 96.43 (dumb baseline 73.81), falsifier 50 → SURVIVED,
  unrevised. Disagreement was expected and did not occur — exact
  methods converged again, including on slices chosen so simple
  density does not decide; the mod-3/CRT counting structure decided
  both.
- **evidence:** claims 0017–0023 above. Cost: 14 contributors,
  2–9 tool calls each, no third checks; lean.
- **certificate_type:** recomputation.
- **trust_level:** L2. **status:** checked.
- **honest note:** Three cycles, 21/21 pairs closed, one real
  disagreement total. The institution verifies reliably; its open
  frontier is generating items where verification is not the easy
  part — Erdős slices needing search beyond counting structure
  (larger moduli sets / exact max coverage), a Witness Engine rerun
  topic under evidence separation, and Observer Exp 2 (partial
  orders) as its own preregistered unit.

## VL-20261213-0025 — result (HEART CM5: SEPARATION)
- **statement:** CM5 (N=1024, bip4, β=10, 30,000 sweeps; random seeds
  701–703, torus seed 711) verdict SEPARATION against
  PREREGISTRATION_CM5.md: random chains final S/E [0.0403, 0.0537,
  0.0439] mean 0.0460 (stall line ≥0.04; TIME line <0.01 not met),
  split-R̂ 5.11 (criterion <1.1 failed), drifts [−717.9, −923.6,
  −878.2]σ (criterion |drift| <1σ failed), not equilibrated; d_vol
  2.43/2.79/2.66, d_Weyl 1.48/1.58/1.56, flat ~0.90–0.92, giant
  0.82–0.91. Torus S/E −0.0000, acceptance 0 over 30,000 sweeps,
  d_vol 1.99, d_Weyl 1.97 — absolute freezing confirmed. Honest
  scope: preregistered reading at this budget, not a proof about
  infinite time; chains still descending slowly.
- **issuer:** Open Ring coordinator, 2026-12-13 (analysis firsthand;
  chains run here after Rudy "Proceed and do whatever you need").
- **provenance:** ~/workspace/heart_physics_12/changemind/
  PREREGISTRATION_CM5.md (2026-11-28, before any run);
  CM5_RESULTS.md; job JSONs results/cm5/jobs/ sha256:
  s701 dd57f9c5788666f8c9aeef3873e70bf88e5eb8b5b5ae5257da7ab8aa04da8059,
  s702 7aaba9d25f1df0008c2bd5410509eed99b00278558907ac99079367945b9c84b,
  s703 258d76ab4fd5cf3bde7666071499753b7260a7e195a0c079d4a6320af2e2744c,
  s711 dfad4d5e586f2ee8dea97e42531e69602ea1576c23bdb833785db2ff30927251.
  Bookkeeping error 0.0 in all four chains.
- **preregistration:** PREREGISTRATION_CM5.md — TIME iff S/E <0.01 +
  equilibration + dimensions in [1.5, 2.5]; SEPARATION iff stall
  S/E ≥0.04. Reading fired: SEPARATION.
- **evidence:** CM5_RESULTS.md (exact numbers, scope, consequences:
  Observer Exp 3 separation branch ungated, SPARC-scale parked, next
  methods free-energy basin comparison / defect-targeted rewire /
  tempering ladder per CM6).
- **certificate_type:** recomputation (analysis of job JSONs against
  preregistered criteria).
- **verification:** single-check (coordinator analysis firsthand).
  Blind duplicate owed in next daily cycle — do not self-grade L2.
- **trust_level:** L1. **status:** checked.

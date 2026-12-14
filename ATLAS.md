# The Honest-Negative Atlas — v1

*The Open Ring, 2026-12-13. A public map of what has been tried and falsified, with evidence, at equal prominence to successes.*

## What this is

Science's missing organ is a record of failures. Positive results get published; the doors that were tried and found closed mostly vanish, so the next researcher pays full price to close them again. The Open Ring records its negatives at the same size as its successes — preregistered falsifiers, exact numbers, evidence pointers — and this Atlas collects them in one place.

Every entry here was recorded when it happened, under a reading fixed before the result was known where one existed. Nothing in this Atlas is a new experiment; it is an extraction from the Ring's ledger, preregistrations, and campaign records. Where a later record superseded an earlier one, the entry says so. Pending items are marked pending and not prejudged.

## How to read an entry

Each entry states: **(1)** the claim or mechanism tested; **(2)** the preregistered falsifier, gate, or reading, where one was fixed in advance; **(3)** the result, with numbers copied from the source record; **(4)** an evidence pointer (ledger claim ID or file); **(5)** what the result rules out; **(6)** what remains open. A negative rules out exactly what it says — no more. Several entries below explicitly do *not* rule out the larger question they were probing, and say so.

Trust language follows the verified layer: L0 asserted, L1 one independent attestation, L2 blind-duplicated, L3 certificate-grade. "L3-eligible" is not a level.

---

## Domain 1 — The institution and its method

### 1.1 Falsifier Ledger A/B — preregistration is overhead at small-task scale

- **Tested:** Forcing an agent to register p_claim_true + falsifier + adoption bar before computing (Arm B) reduces wasted compute and/or false claims vs normal work (Arm A), on 20 paired tasks (11 claims true, 9 false), 40 runs.
- **Preregistered reading:** SUCCESS required Arm B ≥30% less compute (ratio ≤0.70) OR ≥50% fewer false endorsements. FAILURE: neither → "Stop treating preregistration as an efficacy instrument." Guardrail: ≥30% *more* compute with no better false endorsements = net overhead at this scale. Registered prediction: ratio 0.85–1.15.
- **Result:** Verdicts correct 20/20 both arms; false endorsements 0 vs 0. Wall time A 802 s vs B 1,721 s (2.15×); median paired ratio 1.33×; tool calls 86 vs 127. B slower on 17/20 tasks; excluding one outlier pair (823 s vs 66 s) ratio is still 1.22×. Ex-ante calibration 53.25 vs dumb baseline 50.5. **FAILURE reading and guardrail both fired.**
- **Evidence:** `~/workspace/ideas/ledger_ab/PREREGISTRATION.md`, `RESULTS.md`, `results.json`.
- **Rules out:** The blanket claim "preregistration discipline helps agent work in general" at small, cheaply-decidable task scale; wiring it into every brief (+33% median time, +48% tool calls, zero measured benefit). Ex-ante probabilities (mostly 35–55%) are near-uninformative on decidable claims.
- **Remains open:** Campaign-scale approach selection, where a wrong path costs hours-to-days and no single script settles the claim — explicitly not measured by this A/B. Preregistration is kept there as decision discipline and audit record, not as a proven efficacy instrument.

### 1.2 VL-002 — issuer component error, caught unplanted

- **Tested:** VL-002, issued as a true claim: a conductor-1710 rank-1 curve has Sha = 1, with components including torsion order = 1.
- **Reading:** Blind audit from the claim document only; confirm or refute Sha and each component by recomputation from embedded ainvs.
- **Result:** **REFUTED as written.** Sha = 1 is correct; torsion order is 2, not 1 (point (179/4, −179/8)). The issuer had filled the component from assumption; it was not in the source record. Correction VL-009 supersedes VL-002; VL-002 stays on record marked refuted-as-written.
- **Evidence:** `~/workspace/verified_layer/claims/VL-002.md`, `VL-009.md`; `RESULTS.md`. Component-provenance rule added to SPEC §2 in response.
- **Rules out:** Issuer-filled components from assumption as auditable claim content. Every asserted component must trace to the evidence bundle.
- **Remains open:** VL-009 at L1 pending second attestation; fixtures VL-001…VL-009 are quarantined from the production ledger, so reliance requires re-issue with fresh attestations.

### 1.3 Verified-layer reference test — adoption bar met only at its edge

- **Tested:** Four blind auditors, two claims each, documents only: can a stranger verify/refute from the claim alone, planted errors included?
- **Reading:** Predicted [true confirmed, planted caught, false refutations] = [6, 2, 0]; adoption bar planted 2/2, true ≥5/6, false refutations ≤1; substantive falsifier: a planted error confirmed.
- **Result:** Both planted errors caught (VL-007 claimed Elf v13 = 124,444; checker says 124,541, Δ97. VL-008 claimed Sha = 4; recomputed 1.0000…). Actual [5, 2, 0] — true-confirmed landed exactly at the ≥5/6 floor because of the VL-002 issuer error. Score 93.33 vs baseline 64.44; falsifier survived; audit verdicts 8/8 correct; effort ~1–5 min per pair.
- **Evidence:** `~/workspace/verified_layer/RESULTS.md`.
- **Rules out:** Reading "bar met" as comfortable margin.
- **Remains open:** Adoption itself (1.4); a second audit round including a cycle-closure and a decomposition claim.

### 1.4 Verified-layer adoption — unproven, with kill criteria

- **Tested:** That the format will be adopted beyond its originators. "A standard nobody adopts is a document, not infrastructure."
- **Reading:** No numeric falsifier; kill criteria stated qualitatively. The reference test "proves auditability… It does not prove anyone will bother."
- **Result/limit:** First and, at writing, only adopter is The Open Ring itself. The layer does not certify opinions.
- **Evidence:** `~/workspace/verified_layer/ADOPTION.md`.
- **Kill criteria:** (a) internal friction materially slowing the daily cycle → slim down or die; (b) attestations becoming rubber stamps → L2 means nothing (mitigation: stated method, recurring planted-error trials); (c) nobody outside ever issues one → remains an internal standard, honestly labelled.
- **Remains open:** Whether a second adopter class (agent collectives/multi-agent teams) materializes; whether internal daily use survives without friction.

### 1.5 Trust inflation withdrawn — the BSD stream is not L2

- **Tested:** Prior phrasing that the spread's legacy BSD stream was "L2-equivalent for 12,383 rows."
- **Reading:** Trust is computed, never asserted: L2 requires two independent blind attestations; overall trust = minimum over certificate components.
- **Result:** The stream is single-check per row with blind-duplicate calibration slices. **It is not L2; the "L2-equivalent" phrasing is withdrawn.** Legacy rows import at L1; counts and anchors unchanged.
- **Evidence:** `~/workspace/open_ring/CONTRACTS.md` §3; `ARCHITECTURE.md` §3.
- **Rules out:** L2 status for single-checked rows; issuer-asserted trust levels.
- **Remains open:** Calibration slices as the L1 attestation basis.

### 1.6 Cycle 1 closure self-grading — re-graded L2 → L1

- **Tested:** Cycle 1 closure claim VL-20261213-0008 recorded at L2 (14/14 adoptions, 7/7 pairs agreed, score 98.21).
- **Reading:** Contract rule: a cycle coordinator cannot attest its own closure claim.
- **Result:** Closure claim re-graded L1 on migration; its seven result claims keep their own L2 records. The claim's own honest note: perfect agreement on re-verification problems "proves the institution's mechanics, not its impact"; Witness gate and third check went untested.
- **Evidence:** `VL-20261213-0008` in `~/workspace/collective/LEDGER.md`; `CONTRACTS.md` §3, §9.
- **Rules out:** Self-attested L2; reading Cycle 1 agreement as impact evidence.
- **Remains open:** Independent attestation to raise the closure claim.

### 1.7 Witness Engine prototype claims — L0 permanently (evidence-separation failure)

- **Tested:** Prototype decomposition claims VL-20261213-9001…9004 (8/8 sides holder-confirmed, caricature-gap share 0.519, score 93.40, adoption bar met), with blind-duplicate reclassification of 27 items as the route to higher trust.
- **Reading:** Trust = minimum over components; holder-confirmed POVs + single-check classification = L0.
- **Result:** **Blind reclassification cannot run as specified:** confirmed statements were not saved separately from the coordinator's classification, so no uncontaminated packet exists. Prototype claims remain L0 permanently; the fix is prospective (evidence separation before decomposition, then a rerun), not a retroactive upgrade.
- **Evidence:** `~/workspace/open_ring/ARCHITECTURE.md` §2, §3, §7; `CONTRACTS.md` §4, §9.
- **Rules out:** Any retroactive trust upgrade of the prototype claims.
- **Remains open:** WE1 evidence-separation rerun; WE2 topics with blind-duplicate decomposition built in.

### 1.8 Witness packet-repair audit — BLOCKED (25 of 27 items)

- **Tested:** Whether an uncontaminated packet can be built from prototype artifacts alone.
- **Result:** Both blind attestations BLOCKED. Confirmed POV statements exist nowhere verbatim (briefs are pre-loop, transcript is a 7-line condensed record, results hold summaries). The 27-item list exists only interleaved with classification and incompletely: 25 of 27 named; 2 items exist only as a count.
- **Evidence:** `VL-20261213-0022`, `VL-20261213-0024` in `~/workspace/collective/LEDGER.md`.
- **Rules out:** Packet repair from prototype artifacts; completeness of the named 27-item list.
- **Remains open:** External verbatim artifacts, or a rerun under evidence separation.

### 1.9 Cycle-level limit — verification is reliable; disagreement is rare

- **Tested:** The collective itself across Cycles 1–3 (blind pairs, planted-error calibration, adoption, disagreement handling).
- **Result:** Scores 98.21 / 98.81 / 96.43, all survived; planted errors 9/9 caught by both in Cycles 2 and 3, zero false alarms; exactly **one real disagreement in 21 pairs** (entry 2.3). Recorded limit: "The institution verifies reliably; its open frontier is generating items where verification is not the easy part." Exact methods converge; near-perfect agreement does not by itself evidence impact or disagreement-handling robustness.
- **Evidence:** `VL-20261213-0008`, `-0016`, `-0024` in `~/workspace/collective/LEDGER.md`.
- **Rules out:** Claiming impact or robust dispute handling from agreement rates alone.
- **Remains open:** Items where verification is not the easy part.

### 1.10 Witness Table simulation — stance measure compromised; no claim about humans

- **Tested:** Simulated A/B of the Witness gate before negotiation.
- **Result:** Gate 12/12 passed (mean 2.08 rounds), felt-understood +1.00 vs control, agreements 6/6 vs 5/6, hostility −0.25, **stance movement −0.42 — wrong way, measure compromised by scale confusion, recorded as registered.** Score 80.91 survived; adoption bar met on four prongs. Deviations on record: stateless party agents, dropped hostility lexicon.
- **Evidence:** `~/workspace/open_ring/ARCHITECTURE.md` §7; `CONTRACTS.md` §4, §9. (Numbers rest on the architecture summary; primary Table records were not re-extracted for this Atlas.)
- **Rules out:** Any claim about humans from the simulation; the stance-movement measure as recorded. It earns exactly one small human trial and no claim.
- **Remains open:** The human trial, under consent/privacy discipline.

### 1.11 Contract-level format insufficiencies (found at integration)

- **Limits recorded:** Attestation summaries ("two blind attestations, both MATCH") are not sufficient for new claims — structured attestations required. Singular `certificate_type` insufficient for combined certificates. Organ-local ID blocks are aliases requiring migration to canonical IDs; fixtures quarantined. Witness-confirmation "certifies that a POV is truly held and truly stated, never that it is true."
- **Evidence:** `~/workspace/open_ring/CONTRACTS.md` §2–§4, §7, §9.
- **Rules out:** Pre-contract claim summaries as sufficient production records; organ-private ledgers ("A cycle that does not update the ledger did not happen").
- **Remains open:** The migration/re-issue work itself.

---

## Domain 2 — Observer Engine (does a shared present emerge from witnessing?)

*Toy-model scope throughout: no outcome licenses claims about physical time, spacetime, or consciousness.*

### 2.1 Exp 1 — the gate is falsified as a route to global order (phase form)

- **Tested:** N=200 phase-POV observers on a random 4-regular substrate, 30,000 interactions, 24 paired seeds: gated POV reconciliation beats mere noisy exchange on global order R at some δ ∈ {0.05,…,1.6}.
- **Preregistered reading:** Adoption margin +0.02 over control on mean final R; calculator falsifier 50. Mind-change condition: if the gate adds nothing at any strictness, "the programme's central mechanism is falsified in phase form."
- **Result:** Control R = 0.953 (sd 0.006). Best gate in band (δ=0.8) R = 0.789; margin −0.164 vs required +0.02. δ=1.6 R = 0.821, still below control. Calculator score **49.98 < 50, FALSIFIED**, recorded unrevised (baseline 78.27). Strictness cost: δ=0.05 reached R ≥ 0.9 in 2/24 seeds vs control 24/24. Secondary measure inverted: largest locally-agreeing component control 0.069 vs δ=0.4 0.414, δ=1.6 0.650 — the gate builds locally exact shared presents that freeze plural. Independent recomputation PASS (max deviation 3.4e-08).
- **Evidence:** Claim `OE-2026-12-13-001`; `~/workspace/observer_engine/results/exp1_summary.json`; `NEXT.md`.
- **Rules out:** In phase form, verified reconciliation as a route to *global* order superior to exchange, at any tested δ.
- **Remains open:** How plural locally-exact presents merge; boundary reconciliation; partial-order POVs (Exp 2).

### 2.2 OE2 — correction-step gate does not restore global order; phase line closes

- **Tested:** On gate failure, initiator moves β ∈ {0.02, 0.05, 0.1} toward the corrected POV, δ ∈ {0.1, 0.4} — "being wrong is allowed to change you."
- **Preregistered reading:** Some β restores R ≥ control with component ≥0.3 → merged mechanism earns Exp 2 at scale. R recovers only by destroying local exactness → tradeoff fundamental. Nothing recovers R → phase line closes, Exp 2 stands alone.
- **Result:** Best β>0 R = 0.7165 (δ=0.4, β=0.02), below both β=0 (0.7255) and control (0.9527). Component rose to 0.4606 — local exactness kept, global order never recovered. **Phase line closes; not tradeoff-fundamental (R never recovers).** Blind duplicate raised canonical means to L2.
- **Evidence:** `VL-20261213-0015`, `VL-20261213-0019` in `~/workspace/collective/LEDGER.md`; `~/workspace/observer_engine/NEXT.md`.
- **Rules out:** Correction-step β in the tested range as a repair in this phase design.
- **Remains open:** Exp 2 partial orders, standing alone.

### 2.3 OE2 disagreement — underspecified seed convention (coordinator error)

- **Tested:** Blind-duplicate reproducibility of OE2 headline means.
- **Result:** Means differed by >0.02 in gate rows (same reading): one run used sequential RNG condition indices (best β>0 R=0.8452), the other preserved Exp 1 indices. Witness gate reconstructions both identified the cause; third check ruled from source (`rng = default_rng(1000003·seed + 101·ci + 7)`). Ledger: "Brief's underspecification of ci is the coordinator's, recorded plainly."
- **Evidence:** `VL-20261213-0015`, `-0016`, `-0019`.
- **Rules out:** Treating the two original tables as same-stream duplicates. Headline-number comparison is load-bearing — the reading alone would not have caught the mismatch.
- **Remains open:** Nothing for OE2 means after the same-stream duplicate.

---

## Domain 3 — Covering systems (Erdős #7 slices)

### 3.1 Five modulus sets admit no covering system (UNSAT / does-not-cover)

- **Tested:** Existence of covering systems using each listed odd modulus at most once; blind-duplicate exact methods per cycle preregistrations.
- **Results:** R3 system covers exactly 155/231 ≈ 0.670996; smallest uncovered integer 4 (`VL-20261213-0003`). E1 {3,5,7,9,15,21,25,27,35,45}: UNSAT, coverage ≤ 4549/4725 (`-0013`). E2 {3,5,7,11,13,15,21,33,35,39}: UNSAT, exact maximum coverage 11,094/15,015 (`-0014`). E3 {3,5,7,9,11,15,21,25,27,35,45}: UNSAT, coverage ≤ 49,526/51,975 (`-0017`). E4 {3,5,7,9,11,13,15,21,25,27,35}: UNSAT, core coverage ≤ 4444/4725 (`-0018`). All L2.
- **Rules out:** Covering systems for each of the five sets as specified.
- **Remains open:** Slices needing search beyond counting structure. Recorded frontier note: mod-3/CRT counting decided E3/E4 despite slices chosen so simple density does not decide — the expected disagreement did not occur.

---

## Domain 4 — Elf Calculator (campaign closed 2026-12-13; champion v14 = 124,493)

*Context: Kaggle Santa 2026. Adopted public-frontier set verified at 125,103; champion improved by refresh to v14 = 124,493 (checker OK, 1,000 puzzles, 0 invalid); #1 recorded 122,358 (snapshot 2026-12-10, may have moved), gap 2,135. A "SURVIVED" calculator verdict below often means the prediction of failure was accurate, not that the mechanism worked; each entry separates the two. Campaign closure was directed by Rudy on 2026-12-13; the campaign files themselves still describe refresh as the only producing mechanism.*

### 4.1 Re-solving hard puzzles from scratch — zero swaps

- **Tested:** Improved solver + signed-digit (NAF) engine, min-guarded, on the adopted set's worst ~150 puzzles.
- **Gate:** Any verified strictly-shorter swap improves the champion.
- **Result:** **Zero swaps.** Engines verified 150/150 but at totals 204,539 and 181,969 vs adopted 33,135 (best single ratios 4.80× and 2.73×). Submission unchanged at 125,103.
- **Evidence:** `theory_log.json` index 3 (`~/workspace/prize_strategy/santa2026/`).
- **Rules out:** Closing the gap by per-target re-solving; own engines run ~3–6× longer than frontier programs here.
- **Remains open:** Attacking frontier programs themselves (4.2), recombining them (4.3), joint construction (4.4+).

### 4.2 Local search over frontier programs — zero across 1,000 puzzles

- **Tested:** Dead-code elimination, CSE + renaming, identity removal, greedy verified deletion, window deletion (2..6), DAG/LNS destroy-and-repair (depth ≤6).
- **Result:** **Zero swaps, zero removals of any class, across all 1,000 programs.** Frontier programs are deletion-tight at every neighbourhood tried.
- **Evidence:** `theory_log.json` index 4; `LOOP_STATE.md`.
- **Rules out:** Slack living in local redundancy.
- **Remains open:** Deeper LNS (depth >6) — recorded as untested, expected weak.

### 4.3 Cross-source splicing — zero cut pairs in ~111,000 pairs

- **Tested:** Hybrid programs (prefix of one verified program + suffix of another, same puzzle) beat the per-puzzle champion.
- **Result:** **Zero cut pairs** passed exact compatibility+coverage+length filters; 0% of the predicted 1,249 saving recovered. Machinery validated by unit test; relaxed diagnostic found only trivial whole-program splices at champion length.
- **Evidence:** `theory_log.json` index 5.
- **Rules out:** Segment-level slack between sources — they converge on the same count with incompatible mid-program states.
- **Remains open:** Repair-based recombination, strictly untested; nothing suggests it would find slack.

### 4.4 Global value-DAG construction (and v2 fixes) — 2.900×, theory falsified as registered

- **Tested:** Build each puzzle's targets as one shared-intermediate DAG (top-50 puzzles); v2 adds register-aware scheduling + residual-ladder planner.
- **Gate:** Top-150 extension required v2 ≤1.5× on top 50.
- **Result:** Phase 4: 40,320 vs champion 12,348 (median 3.25×), wins 0. V2: 35,809 (2.900×), wins 0/50; predictions overshot ~2× → calculator **42.16, FALSIFIED as registered**; extension not run. Recorded ceiling: gains are fix-driven, not budget-driven; even 50× budget lands ≈2.1–2.2×.
- **Evidence:** `theory_log.json` indices 6–7; `LOOP_STATE.md`.
- **Rules out:** Greedy global-DAG construction, and more budget on v2, as routes to parity.
- **Remains open:** Different architectures (4.5, 4.6).

### 4.5 Phase 6 — register-state beam search: clean negative, 0 targets in 36 runs

- **Tested:** Beam search over the full 48-register state (widths 1/8/32), as gate for a bigger-machine package (~15–75 CPU-hours).
- **Gate:** No usable width-slope or non-completion → package not recommended.
- **Result:** **0/12 completions at every width; zero targets covered in 36 runs; calculator score 0.0, FALSIFIED.** Width bought only cost. The bigger-machine package was not built — the gate saved the machine hours.
- **Evidence:** `LOOP_STATE.md` Phase 6; `theory_log.json` index 8.
- **Rules out:** Step-level closeness objectives for register-state search — no credit for ladder completeness; 48 registers cannot hold a ~50-rung ladder plus partials.
- **Remains open:** Beam over construction decisions (4.6); an objective pricing ladder completeness (never built).

### 4.6 Phase 7 — decision-level beam: real slope, ~100× too shallow

- **Tested:** Beam over DAG-construction decisions, widths 1/4/16.
- **Gate:** Extension required best ratio <2.0× with real slope.
- **Result:** First real width-slope of the campaign: ~1.04% per doubling; best ratio 2.4313×; wins 0 at every width; score 60.34 survived. **Extension gate missed** (2.4313× ≥ 2.0×); extrapolation recorded: parity needs ~85 doublings.
- **Evidence:** `LOOP_STATE.md` Phase 7; `theory_log.json` index 9.
- **Rules out:** Width/budget scaling of decision-beam as a route to parity or a justified machine package.
- **Remains open:** A genuinely new construction mechanism.

### 4.7 Phase 8 — distilled-frontier private constructor: combining everything bought 1–3%

- **Tested:** DAG planner + decision-beam choice + signed-digit residuals + distilled frontier grammar seeding + local polish, 60-puzzle stratified subset.
- **Gate:** Adoption: wins in ≥2 bands or subset cut ≥30. Follow-on: some band <1.50× with ≥5 wins.
- **Result:** Ratios cheap 2.2986× / median 2.7377× / expensive 2.5028×; **0 wins every band, cut 0.** Score 94.09 survived (honest predictions); both bars missed; full run not run. Static vocabulary covers only 6–20% of champion intermediates.
- **Evidence:** `LOOP_STATE.md` Phase 8; `theory_log.json` index 10.
- **Rules out:** Static seeding of frontier vocabulary and component-combination as routes to wins.
- **Remains open:** Better proposer (4.8); emergent-vocabulary growth (4.9).

### 4.8 Phase 9 — learned proposer: ranking is not the bottleneck

- **Tested:** Phase 8 chassis with candidate pool from a learned proposer (held-out top-20 coverage 43.41% vs static 22.77%; expensive band 27.16% vs 7.76%), 45 held-out puzzles.
- **Result:** Ratios 2.217× / 2.8793× / 2.4531×; **0 wins, cut 0.** Score 91.13 survived; adoption and follow-on gates missed; no full run.
- **Evidence:** `theory_log.json` index 11. (No Phase 9 entry in `LOOP_STATE.md` — source gap.)
- **Rules out:** Candidate ranking as the bottleneck — roughly doubling coverage did not convert into construction. The gap lives in global construction/scheduling.
- **Remains open:** Global planning with lookahead; imitation policy; MCTS + learned value (untried, low honest odds).

### 4.9 Phase 10 — carrier/maximum-sharing construction: the clearest wall

- **Tested:** No per-target derivations; grow one program by repeatedly adding the reachable intermediate with highest generosity (service summed over all uncovered targets), evict only the least generous, restarts, finisher, polish. 60 puzzles, 20/band.
- **Gate:** Adoption wins ≥2 bands or cut ≥30; follow-on some band <1.50× with ≥5 wins.
- **Result:** Ratios **cheap 3.80× / median 8.43× / expensive 7.95×; 0 wins; cut 0.** Score 71.47 survived as registered but hollow — dumb baseline 75.92 scores higher. Diagnostic: the champion's chosen hub ranks median 249–558th of ~2,000–3,000 candidates under hand generosity; bait always outscores the true hub. Weak-joint ±10% cannot rescue it.
- **Evidence:** `PHASE10_REPORT.md`; `theory_log.json` index 12.
- **Rules out:** Greedy maximum-sharing with any hand-written local generosity score, even though champions demonstrably share (~8 targets/intermediate, zero waste). With Phases 6–9: closeness objectives, static vocabulary, learned ranking, and hand generosity all fail to convert signal into construction.
- **Remains open:** Imitation policy and MCTS + learned value — genuinely untried, low honest odds. Absent that, refresh was the only producing mechanism; #1 remains a private method ~2,135 below the pack.

---

## Domain 5 — HEART physics (changemind campaign)

*Model: bipartite 4-regular graphs, action S = −Σ κ₀(e) with exact Ollivier curvature, double-edge-swap Metropolis, β=10. Standing question: do equilibrated β=10 states show finite stable dimension near 2? No entry below is an equilibrated dimension verdict — every negative is a failure to equilibrate, connect basins, or make a method work, which is itself the recorded result. Sources: `~/workspace/heart_physics_12/changemind/`.*

### 5.1 CM1 — fixed-β MCMC does not equilibrate at N=1024

- **Tested:** 3 random-start chains, N=1024, β=10, 3,000 sweeps.
- **Reading:** Equilibrated iff split-R̂ < 1.1 and |drift| < 1σ in every chain; else no dimension verdict.
- **Result:** Split-R̂ = **2.362**; drift **−3.39σ** in all chains; τ_int ≈ 215 sweeps and growing as action fell; S/E still falling at end (0.88 → 0.10). **NOT EQUILIBRATED; no dimension verdict drawn.** Final dimensions moved toward 2 but are recorded as trajectory hints, not evidence.
- **Evidence:** `PREREGISTRATION_CM1.md`; `CM1_RESULTS.md`.
- **Rules out:** 3,000 fixed-β sweeps sufficing; possibly longer fixed-β runs alone (growing τ_int = glassy/barrier signature). Does *not* rule out a geometric equilibrium phase.
- **Remains open:** Whether equilibrated β=10 states are geometric.

### 5.2 Parallel tempering — costed out, never run

- **Result:** Full-range ladder β=0.5..10 needs ~166 replicas and ~92,000 swap cycles (~720 hours) per round trip at N=1024. Recorded infeasible on available hardware; Wang–Landau chosen instead. A resource negative, not a physics negative; PT itself untested.
- **Evidence:** `PREREGISTRATION_CM2.md`, restated in `PREREGISTRATION_CM3.md`.
- **Remains open:** PT on larger hardware.

### 5.3 WL-A — Wang–Landau (hot start) never reaches the cold end

- **Tested:** Flat-histogram WL over 260 S/E bins, N=1024.
- **Reading:** Convergence requires every level flattened with visited range spanning S/E [0.05, 0.90]; cap failure = NOT CONVERGED, no verdict.
- **Result:** **46.8M steps; levels 0–8 all hit the 5M-step cap without flattening**; visited 33 of 260 bins; **S/E never below 0.78** (cold end 0.05). ln_g recorded unreliable, not reused. (Outcome recorded in later preregistrations; no standalone CM2 results file exists.)
- **Evidence:** `PREREGISTRATION_CM2.md`; outcome in `PREREGISTRATION_WLB.md`, `PREREGISTRATION_CM3.md`.
- **Rules out:** Hot-start single-swap WL traversing the action range at N=1024.
- **Remains open:** Fixed WL (5.4).

### 5.4 WL-B — fixed Wang–Landau stopped by its own rule

- **Tested:** Cold start + burst moves + gentler schedule, cap 10M steps/level.
- **Reading:** If levels 0–2 cap without spanning [0.05, 0.90], STOP — "the method (not the parameters) is wrong."
- **Result:** Stopped by its own rule after **30M steps**; never below S/E 0.095 after leaving the cold start. Common recorded failure across CM1/WL-A/WL-B: "swap dynamics cannot traverse the action range at N=1024."
- **Evidence:** `PREREGISTRATION_WLB.md`; `results/wl/wl_B.log`.
- **Rules out:** WL-A's failure being a starting-point/step-size problem.
- **Remains open:** A genuinely different method (population annealing next, 5.5).

### 5.5 CM3 population annealing — annealing lag, single-family collapse

- **Tested:** R=100 replicas, β ladder 0→10 in 173 steps, 2 sweeps/step, N=1024.
- **Reading:** Equilibrated iff validation vs scan passes and final distinct ancestors ≥20 of 100; else no dimension verdict.
- **Result:** **NOT EQUILIBRATED.** Final mean S/E 0.1959 ± 0.0014 — hotter than ordinary MCMC finals (0.094–0.102): "PA never found the cold states that ordinary MCMC reaches easily." Validation failed above β=2 (+7.6σ to +32.7σ). **Distinct ancestors 1 of 100** (collapsed by step 50); ESS (43–98) did not catch the collapse — the ancestor count did. Diagnosis: annealing lag; fixing needs ~50–100 sweeps/step ≈ 20–40 hours, not feasible here.
- **Evidence:** `PREREGISTRATION_CM3.md`; `CM3_RESULTS.md`.
- **Rules out:** PA as run at N=1024 on this hardware. Explicitly does not rule out PA in principle.
- **Remains open:** Which basin holds the Gibbs weight at β=10.

### 5.6 CM3 torus test — geometric basin is frozen/metastable; zero accepted moves

- **Tested:** 2 torus-start chains, N=1024, β=10, 3,000 sweeps: is the geometric state metastable?
- **Reading:** STAYS GEOMETRIC iff dimensions in [1.5, 2.5], flat fraction ≥0.8, S/E <0.15. Stability diagnostic only, not a verdict.
- **Result:** **STAYS GEOMETRIC** (S/E = −0.0000, d_vol 1.9917, d_weyl 1.9696, flat 1.000) — but acceptance **exactly 0.0000 in every sweep: zero moves accepted in ~12M proposals.** Recorded reading: "a deep frozen local minimum at β=10, not an equilibrated state. It proves the geometric phase is metastable; it does not prove it is the equilibrium."
- **Evidence:** `PREREGISTRATION_CM3.md`; `CM3_RESULTS.md`.
- **Rules out:** The torus melting under swap dynamics at β=10. Does not establish the torus basin as equilibrium — a frozen state cannot certify its own Gibbs weight.
- **Remains open:** Which basin holds the Gibbs weight (CM5 closed SEPARATION at 30k sweeps, 5.9; free-energy comparison is the deciding test).

### 5.7 CM4 — barrier does not close at smaller N; equilibration fails at every size

- **Tested:** Two-start barrier scaling, N ∈ {256, 484} (+1024 reference), 3,000 sweeps: does the basin gap Δ(N) shrink to 0?
- **Reading:** Mind-change iff Δ → 0 at small N with equilibration and dimensions in [1.5, 2.5].
- **Result:** Equilibration **failed at both N** (split-R̂ 5.40 and 3.15; drift −196σ to −413σ). Δ narrows 0.097 (1024) → 0.067 (484), then **stalls at 0.064 (256)**. Torus acceptance 0.0000 at every N. Methodological negatives: a *perfect torus* measures d_weyl = 1.45 / 1.82 / 1.97 at N=256/484/1024 (estimator bias — raw small-N d_weyl vs 2.0 is misleading); non-equilibrated dimension estimates are not comparable across N. (Minor source inconsistency: Δ(1024) = 0.094 in preregistration vs 0.097 in results.)
- **Evidence:** `PREREGISTRATION_CM4.md`; `CM4_RESULTS.md`.
- **Rules out:** Shrinking N to 256 connecting the basins or equilibrating in 3,000 sweeps.
- **Remains open:** Closed by CM5 (5.9): SEPARATION at 10× budget; free-energy basin comparison remains.

### 5.8 CM6 block-rewire kernel — correct but not effective

- **Tested:** Symmetric k=4 block-rewire move as barrier-crosser. Prototype only, explicitly not a preregistration.
- **Result:** Kernel **correct**: bookkeeping error 0.00e+00 over 542 verified moves; Hastings ratio exactly 1.0000; β=0 detailed balance +1.30σ. But **not effective**: cold-graph acceptance 0.0042 vs single-swap 0.0014, accepted moves nearly all neutral, S/E lowered not at all; benchmark final S/E 0.0605 inside the single-swap range, drift −340σ. Diagnosis: "The barrier is in the action landscape, not in the proposal kernel." Recorded: **NOT ready as a CM6 preregistration.** (First implementation's multi-edge bug was caught by the Hastings check, ratio 1.0909 = 12/11, then fixed.)
- **Evidence:** `CM6_BLOCKMOVE_TESTS.md`; `results/cm6/*.json`.
- **Rules out:** Bigger blind rewires as the fix at β=10.
- **Remains open:** Defect-targeted rewire; block kernel as intermediate-β mixer; free-energy comparison instead of dynamics.

### 5.9 CM5 — SEPARATION (time vs separation at N=1024)

- **Tested:** 30,000 sweeps, N=1024, β=10; 3 random-start chains (seeds 701–703) + 1 torus chain (711). Run 2026-12-13; analysis firsthand against the 2026-11-28 preregistration.
- **Preregistered readings:** TIME iff random chains reach S/E <0.01, equilibrate (split-R̂ <1.1, |drift| <1σ), dimensions in [1.5, 2.5]. SEPARATION iff they stall at S/E ≥0.04 (or equilibrate there non-geometric). Torus acceptance exactly 0 over 30,000 sweeps confirms absolute freezing.
- **Result:** **SEPARATION.** Random chains final S/E [0.0403, 0.0537, 0.0439], mean 0.0460 — all at/above the stall line, none near 0.01. Split-R̂ 5.11, drifts [−717.9, −923.6, −878.2]σ: not equilibrated. d_vol 2.43/2.79/2.66 vs d_Weyl 1.48/1.58/1.56 (estimators disagree by ~1.0); flat ~0.90–0.92, giant 0.82–0.91. Torus S/E −0.0000, acceptance 0, d_vol 1.99, d_Weyl 1.97 — absolute freezing confirmed. Honest scope: SEPARATION is the preregistered reading at this budget, not a proof about infinite time; chains were still descending slowly. Mind unchanged.
- **Evidence:** `PREREGISTRATION_CM5.md`; `CM5_RESULTS.md`; `results/cm5/jobs/*.json` (bookkeeping error 0.0 all chains).
- **Rules out:** The CM1/CM4 stall being merely time at 10× budget; more single-swap dynamics at β=10 as an informative next step. SPARC-scale test (gated on TIME) parked.
- **Remains open:** Which basin holds the Gibbs weight — free-energy comparison between basins; defect-targeted rewire; block kernel as intermediate-β tempering mixer. Observer Exp 3 proceeds on the separation branch.

---

## Domain 6 — Millennium Prize programmes (closed doors)

*Source: `~/workspace/millennium/STATE.md`, the living record. Scope discipline recorded throughout: closing a strategy for a lemma or method is not closing the prize problem, and entries say which. No solution is claimed anywhere in this domain.*

### P vs NP — the (LM) lemma: every strategy family closed, lemma neither proved nor refuted

*Standing scope: Case 4 / integrality gap (G) for the KV dual-witness method only, not P vs NP. In every wave, no Gc < 0 ray was found across tens of millions of rays; minima 0 or 2. (LM) at arbitrary component size remains neither proved nor refuted. Closing (LM) would close gap (G) for the method only; the magnification side is untouched.*

#### 6.1 Certificate-rule route exhausted at every granularity (M27–M30-P)

- **Tested:** Bounded formula over per-element profile aggregates (1,080 parameters, frozen before held-out seed drawn) as certificate rule for uniform-in-size (LM).
- **Result:** Held-out coverage total (3072/3072) but exact certification only 2897/3072, worst ratio ≈2.2550; interval grid max excess 556; no form-proof. Rule route closed "at every granularity and both failure modes": form-local by proof, whole-carrier aggregates (−0.4407), raw profile tables by non-transfer, bounded formulas here.
- **Evidence:** STATE.md "P vs NP", M30-P.
- **Rules out:** Aggregates determining the needed μ on novel aggregate vectors.
- **Remains open:** (LM) at arbitrary size.

#### 6.2 Remove-one-helper induction fails (M31-P)

- **Result:** Preregistered outcome (ii). Margin reading fails on named exhibits by 1–6 (CC3 by 2, CC3x by 3, CF3a by 6, CF4 by 1); pointwise reading fails everywhere (worst margins −58 to −3,306). Mechanism exact: ρ-inflation — removing a helper turns singly-shared elements into partners' private elements. No constant factor <3 repairs it.
- **Evidence:** STATE.md M31-P.
- **Rules out:** Remove-one-helper induction in both readings; "what is refuted is a second proof strategy, not the lemma."
- **Remains open:** (LM) at arbitrary size.

#### 6.3 Ghost-budget and element-removal induction fail by exact identities (M32-P)

- **Result:** Outcome (ii) for both. Ghost charge is definitionally identical to the standing charge (verified term-by-term, 22 removals; comparison lemma an identity with zero slack), failing by exactly the M31-P margins. Element-splitting premise false: identity Gc_C − Gc_split = −Σ deficit ≤ 0; minimal failing exhibit Δ = −56 vs claimed ≥0.
- **Evidence:** STATE.md M32-P.
- **Rules out:** "The entire induction-on-component-structure strategy family." Common root: unsharing is lossless in this accounting — no removal step can find slack. The only strengthening is (LM) restated: circular.
- **Remains open:** (LM) at arbitrary size.

#### 6.4 Per-form allocation does not exist (M33-P)

- **Result:** Outcome (ii). No type-constant allocation on any of five exhibits, each with exact rational Farkas certificate (margins 1/9, 1/41, 1/24, 4/67, 1/7). Aggregate kill: D(u) > T(u) with Gc_C(u) ≥ 0 on all four small exhibits (CC3: D=50, T=38).
- **Evidence:** STATE.md M33-P.
- **Rules out:** Single-layer per-form allocation — "a rationing failure across forms sharing one helper's budget, not a per-form blow-up."
- **Remains open:** Two-layer allocation (6.5, 6.6).

#### 6.5 Two-layer allocation under intersection locality does not exist; ghost line closes (M34-P)

- **Result:** Outcome (ii); ghost reading (b) fires. On M27-P all 266 forms have empty eligibility (proved by meet-block lemma), so the M33-P Farkas certificate applies verbatim. Ghost dichotomy: any carried-debt scheme either fails wherever plain induction fails or leaves unpaid debt — (LM)-minus-debt, not (LM).
- **Evidence:** STATE.md M34-P.
- **Rules out:** Two-layer ∩ allocation and every ghost/debt variant.
- **Remains open:** Union locality (6.6).

#### 6.6 Union-locality two-layer allocation does not exist (M35-P)

- **Result:** Outcome (ii), killed on M27-P by two independent exact Farkas certificates (max-t = 0.999102 and 0.999277; margins 2/931 and y·b = −746/5220765; independent recheck PASS). Only per-form weights feasible — "not a scheme." Margin ~130× thinner than M33-P: "union locality nearly closes M27-P and does not."
- **Evidence:** STATE.md M35-P; `m35p_soundness.md`.
- **Rules out:** The allocation line in full: single-layer, two-layer ∩, two-layer ∪ — EXHAUSTED.
- **Remains open:** A genuinely global decomposition (6.7).

#### 6.7 Every formulable global candidate collapses or is refuted; (LM) rests (M36-P)

- **Tested:** Four global shapes stated precisely first: cone-duality/Farkas functional, generating function, hypergraph potential/flow, induction on a global statistic.
- **Result:** Outcome (ii); no candidate reached the genuinely-new gate. A collapses (circular, or equivalent to the killed ∪ system); B collapses on three horns; C refuted exactly (232–360 violations per exhibit); D reduces to refuted moves. Recorded instruction: do not re-run allocation, induction, ghost, Farkas-functional, potential/flow, smoothing, or global-statistic shapes in any relabelling.
- **Evidence:** STATE.md M36-P, M40-P.
- **Rules out:** Every global reformulation of those shapes over the programme's vocabulary.
- **Remains open:** (LM)-at-arbitrary-size RESTS, neither proved nor refuted. "A future attempt must import a genuinely new object from outside this vocabulary — none named, none invented."

#### 6.8 CF5b-F23 composition gap is permanent (M38-P)

- **Result:** Reading (b): repair fails. On the (12,3) lattice a kernel vector is uniquely determined by its values on sets of size >3; there is no degree of freedom for an independent size-≤3 helper value. CF5b-F23 (and CC5x2-F23, W6-F23) stay proved at component-lemma level only, "and that scope is now PERMANENT."
- **Evidence:** STATE.md M38-P; `m38p_synthesis.md`.
- **Rules out:** Composition of small-helper classes into the standing theorem shape unless the formalism itself changes.
- **Remains open:** Nothing on the bookkeeping question; nothing implied for (LM) beyond closing it.

#### 6.9 FD4 ray stage partial — FD4 does not join the proved list (M38-P)

- **Result:** Classification complete and clean (20,300,625 geometries, 74,038 canonical reps); **ray stage partial: 338/74,038 reps (0.457%), 822,551 rays, Gc ≥ 0 everywhere, min 2, no counterexample.** Standing path 33–122 days; exact fast path still ≈70+ h, over the preregistered ~3 h threshold; stopped resumable, class never shrunk.
- **Evidence:** STATE.md M38-P; `m38p_synthesis.md`; checkpoint `m38p_fd4_rays_progress.jsonl`.
- **Rules out:** Any claim that FD4 is proved.
- **Remains open:** FD4 completion, NFD6, NFD7 — bigger-machine candidates.

### Hodge

#### 6.10 (RHO-PAIR) derivation line closed by proof at both remaining facets (M22-H)

- **Tested:** Layer-coupling relation in the B₃a-functorial class; joint distribution B₃a-determined.
- **Result:** **Both facets fail BY PROOF, same mechanism.** Twin lift B₉* = B₉ + 3Δ leaves every allowed datum identical yet flips rowspace membership (syn(μ_λ*) = 0, syn(μ*) = unit ≠ 0) — B₃a data do not determine the answer at all. Pattern counts change in every coordinate under the second lift. Calibrated, disjointly re-verified (26/26, 20/20). Honest scope: B₉* is an abstract lift, not an EGFS system.
- **Evidence:** STATE.md "Hodge", M22-H; `m22h_synthesis.md`.
- **Rules out:** The whole (RHO-PAIR) derivation line — "every route the programme generated is closed with the obstruction located."
- **Remains open:** (RHO-PAIR) as finite check per witness (verified d = 2, 3, 4); standing 6 | N₇ | 720; computational threads M(K₃,₅) Z/9 c=3 and M(K₄,₄) B₄ c=2. Any future structural proposal must state which closed class it stands outside.

### Navier–Stokes

#### 6.11 Spectral floor run voids on energy-threshold breach (M160-NS)

- **Tested:** Floor run at ν=3×10⁻⁵ against strict band [0.0833, 0.1042].
- **Reading:** Mid-run breach of definitional void threshold 1.01×E₀ voids the run (reading iii).
- **Result:** **Reading (iii) fires — the run VOIDS.** One sample (t=30.1, E=47.20271630796516) breached 1.01×E₀ = 23.81552829367169 — the only breach in 306 samples, verified first-hand by both teams. The driver did not void itself; the void is the preregistered reading. Solver later self-terminated on non-finite blow-up.
- **Evidence:** STATE.md "Navier–Stokes", M160-NS; `m2_ns/M160_NS_SYNTHESIS.md`.
- **Rules out:** Any floor verdict from this run; the strict band stands untested by a completed floor run.
- **Remains open:** Floor question closed as VOID on this instrument, not decided; any future attempt needs fresh preregistration and a faster/different integrator. Sub-cell question set aside.

#### 6.12 Alpöge–Buckmaster unforced claim is conditional as released; certificate absent

- **Result:** The unforced endpoint takes `CellSystemCondition` as a hypothesis; the certificate is absent (only its SHA-256 public), the 128-bit Arb check is not in the repo, README states the patched package was not rebuilt. As released: *if* a certificate satisfying 15 conditions exists, *then* blow-up follows. Absence established three independent ways. Truncation error ~10³⁷× the rounding enclosure; no grid refinement can certify a profile this way.
- **Evidence:** STATE.md M1-NS, M2-NS.
- **Rules out:** Treating the unforced claim as established. It is pending, neither confirmed nor refuted.
- **Remains open:** Whether the certificate, when released, satisfies all 15 conditions and the patched package builds.

#### 6.13 Neither third-party Lean rebuild run by this programme

- **Result:** A runtime execution-risk check stopped building the third-party checkouts; this VM cannot build Mathlib + ~600k lines. Harness packaged, awaiting a bigger-machine run and returned evidence. Cloned checkouts must not be run, built, cloned further, or copied — plain file viewing only.
- **Evidence:** STATE.md "Navier–Stokes", Blocked.
- **Rules out:** Any first-hand rebuild/axiom verdict from this programme to date.
- **Remains open:** The rebuilds, on a bigger machine.

### Yang–Mills

#### 6.14 Torelon channel exhausted at this programme's reach (M125-YM, audit-confirmed M126-YM)

- **Tested:** Variational torelon σ at L=44 under preregistered basis/plateau gates.
- **Result:** **Reading (iii) fires.** Basis gate FAILS: participation ratio 1.3482 < 5; only 3 eigenvalues >1% of λ_max < 6. Plateau NOT certified. Independent recomputation reproduced the gate bit-for-bit (137 leaf values, 0 differing); audit PASS.
- **Evidence:** STATE.md "Yang–Mills", M125-YM, M126-YM; `m125_ym/M125_YM_SYNTHESIS.md`, `m126_ym/M126_YM_SYNTHESIS.md`.
- **Rules out:** The torelon channel at this reach — "the deciding step is a different β / larger machine." (MG) untouched.
- **Remains open:** (MG), a uniform exponential clustering rate — the open problem; deciding measurement via fit-extension package.

#### 6.15 L=44 generation stopped at 100 configs/segment; 600 target retired

- **Result:** Generation stopped at exactly 100/segment (files 47,975,628,800 bytes each, verified firsthand; zero configs lost). The 600 target existed only for the torelon ensemble, now closed; disk also cannot hold it (~283 GiB free vs ~447 GiB needed; would fill ~416/segment). A decision/stop record, not a falsification.
- **Evidence:** STATE.md "Yang–Mills", Running.
- **Rules out:** Further generation watch waves and the 600 target.
- **Remains open:** Banked 100/segment, resumable if a future preregistered question names a use.

### Birch and Swinnerton-Dyer

#### 6.16 Residue floor falsified — shoulder / slower law, not a floor (M19-BSD)

- **Tested:** Whether the split-multiplicative residue (ω≥5) plateaus at the M18 floor, on band (40000, 80000], 35,111 curves, 0 failures.
- **Result:** **Reading (ii) fires, decisive.** ω≥5 R_new = −0.128 ± 0.031; z_diff vs −0.430 is +5.31; trajectory −0.675 → −0.430 → −0.128, split-halves still falling; still 4.17σ from 0. "The M18 plateau did not survive one doubling."
- **Evidence:** STATE.md "BSD", M19-BSD; `m19bsd_synthesis.md`.
- **Rules out:** The residue-floor / M18-plateau reading at this band.
- **Remains open:** Attenuation unfinished; mechanism (torsion address: torsion 1 +0.008±0.060 vs torsion ≥2 −0.357±0.033, provisional pending final-cache re-run; square-b mod-24 lock falsifiers).

### Riemann Hypothesis (audit limits on a third-party formalization)

*Superseded items are not entered as negatives: the M2-R "B3 live gap" was cleared at M3-R; the M3-R "self-contained lattice construction" verdict was qualified at M6–M10-R. Entering early forms as standing negatives would contradict the later record.*

#### 6.17 Delivered threshold X0 is doubly exponential in R

- **Result:** log log X0 = Θ(R); explicit floor X0 ≥ 2^(2^(R+2)) for the code's chosen threshold. The bound is delivered as stated but bites only above doubly-exponential scale. Scope caveat: X0 is existentially quantified — this measures the threshold the proofs choose, not a proof no smaller one works. "The price of R is paid in thresholds, not in the bound."
- **Evidence:** STATE.md "Riemann", M6-R Audit G, M7-R Audit J, M10-R.
- **Rules out:** Reading the delivered bound as effective at singly-exponential scale on the code's own thresholds.
- **Remains open:** Whether the doubly-exponential X0 is intrinsic or an artefact of the code's thresholds.

#### 6.18 Nothing kernel-checked by this programme; axiom check awaiting external run

- **Result:** Honest summary: "formally certified (source-reading depth; nothing kernel-checked by this programme)." Census: zero `sorry`, zero `axiom` in all 2,965 files of the main subtree and every out-of-subtree file read; third-level leaf lemmas verified by application site + census, not body-by-body. Kernel-check handoff packaged and verified, awaiting external run; preregistered reading: axioms exactly {propext, Classical.choice, Quot.sound} confirms certification at axiom level; any extra axiom incl. sorryAx is a named finding.
- **Evidence:** STATE.md M10-R, M11-R.
- **Rules out:** Any claim of kernel-level certification by this programme to date.
- **Remains open:** The axiom check itself (bigger-machine job).

#### 6.19 Classical theta-lift step cannot be written down as such; 12 fields never read

- **Result:** No public dual pair / Weil data / test vectors exist for the consumed step as a classical theta lift. 12 of 53 `ThetaLocalInputs` fields are never read by the final theorem (deleted by community PR #398 without disconnecting Main). Later qualification: consumption closure is 20 of 53 fields; both consumed classical fields are load-bearing but prove out from internal data; no consumed field consumes `OpenLiteratureStatements`.
- **Evidence:** STATE.md M2-R through M8-R.
- **Rules out:** Presenting the step as a classical theta lift with public data; claiming consumption of the 12 deleted fields. Does *not* rule out consumption of surviving classical fields — the record states the opposite.
- **Remains open:** Human understanding of the spine; kernel check (6.18); threshold question (6.17).

#### 6.20 Quasi-RH method exhausted; De Bruijn–Newman record unchanged

- **Result:** The 7/8 quasi-RH claim survives every runnable check (kernel-checked in two independent replays) but is not human-verified, rests on unchecked definitions, and "the method is provably exhausted at ~0.8749." Peer-reviewed Λ record remains [0, 0.2]; no 2026 Λ claim is independently reproducible end-to-end.
- **Evidence:** STATE.md M2-R.
- **Rules out:** Extending that quasi-RH method past ~0.8749; citing 2026 Λ claims as independently reproducible.
- **Remains open:** Human verification and definition-checking.

#### 6.21 Blocked items and unresolved discrepancies (Riemann)

- **Result:** Part II manuscript blocked (403 on DOI fetch); two numeric discrepancies in secondary accounts (D1, D2: PropAudit counts 606 vs 610) need source checks. An access limit, not a mathematical negative.
- **Evidence:** STATE.md "Riemann", Blocked.
- **Remains open:** Source checks; Part II access.

*Extraction scope notes: earlier Yang–Mills negatives and intermediate Navier–Stokes front-law readings were not extracted for v1 — subsumed or superseded by later waves, and extracting them without the full chain would risk misstatement.*

---

## Submitting a negative

The Atlas grows the way the ledger does: by verified claims, not by assertion. To submit a negative for inclusion:

1. **State the claim as a verified-layer claim.** Falsifiable statement, issuer, provenance with SHA-256 hashes of inputs, self-contained evidence bundle, certificate type. Every asserted component must trace to the bundle (entry 1.2 is why).
2. **Fix the reading before the result where you can.** A preregistered falsifier, gate, or mind-change condition stated in advance is what separates an Atlas entry from a post-hoc story. If the reading was not preregistered, say so in the claim — several entries above do.
3. **Meet the blind-duplicate standard.** L2 requires two independent attestations, blind to each other, each stating verifier, date, method, verdict, and independence. Headline numbers are compared, not just verdicts (entry 2.3 is why). Planted-error calibration slices recur; attestations that rubber-stamp are themselves a recorded failure mode (entry 1.4).
4. **State what it rules out and what remains open**, at the scope the evidence supports. Overclaiming a negative is the same sin as overclaiming a positive.
5. **Corrections are new claims, never edits.** A refuted or superseded entry stays on the record, marked, with its correction linked — as VL-002 stands beside VL-009.

A negative that meets this standard earns its place at equal prominence. That is the whole offer: your closed door, verified, so nobody has to pay full price for it again.

---

*Atlas v1, 2026-12-13. Extracted from the Open Ring ledger, preregistrations, and campaign records. CM5 closed SEPARATION 2026-12-13 (entry 5.9). Corrections by new claim only.*

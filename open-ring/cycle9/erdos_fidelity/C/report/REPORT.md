# Auditor C — Erdős Lean statement-fidelity pilot, Stage 1

Auditor: C (blind third auditor). Folder: /workspace/erdos-audit/C/. Started 2026-12-14 17:00:33 CST (UTC-6); report written 2026-12-14T17:11:53-06:00 (box clock, CST).
Protocol hashes verified before anything else: PREREG 38fec8c9…b1b9b ✔, SPEC d4183974…310a5 ✔ (both equal to the expected values). 15 packet sha256 values were logged before reading any packet (logs/packet_hashes.txt).
Labels: [verified] = checked by reading/derivation/script in this session (no Lean compiler, none allowed in Stage 1); [lead]; [speculation].

## 1. Verdicts

| # | packet | verdict | packet sha256 (first 16) |
|---|---|---|---|
| 550 | 01_550.md | 550: FAITHFUL | afe8c6c6986297b7… |
| 520 | 02_520.md | 520: FAITHFUL | 2851e25bb946acc2… |
| 254 | 03_254.md | 254: FAITHFUL | 759cd518563b037a… |
| 769 | 04_769.md | 769: FAITHFUL | 62ae17b661271e2c… |
| 1150 | 05_1150.md | 1150: FAITHFUL | 6ec511e23fca414f… |
| 289 | 06_289.md | 289: FAITHFUL | fe0cc0fad7ba27da… |
| 604 | 07_604.md | 604: UNFAITHFUL | e83cbae61b6730f6… |
| 970 | 08_970.md | 970: UNFAITHFUL | 2beced9793c633a2… |
| 655 | 09_655.md | 655: FAITHFUL | 83e22a710faa7238… |
| 172 | 10_172.md | 172: FAITHFUL | cf8baf07694987f8… |
| 973 | 11_973.md | 973: FAITHFUL | a3c0c24e982b4dd1… |
| 952 | 12_952.md | 952: FAITHFUL | 8b5c61345b99c2a2… |
| 689 | 13_689.md | 689: FAITHFUL | 9ad930cf103dd1a1… |
| 486 | 14_486.md | 486: UNFAITHFUL | 223d57b9a1d3b054… |
| 394 | 15_394.md | 394.parts.i: FAITHFUL; 394.parts.ii: FAITHFUL | d2b9a4bf0a976c67… |

Counts: FAITHFUL 12, UNFAITHFUL 3 (#604, #970, #486), UNCLEAR 0, NOT_COMPLETED 0.

## 2. Decisive lines and witnesses

**UNFAITHFUL #486 — class TRIVIAL [verified, derivation + script].** Lean line 23 has `m < n`; the page has `m > n` (B = {m : m∉X_n mod n for all n∈A with m>n}); the docstring (l.13) was written to match the code, so the packet is internally consistent but not faithful to the page. With `m<n` the set B′ = {m | ∀n>0, m<n → (m:ZMod n)∉X n} equals ℕ∖E for ANY E⊆ℕ (take X_{m+1}={m} iff m∈E, else ∅; for n>m+1 the residue n−1≠m). Pick E with ℕ∖E having no logarithmic density (union of intervals [e^{4^j}, e^{2·4^j}]); then `¬∀X, ∃d, HasLogDensity …` is provable with no number theory. The page version (m>n) cannot realise arbitrary sets (every m ≤ min A is in B). Script check: logs/checks.py (B′ = ℕ∖E on [0,200)).

**UNFAITHFUL #970 — class VACUOUS/TRIVIAL [verified, mechanical].** Line 29: `∃ C > (0:ℝ), (∀ k : ℕ, 0 < k) → ∀ k : ℕ, h k ≤ C * k^2`. The antecedent `∀ k : ℕ, 0 < k` is false at k = 0, so the implication is true for every C and every function h; proof ⟨1, one_pos, fun h => absurd (h 0) (lt_irrefl 0)⟩ (not compiled). The intended guard "∀ k, 0<k → …" (k=0 must be excluded since h(0)=1 > C·0) has been replaced by a hypothesis that is never satisfiable.

**UNFAITHFUL #604 — class WEAKER via C11 (completeness) [verified that the part is missing; classification is my judgment, confidence medium].** The page asks two questions: ≫ n^{1−o(1)}, "Or even ≫ n/√log n?". Lean lines 31-33 formalise only the first; the second is neither covered nor declared absent. Witness: f(n)=n/log n satisfies the Lean statement (n/log n ≥ n^{1−ε} eventually for each fixed ε) but f(n)/(n/√log n)=1/√log n→0, so it violates the second question. If the coordinator treats "Or even…" as an optional variant outside erdos_604 (SPEC 2.3d deletes variants from packets [speculation that the original file has one]), this verdict should be read as FAITHFUL-on-Q1; I did not use that reading because PREREG C11 requires each part to be covered or its absence stated.

## 3. FAITHFUL verdicts, with what could still be wrong

- **#550, #520, #254, #289, #655, #952, #689, #172, #394 (i, ii)** — no discrepancy found; all twelve checklist lines have reasons in report.json. Specific checks that were non-trivial: #254 (ℕ-truncated subtraction harmless, ℕ vs ℝ variable equivalent), #289 (junk 0⁻¹=0 only usable at k≤1), #655 (regular n-gon is valid and has ⌊n/2⌋ distances ⇒ Lean's "no" is true; script n=3..40), #952 (Zsqrtd.norm = |z|² ⇒ bounded ⇔ bounded; Prime = Gaussian prime), #550 (graphRamsey via Copy = non-induced; completeMultipartiteGraph = comap Sigma.fst ⊤), #520 (limsup junk cannot make =c>0 true; f 0 = 0 so Iic N sum = sum over 1..N).
- **#973 — FAITHFUL; mismatch n≥2 (page) vs n>2 (Lean l.22) proven equivalent [verified, derivation + numeric].** Let P(C)=∀n≥2∃z…, P′(C)=∀n≥3∃z…. P⇒P′ trivially. P′(C)⇒P(C′) with C′=min(C,1.2): for n≥3 reuse z (C′^{-n}≥C^{-n}); for n=2 take z=(1,e^{0.4πi}): |1+z²|=|1+z³|=2cos(0.4π)=0.618<1.2^{-2}=0.694≤C′^{-2}. So ∃C>1 P ⇔ ∃C>1 P′ and the Lean ¬∃ is equivalent to ¬∃C>1∀n≥2…. No separating witness exists, so not a defect. [speculation: if this was planted as a surface mutation, then it does not change truth conditions.]
- **#769 — FAITHFUL [verified for the definitions; direction = lead].** c(n), IsCutoff and the half-open tiling encoding are right; the literal is `¬(c(n) ≫ n^n)`. The page does not state the direction; Erdős's quote (n+1 prime ⇒ c(n)>n^n) does not contradict liminf c(n)/n^n=0. Prominent note: the packet's own docstring calls c(n)≫n^n "the highlighted conjecture" while the theorem asserts its negation. No witness ⇒ note only (Policy L).
- **#1150 — FAITHFUL, borderline UNCLEAR [lead].** The page's displayed question Q1 (∃c …>(1+c)√n) and its "In other words, does there exist an 'ultraflat' polynomial" have opposite polarity, and "the answer is yes" for unit-circle coefficients belongs to the ultraflat reading. Lean asserts ¬Q1. I did not issue UNCLEAR: the Lean proposition is the displayed formula and no tie-breaker available to me selects a reading it contradicts. If the coordinator thinks polarity ambiguity is enough, this item is UNCLEAR with readings R1 (decide Q1) / R2 (decide ¬Q1-ish ultraflat exists).
- **#172 — FAITHFUL [lead on convention].** Singletons count in Lean (S.Nonempty). If the page meant |S|≥2 (reading R2), Lean is strictly stronger (witness A={3,4}, colours 3→0,4→1,7,12→2 separates the readings). Tie-breaker (additional text: Moreira's {x,x+y,xy} contains x) weakly supports R1.
- **#394 — FAITHFUL under an UNVERIFIED assumption [lead].** `≪` is not defined in the packet and is not in Mathlib's Analysis/Asymptotics/Defs.lean at the pin. I assumed f ≪ g := f =O[atTop] g. A swapped direction would make part (i) trivially true, so this assumption matters.

**Policy L (my interpretation, applied uniformly):** many Lean statements put a literal answer ("no" via ¬, or "yes") on an open question. I counted that as a discrepancy only if the page text states or implies the opposite answer or if the literal makes the statement trivially provable; an unsupported literal is a note (PREREG §5.1 page-as-stated rule: no witness ⇒ note, FAITHFUL). Items affected by an unsupported literal: #769 (¬), #973 (¬), #1150 (¬), #604 (yes), #689 (yes). Items whose literal the page supports: #520, #655, #952, #486 (¬), #289, #172, #394 (yes). If the coordinator rules differently the five unsupported ones change.

## 4. Deviations, errors and limits (equal prominence to the verdicts)

- D1. SPEC/PREREG tie-breakers "site definitions page" and "yaml comments field" are barred by my task rules: skipped. Only the additional-text tie-breaker was applied (used for #172, #1150).
- D2. No network except Mathlib lookups at d13f23b7 (raw.githubusercontent.com, raw files only). Logged lookups: Combinatorics/SimpleGraph/{Basic,Operations,Copy,CompleteMultipartite,Maps,Acyclic,Coloring/Vertex}.lean, Analysis/Asymptotics/Defs.lean, NumberTheory/Zsqrtd/{Basic,GaussianInt}.lean; plus a few probing fetches of other SimpleGraph files while locating completeMultipartiteGraph (found in Maps.lean). One unauthenticated GitHub code-search API call returned 403 (rate limit), no data. No formal-conjectures, teorth, erdosproblems.com, issues/PRs, AI reviews or other auditors' folders were touched.
- D3. Stage 1 without a Lean compiler: all verdicts are by reading and derivation; claims such as "provable by ⟨1,…⟩" are not machine-checked.
- D4. TIME: about 11.3 minutes of wall time for all 15 items (≈0.8 min/item), far below SPEC's ~25 min/item (375 min). Reason: I did the reasoning in long single passes per item, with scripted instance checks for #973, #655, #486, #394, #172, #289, #970, #604; I did not simulate extra time. This is the known weakness (under-1-minute-per-item) in a milder form; the FAITHFUL verdicts are the ones most exposed to a missed subtle defect. Per-item minutes in report.json are total/15 estimates, not measurements.
- D5. #394: ≪ undefined in the packet (see §3).
- D6. SPEC 2.3c says the attribute becomes "@[category research]"; the packets show "@[category research, question, AMS n]". Harmless but the "question" tag leaks that an answer slot is expected; noted only.
- D7. Partial unblinding about item class: SPEC §1.2 (which I was told to read) prints the 10 real IDs, so I could infer that #289, #970, #973, #952, #486 are the calibration items. I did NOT use this to choose verdicts (each was judged from its packet) — but the inference exists, and I flag it because the "blind" protocol was weakened for calibration scoring.
- D8. Round-trip paragraphs were not written blind to the page: the packet presents the page first and I read it first; the first roundtrip paragraph is therefore only partly independent.
- D9. Schema: §4 has one packet_sha256 slot; I used one report.json for 15 packets and put the hash per item (extension of form, not of verdict).
- D10. Early FAITHFUL-vs-note decisions on literals (Policy L) are my interpretation of PREREG §5.1; it is the biggest source of potential disagreement with A/B.
- Errors/corrections in my own work: (a) my first 604 numeric check printed False below n=10^12 for n/log n ≥ n^0.9; this is expected (threshold ≈4·10^15) — the witness text states this. (b) I initially drafted #769 C11 as "DISCREPANCY" but downgraded it to OK-with-note since 'give good bounds' has no truth conditions; (c) #254 C4 text was rewritten once before freezing. No verdict was changed silently after the packets were read.

## 5. Files
report/REPORT.md, report/report.json, logs/{log.txt, packet_hashes.txt, checks.py, checks_output.txt}, FROZEN.sha256 (sha256 of these files, written last).

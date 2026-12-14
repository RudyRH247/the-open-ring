# Cycle 3, Producer A — results (Q-04, Q-06)

Written Mon Dec 14 2026 01:17:53 GMT+0000 (Coordinated Universal Time). Output folder: /workspace/open-ring/cycle3/A/. Read only /workspace/open-ring/page.txt (did not read cycle3/B or other open-ring files).

Label key: **verified** = I ran/fetched it this session and saw the output; **lead** = reported but not checked by me; **speculation** = my inference; **exploratory** = not preregistered.

---------------------------------------------------------------
## Q-04 — Observer Engine re-simulation

Files: choices.md (written BEFORE any result run), sim.py, result_*.json, log_*.txt.
Disclosure: before the main run I ran one smoke test (T=2,000, 2 seeds, output to /tmp, not kept) only to check the code executes. No choice was changed after it. Runtime was seconds (wall 3.6 s for sens + X1 + X2 combined on 8 cores); the sim.py "elapsed_s" field for the main run says 0.32 s, which I do NOT trust (looks too small for 4.3M interactions); ignore it.

### Choices (full list in choices.md)
N=200, random 4-regular simple connected graph per seed; step = ONE pairwise interaction (random edge, random orientation), T=30,000 (the full target, not reduced); phases U[0,2pi], natural frequencies 0; observation noise sigma=0.3 rad; step size kappa=0.5. Control: both ends move kappa toward a noisy observation of the other. Gate: i holds estimate m_ij + variance v_ij (init random / pi^2; +0.01 inflation per initiation), predicts m_ij; j confirms iff |wrap(m_ij - theta_j)| <= delta; PASS -> exact (noise-free) mutual move, kappa=0.5 (midpoint); FAIL -> noisy correction, Kalman update shrinks v_ij, no phase movement. 24 paired seeds (same graph, initial phases, initial models, interaction sequence and noise draws for control and every delta). delta in {0.05,0.2,0.4,0.8,1.6}.

### Main result (verified, my sim; T=30,000, sigma=0.3, 24 seeds)
| condition | mean R | sd | seeds R>=0.9 | mean largest exact-agreement comp | gate pass frac |
|---|---|---|---|---|---|
| control | 0.9728 | 0.0044 | 24/24 | 0.005 | n/a |
| gate d=0.05 | 0.6978 | 0.2236 | 6/24 | 0.010 | 0.097 |
| gate d=0.2 | 0.9999 | 0.0002 | 24/24 | 0.042 | 0.524 |
| gate d=0.4 | 1.0000 | 0.0000 | 24/24 | 0.948 | 0.785 |
| gate d=0.8 | 1.0000 | 0.0000 | 24/24 | 1.000 | 0.903 |
| gate d=1.6 | 1.0000 | 0.0000 | 24/24 | 1.000 | 0.964 |

Best gate d=1.6, mean R=1.000000; control - best gate = -0.0272 (page convention gate - control = +0.0272); verdict: **DOES NOT REPRODUCE**

Page values for side-by-side: control 0.953 (sd 0.006); best gate 0.789 (delta=0.8); delta=1.6 0.821; margin gate-control = -0.164; delta=0.05 reached R>=0.9 in 2/24 seeds (control 24/24); largest exact-agreement component: control 0.069, delta=0.4 0.414, delta=1.6 0.650.

| quantity | page | mine |
|---|---|---|
| control mean R | 0.953 | 0.9728 |
| best gate mean R | 0.789 (d=0.8) | 1.0000 (d=1.6; d=0.4/0.8 also 1.0000) |
| gate R at d=1.6 | 0.821 | 1.0000 |
| gate - control margin | -0.164 | +0.0272 |
| d=0.05 seeds with R>=0.9 | 2/24 | 6/24 |
| control seeds with R>=0.9 | 24/24 | 24/24 |
| exact-agreement component, control | 0.069 | 0.005 |
| exact-agreement component, d=0.4 | 0.414 | 0.948 |
| exact-agreement component, d=1.6 | 0.650 | 1.000 |

### Verdict (preregistered reading): **DOES NOT REPRODUCE**
control - best gate = 0.9728 - 1.0000 = **-0.0272**, which is not > +0.02. The sign is the OPPOSITE of the page: in my model the best gate beats exchange rather than losing to it.

Mismatches stated plainly (both values given above): my gate does not freeze into plural clusters; the page's -0.164 margin, 0.789/0.821 gate values and the 0.414/0.650 component fractions are not matched. What does match qualitatively: (a) strictness costs at delta=0.05 (R=0.698, 6/24 seeds >=0.9 vs control 24/24); (b) control has almost no exactly-agreeing neighbours (0.005 vs page 0.069) while gates at large delta have many (but mine hit 1.0, i.e. full unification, not plural clusters); (c) control R is high (0.973 vs 0.953).

### Sensitivity (pre-declared): sigma 0.3 -> 0.6, everything else identical (verified)
| condition | mean R | sd | seeds R>=0.9 | mean largest exact-agreement comp | gate pass frac |
|---|---|---|---|---|---|
| control | 0.8941 | 0.0166 | 11/24 | 0.005 | n/a |
| gate d=0.05 | 0.4723 | 0.2434 | 1/24 | 0.010 | 0.068 |
| gate d=0.2 | 0.9838 | 0.0246 | 24/24 | 0.010 | 0.340 |
| gate d=0.4 | 1.0000 | 0.0000 | 24/24 | 0.340 | 0.659 |
| gate d=0.8 | 1.0000 | 0.0000 | 24/24 | 0.960 | 0.874 |
| gate d=1.6 | 1.0000 | 0.0000 | 24/24 | 1.000 | 0.958 |

Best gate d=1.6, mean R=1.000000; control - best gate = -0.1059 (page convention gate - control = +0.1059); verdict: **DOES NOT REPRODUCE**

Verdict flips? **No.** Same verdict (DOES NOT REPRODUCE), margin more negative for control (-0.1059).

### Exploratory (pre-declared before running, NOT the sensitivity)
X1 — gate reconcile goes through the noisy channel like the control:
| condition | mean R | sd | seeds R>=0.9 | mean largest exact-agreement comp | gate pass frac |
|---|---|---|---|---|---|
| control | 0.9728 | 0.0044 | 24/24 | 0.005 | n/a |
| gate d=0.05 | 0.6249 | 0.2144 | 0/24 | 0.005 | 0.074 |
| gate d=0.2 | 0.9544 | 0.0285 | 23/24 | 0.005 | 0.297 |
| gate d=0.4 | 0.9680 | 0.0044 | 24/24 | 0.005 | 0.647 |
| gate d=0.8 | 0.9721 | 0.0041 | 24/24 | 0.005 | 0.874 |
| gate d=1.6 | 0.9726 | 0.0043 | 24/24 | 0.005 | 0.957 |

Best gate d=1.6, mean R=0.972590; control - best gate = +0.0002 (page convention gate - control = -0.0002); verdict: **DOES NOT REPRODUCE**

X2 — T = 300,000 interactions (10x budget):
| condition | mean R | sd | seeds R>=0.9 | mean largest exact-agreement comp | gate pass frac |
|---|---|---|---|---|---|
| control | 0.9723 | 0.0039 | 24/24 | 0.005 | n/a |
| gate d=0.05 | 1.0000 | 0.0000 | 24/24 | 1.000 | 0.856 |
| gate d=0.2 | 1.0000 | 0.0000 | 24/24 | 1.000 | 0.952 |
| gate d=0.4 | 1.0000 | 0.0000 | 24/24 | 1.000 | 0.976 |
| gate d=0.8 | 1.0000 | 0.0000 | 24/24 | 1.000 | 0.990 |
| gate d=1.6 | 1.0000 | 0.0000 | 24/24 | 1.000 | 0.997 |

Best gate d=0.05, mean R=1.000000; control - best gate = -0.0277 (page convention gate - control = +0.0277); verdict: **DOES NOT REPRODUCE**

### Interpretation (speculation unless noted)
- (verified) With my literal reading of the text, the gate outcome depends on whether i's prediction of j is accurate, not on whether i and j are already near each other. Large delta => nearly always PASS => noise-free pairwise averaging => exact global consensus, which beats noisy exchange.
- (speculation) The page's "frozen plural" clusters would need a gate whose pass condition depends on phase proximity (e.g. prediction anchored to i's own phase, or reconcile only when |theta_i - theta_j| is small), or natural-frequency heterogeneity. The page does not specify this; I did not test it (no variation beyond the preregistered ones, to avoid tuning to the page's number).
- (verified) The result is not very sensitive to noise level (sigma 0.3 vs 0.6) or to exact-vs-noisy reconcile for the sign of the verdict; X1 gives gate ~= control (difference 0.0002, essentially a tie, and note the verdict rule would say DOES NOT REPRODUCE there too).
- Absolute numbers are not expected to match; they don't. The qualitative result "control beats gate by >0.02" is NOT reproduced by this implementation. This does not show the page's number is wrong; it shows it is implementation-dependent on unspecified details (a lead for the page: the model description is underspecified for the headline result).

---------------------------------------------------------------
## Q-06 — Literature status: Alpöge / Claude proof of the Riemann hypothesis

Method: web search + fetch of each source page this session (verified = I read the page text; I did NOT run any Lean checker myself, and I could not fetch the NPR page (timeout)). Date of check: Dec 13, 2026.

### VERDICT: **FORMALLY-CHECKED-NOT-REFEREED**
(not CONFIRMED-REFEREED: no journal acceptance found; the claim is not UNVERIFIED: multiple independent machine checks are documented.)

### Answers
- Is the formal proof public? **Yes (verified).** Released 20 Nov 2026 as a 14-part split archive (lean.tar.gz.part01..14) linked from alpo.ge/remark.pdf: 175,187 files, 17,374,215 lines (15,531,759 code) per Sutherland's page. The Lean community maintains a repo (leanprover-community/riemann-hypothesis, "being cleaned up"); a shorter rewrite by Luke Sernau + Anthropic colleagues + Claude was published 25 Nov (lsernau/grh-lean; readable edition ~300k lines, compact ~76k code lines); since 25 Nov the community repo's main branch builds on it (per Banks, arXiv 2612.09198). The "17 million lines" figure matches the original release (17.37M lines; Banks says ~17.4M).
- Independently machine-checked? **Yes (verified from the checkers' own reports; I did not re-run them).** Lean FRO + Mathlib Initiative joint statement 21 Nov: compiles, statement equals Mathlib RiemannHypothesis (checked with comparator and con-leche --compare), exported proof accepted by Lean kernel, con-leche, con-ron and other independent checkers. Andrew Sutherland (MIT) page, last updated 2026-11-27 17:27 UTC: all 175,187 modules compile; only axioms propext, Classical.choice, Quot.sound; nanoda and con-leche accept the full export; lean4lean accepts every module; sandboxed lake build reproduces the export byte for byte; Lean's default kernel accepts the full export (48 h single thread); Comparator and lake comparator report "Your solution is okay!". Separate third-party build audit: Schiller arXiv 2611.37492 (27 Nov; build completed, statement is Mathlib's, three standard axioms) — it explicitly says it does not itself certify the proof.
- Refereed? **No (verified as absence).** Wikipedia (as of 10 Dec 2026): "a complete human-readable account of the proof has not been published in an academic journal." I found no journal submission/acceptance announcement in any source; Clay Mathematics Institute (4 Dec 2026 statement + rules) requires journal publication, then 2 years, then general acceptance; CMI says it "will monitor" and looks forward to "rigorous human understanding". The arXiv papers I found are third-party expository/audit papers (Banks 2612.09198 expository, Dec 5; Askianakis 2612.00887 analysis of earlier-math reuse, Dec 1; Schiller 2611.37492), not a refereed acceptance of the proof. Absence of evidence: I cannot rule out a private submission.
- Is there an author paper on arXiv? **Not found (verified for the searches run).** The author's own text is a 4-page "Remark" PDF on his personal site (alpo.ge/remark.pdf), not an arXiv article. Human-readable expositions exist but are third-party: Banks (arXiv 2612.09198), Rubinstein's 61-page outline of the shortened proof (v1.5.15, revised 11 Dec 2026), and (lead, Wikipedia only) an OpenAI Dec 12 proof of the stronger extended RH with a 145-page human-readable version — I did not check that claim.

### Named experts (what they said; verified from the cited pages)
- Andrew Sutherland (MIT), via Scientific American: "The Lean proof has been compiled and independently rechecked by the Lean kernel with only the three standard axioms ... Honestly the chance that anything is fishy here is approximately zero."
- Lean FRO + Mathlib Initiative (joint statement): "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct."
- Kevin Buzzard (Imperial) via Science: multiple members independently verified within 1 day, "Lo and behold, it all passed"; (Wikipedia, secondary) he set the four-point Lean verification criteria (Xena blog 12 Nov 2026).
- James Maynard (Oxford), SMC 24 Nov: "I suspect that the proof will turn out to be correct ... At the moment the proof is in an unreadable form ... it will require quite a lot of work to really gain this understanding."
- James Davenport (Bath), SMC: needed checks of compilation and of the statement; "a 'black box' statement that the Riemann Hypothesis is true, but the rest of us will have no understanding of WHY".
- Thomas Prellberg (QMUL), SMC: "Is it likely to be correct? My personal judgement is yes" (tempered by OpenAI's earlier withdrawals).
- Martin Bridson (president, Clay Mathematics Institute): "an announcement of historic significance"; CMI 4 Dec: waits for "rigorous human understanding".
- Lead (Wikipedia only, secondary; not verified by me): Tao called the Nov 20 version "appears to use the full power of modern developments on the Langlands program and arithmetic geometry"; Granville and Radziwill criticized the clarity of the document and the lack of human understanding; Sarnak called it a human-AI victory but stressed human understanding.
- Dissent (verified exists, assessed as rebutted on its stated logic): J. L. Nielsen (Substack/PhilArchive self-published) claims the formalization is invalid because a geometry predicate is the constant True. Schiller (arXiv 2611.37492) built the archive, confirmed the theorem type and axioms and rebutted the logical argument, but says it does not certify the proof. Alpöge himself said "the Lean is full of garbage obviously, but compiles" (Wikipedia citing his X post; lead).

### Primary sources (verified fetched)
- Author note: https://alpo.ge/remark.pdf
- Lean community repo: https://github.com/leanprover-community/riemann-hypothesis
- Shorter rewrite repo: https://github.com/lsernau/grh-lean
- Lean FRO + Mathlib Initiative statement: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Sutherland checks (original): https://math.mit.edu/~drew/grh/ ; (shorter): https://math.mit.edu/~drew/shortgrh/
- Clay Mathematics Institute statement 4 Dec 2026: https://www.claymath.org/news/millennium-prize-problems-update/
- Rubinstein page (outline, own checks): https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/index.html
- arXiv (third-party, not refereed acceptance): https://arxiv.org/abs/2612.09198 (Banks), https://arxiv.org/abs/2612.00887 (Askianakis), https://arxiv.org/abs/2611.37492 (Schiller)

### Secondary sources (verified fetched)
- Scientific American 20/21 Nov: https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/
- Science (AAAS) 30 Nov: https://www.science.org/content/article/inside-global-effort-make-sense-ai-s-massive-riemann-proof ; 20 Nov: https://www.science.org/content/article/ai-may-have-solved-math-s-greatest-mystery-can-humans-understand-answer (search snippet only)
- Science Media Centre expert round-up 24 Nov: https://www.sciencemediacentre.org/experts-comment-on-announcement-from-levant-alpoge-that-he-has-solved-the-riemann-hypothesis-with-the-help-of-claude/
- Wikipedia: https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis
- Seen only as search results, not opened: NPR 26 Nov (fetch timed out), IEEE Spectrum, BBC, Harvard Society of Fellows, Nielsen Substack/PhilArchive, various aggregator sites (vibemathlab, psyll etc. — low quality, not relied on).

### Caveats
- Machine-check results are the checkers' reports; I did not run Lean. They rest on the Lean kernel/checkers being sound and on the statement matching Mathlib's RiemannHypothesis (which experts vetted).
- "Not refereed" = no journal acceptance found as of Dec 13, 2026; the status can change.
- Human understanding of the proof is incomplete per Maynard, Davenport, Clay; expository papers exist but were not independently validated by me.

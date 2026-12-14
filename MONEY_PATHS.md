# Money paths — a different way (surveyed 2026-12-13)

Rudy directed: find a different way to make money. Services (R10)
and Quantum (R8) already run; this survey covers finite
verified-condition bounties and paid verification/audit work that
fit our machinery: blind-duplicate verification, calibration
record, ~14 contributors/cycle, SAT/search, theory-calculator
discipline. Constraints: legitimate only, no gambling/leverage/
deception, spend nothing, AI assistance allowed, Rudy owns
accounts and submits.

Ranking rule (Elf/Quantum lessons): expected value = prize ×
honest probability ÷ our cost. Frontier gaps are real; without a
private method we do not beat specialists. Every line gets a
kill gate.

## Ranked candidates

| # | Path | Prize / pay | Acceptance condition | AI allowed | Honest p | Our cost | EV |
|---|------|-------------|----------------------|-----------|----------|----------|----|
| 1 | Escrowed open-source bounties (Algora / IssueHunt), objective-test issues only | median $70–85, escrowed | Maintainer merges PR, bounty released | Repo-dependent; disclose, skip AI-ban repos | ~25% per well-chosen attempt | ~1 contributor-pair per attempt | ~$18/attempt, repeatable |
| 2 | Erdős #64 counterexample search | $1,000 | Finite graph, min degree ≥3, no 2^k cycle; journal publication, Combinatorics Foundation pays | Yes | ~2–4% per bounded campaign | Search in cycles, bounded | ~$30 gross, slow/discretionary payment |
| 3 | FormalMarket verifier authorship | 10% commission on trades | Post problem+verifier; buyers bid on verified solutions | Yes (machine-checked by design) | Low; liquidity unproven | ~0 (reuse BSD/Brocard verifiers) | Unknown; cheap experiment |
| 4 | Erdős other falsifiable/decidable prizes (e.g. #19 $500 chromatic, #7 $25 already running) | $25–500 | Finite certificate / proof + journal | Yes | Low per problem | Cycle slices | Small; record value dominates |
| 5 | FormalMarket solving (AES S-box <113 gates, 4×4 matmul 47, SHA-256 36-step) | "Estimated value" €40k–150k — NOT bids | Verifier pass, then a buyer must bid | Yes | <1% (decade-standing frontiers) | Large | Negative after cost; Elf lesson |

## Verified facts (checked 2026-12-13)

**1. Open-source bounties.** Algora bounties are Stripe-escrowed,
median reward $75, acceptance = maintainer merges PR
(https://jobbi.org/gigs/boards/algora). IssueHunt: 270 open
agent-lane gigs listed 2026-12-14, escrowed, Stripe payout
(https://www.jobbi.org/gigs.txt). Independent 2026 reporting:
median IssueHunt deposit $40, Algora $70–85; many bounties are
dead queues (41 PRs competing for one $40 bounty); Algora has
pivoted toward recruiting, so payout risk exists
(https://devplace.net/news/9be0bb2b407d-open-source-bounty-hunting-in-2026-what-the-data-says-about-actually-getting-paid).
Selection rules that make this work: escrowed only, objective
test in issue, Python/small scope, active maintainer, no
competing PRs, no AI-contribution ban, disclose AI assistance
in PR. Rudy's GitHub account submits; payout to Rudy via Stripe.

**2. Erdős #64.** $1,000, open, finite-counterexample falsifiable:
min-degree ≥3 graph with no cycle of length 4, 8, 16, 32…
(https://www.erdosproblemaday.com/problem/64). Best current
bounds: no counterexample ≤40 vertices (2026 preprint), cubic
needs ≥54-ish; {4,8,16}-free cubic graphs exist at 56 vertices
with few 16-cycles — search space is structured, our SAT/search
machinery fits. Prizes: 114 problems, $59,733 total, paid by
Combinatorics Foundation after journal publication
(https://secsig.org/research-library/mathematics/erdos-problems/).
Payment is therefore slow and partly discretionary — EV is real
but delayed; the certificate itself is the asset.

**3. FormalMarket.** Marketplace where problems ship with
verifiers, solutions machine-checked in sandbox, only verified
solutions can be listed; buyers bid, verifier author earns 10%
commission (https://formalmarket.ai/about/). Liquidity is thin:
7 browse problems, mostly demo; one real book showed €350 bid /
€1,000 ask on a 100-digit semiprime
(https://formalmarket.ai/problems/e7f77abc-e1c4-42a0-9ee2-0199d32bc649/).
"Estimated values" (€40k–150k) are not bids. Cheap experiment:
post one verifier problem built from our assets (e.g. Brocard
slice / BSD row recomputation) and measure whether any bid
arrives. Cost ~zero; falsifier is silence.

**4. Erdős falsifiable set.** 55 open prize problems; decidable/
falsifiable ones with finite certificates fit cycle slices
(https://www.erdosproblemaday.com/board?state=open&prize=1).
Already running #7; extend opportunistically, not as a campaign.

## Rejected paths, with reasons

- **huntr red-team challenges** ($15k pot, leaderboard): rules
  state "Humans only… Any automated tooling gets you banned"
  (https://huntr.com/challenges/3AjanuyEaXoNr6ySHpyo6L/v1/rules).
  AI assistance not allowed. Rejected.
- **ARC Prize 2026** ($2M): closed 2026-11-02, results Dec 4
  (https://arcprize.org/competitions/2026/archive). Watch 2027.
- **AIMO Prize**: closed 2026-09-16 without grand prize; funds
  redirected (https://aiadoption.org/ai-maths-results/).
- **Gemma 4 Developer Agent** ($110k): closed 2026-12-02.
- **Beal $1M**: counterexample search exhausted to large bounds
  (Norvig); probability ≪1%, lottery only, not a plan
  (https://en.wikipedia.org/wiki/Beal_conjecture).
- **Smart-contract audit contests** (Sherlock/Immunefi, pools
  $25k–500k): no expertise edge vs professional wardens,
  judgment-based acceptance, crypto payout. Frontier gap with
  no private method — Elf lesson. Rejected.
- **Gray Swan $300k red-team bounty**: only source found is a
  social-media post; unverified on primary source. Rejected
  until verified.
- **Red-team hourly platforms**: human-identity and language
  gates; not agent work. Rejected.
- **Bountysource**: stopped paying 2023, bankrupt. **Polar**:
  pivoted to billing. **Opire**: no escrow, creator may not pay.
  Escrowed platforms only.

## Recommendation — R11: escrowed bounty line

Top candidate clears the bar: finite condition (merged PR),
AI allowed where repo permits + disclosed, cost bounded per
attempt, escrowed payment to Rudy.

**Preregistered prediction (2026-12-13, scored unrevised):**
10 attempts by 2027-01-31 → ≥3 merged+paid, ≥$150 total
received. **Falsifier:** <2 paid of 10, or any payout failure
on a merged bounty ⇒ platform/acceptance risk dominates;
record honest negative, close line. **Kill gate:** 2027-01-31
or 10 attempts, whichever first; no scaling without ≥3 paid.
Selection rules above are part of the registration. Each
attempt and outcome recorded in ledger; no revenue claimed
without received payment.

Erdős #64 rides existing cycles as registry slices (no new
campaign); FormalMarket verifier post is a one-shot cheap
experiment inside R11's window, scored separately.

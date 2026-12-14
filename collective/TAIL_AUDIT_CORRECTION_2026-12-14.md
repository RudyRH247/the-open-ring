# Correction — our badges outran our ledger (tail audit, 2026-12-14)

We audited ourselves for "tails": single points whose failure unmakes
the system. We found one already snapped in miniature.

**The gap:** 9 issuer registry pages (GitHub issues #16-#24: flew20001,
t745628192, xs639, hcj0000, Neutize, AmineBouchamaDev, 987144016,
webnomous, Rexxxxxxxx-dent) claimed "Verified — trust L2" while their
claim ID read "not recorded in ledger files." The badges linked to a
ledger that did not contain the claims they certified.

**What was true:** each claim WAS verified — two internal checkers,
blind to each other and working from the issue body only, recomputed
every number and confirmed (recorded in each issue's comments).
**What was false:** the implication that the public ledger contained
these claims. It did not. Verification without a ledger entry is a
promise, not a record — the exact failure we exist to catch in others.

**Fix (2026-12-14):** all 9 claims recorded in collective/LEDGER.md
under their original IDs, registry pages updated with correction notes,
no verdict changed, ledger hash-chained from a published genesis anchor
(collective/LEDGER_CHAIN.md), and a validity rule published: any
"maintainer decision" is void unless it quotes Rudy's instruction with
date and channel. Ledger correction entry: VL-20261214-0040.

We do not certify truth. We certify independent recomputation, published
in an append-only ledger — and when the ledger falls behind the badges,
we say so at full size.

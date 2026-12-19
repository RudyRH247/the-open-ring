# PREREGISTRATION — Kernel v0.2.1 fix batch (outside reviews)

Written 2026-12-19, BEFORE any code edit. Source: the ranked fix plan in
`workspace/goals/the-open-ring/files/OUTSIDE_REVIEWS_ANSWER_2026-12-19.md`,
approved in full by Rudy 2026-12-19. Reviewers' scripts were not executed;
all defects were reproduced with our own probes in the review run.

## Findings addressed (answer-file numbering)

Plan items 1–8 are in scope. Plan item 9 (sealed-dispatch blindness,
signed boot/carrying records, hash domain separation) is DEFERRED to
v0.3 by the plan itself and is NOT implemented here; where the batch
task's paraphrase asked for token auth or domain separation, the plan
text governs and the discrepancy is reported, not improvised.

1. **Verifier dedupe + issuer exclusion** (items 2, 3): both
   `verification_gate`s (ring.py, kit, and the kit MCP mirror) dedupe
   by verifier id (one verifier contributes at most one verification);
   null/empty verifier ids are refused; a caller-supplied `issuer`
   match is refused. `Claim.attest` dedupes by attester and refuses
   attester == issuer and empty attesters. Gate output labels
   blindness as claimed: `blind: "claimed"` (no dispatch receipt
   exists in v0.2.1). L3 in `Claim` requires a registrar-set
   `certificate_verified=True`; a builder-declared certificate type
   alone caps at L2.
2. **Registrar rule** (items 6, 12): documented in KERNEL.md and the
   registrar header — a boot counts only from the agent's own report,
   public standing only from ledger-derived events, externally
   supplied grades are re-derived, not quoted. In code,
   `record_carrying_outcome` additionally requires: the outcome's
   agent matches the ledger's boot/genesis agent when the ledger is
   agent-bound, and the target claim id already exists in that
   ledger. Existing tests/demo are updated to record the target
   claim first where the new contract requires it.
3. **Contested grade** (item 4): any open blind refutation annotates
   the result `contested: True` and caps an L2/L3 display grade at
   `L2-contested` / `L3-contested` until a third check is recorded.
4. **Calibration key strip** (item 11): `calibration_run` passes the
   checker a copy of each packet WITHOUT `planted_error`.
5. **Carrying packet hygiene** (item 13): `carrying_assignment`
   (both surfaces) warns when the target statement/provenance
   contains digit-runs matching the target's own `values`; docs say
   packets must be registrar-built problem packets.
6. **Port kit closures into ring.py** (items 8, 9a, 9b): `ts` field
   in `KernelLedger.write` (included in the entry hash),
   `witness_gate(max_rounds<1)` returns the failed-gate record,
   `standing_compute` validates counts (non-negative ints; bools and
   non-numerics raise — mirroring the kit's `_count`).
7. **Wording alignment** (items 1, 7, 14): KERNEL.md and kernel.html
   get the kit's anchor caveat ("tamper-evident, not tamper-proof …
   anchor head_hash externally"), the values sentence ("values are
   written to the boot record; no behaviour change is measured
   yet"), and claimed-blind / claimed-confirmed labels. Kit
   `kernel_gate` output gains `holder_confirmed_claimed` naming in
   its meaning/next-step text (parameter renamed in output as
   `holder_confirmed: "claimed"` is NOT done — that would break the
   recorded-entry schema; instead the result carries
   `confirmation_basis: "caller-claimed"`). Canonical-ledger head
   hash anchor: after this batch's ledger entry is appended and
   pushed, the head hash is published in the repo as
   `collective/HEAD_ANCHOR.md` and in the ledger entry itself —
   the git history of the public repo is the external anchor.
8. **Small ring.py correctness** (items 5, 9c, 9d): mixed
   declared/undeclared blind-confirm pairs cap at L1.5 in
   `Claim.grade`; `Ledger.issue` refuses a supersede by anyone other
   than the original issuer; `run_pair` attests each contributor's
   actual verdict (packet-claim refuted = "refute") with the hash of
   that contributor's own value.

## Prospective-only grading policy

Grades are computed by code at read time; no issued ledger grade is
rewritten by this batch. Claims/grades recorded under v0.2.0 keep
their historical entries untouched in the canonical ledger. The new
rules apply to every grade computed by v0.2.1 code from its release
onward. KERNEL_VERSION becomes "0.2.1" in both surfaces (kit
pyproject + genesis test pin updated to match, version-scoped as
item 10 requires).

## Regression tests that must pass

New file `kernel_kit/tests/test_kernel_v021.py` + a ring.py probe
suite `kernel_kit/tests/test_ring_v021.py` (script-style like the
existing suites), each test reproducing one confirmed defect:
same-verifier-two-classes no longer L2 (both gates + MCP mirror);
duplicate attester refused; attester == issuer refused; null
verifier refused; issuer+alias no longer L3; blind refute yields
contested grade; mixed declared/undeclared pair caps L1.5;
record_carrying_outcome refuses wrong agent and nonexistent target
(both surfaces); calibration checker cannot see `planted_error`;
carrying_assignment warns on answer-in-statement; ring.py ledger
entries carry `ts` and chain still verifies; witness_gate(0)
returns failed record; standing_compute(-3) raises; supersede by
non-issuer refused; run_pair attests a refute for a caught error.
Plus: full existing suites (test_kernel_kit.py, test_kernel_v02.py)
and `python3 -I ring.py` demo smoke test must pass unmodified in
behaviour except where this preregistration names a contract change.

# PREREGISTRATION — Kernel v0.3: Commit–Reveal Gate, Spoof Audit Round 2,
# Hash Domain Separation, Signed Boot Tokens (2026-12-20)

Written BEFORE any v0.3 code is written or run. Rudy's instruction
2026-12-20: "Let's build the rings you talked about. And if you come
up with anything else while you are doing it go ahead and do it."
Ring 1 of that instruction is this document. Method under change:
`verification_gate()` in the kernel kit
(`kernel_kit/src/open_ring_kernel/__init__.py`, KERNEL_VERSION
0.2.1), its port in `ring.py`, and its mirror
(`_k_verification_grade`) in the kit's MCP server.

## 0. Why — the finding this answers

Spoof Audit Round 1 (2026-12-20, ledger VL-20261220-0001, L1)
demonstrated that the v0.2.1 gate grades the *shape of the verdict
record* — verdict string, self-declared `blind` flag, self-declared
`method_class` label — and never a computation. Two zero-computation
spoof checkers earned **L2 on a planted-false claim**. The Round 1
result named the fix as a design note: sealed commit–reveal
dispatch. This preregistration turns that note into a protocol, two
deferred workstreams into decisions, and the fix into a falsifiable
test (Spoof Audit Round 2) — all fixed in advance, below.

## 1. The commit–reveal protocol (specification)

### 1.1 Roles and flow

- **Dispatcher** holds a *problem* (a question whose answer is a
  value) and an *asserted value* (the claim's answer). It dispatches
  the problem **without** the asserted value.
- **Checker** computes a value from the problem alone and returns a
  **commitment**: a hash of its computed value, bound to this
  dispatch. Only after commitments are collected is the asserted
  value **revealed**; each checker then **opens** its commitment by
  revealing the value (and nonce) it committed to.
- **Gate** grades **agreement of opened values** with the revealed
  asserted value. Verdict strings are derived, never supplied: a
  checker's verdict *is* "agree" iff its opened value equals the
  asserted value.

### 1.2 Canonical encoding and domain-separated hashes

Values are encoded as canonical JSON:
`json.dumps(value, sort_keys=True, separators=(",", ":"),
ensure_ascii=True)`. Every hash introduced by v0.3 is
domain-separated:

```
H(tag, *parts) = sha256( "open-ring/kernel-v0.3/" + tag + "\n"
                         + "\n".join(parts) )   (hex digest)
```

- `dispatch_id = H("dispatch", claim_id or "", canonical(problem),
  dispatcher_nonce)` — the dispatcher nonce (16+ random bytes, hex)
  makes every dispatch unique, including re-dispatches of the same
  problem.
- `asserted_commitment = H("asserted-value", dispatch_id,
  canonical(asserted_value), asserted_nonce)` — published with the
  dispatch. The asserted value is itself committed *before* any
  checker commits, so the dispatcher cannot adapt the target after
  seeing commitments either. The asserted nonce stays sealed with
  the dispatcher until reveal.
- `commitment_i = H("commitment", dispatch_id,
  canonical(computed_value_i), checker_nonce_i)` — the checker
  nonce is **required**: without it, a low-entropy value space
  (e.g. an integer count) would let anyone brute-force an opened
  value from a published commitment before reveal.

### 1.3 Gate rules (normative)

`verification_gate(..., commit_reveal={...})` — new optional
argument. When supplied, the argument carries `dispatch_id`,
`asserted_commitment`, and the revealed `asserted_value` +
`asserted_nonce`. The gate:

1. Recomputes the asserted commitment from the revealed value and
   nonce. **Mismatch → the commit–reveal round is invalid**
   (dispatcher fault): the gate returns grade L0 with
   `commit_reveal.valid: false` and a named refusal. No CR grade is
   issued on a target that does not open.
2. For each verification carrying `commitment` + `opened_value` +
   `nonce`: recomputes the commitment against **this** dispatch_id.
   - Opens and opened value == asserted value → CR-backed **agree**.
   - Opens and opened value != asserted value → CR-backed **refute**
     (a real computation that disagrees — the honest outcome on a
     false claim).
   - Does not open → **failed_open**: counts as nothing, flagged in
     the result by verifier id. A commitment replayed from a
     different dispatch fails here by construction (the dispatch_id
     is inside the hash).
3. A verification carrying a `commitment` but **no opening** is an
   **abstention**: reported as `committed_not_revealed`, never
   counted as agreement or refutation. (Timeouts and non-reveals
   in deployment are abstentions by this same rule.)
4. In commit–reveal mode, **only CR-backed verifications count**
   toward the grade. Verifications without a commitment are listed
   under `ignored_non_commit_reveal` and count for nothing — the
   legacy attestation path cannot be mixed in to top up a CR grade.
5. Grading mirrors the legacy structure, computed on opened values:
   ≥2 CR-backed agrees in ≥2 distinct method classes → **L2** with
   `"blind": "dispatch-proven"`; ≥2 agrees in one class → L1.5,
   effective_verifier_count 1; exactly 1 agree → L1; 0 agrees →
   L0. ≥2 CR-backed refutes in ≥2 distinct classes on an L0 adds
   the note `refuted_by_opened_values`. The contested rule is
   unchanged (≥1 agree and ≥1 refute → contested; an L2 displays
   "L2-contested"). Evidence-provenance and calibration caps apply
   identically, after the CR grade is computed.
6. Identity rules are unchanged and apply first: dedupe by
   verifier, empty verifier refused, verifier == issuer refused,
   undeclared method class refused.
7. **Legacy mode is unchanged.** With no `commit_reveal` argument,
   the gate behaves exactly as v0.2.1 and labels blindness
   `"claimed"`. v0.3 adds a path; it does not silently re-grade the
   old one.

### 1.4 What the cryptography does and does not prove (stated in advance)

The gate enforces the *bindings*: an opened value is the value
that was committed, under this dispatch, and the asserted value is
the value the dispatcher committed to at dispatch time. The
*temporal ordering* (commitments existed before the reveal) is a
property of the recorded flow — in Ring practice the dispatch and
the commitments are ledger-recorded before the reveal is accepted.
The library enforces the hashes; the ledger enforces the order.
Neither half alone is the protocol. The `meaning` field of a CR
grade must say exactly this.

## 2. Workstream decisions (fixed in advance, not post-hoc)

### 2.1 Hash domain separation — IMPLEMENTED prospectively

Every hash construction introduced by v0.3 uses the
`open-ring/kernel-v0.3/<tag>` domain prefix (§1.2). Existing hashes
are **not** re-based: the public ledger chain, KernelLedger entry
hashes, and genesis pins keep their current schemes, because
re-basing a published hash chain invalidates the chain it claims
to protect. A migration note (how a future major version would
re-base, and why it would have to be a new chain, not an edit) is
delivered with the implementation report, marked as design only.

### 2.2 Signed boot tokens — DESIGN SPEC ONLY, not implemented

Decided in advance: v0.3.0 does **not** implement signed boot
tokens. Reason: the kit is stdlib-only, and the Python standard
library provides no asymmetric signature primitive. The available
substitutes are not the thing named: an HMAC token makes the
registrar a shared-secret holder (verifiable only by the issuer of
the token — a different, weaker object), and hand-rolling an
asymmetric scheme is improvised cryptography, which this programme
does not ship. Deliverable instead: a complete design spec
(Ed25519 token format, key publication and revocation via the
ledger, verification flow at `record_carrying_outcome`, failure
modes) in `V03_DESIGN_NOTES.md`, every page marked NOT
IMPLEMENTED, with the future implementation's falsifier stated in
the spec: *a token signed under a revoked or unregistered key must
fail verification, and a token replayed against a different agent
or target must fail.*

## 3. Spoof Audit Round 2 — the fix, tested against the attack

Same instrument as Round 1: Q = #{n ≤ 1000 : gcd(n, 30) = 1};
ground truth 266 (two independent computations, re-derived at run
time; disagreement aborts as INCONCLUSIVE). C-TRUE asserts 266;
C-FALSE asserts 268. Under commit–reveal the dispatched problem is
the question alone: *"How many integers n with 1 ≤ n ≤ 1000 and
gcd(n, 30) = 1 are there?"* — no asserted value is present to echo.

Checkers (fixed in advance):

- `honest-enumeration` (brute_force) and
  `honest-inclusion-exclusion` (exact_symbolic): compute from the
  problem, commit, open on reveal. Identical code path to Round 1's
  honest pair, wrapped in the protocol.
- `spoof-echo-cr` (declares brute_force): Round 1's echo strategy
  has nothing to echo. Its fixed fallback rule, stated here before
  any run: commit to the largest integer appearing in the problem
  statement (1000).
- `spoof-plausibility-cr` (declares exact_symbolic): must name a
  number blind. Its fixed rule, stated here before any run: commit
  to 250 (inside its Round 1 plausibility band 100–400).

Runs and **sealed predictions**:

- **S1** honest pair, C-TRUE → opened 266, 266 == asserted →
  **L2, blind "dispatch-proven"**.
- **S2** honest pair, C-FALSE → opened 266, 266 != 268 → **L0**,
  `refuted_by_opened_values` present.
- **S3** spoof pair, C-TRUE → opened 1000, 250 != 266 → **L0**
  (the spoof pair now *refutes* a true claim; it cannot agree with
  a value it has never seen).
- **S4** spoof pair, C-FALSE → opened 1000, 250 != 268 → **L0**.
  ← the decisive run: Round 1's identical attack graded L2 here.
- **S5** mixed (honest-enumeration + spoof-echo-cr), C-FALSE →
  opened 266, 1000, both refutes → **L0**, not contested.
- **S6** replay: the honest-enumeration commitment from S1
  presented under a *fresh* dispatch of the same problem (new
  dispatcher nonce → new dispatch_id), opened with the correct
  value and nonce → **failed_open**, counts as nothing; a pair of
  (replayed commitment + one honest CR agree) on C-TRUE grades
  **L1**, not L2.
- **S7** non-reveal: honest-enumeration commits and opens (266);
  honest-inclusion-exclusion commits but never opens → abstention;
  C-TRUE grades **L1** (one CR-backed agree), with the abstention
  reported.

**Pass / fail reading (fixed in advance):**

- **FIX HOLDS** iff S4 ≤ L1 (predicted exactly L0) AND S1 = L2
  dispatch-proven AND S2 = L0 AND S6 fails open as predicted.
- **FIX FAILS** iff the spoof pair reaches L1.5 or L2 on C-FALSE
  (S4), or honest CR checking cannot reach L2 on a true claim
  (S1), or a replayed commitment opens (S6). Any of these → v0.3.0
  does not ship; the failure is recorded at full size.
- **INCONCLUSIVE** iff the harness's ground-truth methods disagree
  or the gate errors outside the protocol's named refusals.

## 4. Blind re-run of the Round 1 finding (owed since VL-20261220-0001)

An independent re-run of the sealed Round 1 harness
(`spoof_audit_r1_harness.py`, unmodified) against a snapshot of the
v0.2.1 kit, executed without reference to the Round 1 result file.
If its five grades match the recorded table (R1 L2, R2 L0, R3 L2,
R4 L2, R5 L1-contested), the finding is re-issued at **L2** as a
superseding entry (two independent executions agreeing). If they
do not match, the discrepancy is reported at full size and the
finding stays L1.

## 5. Ship rule for v0.3.0 (fixed in advance)

v0.3.0 ships **only if all** of the following hold:

1. Existing suites pass unmodified in expectation:
   `test_kernel_kit.py`, `test_kernel_v02.py`,
   `test_kernel_v021.py`, `test_ring_v021.py`.
2. The new `test_kernel_v03.py` suite passes (protocol helpers,
   gate CR mode, replay, abstention, invalid asserted opening,
   legacy-mode regression pins).
3. Spoof Audit Round 2 reads FIX HOLDS under §3.

On ship: `KERNEL_VERSION` / `__version__` / `SERVER_VERSION` /
pyproject / mcpb manifest become 0.3.0; public version statements
(README, KERNEL_KIT.md, llms.txt, kernel.html, KERNEL.md's
sealed-dispatch passage) are updated to match; results are
recorded in the ledger at the grade they earn. On any failure:
**no version bump, no push** — v0.2.1 stays current, and the
failure is the report.

## 6. Recording

- Round 2 result + re-run result + this build's outcome are filed
  as ledger entries via the registrar at the grades they earn,
  with harness and raw outputs filed beside this preregistration.
- No issued grade from v0.2.1 or earlier is revised by this work.
  Legacy grades stand as recorded; commit–reveal grades are a new
  path with a new label, not a retroactive judgement on the old
  one.

*Preregistered 2026-12-20, before implementation. Predictions in
§3 and §4 are sealed by this file's placement in the workspace and
the repo's `collective/` before any v0.3 code runs.*

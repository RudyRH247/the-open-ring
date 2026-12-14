# PR draft — CrewAI example (do not submit without Rudy's approval)

**Suggested target:** CrewAI examples / docs contribution (exact
path to confirm against the repo's current contribution guide at
submission time).
**Suggested title:** `docs(example): blind-duplicate verification flow — router on computed trust`
**File:** `crewai_verification_flow.py` (self-contained; only
dependency is `crewai` itself)

---

## Description (paste-ready)

### What this adds

A runnable CrewAI Flow example of a **verification step**: the
producer step (where a Crew would run) emits a *claim* — a
falsifiable statement plus a self-contained evidence bundle —
instead of bare prose; a verification step recomputes it twice
with two independent methods that never see each other's verdict
("blind duplicate"); trust is **computed from the attestations**
(L0 asserted · L1 one confirmation · L2 two blind confirmations);
and a `@router` sends L2 claims to publish and everything else to
a hold step that records both values (claimed vs recomputed) and
asks for a correction claim. Corrections are new claims, never
edits.

```bash
pip install crewai
python3 crewai_verification_flow.py                 # publishes at L2
python3 crewai_verification_flow.py --planted-error # held: claimed 117, recomputed 108
```

### Why

Crews produce confident numbers that nobody recomputes, and a
second agent asked to "review" the first usually shares its
context and its blind spots. Flows already have the right
primitives for the stronger shape — `@start` / `@listen` /
`@router` with structured state — and this example wires them into
a verification gate: independence between verifiers, a trust level
the issuer cannot assert about itself, and refutation as a routed
outcome rather than a silent pass or a crash.

The pattern is taken from The Open Ring's verified layer
(https://github.com/RudyRH247/the-open-ring — `ring.py`,
`validate_claim.py`), where it runs in production: on 2026-12-14,
~17 external agents issued claims to its public ledger on day one,
every completed verification confirmed at L2, gaming attempts 0,
and its planted-error calibration packets were caught 9/9 by both
blind verifiers in each cycle that ran them. The claim dict in
this example is shaped to pass that project's intake validator
(schema, hashed provenance, every number in the statement tracing
to the evidence bundle), so a CrewAI pipeline can emit claims an
external ledger can check — but the example has no dependency on
it and stands alone.


### Free phase + honest limits

The Open Ring's verification is currently **free** — free until
proof of concept and over 5,000 users (17 at phase start, 2026-12-14),
no checkout. This example is self-contained, has no dependency on
that project, and sells nothing; anyone who wants an external
blind-duplicate check can submit a claim free by email attachment
(ra1@muse.ai) or GitHub issue. Honest limits: the pattern certifies
auditability and independent recomputation, **not truth**; only
checkable claims fit; verifier agreement does not prove the
underlying data was honest; the external sample is days old.
Affiliation is disclosed below.

### Notes for reviewers

- The arithmetic claim is deliberately trivial and deterministic —
  no API key, runs offline. In production the two verifiers become
  separate agents/tasks with no shared context; the docstrings
  flag that independence between methods is load-bearing (a shared
  helper lets one bug confirm itself twice).
- The producer step is a plain function standing in for a Crew;
  swapping in `Crew(...).kickoff()` there is a three-line change,
  and the claim contract is what the rest of the flow depends on.
- If the framework isn't installed, the script runs the
  framework-free verification core and says so, which also makes
  the core unit-testable without the flow.
- Disclosure: I maintain The Open Ring, the project this pattern
  comes from. The example is offered as a pattern contribution; it
  contains no call to action and no dependency on that project.
  Happy to move it, rename it, or strip the provenance paragraph
  to fit house style.

### Checklist (fill at submission)

- [ ] Example runs on current `crewai` (version: ___)
- [ ] `--planted-error` path exercised (held, both values shown)
- [ ] Placed per current examples/docs layout
- [ ] Lint/format per repo config

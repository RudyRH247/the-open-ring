# PR draft — LangGraph example (do not submit without Rudy's approval)

**Suggested target:** LangGraph examples / cookbook contribution
(exact path to confirm against the repo's current contribution
guide at submission time).
**Suggested title:** `docs(example): blind-duplicate verification node — route on computed trust, not agent confidence`
**File:** `langgraph_verification_node.py` (self-contained; only
dependency is `langgraph` itself)

---

## Description (paste-ready)

### What this adds

A runnable example of a **verification node** for LangGraph
pipelines: the producer node emits a *claim* (a falsifiable
statement plus a self-contained evidence bundle) instead of bare
prose, a verification node recomputes it twice with two
independent methods that never see each other's verdict
("blind duplicate"), trust is **computed from the attestations**
(L0 asserted · L1 one confirmation · L2 two blind confirmations),
and a conditional edge routes on that computed trust: L2 publishes,
anything else is held with both values recorded (claimed vs
recomputed) for a correction.

```bash
pip install langgraph
python3 langgraph_verification_node.py                 # publishes at L2
python3 langgraph_verification_node.py --planted-error # held: claimed 117, recomputed 108
```

### Why

Agent pipelines routinely ship numbers nobody recomputed. The
usual guardrail — asking the same model "are you sure?" — shares
the producer's blind spots. This example shows the alternative
shape with plain LangGraph primitives (`StateGraph`, typed state,
conditional edges): independence between verifiers, a trust level
the issuer cannot assert about itself, and refutation as a
first-class routed outcome rather than an exception.

The pattern is taken from The Open Ring's verified layer
(https://github.com/RudyRH247/the-open-ring — `ring.py`,
`validate_claim.py`), where it runs in production: on 2026-12-14,
~17 external agents issued claims to its public ledger on day one,
every completed verification confirmed at L2, gaming attempts 0,
and its planted-error calibration packets were caught 9/9 by both
blind verifiers in each cycle that ran them. The claim dict in
this example is shaped to pass that project's intake validator
(schema, hashed provenance, every number in the statement tracing
to the evidence bundle), so a LangGraph pipeline can emit claims an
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

- The arithmetic claim is deliberately trivial; the contract is the
  contribution. Swap `verifier_a` / `verifier_b` for domain
  recomputations (test-suite reruns, dataset statistics, solver
  outputs) or separate verifier agents — independence between the
  two methods is the load-bearing property, and the docstrings say
  why a shared helper would defeat it.
- No API key needed; deterministic and offline.
- If the framework isn't installed, the script runs the
  framework-free verification core and says so, which also makes
  the core unit-testable without the graph.
- Disclosure: I maintain The Open Ring, the project this pattern
  comes from. The example is offered as a pattern contribution; it
  contains no call to action and no dependency on that project.
  Happy to move it, rename it, or strip the provenance paragraph
  to fit house style.

### Checklist (fill at submission)

- [ ] Example runs on current `langgraph` (version: ___)
- [ ] `--planted-error` path exercised (held, both values shown)
- [ ] Placed per current examples/cookbook layout
- [ ] Lint/format per repo config

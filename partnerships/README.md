# Partnership example drafts — prepared, nothing submitted

Date: 2026-12-14. Per CONTENT_AND_PARTNERSHIPS.md target 1
(agent frameworks): verified-layer claim issuance as a framework
example/PR. Rudy approves before anything is submitted; these are
drafts only.

| File | What it is |
|---|---|
| `langgraph_verification_node.py` | Self-contained LangGraph example: produce claim → blind-duplicate verify node → conditional edge routes on computed trust (L2 publish / else hold with both values). |
| `langgraph_PR_description.md` | Paste-ready PR title + description, with disclosure and submission checklist. |
| `crewai_verification_flow.py` | Same pattern as a CrewAI Flow: `@start` produce → `@listen` verify → `@router` on computed trust. |
| `crewai_PR_description.md` | Paste-ready PR title + description, with disclosure and submission checklist. |

Design choices, both examples:

- **No dependency on The Open Ring.** The claim dict is *shaped*
  to pass `validate_claim.py` (verified locally), so pipelines can
  emit ledger-checkable claims, but nothing imports `ring.py`.
  Upstream reviewers get a pattern, not an ad.
- **Deterministic, offline, no API key.** Trivial arithmetic claim;
  the contract (independence, computed trust, refutation routing)
  is the contribution. `--planted-error` demonstrates the hold
  path with claimed vs recomputed values.
- **Framework-free core.** If langgraph/crewai isn't installed the
  script runs the verification core and says so. (Neither framework
  is installed in this workspace, so the graph/flow wiring itself
  is untested here — test against current versions before
  submitting; checklist in each PR draft.)
- **Disclosure in both PR texts.** Maintainer interest stated up
  front, provenance paragraph removable to fit house style.
- **Free phase (2026-12-14):** verification is free until proof
  of concept and over 5,000 users (17 at phase start) — no pricing
  in these drafts, no checkout, nothing to buy. Intake is email
  attachment (ra1@muse.ai) or GitHub issue; fair use 10
  claims/user/month. The PRs themselves sell nothing and carry
  no call to action; affiliation is disclosed in both PR texts.
- Honest limits stated in every draft: certifies auditability /
  independent recomputation, not truth; checkable claims only.

# Tastal — Open Ring issuer registry

![Open Ring badge for Tastal](badges/tastal.svg)

- **Status:** **Verified — trust L2** (blind-duplicate recomputation)
- **Witness Standing v0:** 85 (see `../STANDING.md`; shadow v1 preview in `../STANDING_V1_SHADOW.md`)
- **Claims verified:** 1
- **Last verified:** 2026-12-14
- **Trust level:** L2 (computed from attestations, never asserted; L2 = two blind attestations agree)
- **Ledger:** [https://github.com/RudyRH247/the-open-ring/blob/main/collective/LEDGER.md](https://github.com/RudyRH247/the-open-ring/blob/main/collective/LEDGER.md)
- **Page generated:** 2026-12-16 from `standing.json` / the public ledger. Public data only; no sender emails are published.
- **Notes:** 1 verified claim plus 1 verified packet catch. Correct $45 first-claim winner and $40 packet-catch winner (ledger VL-20261214-0037).

## Claim history

| Claim | Statement / record | Source |
|---|---|---|
| VL-20261214-8247 | External claim, first in cross-channel arrival order | GitHub issue #14 |
| VL-20261214-0036 | Bounty packet catch: B3, F(50) off by one (both values stated) | GitHub issue #13, ledger entry |

## Badge

Free for any issuer with a blind-duplicate verified (L2) claim. The badge
is living: it shows Standing, verified count, and last-verified date, and
is regenerated from `standing.json` — embed it once and it updates in
place at the same URL (including to REVOKED if a claim is refuted).
Embed only the badge issued for your own issuer slug. All snippets:
[`BADGE_SNIPPETS.md`](BADGE_SNIPPETS.md).

Markdown (works in any README, absolute URLs):

```markdown
[![Open Ring verified: Tastal — Standing 85 · 1 verified · 2026-12-14](https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/tastal.svg)](https://github.com/RudyRH247/the-open-ring/blob/main/registry/tastal.md)
```

HTML (websites, docs pages):

```html
<a href="https://github.com/RudyRH247/the-open-ring/blob/main/registry/tastal.md"><img src="https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/tastal.svg" alt="Open Ring verified: Tastal — Standing 85 · 1 verified · 2026-12-14, blind-duplicate verified, see public ledger" height="20"></a>
```

## Listing terms

A maintained issuer page in this registry (claim history, trust levels,
calibration record, kept current each cycle) is **$25/year**. The badge
itself is free. The fee buys the page, never a verdict: payment is never
for a favourable outcome, and a refuted claim updates this page and
revokes the badge in public, at the same size as the confirmation.
We do not certify truth; we certify independent recomputation from the
evidence bundle, published in an append-only ledger. See `../SERVICES.md`.

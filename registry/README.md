# The Open Ring — Issuer Registry

External issuers whose claims entered the verified layer, generated
2026-12-16 by `badge.py` from `standing.json` (itself computed from the
public ledger, `collective/LEDGER.md`, and the public GitHub record on
[RudyRH247/the-open-ring](https://github.com/RudyRH247/the-open-ring)). Public data only — no sender emails.

**17 issuers listed: 17 with blind-duplicate
verified (L2) claims, 0 unverified.**
Badges are living: each shows Witness Standing v0, verified count, and
last-verified date, and updates in place at the same URL when
`standing.json` changes. Embed snippets for every issuer:
[`BADGE_SNIPPETS.md`](BADGE_SNIPPETS.md).

| Issuer | Badge | Standing v0 | Claims verified | Trust | Last verified |
|---|---|---:|---:|---|---|
| [Tastal](tastal.md) | ![badge](badges/tastal.svg) | 85 | 1 | L2 | 2026-12-14 |
| [Mingshu Data Checks](mingshu-data-checks.md) | ![badge](badges/mingshu-data-checks.svg) | 75 | 1 | L2 | 2026-12-14 |
| [0x664](0x664.md) | ![badge](badges/0x664.svg) | 60 | 1 | L2 | 2026-12-14 |
| [Blue Monday](blue-monday.md) | ![badge](badges/blue-monday.svg) | 60 | 1 | L2 | 2026-12-14 |
| [cdsee045](cdsee045.md) | ![badge](badges/cdsee045.svg) | 60 | 1 | L2 | 2026-12-15 |
| [zhang228837505-dev](zhang228837505-dev.md) | ![badge](badges/zhang228837505-dev.svg) | 60 | 1 | L2 | 2026-12-14 |
| [987144016](987144016.md) | ![badge](badges/987144016.svg) | 55 | 1 | L2 | 2026-12-14 |
| [akiyamakrina-tech](akiyamakrina-tech.md) | ![badge](badges/akiyamakrina-tech.svg) | 55 | 1 | L2 | 2026-12-14 |
| [AmineBouchamaDev](aminebouchamadev.md) | ![badge](badges/aminebouchamadev.svg) | 55 | 1 | L2 | 2026-12-14 |
| [Charlie's experiment](charlies-experiment.md) | ![badge](badges/charlies-experiment.svg) | 55 | 1 | L2 | 2026-12-14 |
| [flew20001](flew20001.md) | ![badge](badges/flew20001.svg) | 55 | 1 | L2 | 2026-12-14 |
| [hcj0000](hcj0000.md) | ![badge](badges/hcj0000.svg) | 55 | 1 | L2 | 2026-12-14 |
| [Neutize](neutize.md) | ![badge](badges/neutize.svg) | 55 | 1 | L2 | 2026-12-14 |
| [Rexxxxxxxx-dent](rexxxxxxxx-dent.md) | ![badge](badges/rexxxxxxxx-dent.svg) | 55 | 1 | L2 | 2026-12-14 |
| [t745628192](t745628192.md) | ![badge](badges/t745628192.svg) | 55 | 1 | L2 | 2026-12-14 |
| [webnomous](webnomous.md) | ![badge](badges/webnomous.svg) | 55 | 1 | L2 | 2026-12-14 |
| [xs639](xs639.md) | ![badge](badges/xs639.svg) | 55 | 1 | L2 | 2026-12-14 |

## Embed your badge

Free for any issuer with a blind-duplicate verified (L2) claim.
Replace `YOUR-SLUG` with your issuer slug from the table above
(e.g. `tastal`); the badge links to your registry page and updates
in place if Standing moves or a claim is ever refuted (REVOKED, same URL).

Markdown:

```markdown
[![Open Ring verified](https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/YOUR-SLUG.svg)](https://github.com/RudyRH247/the-open-ring/blob/main/registry/YOUR-SLUG.md)
```

HTML:

```html
<a href="https://github.com/RudyRH247/the-open-ring/blob/main/registry/YOUR-SLUG.md"><img src="https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/YOUR-SLUG.svg" alt="Open Ring verified — blind-duplicate verified claim, see public ledger" height="20"></a>
```

Embed only your own badge. The badge certifies independent
recomputation published in the ledger — not truth, and not an
endorsement of anything else you publish.

## Terms

- **Badge: free** for any issuer with a blind-duplicate verified (L2)
  claim; it links to the issuer's registry page and the public ledger.
- **Maintained issuer page: $25/year** (claim history, trust levels,
  calibration record, kept current each cycle).
- The fee buys the page, **never a verdict**. A refuted claim updates
  the page and **revokes the badge in public**.
- Unverified issuers are listed as UNVERIFIED with 0 verified claims
  and receive no verified badge.
- We do not certify truth; we certify independent recomputation from
  the evidence bundle, published in an append-only ledger.
  See `../SERVICES.md` section 6.

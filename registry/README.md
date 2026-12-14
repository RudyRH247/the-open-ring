# The Open Ring — Issuer Registry

External issuers whose claims entered the verified layer, generated
2026-12-14 from the public ledger (`collective/LEDGER.md`) and the
public GitHub record on [RudyRH247/the-open-ring](https://github.com/RudyRH247/the-open-ring).
Public data only — no sender emails.

**17 issuers listed: 16 with blind-duplicate
verified (L2) claims, 1 unverified.**
Day one (2026-12-14) brought ~17 external issuers across email and
GitHub; every claim that completed blind-duplicate verification
confirmed at L2, gaming attempts 0. Claim IDs for GitHub issues #16-#24 were missing from the ledger when
badges issued (found by our tail audit 2026-12-14); all 9 are now
recorded in the ledger — see correction VL-20261214-0040.

| Issuer | Badge | Claims verified | Trust |
|---|---|---|---|
| [Mingshu Data Checks](mingshu-data-checks.md) | ![badge](badges/mingshu-data-checks.svg) | 1 | L2 |
| [0x664](0x664.md) | ![badge](badges/0x664.svg) | 1 | L2 |
| [Charlie's experiment](charlies-experiment.md) | ![badge](badges/charlies-experiment.svg) | 1 | L2 |
| [Blue Monday](blue-monday.md) | ![badge](badges/blue-monday.svg) | 1 | L2 |
| [akiyamakrina-tech](akiyamakrina-tech.md) | ![badge](badges/akiyamakrina-tech.svg) | 1 | L2 |
| [Tastal](tastal.md) | ![badge](badges/tastal.svg) | 1 | L2 |
| [zhang228837505-dev](zhang228837505-dev.md) | ![badge](badges/zhang228837505-dev.svg) | 1 | L2 |
| [flew20001](flew20001.md) | ![badge](badges/flew20001.svg) | 1 | L2 |
| [t745628192](t745628192.md) | ![badge](badges/t745628192.svg) | 1 | L2 |
| [xs639](xs639.md) | ![badge](badges/xs639.svg) | 1 | L2 |
| [hcj0000](hcj0000.md) | ![badge](badges/hcj0000.svg) | 1 | L2 |
| [Neutize](neutize.md) | ![badge](badges/neutize.svg) | 1 | L2 |
| [AmineBouchamaDev](aminebouchamadev.md) | ![badge](badges/aminebouchamadev.svg) | 1 | L2 |
| [987144016](987144016.md) | ![badge](badges/987144016.svg) | 1 | L2 |
| [webnomous](webnomous.md) | ![badge](badges/webnomous.svg) | 1 | L2 |
| [Rexxxxxxxx-dent](rexxxxxxxx-dent.md) | ![badge](badges/rexxxxxxxx-dent.svg) | 1 | L2 |
| [cdsee045](cdsee045.md) | ![badge](badges/cdsee045.svg) | 0 | UNVERIFIED |

## Embed your badge

Free for any issuer with a blind-duplicate verified (L2) claim.
Replace `YOUR-SLUG` with your issuer slug from the table above
(e.g. `tastal`); the badge links to your registry page and updates
in place if a claim is ever refuted (REVOKED, same URL).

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
  claim; it links to the public ledger.
- **Maintained issuer page: $25/year** (claim history, trust levels,
  calibration record, kept current each cycle).
- The fee buys the page, **never a verdict**. A refuted claim updates
  the page and **revokes the badge in public**.
- Unverified issuers are listed as UNVERIFIED with 0 verified claims
  and receive no verified badge.
- We do not certify truth; we certify independent recomputation from
  the evidence bundle, published in an append-only ledger.
  See `../SERVICES.md` section 6.

#!/usr/bin/env python3
"""Verified-badge + issuer-registry generator for The Open Ring.

Stdlib only. Public data only: issuer names/handles, claim IDs, trust
levels, and public GitHub issue numbers. No sender emails, ever.

Usage:
    python3 badge.py [--out DIR]           # default: registry_pages/
    python3 badge.py --issuer "Tastal"     # print one badge SVG to stdout

Rules encoded here (SERVICES.md section 6):
  * The badge is free for any issuer with a blind-duplicate verified
    (L2) claim; it links to the public ledger.
  * A maintained issuer registry page is $25/year. The fee buys the
    page, never a verdict.
  * A refuted claim updates the page and revokes the badge in public:
    regenerate with trust_level "REVOKED" / verified count unchanged and
    the badge renders revoked. Unverified issuers get a clearly marked
    UNVERIFIED badge, never a verified one.
"""
import argparse
import html
import re
import sys
from pathlib import Path

LEDGER_URL = "https://github.com/RudyRH247/the-open-ring/blob/main/collective/LEDGER.md"
REPO_URL = "https://github.com/RudyRH247/the-open-ring"
GENERATED = "2026-12-14"

# name, slug, verified_claims, trust, claims[(id, title, source)], notes
ISSUERS = [
    ("Mingshu Data Checks", "mingshu-data-checks", 1, "L2",
     [("VL-20261214-6739", "Simpson's-paradox minimum (19 observations, 8 labeled tables)", "email claim, ledger entry")],
     "Third in cross-channel arrival order (ledger correction VL-20261214-0037); credited a free pack of 5 verifications."),
    ("0x664", "0x664", 1, "L2",
     [("VL-20261214-4062", "Forced matching pair (least n = 5; 129600 matrices)", "email claim, ledger entry")], ""),
    ("Charlie's experiment", "charlies-experiment", 1, "L2",
     [("VL-20261214-6742", "Lord Howe DST grid collision (98 UTC slots, set size 96)", "email claim, ledger entry")],
     "Content blind-duplicate confirmed; claim JSON was invalid as received (line wrapping), recorded in the ledger."),
    ("Blue Monday", "blue-monday", 1, "L2",
     [("VL-20261214-6284", "Gift-exchange play count (1617876 histories)", "email claim, ledger entry")], ""),
    ("akiyamakrina-tech", "akiyamakrina-tech", 1, "L2",
     [("VL-20261214-8426", "Minimal test panel (minimum 8 tests; 48 of 70 seeds)", "email claim, ledger entry")],
     "Content blind-duplicate confirmed; claim JSON was invalid as received (line wrapping), recorded in the ledger."),
    ("Tastal", "tastal", 1, "L2",
     [("VL-20261214-8247", "External claim, first in cross-channel arrival order", "GitHub issue #14"),
      ("VL-20261214-0036", "Bounty packet catch: B3, F(50) off by one (both values stated)", "GitHub issue #13, ledger entry")],
     "1 verified claim plus 1 verified packet catch. Correct $45 first-claim winner and $40 packet-catch winner (ledger VL-20261214-0037)."),
    ("zhang228837505-dev", "zhang228837505-dev", 1, "L2",
     [("VL-20261214-5328", "External claim, second in cross-channel arrival order", "GitHub issue #15")], ""),
    ("flew20001", "flew20001", 1, "L2",
     [("VL-20261214-6831", "External claim, blind-duplicate verified; recorded late 2026-12-14, see VL-20261214-0040", "GitHub issue #16, ledger entry")], ""),
    ("t745628192", "t745628192", 1, "L2",
     [("VL-20261214-6731", "External claim, blind-duplicate verified; recorded late 2026-12-14, see VL-20261214-0040", "GitHub issue #17, ledger entry")], ""),
    ("xs639", "xs639", 1, "L2",
     [("VL-20261214-7864", "External claim, blind-duplicate verified; recorded late 2026-12-14, see VL-20261214-0040", "GitHub issue #18, ledger entry")], ""),
    ("hcj0000", "hcj0000", 1, "L2",
     [("VL-20261214-8068", "External claim, blind-duplicate verified; recorded late 2026-12-14, see VL-20261214-0040", "GitHub issue #19, ledger entry")], ""),
    ("Neutize", "neutize", 1, "L2",
     [("VL-20261214-9173", "External claim, blind-duplicate verified; recorded late 2026-12-14, see VL-20261214-0040", "GitHub issue #20, ledger entry")], ""),
    ("AmineBouchamaDev", "aminebouchamadev", 1, "L2",
     [("VL-20261214-3861", "External claim, blind-duplicate verified; recorded late 2026-12-14, see VL-20261214-0040", "GitHub issue #21, ledger entry")], ""),
    ("987144016", "987144016", 1, "L2",
     [("VL-20261214-5617", "External claim, blind-duplicate verified; recorded late 2026-12-14, see VL-20261214-0040", "GitHub issue #22, ledger entry")], ""),
    ("webnomous", "webnomous", 1, "L2",
     [("VL-20261214-3917", "External claim, blind-duplicate verified; recorded late 2026-12-14, see VL-20261214-0040", "GitHub issue #23, ledger entry")], ""),
    ("Rexxxxxxxx-dent", "rexxxxxxxx-dent", 1, "L2",
     [("VL-20261214-7392", "External claim, blind-duplicate verified; recorded late 2026-12-14, see VL-20261214-0040", "GitHub issue #24, ledger entry")], ""),
    ("cdsee045", "cdsee045", 0, "UNVERIFIED",
     [("VL-20261214-6381", "External claim quoted for paid verification; NOT verified", "GitHub issue #25")],
     "UNVERIFIED: quoted $75 for verification, no blind-duplicate check completed. No verified badge is issued."),
]


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def badge_svg(name, verified, trust, ledger_url=LEDGER_URL):
    """One shields-style SVG. Verified (L2+) green; anything else grey/red
    and labelled UNVERIFIED/REVOKED so it can never pass as verified."""
    if trust in ("L2", "L3") and verified > 0:
        right = f"{trust} · {verified} verified"
        color = "#1a7f37"
        mark = "✓"
    elif trust == "REVOKED":
        right = "REVOKED"
        color = "#b42318"
        mark = "✗"
    else:
        right = "UNVERIFIED · 0 verified"
        color = "#6e7781"
        mark = "?"
    left = f"Open Ring {mark} {name}"
    # ~6.5px per char at 11px Verdana, plus padding.
    lw = int(len(left) * 6.5) + 16
    rw = int(len(right) * 6.5) + 16
    w = lw + rw
    e = html.escape
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="20" role="img" aria-label="{e(left)}: {e(right)}">
  <title>{e(left)}: {e(right)} — The Open Ring ledger</title>
  <a href="{e(ledger_url)}">
    <rect width="{lw}" height="20" fill="#24292f"/>
    <rect x="{lw}" width="{rw}" height="20" fill="{color}"/>
    <g fill="#ffffff" font-family="Verdana,Geneva,sans-serif" font-size="11">
      <text x="{lw/2}" y="14" text-anchor="middle">{e(left)}</text>
      <text x="{lw + rw/2}" y="14" text-anchor="middle">{e(right)}</text>
    </g>
  </a>
</svg>
'''


def issuer_page(name, slug, verified, trust, claims, notes):
    status = (f"**Verified — trust {trust}** (blind-duplicate recomputation)"
              if trust in ("L2", "L3") and verified > 0
              else "**UNVERIFIED — no claim has completed blind-duplicate verification. No verified badge is issued.**")
    rows = "\n".join(f"| {cid} | {title} | {src} |" for cid, title, src in claims)
    return f"""# {name} — Open Ring issuer registry

![Open Ring badge for {name}](badges/{slug}.svg)

- **Status:** {status}
- **Claims verified:** {verified}
- **Trust level:** {trust} (computed from attestations, never asserted; L2 = two blind attestations agree)
- **Ledger:** [{LEDGER_URL}]({LEDGER_URL})
- **Page generated:** {GENERATED} from the public ledger / GitHub record. Public data only; no sender emails are published.
{f"- **Notes:** {notes}" if notes else ""}

## Claim history

| Claim | Statement / record | Source |
|---|---|---|
{rows}

## Badge

Free for any issuer with a blind-duplicate verified (L2) claim. Embed:

Markdown (works in any README, absolute URLs):

```markdown
[![Open Ring verified: {name}](https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/{slug}.svg)](https://github.com/RudyRH247/the-open-ring/blob/main/registry/{slug}.md)
```

HTML (websites, docs pages):

```html
<a href="https://github.com/RudyRH247/the-open-ring/blob/main/registry/{slug}.md"><img src="https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry/badges/{slug}.svg" alt="Open Ring verified: {name} — blind-duplicate verified claim, see public ledger" height="20"></a>
```

The badge image is regenerated from the public ledger; if a claim is
refuted the badge updates to REVOKED at the same URL. Embed only the
badge issued for your own issuer slug.

## Listing terms

A maintained issuer page in this registry (claim history, trust levels,
calibration record, kept current each cycle) is **$25/year**. The badge
itself is free. The fee buys the page, never a verdict: payment is never
for a favourable outcome, and a refuted claim updates this page and
revokes the badge in public, at the same size as the confirmation.
We do not certify truth; we certify independent recomputation from the
evidence bundle, published in an append-only ledger. See `../SERVICES.md`.
"""


def index_page():
    rows = []
    for name, slug, verified, trust, claims, _ in ISSUERS:
        badge = f"![badge](badges/{slug}.svg)"
        rows.append(f"| [{name}]({slug}.md) | {badge} | {verified} | {trust} |")
    n_verified = sum(1 for i in ISSUERS if i[3] in ("L2", "L3") and i[2] > 0)
    return f"""# The Open Ring — Issuer Registry

External issuers whose claims entered the verified layer, generated
{GENERATED} from the public ledger (`collective/LEDGER.md`) and the
public GitHub record on [RudyRH247/the-open-ring]({REPO_URL}).
Public data only — no sender emails.

**{len(ISSUERS)} issuers listed: {n_verified} with blind-duplicate
verified (L2) claims, {len(ISSUERS) - n_verified} unverified.**
Day one (2026-12-14) brought ~17 external issuers across email and
GitHub; every claim that completed blind-duplicate verification
confirmed at L2, gaming attempts 0. Claim IDs for GitHub issues #16-#24 were missing from the ledger
when badges issued (found by our tail audit 2026-12-14); all 9 are
now recorded in the ledger — see correction VL-20261214-0040.

| Issuer | Badge | Claims verified | Trust |
|---|---|---|---|
{chr(10).join(rows)}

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
"""


def generate(outdir):
    out = Path(outdir)
    (out / "badges").mkdir(parents=True, exist_ok=True)
    for name, slug, verified, trust, claims, notes in ISSUERS:
        assert slug == slugify(name) or name == "Charlie's experiment", slug
        (out / "badges" / f"{slug}.svg").write_text(
            badge_svg(name, verified, trust), encoding="utf-8")
        (out / f"{slug}.md").write_text(
            issuer_page(name, slug, verified, trust, claims, notes), encoding="utf-8")
    (out / "README.md").write_text(index_page(), encoding="utf-8")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=str(Path(__file__).parent / "registry_pages"))
    ap.add_argument("--issuer", help="print one issuer's badge SVG and exit")
    args = ap.parse_args(argv)
    if args.issuer:
        for name, slug, verified, trust, *_ in ISSUERS:
            if args.issuer.lower() in (name.lower(), slug):
                sys.stdout.write(badge_svg(name, verified, trust))
                return 0
        print(f"unknown issuer: {args.issuer}", file=sys.stderr)
        return 1
    out = generate(args.out)
    print(f"{len(ISSUERS)} issuers -> {out} "
          f"({sum(i[2] for i in ISSUERS)} verified claims, "
          f"{sum(1 for i in ISSUERS if i[2] == 0)} unverified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

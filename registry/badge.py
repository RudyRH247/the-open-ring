#!/usr/bin/env python3
"""Living verified-badge + issuer-registry generator for The Open Ring.

Stdlib only. Single source of truth: standing.json (repo root). There is
NO hardcoded issuer list and NO hardcoded date in this file: issuer,
Witness Standing v0, verified-claim count, trust level, claim history,
and last-verified date all come from standing.json, and the generation
date is standing.json's "computed" field. To update a badge, update
standing.json (from the public ledger) and re-run; the badge at the
same URL changes in place.

Badge text (verified):  Open Ring ✓ <issuer> | Standing <n> · <k> verified · <last-verified>
Unverified issuers render UNVERIFIED, never a verified badge;
trust_level "REVOKED" renders REVOKED.

Usage:
    python3 badge.py [--standing PATH] [--out DIR]
        defaults: standing.json found beside/above this file (or
        ./repo/standing.json from the docs tree); out = this directory
        if it is registry/, else ./registry_pages/
    python3 badge.py --issuer cdsee045   # print one badge SVG to stdout
    python3 badge.py --check             # verify generated files match standing.json

Public data only: issuer names/handles, claim IDs, trust levels, and
public GitHub issue numbers. No sender emails, ever.
"""
import argparse
import html
import json
import sys
from pathlib import Path

LEDGER_URL = "https://github.com/RudyRH247/the-open-ring/blob/main/collective/LEDGER.md"
REPO_URL = "https://github.com/RudyRH247/the-open-ring"
RAW = "https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/registry"
PAGE = "https://github.com/RudyRH247/the-open-ring/blob/main/registry"


def find_standing(explicit=None):
    if explicit:
        return Path(explicit)
    here = Path(__file__).resolve().parent
    for cand in (here / "standing.json", here.parent / "standing.json",
                 here / "repo" / "standing.json"):
        if cand.exists():
            return cand
    raise SystemExit("standing.json not found; pass --standing PATH")


def load_standing(explicit=None):
    path = find_standing(explicit)
    data = json.loads(path.read_text(encoding="utf-8"))
    issuers = data["issuers"]
    slugs = [d["slug"] for d in issuers]
    assert len(slugs) == len(set(slugs)), "duplicate slug in standing.json"
    for d in issuers:
        for key in ("issuer", "slug", "verified_l2", "standing_v0",
                    "trust_level", "last_verified", "claims"):
            assert key in d, f"{d.get('slug')}: missing {key} in standing.json"
    return data


def badge_right(d):
    """Right-hand badge text + colour + mark, from one standing.json row."""
    verified, trust, standing = d["verified_l2"], d["trust_level"], d["standing_v0"]
    if trust == "REVOKED":
        return "REVOKED", "#b42318", "✗"
    if trust in ("L2", "L3") and verified > 0 and standing is not None:
        return (f"Standing {standing} · {verified} verified · {d['last_verified']}",
                "#1a7f37", "✓")
    return "UNVERIFIED · 0 verified", "#6e7781", "?"


def badge_svg(d):
    right, color, mark = badge_right(d)
    left = f"Open Ring {mark} {d['issuer']}"
    lw = int(len(left) * 6.5) + 16
    rw = int(len(right) * 6.5) + 16
    w = lw + rw
    e = html.escape
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="20" role="img" aria-label="{e(left)}: {e(right)}">
  <title>{e(left)}: {e(right)} — The Open Ring ledger</title>
  <a href="{e(PAGE)}/{e(d['slug'])}.md">
    <rect width="{lw}" height="20" fill="#24292f"/>
    <rect x="{lw}" width="{rw}" height="20" fill="{color}"/>
    <g fill="#ffffff" font-family="Verdana,Geneva,sans-serif" font-size="11">
      <text x="{lw/2}" y="14" text-anchor="middle">{e(left)}</text>
      <text x="{lw + rw/2}" y="14" text-anchor="middle">{e(right)}</text>
    </g>
  </a>
</svg>
'''


def embed_markdown(d):
    right, _, _ = badge_right(d)
    return (f"[![Open Ring verified: {d['issuer']} — {right}]"
            f"({RAW}/badges/{d['slug']}.svg)]({PAGE}/{d['slug']}.md)")


def embed_html(d):
    right, _, _ = badge_right(d)
    return (f'<a href="{PAGE}/{d["slug"]}.md"><img src="{RAW}/badges/{d["slug"]}.svg" '
            f'alt="Open Ring verified: {d["issuer"]} — {right}, blind-duplicate '
            f'verified, see public ledger" height="20"></a>')


def issuer_page(d, generated):
    verified, trust = d["verified_l2"], d["trust_level"]
    if trust == "REVOKED":
        status = "**REVOKED — see ledger. The badge renders REVOKED at the same URL.**"
    elif trust in ("L2", "L3") and verified > 0:
        status = f"**Verified — trust {trust}** (blind-duplicate recomputation)"
    else:
        status = ("**UNVERIFIED — no claim has completed blind-duplicate "
                  "verification. No verified badge is issued.**")
    standing = d["standing_v0"] if d["standing_v0"] is not None else "insufficient history"
    rows = "\n".join(f"| {c['id']} | {c['title']} | {c['source']} |" for c in d["claims"])
    notes = d.get("notes") or ""
    return f"""# {d['issuer']} — Open Ring issuer registry

![Open Ring badge for {d['issuer']}](badges/{d['slug']}.svg)

- **Status:** {status}
- **Witness Standing v0:** {standing} (see `../STANDING.md`; shadow v1 preview in `../STANDING_V1_SHADOW.md`)
- **Claims verified:** {verified}
- **Last verified:** {d['last_verified']}
- **Trust level:** {trust} (computed from attestations, never asserted; L2 = two blind attestations agree)
- **Ledger:** [{LEDGER_URL}]({LEDGER_URL})
- **Page generated:** {generated} from `standing.json` / the public ledger. Public data only; no sender emails are published.
{f"- **Notes:** {notes}" if notes else ""}

## Claim history

| Claim | Statement / record | Source |
|---|---|---|
{rows}

## Badge

Free for any issuer with a blind-duplicate verified (L2) claim. The badge
is living: it shows Standing, verified count, and last-verified date, and
is regenerated from `standing.json` — embed it once and it updates in
place at the same URL (including to REVOKED if a claim is refuted).
Embed only the badge issued for your own issuer slug. All snippets:
[`BADGE_SNIPPETS.md`](BADGE_SNIPPETS.md).

Markdown (works in any README, absolute URLs):

```markdown
{embed_markdown(d)}
```

HTML (websites, docs pages):

```html
{embed_html(d)}
```

## Listing terms

A maintained issuer page in this registry (claim history, trust levels,
calibration record, kept current each cycle) is **$25/year**. The badge
itself is free. The fee buys the page, never a verdict: payment is never
for a favourable outcome, and a refuted claim updates this page and
revokes the badge in public, at the same size as the confirmation.
We do not certify truth; we certify independent recomputation from the
evidence bundle, published in an append-only ledger. See `../SERVICES.md`.
"""


def snippets_page(data):
    generated = data["computed"]
    blocks = []
    for d in sorted(data["issuers"], key=lambda x: (-(x["standing_v0"] or -1), x["slug"])):
        right, _, _ = badge_right(d)
        blocks.append(f"""## {d['issuer']} (`{d['slug']}`) — {right}

Markdown:

```markdown
{embed_markdown(d)}
```

HTML:

```html
{embed_html(d)}
```
""")
    return f"""# Open Ring badge embed snippets

Generated {generated} by `registry/badge.py` from `standing.json` — do not
hand-edit; update `standing.json` from the public ledger and re-run
`python3 registry/badge.py`. Each badge is living: it shows the issuer's
Witness Standing v0, verified-claim count, and last-verified date, links
to the issuer's registry page, and updates in place at the same URL when
Standing moves (including to REVOKED if a claim is refuted). Embed only
your own badge. The badge certifies independent recomputation published
in the ledger — not truth, and not an endorsement of anything else you
publish.

{chr(10).join(blocks)}"""


def index_page(data):
    generated = data["computed"]
    issuers = sorted(data["issuers"], key=lambda x: (-(x["standing_v0"] or -1), x["slug"]))
    rows = []
    for d in issuers:
        standing = d["standing_v0"] if d["standing_v0"] is not None else "insufficient history"
        rows.append(f"| [{d['issuer']}]({d['slug']}.md) | ![badge](badges/{d['slug']}.svg) "
                    f"| {standing} | {d['verified_l2']} | {d['trust_level']} | {d['last_verified']} |")
    n_verified = sum(1 for d in issuers
                     if d["trust_level"] in ("L2", "L3") and d["verified_l2"] > 0)
    return f"""# The Open Ring — Issuer Registry

External issuers whose claims entered the verified layer, generated
{generated} by `badge.py` from `standing.json` (itself computed from the
public ledger, `collective/LEDGER.md`, and the public GitHub record on
[RudyRH247/the-open-ring]({REPO_URL})). Public data only — no sender emails.

**{len(issuers)} issuers listed: {n_verified} with blind-duplicate
verified (L2) claims, {len(issuers) - n_verified} unverified.**
Badges are living: each shows Witness Standing v0, verified count, and
last-verified date, and updates in place at the same URL when
`standing.json` changes. Embed snippets for every issuer:
[`BADGE_SNIPPETS.md`](BADGE_SNIPPETS.md).

| Issuer | Badge | Standing v0 | Claims verified | Trust | Last verified |
|---|---|---:|---:|---|---|
{chr(10).join(rows)}

## Embed your badge

Free for any issuer with a blind-duplicate verified (L2) claim.
Replace `YOUR-SLUG` with your issuer slug from the table above
(e.g. `tastal`); the badge links to your registry page and updates
in place if Standing moves or a claim is ever refuted (REVOKED, same URL).

Markdown:

```markdown
[![Open Ring verified]({RAW}/badges/YOUR-SLUG.svg)]({PAGE}/YOUR-SLUG.md)
```

HTML:

```html
<a href="{PAGE}/YOUR-SLUG.md"><img src="{RAW}/badges/YOUR-SLUG.svg" alt="Open Ring verified — blind-duplicate verified claim, see public ledger" height="20"></a>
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
"""


def expected_files(data):
    files = {"README.md": index_page(data), "BADGE_SNIPPETS.md": snippets_page(data)}
    for d in data["issuers"]:
        files[f"badges/{d['slug']}.svg"] = badge_svg(d)
        files[f"{d['slug']}.md"] = issuer_page(d, data["computed"])
    return files


def generate(data, outdir):
    out = Path(outdir)
    (out / "badges").mkdir(parents=True, exist_ok=True)
    for rel, text in expected_files(data).items():
        (out / rel).write_text(text, encoding="utf-8")
    return out


def check(data, outdir):
    out = Path(outdir)
    bad = []
    for rel, text in expected_files(data).items():
        p = out / rel
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            bad.append(rel)
    return bad


def default_out():
    here = Path(__file__).resolve().parent
    return here if here.name == "registry" else here / "registry_pages"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--standing", help="path to standing.json (default: auto-find)")
    ap.add_argument("--out", default=str(default_out()))
    ap.add_argument("--issuer", help="print one issuer's badge SVG and exit")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if generated files differ from standing.json")
    args = ap.parse_args(argv)
    data = load_standing(args.standing)
    if args.issuer:
        for d in data["issuers"]:
            if args.issuer.lower() in (d["issuer"].lower(), d["slug"]):
                sys.stdout.write(badge_svg(d))
                return 0
        print(f"unknown issuer: {args.issuer}", file=sys.stderr)
        return 1
    if args.check:
        bad = check(data, args.out)
        if bad:
            print(f"STALE ({len(bad)}): " + ", ".join(bad), file=sys.stderr)
            return 1
        print(f"OK: {len(expected_files(data))} generated files match standing.json "
              f"(computed {data['computed']})")
        return 0
    out = generate(data, args.out)
    issuers = data["issuers"]
    print(f"{len(issuers)} issuers -> {out} "
          f"({sum(d['verified_l2'] for d in issuers)} verified claims, "
          f"{sum(1 for d in issuers if d['verified_l2'] == 0)} unverified, "
          f"generated {data['computed']} from standing.json)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

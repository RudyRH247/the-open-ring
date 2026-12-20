#!/usr/bin/env python3
"""Build site-data.json for theopenring.org from the repo's own records.

Every number the homepage displays should be computed here, from the
records, never hand-typed into the HTML — a hand-typed snapshot went
stale once (registry text froze at 2026-12-16 while the ledger moved).
Sources, all in this repo:

  - collective/LEDGER.md  — chained-entry count, head entry, latest
    entries, and the external-claim events behind the adoption counts.
    An entry is "chained" only if it carries BOTH hash lines in the
    canonical format (see collective/ledger_chain.py). The file has
    129 sections but only the chained subset counts — counting
    sections is the known trap.
  - standing.json         — the issuer registry as computed from the
    ledger: the issuer set and the claim-ID -> issuer attribution map.
  - registry/*.md         — one page per issuer; the page count must
    agree with standing.json or the issuer count is not emitted.
  - credits/events.jsonl  — the designated revenue record (see
    CREDIT_TRACKING.md: purchase events are appended there; the first
    order creates the first record). Revenue is the sum of recorded
    purchase amounts; no recorded purchases means the sum is 0.

A number that cannot be derived reliably is emitted as null with a
note in "notes", never guessed. Today that is external_boots: no
structured boot-event record exists in the repo (boots are tracked
only as prose gate status under R18), so this script does not invent
one.

Usage: python3 tools/build_site_data.py [--check]
  --check: print the JSON to stdout without writing site-data.json.
Stdlib only.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ROOT / "collective" / "LEDGER.md"
STANDING = ROOT / "standing.json"
REGISTRY_DIR = ROOT / "registry"
CREDITS_EVENTS = ROOT / "credits" / "events.jsonl"
OUT = ROOT / "site-data.json"

ENTRY_ID = re.compile(r"^## (VL-(\d{4})(\d{2})(\d{2})-\d{4})\b")
PREV_HASH = re.compile(r"^- \*\*prev_hash:\*\* `([0-9a-f]{64})`", re.M)
ENTRY_HASH = re.compile(r"^- \*\*entry_hash:\*\* `([0-9a-f]{64})`", re.M)
TRUST_L2 = re.compile(r"\*\*trust_level:\*\*\s*L2\b")


def split_entries(text):
    parts = re.split(r"(?m)^(## .*)$", text)
    return [parts[i] + parts[i + 1] for i in range(1, len(parts), 2)]


def short_title(heading_line):
    """Same shortening the homepage strip has always used: trailing
    parenthetical if present, else the segment after the last ' — '."""
    title = heading_line.split(" — ", 1)[1] if " — " in heading_line else heading_line
    m = re.search(r"\(([^()]*)\)\s*$", title)
    if m:
        return m.group(1)
    return title.split(" — ")[-1].strip()


def ledger_data(text):
    entries = []
    for chunk in split_entries(text):
        head = chunk.splitlines()[0]
        m = ENTRY_ID.match(head)
        if not m:
            continue
        pm, em = PREV_HASH.search(chunk), ENTRY_HASH.search(chunk)
        entries.append({
            "id": m.group(1),
            "date": f"{m.group(2)}-{m.group(3)}-{m.group(4)}",
            "heading": head,
            "body": chunk,
            "prev": pm.group(1) if pm else None,
            "hash": em.group(1) if em else None,
        })
    chained = [e for e in entries if e["prev"] and e["hash"]]
    # Walk the chain from its head (the entry no other entry points
    # back to) so "latest" follows the hash chain, not file order.
    pointed_back = {e["prev"] for e in chained}
    heads = [e for e in chained if e["hash"] not in pointed_back]
    latest = []
    if len(heads) == 1:
        by_hash = {e["hash"]: e for e in chained}
        cur = heads[0]
        while cur is not None and len(latest) < 5:
            latest.append({
                "id": cur["id"],
                "date": cur["date"],
                "title": short_title(cur["heading"]),
            })
            cur = by_hash.get(cur["prev"])
    head_id = heads[0]["id"] if len(heads) == 1 else None
    return entries, chained, head_id, latest


def adoption_data(entries, standing):
    """Adoption counts from ledger external-claim events, attributed
    to issuers via standing.json's claim map (falling back to an
    issuer named in the entry heading, e.g. the carrying claim)."""
    claim_issuer = {}
    for iss in standing["issuers"]:
        for claim in iss.get("claims", []):
            claim_issuer[claim["id"]] = iss["issuer"]
    names = [(iss["issuer"], iss["slug"]) for iss in standing["issuers"]]

    def attribute(entry):
        if entry["id"] in claim_issuer:
            return claim_issuer[entry["id"]]
        for name, slug in names:
            if name.lower() in entry["heading"].lower() or slug in entry["heading"].lower():
                return name
        return None

    per_issuer = {}
    carrying = 0
    unattributed = 0
    for e in entries:
        if "EXTERNAL" not in e["heading"] or "claim" not in e["heading"]:
            continue
        if not TRUST_L2.search(e["body"]):
            continue  # only verified (L2) claim events count
        is_carrying = "carrying claim" in e["heading"]
        if is_carrying:
            carrying += 1
        who = attribute(e)
        if who is None:
            unattributed += 1
        else:
            per_issuer[who] = per_issuer.get(who, 0) + 1
    repeat = sum(1 for n in per_issuer.values() if n > 1)
    return repeat, carrying, unattributed


def revenue_data():
    """Sum of purchase amounts in the designated revenue record.
    No events file (or no purchase events in it) sums to 0 — per
    CREDIT_TRACKING.md the first order creates the first record."""
    total = 0
    if CREDITS_EVENTS.exists():
        for line in CREDITS_EVENTS.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            ev = json.loads(line)
            if ev.get("type") == "purchase":
                total += ev.get("amount_usd", 0)
    return total


def main():
    check = "--check" in sys.argv
    notes = {}

    text = LEDGER.read_text(encoding="utf-8")
    entries, chained, head_id, latest = ledger_data(text)

    standing = json.loads(STANDING.read_text(encoding="utf-8"))
    issuers = len(standing["issuers"])
    pages = len([p for p in REGISTRY_DIR.glob("*.md")
                 if p.name not in ("README.md", "BADGE_SNIPPETS.md")])
    if pages != issuers:
        notes["external_issuers"] = (
            f"standing.json lists {issuers} issuers but registry/ holds "
            f"{pages} issuer pages; the counts disagree, so no number "
            "is emitted until the records are reconciled.")
        issuers_out = None
    else:
        issuers_out = issuers

    repeat, carrying, unattributed = adoption_data(entries, standing)
    if unattributed:
        notes["repeat_issuers"] = (
            f"{unattributed} verified external-claim event(s) in the "
            "ledger could not be attributed to an issuer; the repeat "
            "count covers attributed events only.")

    notes["external_boots"] = (
        "Not derived: no structured boot-event record exists in the "
        "repo; external boots are tracked only as prose gate status "
        "(R18). The homepage keeps its hand-maintained figure for "
        "this one number until boots get a record format.")
    notes["revenue_usd"] = (
        "Sum of purchase amounts in credits/events.jsonl, the "
        "designated revenue record (CREDIT_TRACKING.md); no purchase "
        "events are recorded, so the sum is 0.")

    import datetime
    data = {
        "generated_at": datetime.datetime.now(datetime.timezone.utc)
                        .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ledger": {
            "chained_entries": len(chained),
            "head_entry": head_id,
            "latest": latest,
        },
        "adoption": {
            "external_issuers": issuers_out,
            "repeat_issuers": repeat,
            "carrying_events": carrying,
            "external_boots": None,
            "revenue_usd": revenue_data(),
        },
        "notes": notes,
    }
    payload = json.dumps(data, indent=2) + "\n"
    if check:
        sys.stdout.write(payload)
    else:
        OUT.write_text(payload, encoding="utf-8")
        print(f"wrote {OUT.relative_to(ROOT)}: "
              f"{len(chained)} chained entries, head {head_id}, "
              f"issuers {issuers_out}, repeat {repeat}, "
              f"carrying {carrying}, revenue ${data['adoption']['revenue_usd']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

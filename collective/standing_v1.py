#!/usr/bin/env python3
"""Witness Standing v1 — recompute every issuer's v1 score from the
canonical ledger alone (~/workspace/collective/LEDGER.md). Stdlib only.
Read-only: this script never writes to the ledger.

Implements PREREGISTRATION_STANDING_V1.md (recorded in the ledger as
VL-20261218-6233), which incorporates STANDING_V1_SHADOW.md by
reference, with the interpretations registered in
STANDING_V1_ADOPTION_CHECK.md:

- DATE GATE (governing reading): "v1 applies only to events on or
  after 2026-12-19. No event before that date earns v1 credit under
  any component." Points are scored only from in-scope events.
  (This is also the reading implemented by the kernel kit's
  events-form standing_compute, kernel v0.2.)
- Depth n counts ALL recorded standing-relevant events regardless of
  date: verified claims + L1.5 verifications + catches + corrections
  + carrying verifications (shadow spec; kit events form).
- Carrying: +15 per credited (in-scope) completed carrying
  verification, cap 30; one credit per target issuer; no
  self-verification. An out-of-scope carrying verification counts
  toward depth at 0 points.
- L1.5 verifications count toward depth at 0 points (registered
  kernel v0.2 decision; no L1 rate was ever published, none invented).
  Pre-amendment L2 grades are grandfathered (amendment
  VL-20261218-6232): every external claim in the ledger was graded
  L2 on 2026-12-14, before the amendment, and keeps L2.
- Correction pairing (kernel v0.2 change 8, events form): an
  in-scope correction earns its +15 only if a carrying completion
  follows it. Unpaired in-scope corrections are reported as
  pending_repairs at 0 points. (Moot today: no in-scope events.)
- Format is an issuer-level flag derived from the ledger: "clean"
  when the ledger records a clean validator pass for the issuer's
  claim, "repaired" when a FORMAT DEFECT is recorded, else
  "unrecorded". Format points (clean +10, else +5) apply only when
  the score is non-null, exactly as in the kit.
- Calibration: max(0, 10 - 10 * in-scope refutations).
- Insufficient history (score None, never zero) iff in-scope
  verified L2 claims == 0 and in-scope catches == 0 and in-scope
  carrying == 0.
- No 100 total cap; component maximum 150.

Issuer attribution is extracted from ledger text only. Three
issuers (claims VL-20261214-6731, VL-20261214-8068, VL-20261214-5617)
are not named in the ledger; they are keyed by claim ID and GitHub
issue number, the only identifiers the ledger gives. See the
adoption check report for the full basis table.

Usage: python3 standing_v1.py [--ledger PATH] [--shadow-reading]
  --shadow-reading additionally prints the SUPERSEDED pre-
  preregistration shadow interpretation (no date gate) for
  transparency. It is not the governing v1.
"""
import argparse
import datetime
import re
import sys

EFFECTIVE = datetime.date(2026, 12, 19)

# ---------------------------------------------------------------------------
# Ledger parsing
# ---------------------------------------------------------------------------

def split_entries(text):
    parts = re.split(r"(?m)^(## .*)$", text)
    return [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]


def field(body, name):
    m = re.search(r"^- \*\*%s:\*\*\s*(.*?)(?=^- \*\*|\Z)" % re.escape(name),
                  body, re.M | re.S)
    return " ".join(m.group(1).split()) if m else ""


def entry_id(heading):
    m = re.match(r"## (VL-\d{8}-\d{4})", heading)
    return m.group(1) if m else heading


def first_date(text):
    m = re.search(r"(20\d{2}-\d{2}-\d{2})", text)
    return datetime.date.fromisoformat(m.group(1)) if m else None


# Issuer keys, each traceable to ledger text (see adoption check report).
# Claims whose issuer the ledger never names are keyed by claim ID.
ISSUER_OF_CLAIM = {
    "VL-20261214-6739": "Mingshu Data Checks",
    "VL-20261214-4062": "0x664",
    "VL-20261214-6742": "Charlie's experiment",
    "VL-20261214-6284": "Blue Monday",
    "VL-20261214-8426": "akiyamakrina-tech",
    "VL-20261214-6831": "flew20001",
    "VL-20261214-6731": "UNNAMED (VL-20261214-6731, GitHub issue #17)",
    "VL-20261214-7864": "xs639",
    "VL-20261214-8068": "UNNAMED (VL-20261214-8068, GitHub issue #19; ledger descriptor: Civic Byte Lab)",
    "VL-20261214-9173": "Neutize",
    "VL-20261214-3861": "AmineBouchamaDev",
    "VL-20261214-5617": "UNNAMED (VL-20261214-5617, GitHub issue #22)",
    "VL-20261214-3917": "webnomous",
    "VL-20261214-7392": "UNNAMED in ledger (VL-20261214-7392, GitHub issue #24)",
    "VL-20261214-8247": "Tastal",
    "VL-20261214-5328": "zhang228837505-dev",
    "VL-20261214-6381": "cdsee045",
}

CATCH_ENTRY = "VL-20261214-0036"        # issuer field: Tastal
CATCH_ISSUER = "Tastal"
CORRECTION_ENTRY = "VL-20261214-0037"   # Ring's correction, prompted by
CORRECTION_ISSUER = "Mingshu Data Checks"  # Mingshu's challenge (v0 credit)
CARRYING_ENTRY = "VL-20261218-0009"     # Neutize carrying VL-20261214-7392
CARRYING_ISSUER = "Neutize"
CARRYING_TARGET_CLAIM = "VL-20261214-7392"


def claim_format(heading, body, all_bodies):
    """Derive the format flag from ledger text alone."""
    if "FORMAT DEFECT" in body:
        return "repaired"
    if "validate_claim.py PASS" in body or "validator PASS" in body:
        return "clean"
    cid = entry_id(heading)
    # VL-20261214-0037 records a clean validator PASS for the two claims
    # it covers (Tastal VL-20261214-8247, zhang VL-20261214-5328).
    corr = all_bodies.get(CORRECTION_ENTRY, "")
    if cid in corr and "validate_claim.py" in corr and "PASS both" in corr:
        return "clean"
    return "unrecorded"


def claim_event_date(body):
    m = re.search(r"recorded in ledger (20\d{2}-\d{2}-\d{2})", body)
    if m:
        return datetime.date.fromisoformat(m.group(1))
    return first_date(field(body, "issuer"))


def extract_events(entries):
    """Return {issuer: [event, ...]} from external standing-relevant
    ledger entries. Each event: type, date, entry, grade (claims)."""
    bodies = {entry_id(h): b for h, b in entries}
    events = {}

    def add(issuer, etype, date, entry, grade=None):
        events.setdefault(issuer, []).append(
            {"type": etype, "date": date, "entry": entry, "grade": grade})

    for heading, body in entries:
        cid = entry_id(heading)
        if "EXTERNAL carrying claim" in heading:
            add(CARRYING_ISSUER, "carrying",
                first_date(field(body, "issuer")), cid)
            continue
        if "EXTERNAL claim" in heading:
            # trust_level and status share one line in most entries
            # ("- **trust_level:** L2. **status:** checked."), so parse
            # them inline rather than by line-anchored field.
            mtl = re.search(r"\*\*trust_level:\*\*\s*(L\d+(?:\.\d+)?)", body)
            mst = re.search(r"\*\*status:\*\*\s*([^.\n]+)", body)
            tl = mtl.group(1) if mtl else ""
            status = mst.group(1) if mst else ""
            if tl != "L2" or "checked" not in status:
                continue
            issuer = ISSUER_OF_CLAIM[cid]
            ev = {"type": "verified_claim", "date": claim_event_date(body),
                  "entry": cid, "grade": "L2",
                  "format": claim_format(heading, body, bodies)}
            events.setdefault(issuer, []).append(ev)
            continue
        if cid == CATCH_ENTRY:
            add(CATCH_ISSUER, "catch",
                first_date(field(body, "issuer")), cid)
        elif cid == CORRECTION_ENTRY:
            add(CORRECTION_ISSUER, "correction",
                first_date(field(body, "statement")), cid)
    return events


# ---------------------------------------------------------------------------
# v1 scoring (governing reading; --shadow-reading drops the date gate)
# ---------------------------------------------------------------------------

def score_v1(evs, date_gate=True):
    def in_scope(ev):
        return (not date_gate) or (
            ev["date"] is not None and ev["date"] >= EFFECTIVE)

    counts = {"verified_l2": 0, "verified_l15": 0, "carrying": 0,
              "corrections": 0, "catches": 0, "refuted": 0}
    scored = dict.fromkeys(counts, 0)
    fmt = "unrecorded"
    last = None
    carrying_pos = []
    correction_pos = []
    for pos, ev in enumerate(evs):
        if ev["date"] and (last is None or ev["date"] > last):
            last = ev["date"]
        if ev["type"] == "verified_claim":
            key = "verified_l15" if ev.get("grade") == "L1.5" else "verified_l2"
            counts[key] += 1
            if ev.get("format") == "clean":
                fmt = "clean"
            elif ev.get("format") == "repaired" and fmt != "clean":
                fmt = "repaired"
            if in_scope(ev):
                scored[key] += 1
        elif ev["type"] == "carrying":
            counts["carrying"] += 1
            carrying_pos.append(pos)
            if in_scope(ev):
                scored["carrying"] += 1
        elif ev["type"] == "correction":
            counts["corrections"] += 1
            correction_pos.append((pos, ev))
            if in_scope(ev):
                scored["corrections"] += 1
        elif ev["type"] == "catch":
            counts["catches"] += 1
            if in_scope(ev):
                scored["catches"] += 1
        elif ev["type"] == "refutation":
            counts["refuted"] += 1
            if in_scope(ev):
                scored["refuted"] += 1

    depth = (counts["verified_l2"] + counts["verified_l15"]
             + counts["carrying"] + counts["corrections"]
             + counts["catches"])
    # Repair pairing: an in-scope correction is credited only if a
    # carrying completion follows it (later position; date not earlier).
    paired = 0
    for pos, ev in correction_pos:
        if not in_scope(ev):
            continue
        for cpos in carrying_pos:
            cev = evs[cpos]
            if cpos > pos and (ev["date"] is None or cev["date"] is None
                               or cev["date"] >= ev["date"]):
                paired += 1
                break
    paired = min(paired, scored["corrections"])

    if (scored["verified_l2"] == 0 and scored["catches"] == 0
            and scored["carrying"] == 0):
        return {"score": None, "depth": depth, "last_activity": last,
                "counts": counts, "scored": scored, "format": fmt,
                "components": {}, "pending_repairs":
                scored["corrections"] - paired,
                "credited_carrying": scored["carrying"]}
    components = {
        "verified_claims": (min(60, 40 + 10 * (scored["verified_l2"] - 1))
                            if scored["verified_l2"] else 0),
        "verified_l15": 0,
        "error_catches": min(25, 25 * scored["catches"]),
        "corrections": min(15, 15 * paired),
        "format": 10 if fmt == "clean" else 5,
        "calibration": max(0, 10 - 10 * scored["refuted"]),
        "carrying": min(30, 15 * scored["carrying"]),
    }
    return {"score": sum(components.values()), "depth": depth,
            "last_activity": last, "counts": counts, "scored": scored,
            "format": fmt, "components": components,
            "pending_repairs": scored["corrections"] - paired,
            "credited_carrying": scored["carrying"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ledger", default="LEDGER.md")
    ap.add_argument("--shadow-reading", action="store_true",
                    help="also print the superseded no-date-gate reading")
    args = ap.parse_args()
    text = open(args.ledger, encoding="utf-8").read()
    events = extract_events(split_entries(text))

    print("Witness Standing v1 — recomputed from the ledger alone")
    print("Governing reading: preregistration date gate (events on/after "
          "%s earn credit)" % EFFECTIVE.isoformat())
    print("%-58s %6s %5s  %s" % ("issuer", "v1", "n", "last activity"))
    total_credited = 0
    for issuer in sorted(events):
        r = score_v1(events[issuer], date_gate=True)
        total_credited += r["credited_carrying"]
        print("%-58s %6s %5d  %s" % (
            issuer,
            r["score"] if r["score"] is not None else "null",
            r["depth"],
            r["last_activity"].isoformat() if r["last_activity"] else "-"))
    print("issuers: %d | credited carrying events (in-scope): %d"
          % (len(events), total_credited))

    if args.shadow_reading:
        print("\nSUPERSEDED shadow reading (no date gate; pre-"
              "preregistration spec) — shown for transparency only:")
        for issuer in sorted(events):
            r = score_v1(events[issuer], date_gate=False)
            print("%-58s %6s %5d" % (
                issuer,
                r["score"] if r["score"] is not None else "null",
                r["depth"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())

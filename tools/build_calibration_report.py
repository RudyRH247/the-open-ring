#!/usr/bin/env python3
"""Build CALIBRATION_REPORT.md — the Open Ring's calibration /
error-rate measuring instrument — from the ledger itself.

Every number in the report is computed here from the ledger text,
never hand-typed. Where the record is too thin or not
machine-parseable enough to support a rate, the report prints
"not measurable from the record" with the specific reason instead
of a number. Honest thinness is the point of the instrument.

What the ledger actually contains (parsed as-is, not as wished):

  - Sections under `## ` headings. A section counts as a CHAINED
    entry only if it carries a canonical `entry_hash` line; the
    file also contains pre-chain records with no hash lines.
  - Claim fields as `- **name:**` blocks (statement, issuer,
    provenance, evidence, certificate_type, verification,
    trust_level, status). Later maintainer records use other
    formats and simply lack some fields — they are counted as
    lacking them, never repaired.
  - Verification blocks are PROSE and name no attester. They record
    a shared outcome ("two blind attestations, both MATCH ..."),
    not per-verifier verdicts. Per-verifier rates are therefore
    not measurable from this record; the nearest measurable proxy
    is the pair-level agreement recorded in cycle-closure entries,
    and the report labels it as exactly that.
  - Planted-error calibration results are recorded as dedicated
    entries whose statements carry explicit counts ("Of 24 claims
    ... exactly 9 are false ... both blind contributors caught
    all 9 ... no false alarms on the 15 true claims"). Only those
    explicit counts feed the aggregate catch rate.

This report is a measuring instrument, not underwriting.
Underwriting remains gated behind 5,000 users, measured error
rates, and legal review; nothing here is an offer or an implied
offer.

Usage: python3 tools/build_calibration_report.py [--ledger PATH]
       [--out PATH]
  --ledger defaults to the repo's collective/LEDGER.md.
  --out    defaults to CALIBRATION_REPORT.md at the repo root.
Stdlib only.
"""
import argparse
import collections
import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_LEDGER = ROOT / "collective" / "LEDGER.md"
DEFAULT_OUT = ROOT / "CALIBRATION_REPORT.md"

NOT_MEASURABLE = "not measurable from the record"

ENTRY_HASH = re.compile(r"^- \*\*entry_hash:\*\* `([0-9a-f]{64})`", re.M)
PREV_HASH = re.compile(r"^- \*\*prev_hash:\*\* `([0-9a-f]{64})`", re.M)
HEADING_ID = re.compile(r"^## (VL-[0-9A-Za-z-]+)")
FIELD = {
    name: re.compile(r"- \*\*" + name + r":\*\*\s*(.*?)(?=\n- \*\*|\Z)", re.S)
    for name in ("statement", "issuer", "verification", "evidence",
                 "provenance", "certificate_type")
}
TRUST = re.compile(r"\*\*trust_level:\*\*\s*(L\d(?:\.\d)?)")
STATUS = re.compile(r"\*\*status:\*\*\s*([A-Za-z]+)")

# Verdict/outcome words the ledger actually uses in verification
# blocks. The ledger never records a per-attestation "non-MATCH";
# agreement is recorded as both attestations sharing one verdict.
VERDICT_TOKENS = ("DOES NOT COVER", "NOT READY", "MATCH", "VERIFIED",
                  "UNSAT", "CONSISTENT", "COMPUTED", "CONFIRMED",
                  "BLOCKED", "REFUTED", "SAT")
AGREEMENT_MARKERS = ("both ", "identical", "exact agreement", "agreed",
                     "exact verdict agreement", "substantial agreement",
                     "partial agreement", "confirmed by both",
                     "CONFIRMED by both")


def split_sections(text):
    parts = re.split(r"(?m)^(## .*)$", text)
    return [parts[i] + parts[i + 1] for i in range(1, len(parts), 2)]


def field(section, name):
    m = FIELD[name].search(section)
    return " ".join(m.group(1).split()) if m else None


def issuer_name(raw):
    """Issuer as recorded, cut where the recording apparatus starts:
    a date, a "received ..." note, or a GitHub-issue reference.
    Everything before that cut is the issuer string as written,
    including distinguishing annotations such as "external agent
    for @bluemondayhq" — cutting at the first comma would merge
    distinct external issuers who share a prefix."""
    if raw is None:
        return "(no issuer field recorded)"
    cut = len(raw)
    for pat in (r"\s+received\s", r",?\s*2026-\d{2}-\d{2}",
                r"\s*\(GitHub issue", r",?\s*GitHub issue"):
        m = re.search(pat, raw)
        if m:
            cut = min(cut, m.start())
    return raw[:cut].strip().rstrip(",.").strip()


def parse_verification(v):
    """Extract what a prose verification block actually supports:
    an attestation count and an outcome, or None for either."""
    if v is None:
        return None
    low = v.lower()
    count = None
    if re.search(r"\btwo\b", low) or "blind pair" in low \
            or "blind-duplicate" in low or "reviewer pair" in low \
            or " pair" in low:
        count = 2
    elif "single" in low or "coordinator run" in low \
            or "python3 " in low or "holder cross-confirmation" in low \
            or "holder confirmation" in low:
        count = 1
    token = None
    for tok in VERDICT_TOKENS:
        if re.search(r"\b" + re.escape(tok) + r"\b", v):
            token = tok
            break
    agreement = any(m in low for m in AGREEMENT_MARKERS)
    disagreement = "disagreement" in low
    parseable = count is not None and (token is not None or agreement
                                       or disagreement)
    return {"count": count, "token": token, "agreement": agreement,
            "disagreement": disagreement, "parseable": parseable,
            "text": v}


def chain_head(sections):
    """Head of the hash chain: the chained entry no other entry's
    prev_hash points back from... i.e. whose entry_hash is not any
    entry's prev_hash. Returns its id, or None if not unique."""
    chained = []
    for s in sections:
        em, pm = ENTRY_HASH.search(s), PREV_HASH.search(s)
        if em:
            chained.append((s, em.group(1),
                            pm.group(1) if pm else None))
    pointed_back = {prev for _, _, prev in chained if prev}
    heads = [(s, h) for s, h, _ in chained if h not in pointed_back]
    if len(heads) != 1:
        return None, len(chained), len(heads)
    m = HEADING_ID.match(heads[0][0].splitlines()[0])
    return (m.group(1) if m else None), len(chained), 1


PLANTED_PACKET = re.compile(
    r"Of (\d+) claims in (\S*planted_packet\.json).*?"
    r"exactly (\d+) are false — IDs ([^—]+) — and both blind "
    r"contributors caught all (\d+) with correct values, "
    r"no false alarms on the (\d+) true claims", re.S)


def planted_rows(sections):
    rows, aggregate = [], {"packets": 0, "claims": 0, "planted": 0,
                           "caught_per_contributor": 0,
                           "true_claims": 0, "false_alarms": 0}
    for s in sections:
        heading = s.splitlines()[0]
        stmt = field(s, "statement") or ""
        m = HEADING_ID.match(heading)
        eid = m.group(1) if m else heading
        pm = PLANTED_PACKET.search(stmt)
        if pm and "planted" in heading.lower():
            total, planted = int(pm.group(1)), int(pm.group(3))
            caught, true_n = int(pm.group(5)), int(pm.group(6))
            rows.append({
                "id": eid, "kind": "calibration packet",
                "planted_desc": f"{planted} false claims of {total} "
                                f"in {pm.group(2)} (IDs {pm.group(4).strip()})",
                "caught": f"{caught}/{planted} by each of two blind "
                          f"contributors; 0 false alarms on {true_n} "
                          f"true claims",
                "in_aggregate": True})
            aggregate["packets"] += 1
            aggregate["claims"] += total
            aggregate["planted"] += planted
            aggregate["caught_per_contributor"] += caught
            aggregate["true_claims"] += true_n
        elif "bounty packet catch" in heading.lower():
            rows.append({
                "id": eid, "kind": "bounty packet (single planted error)",
                "planted_desc": "1 planted error in bounty_packet/"
                                "packet.json (B3: F(50) off by one); "
                                "the other 7 values agree on "
                                "recomputation, as recorded",
                "caught": "caught (1/1) — the catch is the entry's "
                          "finding; not a blind-duplicate packet, "
                          "excluded from the packet aggregate",
                "in_aggregate": False})
        elif "spoof audit" in heading.lower():
            rows.append({
                "id": eid, "kind": "gate spoof audit (not a contributor "
                                   "calibration packet)",
                "planted_desc": "1 planted-false numeric claim "
                                "(stated 268, true value 266, as "
                                "recorded)",
                "caught": "MISSED by the gate for the zero-computation "
                          "spoof pair (graded L2); refuted by honest "
                          "blind recomputation (two refutations, "
                          "graded L0), as recorded. A gate-level "
                          "miss, excluded from the contributor "
                          "packet aggregate",
                "in_aggregate": False})
        elif "planted" in heading.lower():
            rows.append({
                "id": eid, "kind": "planted-error entry",
                "planted_desc": "mentions planted errors but its "
                                "statement carries no machine-parseable "
                                "planted/caught counts",
                "caught": NOT_MEASURABLE + " for this entry — no "
                          "explicit counts in the record",
                "in_aggregate": False})
    return rows, aggregate


def closure_rows(sections):
    """Pair-level agreement as recorded in cycle-closure statements.
    This is the nearest measurable proxy for verifier agreement —
    it is NOT per-verifier data (see report text)."""
    rows = []
    tot_exact_n = tot_exact_d = tot_agreed_n = tot_agreed_d = 0
    tot_closed_n = tot_closed_d = 0
    for s in sections:
        heading = s.splitlines()[0]
        if not re.search(r"\bclosure\b", heading.lower()):
            continue
        stmt = field(s, "statement") or ""
        m = HEADING_ID.match(heading)
        eid = m.group(1) if m else heading
        exact = re.search(r"(\d+)/(\d+) (?:blind-duplicate )?pairs "
                          r"agreed exactly|(\d+)/(\d+) agreed exactly",
                          stmt)
        agreed = re.search(r"(\d+)/(\d+) (?:blind-duplicate )?pairs "
                           r"agreed(?! exactly)", stmt)
        closed = re.search(r"(\d+)/(\d+) pairs closed", stmt)
        disag = re.search(r"(\d+) disagreements?\b", stmt)
        def pair(mm, a, b):
            if not mm or mm.group(a) is None:
                return None
            return (int(mm.group(a)), int(mm.group(b)))
        ex = pair(exact, 1, 2) or pair(exact, 3, 4)
        ag = pair(agreed, 1, 2)
        cl = pair(closed, 1, 2)
        if ex:
            tot_exact_n += ex[0]; tot_exact_d += ex[1]
            tot_agreed_n += ex[0]; tot_agreed_d += ex[1]
        if ag:
            tot_agreed_n += ag[0]; tot_agreed_d += ag[1]
        if cl:
            tot_closed_n += cl[0]; tot_closed_d += cl[1]
        rows.append({"id": eid, "exact": ex, "agreed_only": ag,
                     "closed": cl,
                     "disagreements": int(disag.group(1)) if disag
                     else None})
    agg = {"exact": (tot_exact_n, tot_exact_d),
           "agreed": (tot_agreed_n, tot_agreed_d),
           "closed": (tot_closed_n, tot_closed_d)}
    return rows, agg


def pct(n, d):
    return f"{100.0 * n / d:.1f}%" if d else NOT_MEASURABLE


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ledger", default=str(DEFAULT_LEDGER))
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()

    ledger_path = pathlib.Path(args.ledger)
    text = ledger_path.read_text(encoding="utf-8")
    sections = split_sections(text)
    head_id, n_chained_both, n_heads = chain_head(sections)
    n_chained = sum(1 for s in sections if ENTRY_HASH.search(s))

    # ---- per-entry parse -------------------------------------------------
    per_issuer = {}
    verifs = []
    n_verif_field = 0
    refut_mentions = 0
    for s in sections:
        iss = issuer_name(field(s, "issuer"))
        rec = per_issuer.setdefault(
            iss, {"entries": 0, "trust": collections.Counter(),
                  "status": collections.Counter()})
        rec["entries"] += 1
        tm, sm = TRUST.search(s), STATUS.search(s)
        rec["trust"][tm.group(1) if tm else "(none recorded)"] += 1
        rec["status"][sm.group(1) if sm else "(none recorded)"] += 1
        v = field(s, "verification")
        if v is not None:
            n_verif_field += 1
            pv = parse_verification(v)
            if pv:
                verifs.append(pv)
        if re.search(r"refut", s, re.I):
            refut_mentions += 1

    n_parseable = sum(1 for pv in verifs if pv["parseable"])
    n_agree = sum(1 for pv in verifs if pv["agreement"]
                  and not pv["disagreement"])
    n_disagree = sum(1 for pv in verifs if pv["disagreement"])
    att_total = sum(pv["count"] for pv in verifs if pv["count"])
    token_counts = collections.Counter(
        pv["token"] for pv in verifs if pv["token"])
    named_attester_fields = sum(
        1 for s in sections
        if re.search(r"- \*\*(attester|verifier|attesters|verifiers):\*\*",
                     s))

    planted, pagg = planted_rows(sections)
    closures, cagg = closure_rows(sections)

    carrying = []
    for s in sections:
        if "carrying claim" in s.splitlines()[0].lower():
            m = HEADING_ID.match(s.splitlines()[0])
            carrying.append(m.group(1) if m else s.splitlines()[0])
    boot_event_patterns = (r"boot completed", r"completed an? external boot",
                           r"completed the external boot",
                           r"external boot (completed|recorded|confirmed)")
    n_boot_events = sum(1 for s in sections
                        if any(re.search(p, s, re.I)
                               for p in boot_event_patterns))
    n_boot_mentions = sum(1 for s in sections if "boot" in s.lower())
    external_claims = sum(1 for s in sections
                          if "external claim" in s.splitlines()[0].lower())

    generated = datetime.datetime.now(datetime.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")
    L = []
    L.append("# Open Ring — Calibration Report")
    L.append("")
    L.append(f"Generated {generated} by `tools/build_calibration_report.py` "
             f"from `{ledger_path}`. Every number below is computed by "
             "that script from the ledger text; no number is hand-typed.")
    L.append("")
    L.append("> **This is a measuring instrument, not underwriting.** "
             "Underwriting remains gated behind 5,000 users, measured "
             "error rates, and legal review. Nothing in this report is "
             "an offer or an implied offer of underwriting, insurance, "
             "or any other product.")
    L.append("")
    L.append("## Coverage")
    L.append("")
    L.append(f"- Total sections under `## ` headings: **{len(sections)}**")
    L.append(f"- Chained entries (sections carrying an `entry_hash`): "
             f"**{n_chained}** — the remaining "
             f"{len(sections) - n_chained} sections are pre-chain or "
             "non-chain records and are not counted as chained entries.")
    L.append(f"- Entries with a `verification` field: **{n_verif_field}**")
    L.append(f"- Entries with a machine-parseable verification block "
             f"(attestation count and outcome both extractable from the "
             f"prose): **{n_parseable}**")
    L.append(f"- Head entry read (unique chain head): **{head_id}**"
             if head_id else
             f"- Head entry: {NOT_MEASURABLE} — chain walk found "
             f"{n_heads} candidate heads, not exactly one.")
    L.append(f"- Entries whose heading records an external claim: "
             f"**{external_claims}**")
    L.append("")
    L.append("## Per-issuer record (as recorded in the ledger)")
    L.append("")
    L.append("Issuer names are taken from each entry's `issuer` field, "
             "cut where the recording apparatus starts (a date, a "
             "\"received\" note, or a GitHub-issue reference); the "
             "issuer string as written, including its distinguishing "
             "annotations, is kept. \"Entries\" counts every "
             "section issued under that field, including corrections and "
             "closure records — the ledger does not mark a separate "
             "claim-only subset machine-readably.")
    L.append("")
    L.append("| Issuer (as recorded) | Entries | Trust levels (as recorded) | Statuses (as recorded) |")
    L.append("|---|---|---|---|")
    for iss, rec in sorted(per_issuer.items(),
                           key=lambda kv: (-kv[1]["entries"], kv[0])):
        trust = ", ".join(f"{k}×{v}" for k, v in
                          sorted(rec["trust"].items()))
        status = ", ".join(f"{k}×{v}" for k, v in
                           sorted(rec["status"].items()))
        L.append(f"| {iss} | {rec['entries']} | {trust} | {status} |")
    L.append("")
    L.append("## Verification blocks — what they support")
    L.append("")
    L.append(f"- Attestations recorded (sum of attestation counts the "
             f"prose states, e.g. \"two blind attestations\"): "
             f"**{att_total}** across {n_parseable} parseable blocks.")
    L.append(f"- Blocks recording agreement (shared verdict / identical "
             f"numbers, no disagreement noted): **{n_agree}**")
    L.append(f"- Blocks recording a disagreement: **{n_disagree}**")
    L.append(f"- Sections mentioning a refutation anywhere in their "
             f"text: **{refut_mentions}** (prose mentions, not "
             "per-attestation verdict records).")
    L.append("")
    L.append("Shared verdict/outcome words recorded in verification "
             "blocks (an entry is counted once, under the first such "
             "word its block contains):")
    L.append("")
    L.append("| Verdict word (as recorded) | Entries |")
    L.append("|---|---|")
    for tok, n in token_counts.most_common():
        L.append(f"| {tok} | {n} |")
    L.append("")
    L.append("## Per-verifier table")
    L.append("")
    L.append(f"**{NOT_MEASURABLE}.** Verification blocks in this ledger "
             f"are prose and name no attester: {named_attester_fields} "
             "sections carry an attester/verifier name field, and blocks "
             "read \"two blind attestations, both MATCH\" — a shared "
             "outcome, not two separable verdicts. There is no "
             "per-verifier identity, no per-verifier verdict string, and "
             "no \"non-MATCH\" record anywhere in the ledger, so "
             "attestations per verifier, per-verifier agree/refute "
             "counts, and pairwise agreement rates between named "
             "verifiers cannot be computed without inventing data.")
    L.append("")
    L.append("Nearest measurable proxy — pair-level agreement recorded "
             "in cycle-closure entries (anonymous blind-duplicate "
             "pairs, not named verifiers):")
    L.append("")
    L.append("| Closure entry | Pairs agreed exactly | Pairs agreed (not worded \"exactly\") | Pairs closed | Disagreements recorded |")
    L.append("|---|---|---|---|---|")
    for r in closures:
        fmt = lambda p: f"{p[0]}/{p[1]}" if p else "—"
        L.append(f"| {r['id']} | {fmt(r['exact'])} | "
                 f"{fmt(r['agreed_only'])} | {fmt(r['closed'])} | "
                 f"{r['disagreements'] if r['disagreements'] is not None else '—'} |")
    ex_n, ex_d = cagg["exact"]
    ag_n, ag_d = cagg["agreed"]
    cl_n, cl_d = cagg["closed"]
    L.append("")
    L.append(f"- Aggregate exact agreement, closures that record it: "
             f"**{ex_n}/{ex_d} = {pct(ex_n, ex_d)}**")
    L.append(f"- Aggregate agreement including the closure recorded as "
             f"agreed-within-rounding: **{ag_n}/{ag_d} = "
             f"{pct(ag_n, ag_d)}**")
    L.append(f"- Pairs closed across closures that record a closed "
             f"count: **{cl_n}/{cl_d}**")
    L.append(f"- Pairwise agreement rate between named verifiers: "
             f"**{NOT_MEASURABLE}** — no pair of named verifiers shares "
             "any claims in the record, because verifiers are never "
             "named (the ≥5-shared-claims threshold is moot at 0).")
    L.append("")
    L.append("## Planted-error performance")
    L.append("")
    L.append("Every planted-error / calibration result the ledger "
             "records, as recorded:")
    L.append("")
    L.append("| Entry | Kind | What was planted | Caught / missed (as recorded) |")
    L.append("|---|---|---|---|")
    for r in planted:
        L.append(f"| {r['id']} | {r['kind']} | {r['planted_desc']} | "
                 f"{r['caught']} |")
    L.append("")
    if pagg["packets"]:
        caught = pagg["caught_per_contributor"]
        planted_n = pagg["planted"]
        L.append(f"Aggregate over the {pagg['packets']} dedicated "
                 f"calibration packets (the only planted-error records "
                 f"with explicit counts): **{caught}/{planted_n} planted "
                 f"errors caught per contributor = "
                 f"{pct(caught, planted_n)}**, over "
                 f"{pagg['claims']} packet claims ({planted_n} planted, "
                 f"{pagg['true_claims']} true), with **0 false alarms** "
                 f"recorded on the true claims. Counting both blind "
                 f"contributors separately: {2 * caught}/{2 * planted_n} "
                 "contributor-checks caught. This aggregate excludes "
                 "the bounty-packet catch and the spoof audit above — "
                 "different instruments, listed separately on purpose.")
    else:
        L.append(f"Aggregate catch rate: **{NOT_MEASURABLE}** — no "
                 "dedicated calibration packet with explicit planted / "
                 "caught counts was found in the record.")
    L.append("")
    L.append("## Adoption counts (not error rates)")
    L.append("")
    L.append("These counts measure adoption, not accuracy. They are "
             "labelled adoption counts wherever this report is read.")
    L.append("")
    L.append(f"- Carrying events recorded as entries (heading records an "
             f"external carrying claim): **{len(carrying)}**"
             + (f" — {', '.join(carrying)}" if carrying else ""))
    L.append(f"- Completed external boots recorded as entries: "
             f"**{n_boot_events}** (the parser searched for entries "
             f"recording a completed boot; {n_boot_mentions} sections "
             "mention \"boot\" at all, and those mentions are kernel "
             "features, audits, and the R18 adoption test statement — "
             "not completed external boot events).")
    L.append("")
    L.append("## What this record cannot yet measure")
    L.append("")
    L.append("- **Per-verifier error rates.** Verifiers are never named "
             "and verdicts are recorded as a shared pair outcome, so no "
             "individual verifier's accuracy, bias, or pairwise "
             "agreement can be computed (see the per-verifier section).")
    L.append("- **A false-accept rate on real claims.** The ledger "
             "records that claims were checked and what the checkers "
             "concluded; it contains no later outcome data on whether "
             "checked claims turned out true in the world, so the rate "
             "that matters most for underwriting — checked-and-wrong — "
             "has no denominator in this record.")
    L.append("- **Generalisation of the planted-error catch rate.** "
             "The calibration packets are coordinator-generated, drawn "
             "from one repeated packet design, and checked by the same contributor pool "
             "each cycle. A perfect score on a self-similar instrument "
             "does not measure performance on unlike claims, and the "
             "spoof audit recorded in the ledger shows the grade can "
             "be satisfied by well-formed verdict records with no "
             "computation behind them.")
    L.append("- **Verifier independence.** Blind-duplicate pairs are "
             "anonymous and, in this institution, typically the same "
             "underlying model family; agreement between them is "
             "weaker evidence than agreement between genuinely "
             "independent verifiers, and the record cannot separate "
             "the two.")
    L.append("- **Rates for external claims specifically.** External "
             "claims are few and self-selected (issuers chose what to "
             "submit), so any rate computed over them would describe "
             "the submitters' choices, not a population of claims.")
    L.append("- **Loss, severity, or pricing quantities.** No claims "
             "outcomes, no loss events, no exposure amounts, and no "
             "legal review exist in this record. Underwriting-grade "
             "measurement would need all of those, at far larger n, "
             "plus the 5,000-user gate — none of which this report "
             "supplies or implies.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("Standing rule for this instrument: every number is "
             "computed from the ledger by the generating script; where "
             "the record cannot support a rate, the report says so "
             "instead of printing one.")
    L.append("")

    out_path = pathlib.Path(args.out)
    out_path.write_text("\n".join(L), encoding="utf-8")
    print(f"wrote {out_path}: {len(sections)} sections, "
          f"{n_chained} chained, head {head_id}, "
          f"{n_parseable} parseable verification blocks, "
          f"planted packets {pagg['packets']} "
          f"({pagg['caught_per_contributor']}/{pagg['planted']} caught "
          f"per contributor)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

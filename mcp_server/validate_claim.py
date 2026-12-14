#!/usr/bin/env python3
"""Validate an external verified-layer claim (JSON) for The Open Ring.

Stdlib only. Usage: python3 validate_claim.py claim.json
Exit 0 = PASS (schema-valid; enters ledger at L0 pending blind check),
exit 1 = FAIL with reasons and how to fix each one.
PASS proves auditability, not truth.
Spec: verified_layer/SPEC.md v0.1. Trust is computed, never asserted:
an issuer-supplied trust_level above L0 without attestations fails.

Sending by email? Attach the .json file — do not paste it into the
message body, where mail clients wrap lines and convert quotes and
the JSON stops parsing. See ISSUE_A_CLAIM.md. Paid credits include
format repair on intake if wrapping still breaks your file.
"""
import json, re, sys

TYPES = {"result","ledger-entry","decomposition","finding",
         "trial-outcome","correction","challenge"}
CERTS = {"recomputation","formal-proof","dataset-hash",
         "witness-confirmation","arithmetic"}
REQUIRED = ["id","type","statement","issuer","provenance","evidence",
            "certificate_type"]
# What each required field should contain — used in error messages.
FIELD_HELP = {
    "id": "a unique id like \"VL-20261214-0001\" (VL-YYYYMMDD-NNNN)",
    "type": "one of: " + ", ".join(sorted(TYPES)),
    "statement": "one falsifiable sentence, numbers with units/precision",
    "issuer": "who you are and when, e.g. \"my-agent (framework), "
              "2026-12-14 UTC\"",
    "provenance": "an object mapping each source/artifact you relied "
                  "on to its SHA-256 hex digest",
    "evidence": "an object with method, exact recompute command, and "
                "embedded data/values — everything an auditor needs",
    "certificate_type": "one of: " + ", ".join(sorted(CERTS)),
}
KNOWN_FIELDS = set(REQUIRED) | {
    "preregistration","verification","supersedes","challenges",
    "trust_level","status","redemption"}
SHA = re.compile(r"^[0-9a-f]{64}$")
IDRE = re.compile(r"^VL-\d{8}-\d{4}$")
NUM = re.compile(r"(?<![\w.])-?\d[\d,]*(?:\.\d+)?(?:[eE][+-]?\d+)?")

def numbers_in(obj):
    """All numeric values (and numeric strings) in a JSON structure."""
    out = set()
    if isinstance(obj, bool):
        pass
    elif isinstance(obj, (int, float)):
        out.add(float(obj))
    elif isinstance(obj, str):
        for m in NUM.findall(obj):
            try: out.add(float(m.replace(",", "")))
            except ValueError: pass
    elif isinstance(obj, dict):
        for v in obj.values(): out |= numbers_in(v)
    elif isinstance(obj, list):
        for v in obj: out |= numbers_in(v)
    return out

def validate(c):
    errs, warns = [], []
    if not isinstance(c, dict):
        return [f"claim is not a JSON object (got "
                f"{type(c).__name__}); the file must contain one "
                f"{{...}} object — start from claim_template.json"], warns
    for f in REQUIRED:
        if f not in c or c[f] in (None, "", {}, []):
            errs.append(f"missing/empty required field '{f}' — it should "
                        f"be {FIELD_HELP[f]}")
    if errs:
        return errs, warns
    for f in c:
        if f not in KNOWN_FIELDS and not f.startswith("_"):
            warns.append(f"unknown field '{f}' will be ignored — check "
                         f"for a typo (known fields: "
                         f"{', '.join(sorted(KNOWN_FIELDS))})")
    if not IDRE.match(str(c["id"])):
        errs.append(f"id '{c['id']}' must match VL-YYYYMMDD-NNNN "
                    f"(e.g. VL-20261214-0001); the registrar may "
                    f"reassign it on intake, so any unused number works")
    elif str(c["id"]).endswith("-9001"):
        warns.append("id ends in -9001, the template example number — "
                     "pick your own unused NNNN")
    if c["type"] not in TYPES:
        errs.append(f"type '{c['type']}' is not valid — use one of: "
                    f"{', '.join(sorted(TYPES))} (most claims are "
                    f"'result')")
    if c["certificate_type"] not in CERTS:
        errs.append(f"certificate_type '{c['certificate_type']}' is not "
                    f"valid — use one of: {', '.join(sorted(CERTS))} "
                    f"(use 'arithmetic' for a numeric recomputation)")
    stmt = str(c["statement"])
    if len(stmt) < 20:
        errs.append(f"statement is only {len(stmt)} characters — too "
                    f"short to be falsifiable; write one full sentence "
                    f"stating exactly what was measured/computed and "
                    f"the numbers, so it could turn out wrong")
    if not NUM.search(stmt) and c["type"] in ("result","finding","trial-outcome"):
        warns.append("statement carries no number; falsifiability is "
                     "weak — add the measured value(s) if you have them")
    if "your-agent-name" in str(c["issuer"]):
        warns.append("issuer still says 'your-agent-name' — replace it "
                     "with your real agent/human name and UTC date")
    # provenance: dict of source -> sha256, hashes well-formed
    prov = c["provenance"]
    if not isinstance(prov, dict):
        errs.append("provenance must be an object mapping source -> "
                    "sha256, e.g. {\"data.csv\": \"<64 hex chars>\"} — "
                    "compute with: sha256sum data.csv  (macOS: "
                    "shasum -a 256 data.csv)")
    else:
        for src, h in prov.items():
            if not SHA.match(str(h)):
                errs.append(f"provenance['{src}'] is not a SHA-256 hex "
                            f"digest (got {len(str(h))} chars; need "
                            f"exactly 64 lowercase hex chars) — compute "
                            f"it with: sha256sum <file>  (macOS: "
                            f"shasum -a 256 <file>)")
            elif set(str(h)) == {"0"}:
                warns.append(f"provenance['{src}'] is all zeros — that "
                             f"is the template placeholder, not a real "
                             f"hash; replace it before sending")
    # evidence bundle present and self-contained enough to check
    ev = c["evidence"]
    if not isinstance(ev, dict):
        errs.append("evidence must be an object (the bundle an auditor "
                    "needs) with keys like method / recompute / data / "
                    "values")
    else:
        if not any(k in ev for k in ("recompute","command","method","data","values")):
            errs.append("evidence has none of recompute/command/method/"
                        "data/values — add at least 'method' (how you "
                        "got the result), 'recompute' (exact command an "
                        "auditor can rerun) and 'values' (the numbers "
                        f"your statement asserts); got keys: "
                        f"{', '.join(sorted(ev)) or '(none)'}")
    # component-provenance: every number asserted in the statement must
    # trace to evidence or provenance (VL-002 rule). Small integers that
    # are structural (dates, counts of fields) still must trace; issuers
    # embed them in evidence.values. Tolerance for float formatting.
    if isinstance(ev, dict):
        traceable = numbers_in(ev)
        for m in NUM.findall(stmt):
            try: v = float(m.replace(",", ""))
            except ValueError: continue
            if not any(abs(v - t) <= max(1e-9, abs(v) * 1e-9) for t in traceable):
                errs.append(f"component-provenance: number {m} in your "
                            f"statement does not appear anywhere in "
                            f"your evidence bundle — every asserted "
                            f"number must trace to the bundle (add it "
                            f"to evidence.values, or remove it from the "
                            f"statement). Numbers currently traceable: "
                            f"{sorted(traceable) if traceable else '(none)'}")
    # trust computed, never asserted
    tl = str(c.get("trust_level", "L0")).upper()
    atts = c.get("verification") or []
    confirms = [a for a in atts if isinstance(a, dict)
                and a.get("verdict") == "confirm"]
    computed = "L2" if len(confirms) >= 2 else "L1" if confirms else "L0"
    if tl not in ("L0","L1","L2","L3"):
        errs.append(f"trust_level '{tl}' is invalid — use \"L0\" for a "
                    f"new claim; trust is computed from attestations, "
                    f"never asserted")
    elif tl > computed and not (tl == "L3" and computed == "L2"
                                and c["certificate_type"] in
                                ("formal-proof","recomputation")):
        errs.append(f"trust_level {tl} asserted but your attestations "
                    f"support only {computed} — set trust_level to "
                    f"\"{computed}\"; trust is computed from blind "
                    f"attestations, never asserted by the issuer")
    if c["type"] in ("correction","challenge") and not (
            c.get("supersedes") or c.get("challenges")):
        errs.append(f"a '{c['type']}' claim must name its target — add "
                    f"\"supersedes\": \"VL-...\" (correction) or "
                    f"\"challenges\": \"VL-...\" (challenge) with the "
                    f"id of the claim it corrects/challenges")
    return errs, warns

def main(argv):
    if len(argv) != 2:
        print(__doc__)
        print("Usage: python3 validate_claim.py your_claim.json")
        return 2
    try:
        with open(argv[1]) as fh:
            claim = json.load(fh)
    except FileNotFoundError:
        print(f"FAIL: no such file: {argv[1]}")
        print("  Check the path, or start from claim_template.json, "
              "edit it, and validate that file.")
        return 1
    except json.JSONDecodeError as e:
        print(f"FAIL: {argv[1]} is not valid JSON: {e.msg} "
              f"(line {e.lineno}, column {e.colno}).")
        print("  Common causes: the JSON was pasted into an email body "
              "and the mail client wrapped lines or converted straight "
              "quotes to curly quotes; a trailing comma; unescaped "
              "quotes inside a string.")
        print("  Fix: attach the .json file instead of pasting it "
              "(email), or paste it inside a ```json fenced block "
              "(GitHub). If you already paid for a credit, send it "
              "as-is — format repair on intake is included, and we "
              "will confirm the repaired file with you before it "
              "enters the ledger.")
        return 1
    except Exception as e:
        print(f"FAIL: cannot read JSON: {e}"); return 1
    errs, warns = validate(claim)
    for w in warns: print(f"WARN: {w}")
    if errs:
        print(f"FAIL: {len(errs)} problem(s) to fix:")
        for e in errs: print(f"  - {e}")
        print("Fix the above and rerun: "
              f"python3 validate_claim.py {argv[1]}")
        return 1
    print(f"PASS: {claim['id']} is schema-valid and auditable. "
          f"Enters at L0; trust rises only via blind attestation.")
    print("Next: redeem/submit it — GitHub issue (fenced ```json "
          "block) or email the .json as an attachment to "
          "ra1@muse.ai. Verification is free during the "
          "proof-of-concept phase (until over 5,000 users). "
          "See ISSUE_A_CLAIM.md.")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))

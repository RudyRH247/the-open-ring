#!/usr/bin/env python3
"""Append-only claim ledger for The Open Ring. See LEDGER-FORMAT.md.
Commands: add <json> | verify | heads | count
Refuses to append if any existing line was changed (hash chain), and refuses malformed records."""
import sys, os, json, hashlib, datetime

PATH = os.environ.get("LEDGER", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ledger.jsonl"))
GENESIS = "0" * 64
LABELS = {"verified", "lead", "speculation"}
WRITABLE_STATUS = {"active", "revoked"}   # "superseded" is derived, never written
VERDICTS = {"confirm", "refute", "blocked"}


def h(line):
    return hashlib.sha256(line.encode("utf8")).hexdigest()


def die(msg):
    sys.exit("REFUSED: " + msg)


def read_all():
    recs, prev = [], GENESIS
    if not os.path.exists(PATH):
        return recs, prev
    with open(PATH, encoding="utf8") as f:
        text = f.read()
    if text and not text.endswith("\n"):
        die("ledger does not end with a newline (a line was truncated or edited)")
    lines = text.split("\n")[:-1] if text else []
    for n, line in enumerate(lines, 1):
        try:
            r = json.loads(line)
        except ValueError:
            die("line %d is not valid JSON" % n)
        if r.get("prev") != prev:
            die("line %d breaks the hash chain: an earlier line was edited, removed or reordered" % n)
        recs.append(r)
        prev = h(line)
    return recs, prev


def computed_trust(atts):
    ok = {a["verifier"] for a in atts if a.get("verdict") == "confirm" and a.get("blind") is True}
    anyconf = {a["verifier"] for a in atts if a.get("verdict") == "confirm"}
    if len(ok) >= 2:
        return "L2"
    return "L1" if len(anyconf) >= 1 else "L0"


def validate(r, ids):
    for k in ("statement", "label", "evidence", "attestations", "supersedes"):
        if k not in r:
            die("missing field: " + k)
    if not isinstance(r["statement"], str) or not r["statement"].strip():
        die("statement must be a non-empty string")
    if r["label"] not in LABELS:
        die("label must be one of %s" % sorted(LABELS))
    if r.get("status", "active") not in WRITABLE_STATUS:
        die("status must be active or revoked when written (superseded is derived)")
    if not isinstance(r["attestations"], list) or not isinstance(r["supersedes"], list):
        die("attestations and supersedes must be lists")
    for a in r["attestations"]:
        for k in ("verifier", "date", "method", "verdict", "blind"):
            if k not in a:
                die("attestation missing field: " + k)
        if a["verdict"] not in VERDICTS:
            die("attestation verdict must be one of %s" % sorted(VERDICTS))
    for s in r["supersedes"]:
        if s not in ids:
            die("supersedes unknown id: " + s)
    if r.get("status") == "revoked" and not r["supersedes"]:
        die("a revoked record must supersede the claim it revokes")
    t = computed_trust(r["attestations"])
    if r.get("trust", t) != t:
        die("trust %s does not match attestations (computed %s); trust is never asserted" % (r["trust"], t))
    r["trust"] = t
    if r["label"] == "verified" and (t == "L0" or any(a["verdict"] == "refute" for a in r["attestations"])):
        die("label 'verified' needs trust >= L1 and no refuting attestation")


def cmd_add(raw):
    recs, prev = read_all()          # refuses here if any old line was touched
    ids = {r["id"] for r in recs}
    r = json.loads(raw)
    now = datetime.datetime.now().astimezone()
    r.setdefault("date", now.isoformat(timespec="seconds"))
    r.setdefault("status", "active")
    if "id" not in r:
        stamp = now.strftime("%Y%m%d")
        n = 1 + sum(1 for x in recs if x["id"].startswith("L-" + stamp))
        r["id"] = "L-%s-%04d" % (stamp, n)
    if r["id"] in ids:
        die("id already exists (ids are never reused, lines are never edited): " + r["id"])
    validate(r, ids)
    r["prev"] = prev
    line = json.dumps(r, ensure_ascii=False, sort_keys=True)
    with open(PATH, "a", encoding="utf8") as f:
        f.write(line + "\n")
    print("appended", r["id"], "trust", r["trust"], "head", h(line))


def derive(recs):
    sup = {}
    for r in recs:
        for s in r["supersedes"]:
            sup[s] = r
    out = []
    for r in recs:
        if r["id"] in sup:
            state = "revoked" if sup[r["id"]]["status"] == "revoked" else "superseded"
        else:
            state = r["status"]
        out.append((r, state))
    return out


def cmd_verify():
    recs, prev = read_all()
    ids = set()
    for r in recs:
        validate(dict(r), ids | {r["id"]} | set(r["supersedes"]))
        ids.add(r["id"])
    print("OK: %d lines, chain intact, head %s" % (len(recs), prev))


def cmd_heads():
    recs, _ = read_all()
    for r, state in derive(recs):
        print(r["id"], state, r["label"], r["trust"], "|", r["statement"][:90])


def cmd_count():
    recs, _ = read_all()
    d = derive(recs)
    live = [r for r, s in d if s == "active"]
    l2 = [r for r in live if r["trust"] == "L2"]
    print("lines:", len(recs))
    print("live claims:", len(live), "| confirmed blind-duplicated (L2, live):", len(l2))
    print("at L0:", sum(r["trust"] == "L0" for r in live), "| at L1:", sum(r["trust"] == "L1" for r in live))
    print("superseded:", sum(s == "superseded" for _, s in d), "| revoked:", sum(s == "revoked" for _, s in d))
    print("(error and catch rate come from calibration-batch claims; report them next to this count)")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "add" and len(a) == 2:
        cmd_add(a[1])
    elif a[0] == "verify":
        cmd_verify()
    elif a[0] == "heads":
        cmd_heads()
    elif a[0] == "count":
        cmd_count()
    else:
        sys.exit(__doc__)

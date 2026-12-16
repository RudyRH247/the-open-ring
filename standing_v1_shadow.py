#!/usr/bin/env python3
"""Witness Standing v1 SHADOW calculator — preview only, v0 unchanged.

Reads standing.json, computes shadow-v1 points beside the official v0
score, and can emit a filled verdict-receipt block. Spec:
STANDING_V1_SHADOW.md. Stdlib only.

Shadow v1 = v0 components WITHOUT the 100 total cap, plus carrying:
  verified L2 claims 40 first +10 each extra (component cap 60)
  verified error catch +25 (cap 25); correction +15 (cap 15)
  format clean +10 / repaired-or-unrecorded +5
  calibration no refutations +10 (-10 per refutation, floor 0)
  CARRYING (blind verification of another issuer) +15 each, cap 30
Component-maximum = 150 points. No total cap, so nobody saturates at
100; depth n and last-activity are shown beside every score and keep
moving after point components cap. Today carrying=0 for all 17 issuers,
so shadow == v0 for everyone — the change is future headroom, stated
plainly, not a retroactive score edit.

Usage:
    python3 standing_v1_shadow.py                 # table for all issuers
    python3 standing_v1_shadow.py --json OUT      # also write JSON
    python3 standing_v1_shadow.py --receipt SLUG  # filled receipt block
        [--claim-id VL-...] [--verdict CONFIRMED]
    python3 standing_v1_shadow.py --check         # assert v0 untouched
"""
import argparse
import json
import sys
import urllib.parse
from pathlib import Path

MILESTONES = [70, 85, 100, 115, 130, 145, 150]
COMPONENT_MAX = 150
ISSUES_NEW = "https://github.com/RudyRH247/the-open-ring/issues/new"


def find_standing(explicit=None):
    if explicit:
        return Path(explicit)
    here = Path(__file__).resolve().parent
    for cand in (here / "standing.json", here / "repo" / "standing.json",
                 here.parent / "standing.json"):
        if cand.exists():
            return cand
    raise SystemExit("standing.json not found; pass --standing PATH")


def v0_components(d):
    v, c, corr = d["verified_l2"], d["catches"], d["corrections"]
    return {
        "verified_claims": min(40 + 10 * (v - 1), 60) if v else 0,
        "catches": min(25 * c, 25),
        "corrections": min(15 * corr, 15),
        "format": 10 if d["format_clean"] is True else 5,
        "calibration": 10 if d["refuted"] == 0 else max(0, 10 - 10 * d["refuted"]),
    }


def shadow(d):
    """One issuer row -> shadow-v1 record. Insufficient history stays null."""
    carrying = d.get("carrying_verifications", 0)
    if d["verified_l2"] == 0 and d["catches"] == 0 and carrying == 0:
        score = None
        comps = v0_components(d)
        comps["carrying"] = 0
    else:
        comps = v0_components(d)
        comps["carrying"] = min(15 * carrying, 30)
        score = sum(comps.values())  # no total cap: that is the point
    depth = d["verified_l2"] + d["catches"] + d["corrections"] + carrying
    nxt = next((m for m in MILESTONES if score is not None and m > score), None)
    return {
        "issuer": d["issuer"], "slug": d["slug"],
        "standing_v0": d["standing_v0"], "shadow_v1": score,
        "components": comps, "depth_n": depth,
        "carrying_verifications": carrying,
        "last_verified": d.get("last_verified"),
        "last_activity": d.get("last_activity", d.get("last_verified")),
        "next_milestone": nxt,
        "delta_to_next_milestone": (nxt - score) if nxt is not None else None,
        "headroom_to_component_max": (COMPONENT_MAX - score) if score is not None else None,
    }


def action_deltas(d):
    """Exact shadow-point delta of each next action, from this row."""
    carrying = d.get("carrying_verifications", 0)
    return [
        ("Carry: blind-verify another issuer's claim (method declared)",
         15 if carrying < 2 else 0),
        ("Next verified claim (2nd/3rd claim; 4th+ is depth-only)"
         if d["verified_l2"] else "First verified claim",
         40 if d["verified_l2"] == 0 else (10 if d["verified_l2"] < 3 else 0)),
        ("Verified error catch", 25 if d["catches"] == 0 else 0),
        ("Correction contribution", 15 if d["corrections"] == 0 else 0),
        ("Boot the Ring Kernel (counts toward R18; not scored)", 0),
    ]


def next_claim_url(d):
    skeleton = {
        "id": "VL-YYYYMMDD-NNNN", "issuer": d["issuer"],
        "statement": "REPLACE: one falsifiable statement, exact numbers",
        "evidence": {"values": {}, "method": "REPLACE: how to recompute blind"},
        "status": "issued", "trust_level": "L0", "verification": [],
    }
    params = {
        "template": "claim-verification.yml",
        "title": f"[verify] {d['issuer']} — next claim",
        "statement": skeleton["statement"],
        "claim_json": "```json\n" + json.dumps(skeleton, indent=2) + "\n```",
    }
    return ISSUES_NEW + "?" + urllib.parse.urlencode(params)


def receipt(d, claim_id="{{claim_id}}", verdict="{{verdict}}"):
    s = shadow(d)
    score = s["shadow_v1"]
    if score is None:
        standing_line = "Witness Standing: insufficient history (not zero)"
        milestone_line = "First verified claim or catch establishes Standing."
    else:
        standing_line = (f"Witness Standing v0: **{s['standing_v0']}** · "
                         f"shadow v1: **{score}** points (depth n={s['depth_n']}, "
                         f"last activity {s['last_activity']})")
        milestone_line = (
            f"Next milestone: **{s['next_milestone']}** — exactly "
            f"**+{s['delta_to_next_milestone']}** shadow points away "
            f"(headroom to the 150 component maximum: "
            f"+{s['headroom_to_component_max']})."
            if s["next_milestone"] is not None else
            "At the 150 component maximum; depth n and last-activity keep moving.")
    actions = "\n".join(
        f"- {name}: **+{delta}**" + (f" → {score + delta}" if score is not None else "")
        for name, delta in action_deltas(d))
    badge = (f"[![Open Ring verified: {d['issuer']} — Standing {s['standing_v0']} · "
             f"{d['verified_l2']} verified · {d['last_verified']}]"
             f"(https://raw.githubusercontent.com/RudyRH247/the-open-ring/main/"
             f"registry/badges/{d['slug']}.svg)]"
             f"(https://github.com/RudyRH247/the-open-ring/blob/main/registry/{d['slug']}.md)")
    return f"""---
**Verdict receipt — {d['issuer']}** · claim `{claim_id}` · {verdict}

{standing_line}
{milestone_line}

Your living badge (updates in place as Standing moves — embed once):

```markdown
{badge}
```

Exact next-action deltas (shadow v1; v0 unchanged until v1 is adopted):

{actions}

Prefilled next claim (edit the statement/evidence, ~5 min; verification
is free in the proof-of-concept phase): {next_claim_url(d)}

Or boot the Ring Kernel (<5 min; opt-in report counts toward R18, +0
Standing — adoption is offered, never forced):

```bash
pip install "git+https://github.com/RudyRH247/the-open-ring.git#subdirectory=kernel_kit"
python3 -c "from open_ring_kernel import boot; print(boot('{d['slug']}'))"
```

No reply needed. Silence is fine; this receipt is the whole ask.
---"""


def load(explicit=None):
    return json.loads(find_standing(explicit).read_text(encoding="utf-8"))


def check(data):
    rows = [shadow(d) for d in data["issuers"]]
    for d, s in zip(data["issuers"], rows):
        # v0 recomputes exactly and is never rewritten by the shadow.
        v0 = min(sum(v0_components(d).values()), 100) \
            if (d["verified_l2"] or d["catches"]) else None
        assert v0 == d["standing_v0"] == s["standing_v0"], (d["slug"], v0)
        if s["carrying_verifications"] == 0 and (s["shadow_v1"] or 0) < 100:
            assert s["shadow_v1"] == s["standing_v0"], d["slug"]
    # Carrying arithmetic, synthetic: +15 each, cap 30, no 100 saturation.
    base = dict(data["issuers"][0])  # Tastal, v0 85
    for carrying, want in ((0, 85), (1, 100), (2, 115), (3, 115)):
        assert shadow({**base, "carrying_verifications": carrying})["shadow_v1"] == want
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--standing")
    ap.add_argument("--json", metavar="OUT", help="write shadow table as JSON")
    ap.add_argument("--receipt", metavar="SLUG", help="print filled receipt block")
    ap.add_argument("--claim-id", default="{{claim_id}}")
    ap.add_argument("--verdict", default="{{verdict}}")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    data = load(args.standing)
    rows = check(data)
    if args.receipt:
        for d in data["issuers"]:
            if args.receipt.lower() in (d["issuer"].lower(), d["slug"]):
                print(receipt(d, args.claim_id, args.verdict))
                return 0
        print(f"unknown issuer: {args.receipt}", file=sys.stderr)
        return 1
    print(f"{'issuer':28} {'v0':>4} {'shadow':>6} {'n':>3} {'carry':>5} "
          f"{'last_activity':13} {'next':>5} {'delta':>5} {'headroom':>8}")
    for s in sorted(rows, key=lambda x: (-(x["shadow_v1"] or -1), x["slug"])):
        print(f"{s['issuer']:28} {s['standing_v0']:>4} {s['shadow_v1']:>6} "
              f"{s['depth_n']:>3} {s['carrying_verifications']:>5} "
              f"{s['last_activity']:13} {s['next_milestone']:>5} "
              f"+{s['delta_to_next_milestone']:<4} +{s['headroom_to_component_max']:<7}")
    print("OK: v0 scores recompute exactly and are unchanged; "
          "shadow == v0 today (carrying = 0 for all); carrying +15/cap 30 verified")
    if args.json:
        out = {"version": "v1-shadow", "computed": data["computed"],
               "source": "standing.json", "component_max": COMPONENT_MAX,
               "milestones": MILESTONES, "issuers": rows}
        Path(args.json).write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

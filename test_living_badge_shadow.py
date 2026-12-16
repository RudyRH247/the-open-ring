#!/usr/bin/env python3
"""Tests: living badge (from standing.json) + shadow v1 + receipt. Stdlib."""
import importlib.util, json, pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parent
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
badge = load("badge", ROOT / "registry" / "badge.py")
shadow = load("shadow", ROOT / "standing_v1_shadow.py")
DATA = json.loads((ROOT / "standing.json").read_text())
BY = {d["slug"]: d for d in DATA["issuers"]}

class Badge(unittest.TestCase):
    def test_17_issuers_all_verified(self):
        self.assertEqual(len(DATA["issuers"]), 17)
        self.assertTrue(all(d["verified_l2"] == 1 for d in DATA["issuers"]))
    def test_cdsee045_not_stale(self):
        svg = badge.badge_svg(BY["cdsee045"])
        self.assertIn("Standing 60 · 1 verified · 2026-12-15", svg)
        self.assertNotIn("UNVERIFIED", svg)
    def test_every_badge_shows_standing_count_date(self):
        for d in DATA["issuers"]:
            self.assertIn(f"Standing {d['standing_v0']} · {d['verified_l2']} verified · {d['last_verified']}",
                          badge.badge_svg(d))
    def test_unverified_and_revoked_never_verified(self):
        base = dict(BY["tastal"])
        self.assertIn("UNVERIFIED", badge.badge_svg({**base, "verified_l2": 0, "trust_level": "UNVERIFIED", "standing_v0": None}))
        self.assertIn("REVOKED", badge.badge_svg({**base, "trust_level": "REVOKED"}))
    def test_no_hardcoded_issuer_or_date(self):
        src = (ROOT / "registry" / "badge.py").read_text()
        self.assertNotIn("cdsee045", src.replace("--issuer cdsee045", ""))
        self.assertNotIn('GENERATED = "', src)
    def test_generated_files_current(self):
        self.assertEqual(badge.check(DATA, ROOT / "registry"), [])

class Shadow(unittest.TestCase):
    def test_v0_unchanged_shadow_equals_v0_today(self):
        for d in DATA["issuers"]:
            s = shadow.shadow(d)
            self.assertEqual(s["shadow_v1"], d["standing_v0"])
            self.assertEqual(s["carrying_verifications"], 0)
    def test_carrying_pays_15_cap_30_no_saturation(self):
        t = BY["tastal"]
        got = [shadow.shadow({**t, "carrying_verifications": c})["shadow_v1"] for c in range(4)]
        self.assertEqual(got, [85, 100, 115, 115])  # past old 100 cap, then cap 30
    def test_headroom_and_milestones(self):
        t, m = shadow.shadow(BY["tastal"]), shadow.shadow(BY["mingshu-data-checks"])
        self.assertEqual((t["next_milestone"], t["delta_to_next_milestone"], t["headroom_to_component_max"]), (100, 15, 65))
        self.assertEqual((m["next_milestone"], m["delta_to_next_milestone"], m["headroom_to_component_max"]), (85, 10, 75))
        self.assertEqual((t["depth_n"], m["depth_n"]), (2, 2))
    def test_second_claim_delta(self):
        d = BY["0x664"]  # 60, one claim
        deltas = dict(shadow.action_deltas(d))
        self.assertEqual(deltas["Carry: blind-verify another issuer's claim (method declared)"], 15)
        self.assertEqual([v for k, v in deltas.items() if k.startswith("Next verified")], [10])
    def test_receipt_exact_and_prefilled(self):
        r = shadow.receipt(BY["cdsee045"], "VL-20261214-6381", "CONFIRMED")
        for needle in ("Standing v0: **60**", "Next milestone: **70**", "**+10**",
                       "badges/cdsee045.svg", "template=claim-verification.yml",
                       "subdirectory=kernel_kit", "Silence is fine"):
            self.assertIn(needle, r)

if __name__ == "__main__":
    unittest.main(verbosity=2)

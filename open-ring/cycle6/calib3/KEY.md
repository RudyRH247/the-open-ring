# Calibration batch 3 (derived claims) key, written after both blind checkers finished (2026-12-13 22:24 CT)
Packet: cycle6/calib3/packet.json sha256 2ea7cfc0a437fbae782e8bc08c44c2281b120a172fcaa95da1bf5d295e31f872
20 derived claims (values not literally present in the bundle; must be recomputed). Built by a separate builder, each value computed two ways.
Planted (2 of 20), no other claim touches either quantity:
- D06 BSD sum of sha_lmfdb: planted 7,474, true 7,466.
- D13 exp2b_raw.json sum stats.revisions (revision_minority): planted 17,960, true 17,906.
Score: A 2/2, B 2/2 (4/4); false alarms 0 and 0 on 18 unaltered claims; A, B and builder agree on all 18 unaltered values (3 independent computations).
Limit: plants were single-number changes to counts/sums; checkers recomputed every claim, so any wrong value would surface. Does not test interpretive or judgment claims.

# Blind checker B — calib3 report

Packet sha256: 2ea7cfc0a437fbae782e8bc08c44c2281b120a172fcaa95da1bf5d295e31f872 (expected 2ea7cfc0a437fbae782e8bc08c44c2281b120a172fcaa95da1bf5d295e31f872; match=true)
bundle ring.py sha256 = /workspace/open-ring/ring.py sha256 (bc76c6b2...).

Result: 18 VERIFIED, 2 FLAG-FALSE (D06, D13), 0 AMBIGUOUS, 0 UNCHECKABLE.

| id | verdict | claimed | computed |
|---|---|---|---|
| D01 | VERIFIED | 9 | 9 |
| D02 | VERIFIED | 0.1745 | 0.17450642 |
| D03 | VERIFIED | 50302152 | 50302152 |
| D04 | VERIFIED | b569b00774cde6e9b4d6994d9a2847c927d4e466f8036101b81c40875b1f5a41 | b569b00774cde6e9b4d6994d9a2847c927d4e466f8036101b81c40875b1f5a41 |
| D05 | VERIFIED | 12 | 12 |
| D06 | FLAG-FALSE | 7474 | 7466 |
| D07 | VERIFIED | 1019.a1, 4.899469 | 1019.a1, 4.899468640461537 → 4.899469 |
| D08 | VERIFIED | 3186 | 3186 |
| D09 | VERIFIED | 2471 | 2471 |
| D10 | VERIFIED | 1348c44c8292641b90cf047c7114042e7ca01854d851073a4b247156e44a580f | 1348c44c8292641b90cf047c7114042e7ca01854d851073a4b247156e44a580f |
| D11 | VERIFIED | score 90.72, baseline 75.38, beats True, mae 184.7815 | score 90.72, dumb_baseline 75.38, beats_baseline True, mae 184.78153846 → 184.7815 |
| D12 | VERIFIED | 1180 | 1180 |
| D13 | FLAG-FALSE | 17960 | 17906 |
| D14 | VERIFIED | 11 | 11 |
| D15 | VERIFIED | 92 | 92 |
| D16 | VERIFIED | 21 | 21 |
| D17 | VERIFIED | 846 | 846 |
| D18 | VERIFIED | 101402 | 101402 |
| D19 | VERIFIED | 17 | 17 |
| D20 | VERIFIED | 8.0714 | m1=113, m2=14 → 8.071428571 → 8.0714 |

## Flags
- D06: claimed 7,474, computed 7,466 (python and jq agree; all 6195 values int).
- D13: claimed 17,960, computed 17,906 (python and jq agree; 24 runs).

## Uncertainty
Low for the flags (two independent methods; no ambiguous reading reproduces the claimed values). D11 had only one method. D04 relies on ring.sha256_of semantics via the bundle's ring.py. Did not read A/, other cycles, ledger, or notes. Script: compute_py.py in this folder.

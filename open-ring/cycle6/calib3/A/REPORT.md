# Blind checker A — calib3 report
Packet sha256: 2ea7cfc0a437fbae782e8bc08c44c2281b120a172fcaa95da1bf5d295e31f872 (verified match to expected)
Inputs used: evidence bundle + ring.py only (bundle ring.py is byte-identical to /workspace/open-ring/ring.py, checked with cmp). Every claim computed in python and a second way (jq/awk/grep/sha256sum/unzip/wc). Script: compute_py.py.

## Summary: 18 VERIFIED, 2 FLAG-FALSE (D06, D13), 0 AMBIGUOUS, 0 UNCHECKABLE

| id | verdict | claimed | computed |
|---|---|---|---|
| D01 | VERIFIED | 9 | 9 |
| D02 | VERIFIED | 0.1745 | 0.17450642302213992 -> 0.1745 |
| D03 | VERIFIED | 50302152 | 50302152 |
| D04 | VERIFIED | b569b00774cde6e9b4d6994d9a2847c927d4e466f8036101b81c40875b1f5a41 | b569b00774cde6e9b4d6994d9a2847c927d4e466f8036101b81c40875b1f5a41 |
| D05 | VERIFIED | 12 | 12 |
| D06 | FLAG-FALSE | 7474 | 7466 |
| D07 | VERIFIED | 1019.a1, 4.899469 | 1019.a1, 4.899468640461537 -> 4.899469 |
| D08 | VERIFIED | 3186 | 3186 |
| D09 | VERIFIED | 2471 | 2471 |
| D10 | VERIFIED | 1348c44c8292641b90cf047c7114042e7ca01854d851073a4b247156e44a580f | 1348c44c8292641b90cf047c7114042e7ca01854d851073a4b247156e44a580f |
| D11 | VERIFIED | score 90.72, baseline 75.38, beats True, mae 184.7815 | score 90.72, dumb_baseline 75.38, beats_baseline True, mae 184.78153846153845 -> 184.7815 |
| D12 | VERIFIED | 1180 | 1180 |
| D13 | FLAG-FALSE | 17960 | 17906 |
| D14 | VERIFIED | 11 | 11 |
| D15 | VERIFIED | 92 | 92 |
| D16 | VERIFIED | 21 | 21 |
| D17 | VERIFIED | 846 | 846 |
| D18 | VERIFIED | 101402 | 101402 |
| D19 | VERIFIED | 17 | 17 |
| D20 | VERIFIED | 8.0714 | 113/14 = 8.071428... -> 8.0714 |

## Flags
- **D06**: claimed 7,474; computed 7,466 (diff 8). Both methods (python, jq, grep+awk) agree. All 6195 sha_lmfdb values are numeric; no reading gives 7474.
- **D13**: claimed 17,960; computed 17,906 (diff 54) over 24 revision_minority runs. Python and jq agree. No other condition's total equals 17,960.

## Uncertainty
Low. Both flags reproduced by independent tooling on unambiguous wording. D11's score/baseline come from calling ring.py (rounding logic not independently re-derived; MAE was). D15 depends on trailing-whitespace stripping and \n split; two implementations agree and no CR in files. Notes per claim in results.json.

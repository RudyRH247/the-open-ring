# Checker A report

packet.json sha256 checked: 9417cc73c5bd416e8a12041976697a3e5ba0a6bf7a989f8c0b345219b5214c9a (matches expected)
ring.py sha256 bc76c6b2a853405d10be72fe3176163843b0e6653484a1e88241f0482ce8d386 (bundle copy identical)

| id | verdict | claimed | checked |
|---|---|---|---|
| C01 | VERIFIED | 84.93 / 57.25 | 84.93 / 57.25 (mae 0.8667); 84.93>=50 survives |
| C02 | VERIFIED | c36ea933…85dc | c36ea9337ade38210780b71a7d44b9ebcc9939bd0a5be227a7915a118c4c85dc |
| C03 | VERIFIED | d30f923e…9fdb | d30f923e8ae2ab08aba2703a6f4d9bbe509628353380adca4bfb0d6b8bf89fdb |
| C04 | VERIFIED | mean 0.0638, Delta 0.064 | 0.0638, 0.064 |
| C05 | VERIFIED | mean 0.0972, Delta 0.097 | 0.0972, 0.097 |
| C06 | VERIFIED | 484 = 22^2 | 484 |
| C07 | VERIFIED | 260 bins | 260.0 |
| C08 | VERIFIED | 256,000 moves | 256,000 (assuming one proposal per edge per sweep) |
| C09 | FLAG-MISMATCH | 1.0833 (= 13/12) | 1.0909 (= 12/11) |
| C10 | VERIFIED | every 250 sweeps, resumes from .npz | CHUNK=250, npz checkpoint |
| C11 | VERIFIED | ~60M | 61.44M |
| C12 | FLAG-MISMATCH | 0.21 s/sweep ~= 116 min | 0.17 s/sweep ~= 95 min |
| C13 | VERIFIED | 41 swaps (-48) | 41 rows differ, -48 |
| C14 | VERIFIED | 3.80x (1.85x) | 3.797 -> 3.80x; 1.850 -> 1.85x |
| C15 | VERIFIED | 1320.n2 = 4 (Sha) | 4 |
| C16 | VERIFIED | 47,975,628,800 = 100 x 479,756,288 | 47,975,628,800 |
| C17 | VERIFIED | increment +28.58273986784159 from E=18.619976440123573 | sum 47.20271630796516 = stated E at t=30.1 |
| C18 | VERIFIED | 97,200,000 | 97,200,000 |
| C19 | VERIFIED | 5,577.8/22,311.2; 924.8/3,699.2; 80.0/320.0 | 5577.8/22311.2; 924.8/3699.2; 80.0/320.0 |
| C20 | VERIFIED | 98.21 | 98.21 (baseline 75.0) |

## Flags
- C09 FLAG-MISMATCH: claimed 1.0833 (=13/12); source line 68 says 1.0909 (=12/11).
- C12 FLAG-MISMATCH: claimed 0.21 s/sweep ~= 116 min; source line 45 says 0.17 s/sweep ~= 95 min.

## Method notes / uncertainty
All 20 source lines were string-matched programmatically (contiguous). Truth recomputed via sha256sum, ring.score_prediction, python arithmetic, CSV diff, JSONL lookup. Not recomputable from bundle: raw chain runs (C04/C05 Rhat/drift), phase10 subset actuals (C14), NS/YM raw data (C16/C17 underlying), file sizes. C08/C11 assume one proposal per edge per sweep (inferred). C18 checks only the product.

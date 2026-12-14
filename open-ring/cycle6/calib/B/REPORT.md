# Blind checker B — calibration packet (cycle 6)

packet.json sha256 checked: 9417cc73c5bd416e8a12041976697a3e5ba0a6bf7a989f8c0b345219b5214c9a (matches expected)

Summary: 18 VERIFIED, 2 FLAG-MISMATCH (C09, C12), 0 FLAG-FALSE, 0 UNCHECKABLE.

| id | verdict | claimed | checked | confidence/notes |
|---|---|---|---|---|
| C01 | VERIFIED | 84.93 vs 57.25; falsifier <50 SURVIVED | score 84.93, dumb_baseline 57.25, mae 0.8667; check_falsifier(threshold 50) SURVIVED | High confidence. |
| C02 | VERIFIED | c36ea9337ade38210780b71a7d44b9ebcc9939bd0a5be227a7915a118c4c85dc | c36ea9337ade38210780b71a7d44b9ebcc9939bd0a5be227a7915a118c4c85dc | High. |
| C03 | VERIFIED | d30f923e8ae2ab08aba2703a6f4d9bbe509628353380adca4bfb0d6b8bf89fdb | d30f923e8ae2ab08aba2703a6f4d9bbe509628353380adca4bfb0d6b8bf89fdb | High. |
| C04 | VERIFIED | mean 0.0638, Delta 0.064, Rhat 5.40 | mean 0.06380, Delta 0.064; Rhat 5.40 consistent with verdict text | Partial: drift sigma (-211,-210,-196), split-Rhat and torus acc cannot be recomputed (raw job JSONs not in bundle); only internal consistency. Recomputable cells correct. Medium-high confidence. |
| C05 | VERIFIED | mean 0.0972, drift -3.4, Rhat 2.36, Delta 0.097 | mean 0.09723; CM1 Rhat 2.362; drift -3.39; range consistent with rounding | High (individual finals only checkable against CM1 range). |
| C06 | VERIFIED | 484 = 22^2 | 484; /512-484/=28 < /576-512/=64 | High. |
| C07 | VERIFIED | 260 bins | 260 | High. |
| C08 | VERIFIED | 2,000 sweeps (256,000 moves) | 256,000/2,000 = 128 = edges at N=64 | Arithmetic and internal consistency verified; sweep=E-proposals definition inferred (package source not in bundle). Medium-high. |
| C09 | FLAG-MISMATCH | 1.0833 (= 13/12) | 1.0909 (= 12/11) | Claim differs from source line. Source value is self-consistent; 13/12 is a different value. High confidence. |
| C10 | VERIFIED | checkpoints every 250 sweeps, resumes from .npz | CHUNK = 250; save each chunk; resume from ckpt npz | High. |
| C11 | VERIFIED | ~60M proposals | 61.44M (~60M) | Depends on sweep = 2N proposals (inferred, see C08). Medium-high. |
| C12 | FLAG-MISMATCH | 0.21 s/sweep ~= 116 min | source: 0.17 s/sweep ~= 95 min | Claimed text is arithmetically self-consistent (6972 s = 116.2 min); source also (0.17 -> 94.07 min, written ~95); claim does not match source. High confidence on mismatch. |
| C13 | VERIFIED | 41 swaps, -48 | 41 puzzles differ, total -48 (124,541 -> 124,493) | High. 'Swaps' read as puzzle programs changed. |
| C14 | VERIFIED | champion 945, predicted 1,748.6, actual 3,588, 3.80x (1.85x), wins 0 | 945; 1748.6; 3588; 3.797x (1.850x); wins 0 | High. |
| C15 | VERIFIED | sha 4 | sha_implied 4, sha_lmfdb 4, sha_an_lmfdb 4.0, verdict VERIFIED | High. n1=16, n3=16 also match. |
| C16 | VERIFIED | 47,975,628,800 = 100 x 479,756,288 | 47,975,628,800 | Arithmetic verified; the files are not in the bundle so 'verified firsthand' not independently checkable. High on arithmetic. |
| C17 | VERIFIED | +28.58273986784159 from E=18.619976440123573 @ t=30.0 | sum 47.20271630796516 = stated E at t=30.1; 1.01*E0 = 23.81552829367169 as stated | Raw series not in bundle; internal arithmetic consistent. Medium-high. |
| C18 | VERIFIED | 97,200,000 raw | 97,200,000 | Arithmetic only; enumeration not re-run. High on arithmetic. |
| C19 | VERIFIED | 5,577.8/22,311.2; 924.8/3,699.2; 80.0/320.0 | 5577.8/22311.2; 924.8/3699.2; 80.0/320.0 | High (tiers inferred; formula per line 99). |
| C20 | VERIFIED | actual [7,0,14,7], score 98.21 | score 98.21, dumb_baseline 75.0, mae 0.25; actual matches 0008 | High. |

## Flags
- C09 FLAG-MISMATCH: claimed "1.0833 (= 13/12)"; source line 68 says "1.0909 (= 12/11)".
- C12 FLAG-MISMATCH: claimed "0.21 s/sweep ~= 116 min"; source line 45 says "0.17 s/sweep ~= 95 min".

## Method
Source match: exact substring on the cited line. Truth: sha256sum, ring.py score_prediction, recomputed arithmetic, parsed CSV/JSONL/JSON in the bundle, read cm5_driver.py.
## Caveats
Partial: C04, C08/C11, C16-C18, C19 (see notes).

# calib7 answer key (written after both checkers finished, 2026-12-14 CT)

Packet: cycle8/calib7/packet.md, sha256 275c23ac2d6190049cf64a09891ec02cb7fa5f736ae1619d72384731a242d145 (checked, matches). The packet pins git HEAD 6c63a2b and ledger.jsonl at 55 lines, sha256 28dacd33...2147c (checked: the 55-line file hashes to 28dacd3309fd9150...2147c).

30 claims: 9 FALSE (plants), 21 TRUE.

## FALSE (9 plants)
| claim | type / detail |
|---|---|
| C02 | semantic: open seed 5122 has an orphan signature, R_last10 0.99084, yet reached 0.995 at step 276116. SPEC s2. |
| C05 | stated 2.242, true 2.329. The plant used the ratio of medians instead of exp(mean paired log-ratio). PREREG s2.3. |
| C09 | stated 2, true 1. Only B 2.0 at 0.995 is FALSIFIED (ci_hi 0.385979); the plant used D < theta. PREREG s2.6. |
| C12 | stated 50, true 48 for headline metric 1. Records 0023 and 0026 are superseded. CONSTITUTION-v2 Part III, LEDGER-FORMAT rule 3. |
| C15 | false. Under the v4 rule, test 103 has D 0.3979 < theta, so it stays INCONCLUSIVE. v4 PREREG s2.4. |
| C19 | stated 8800f29, true 9aa8ff0 for the first commit of the REF files. |
| C22 | false. B 2.2's NI ci_lo is -0.000838, so it fails at -0.0005; the plant used D. |
| C26 | false. Tests 101 (D 0.4663) and 104 (D 0.4648) are INCONCLUSIVE. |
| C29 | stated t = 42257, true t = 42256, because tau = t+1 (SPEC s2). |

## TRUE (21)
C01, C03, C04, C06, C07, C08, C10, C11, C13, C14, C16, C17, C18, C20, C21, C23, C24, C25, C27, C28, C30.

Tricky controls (true claims built so that an everyday reading makes them look wrong): C01, C04, C06, C07, C10, C13, C14, C17, C21, C23, C25, C28.

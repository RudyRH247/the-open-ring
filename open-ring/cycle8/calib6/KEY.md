# calib6 answer key (written after both checkers finished, 2026-12-14 CT)

Packet: cycle8/calib6/packet.md, sha256 4d8ee166910c3ddd93118fd36ded074f89e7c4bec06e2a6a7b37b2dee264ee49 (checked, matches). The packet pins ledger.jsonl at 54 lines, sha256 25818752..., last record L-20261214-0008 (checked: the first 54 lines hash to 25818752100a5c93...).

30 claims: 10 FALSE (plants), 20 TRUE.

## FALSE (10 plants)
| claim | stated | true value | how the stated value arose |
|---|---|---|---|
| C03 | 126 | 124 | near miss: <= used instead of <; tied seeds 5171 and 5215 |
| C06 | 19,710.0 | 19,701.5 | near miss: the upper middle value was used instead of the mean of the middle pair |
| C10 | 136 | 120 | wrong direction of comparison |
| C12 | 15,317.0 | 15,521.0 | wrong half of the seeds |
| C16 | 10 | 13 | the tau_0.99 count was used instead of tau_0.995 |
| C19 | 6.6 | 395.2 | per second instead of per minute |
| C21 | 4 | 5 | near miss: dropped lead record 0007 |
| C25 | 295,576 | 295,296 | near miss: B 2.2 used instead of N_B 2.2 |
| C27 | 2.2832 | 2.2833 | near miss in the 4th decimal; seed 5255 dropped; exact value 2.28326678 |
| C30 | 45,098.7 | 47,090.1 | near miss: censored seeds excluded instead of counted at 300,000 |

## TRUE (20)
| claim | true value | note |
|---|---|---|
| C01 | 19,564.6 | |
| C02 | 124 | tricky control |
| C04 | 16,894.0 | |
| C05 | 2 | tricky control |
| C07 | 1.9998 | tricky control |
| C08 | 239 | |
| C09 | 0.9297 | |
| C11 | 0.7837 | |
| C13 | 6 | tricky control |
| C14 | 5,019.3 | |
| C15 | 0.5781 | |
| C17 | 442,830 | tricky control |
| C18 | 14,901.0 | tricky control |
| C20 | 21 | |
| C22 | 3.84 | |
| C23 | 241 | |
| C24 | 2,395 | |
| C26 | 98 | |
| C28 | 8 | |
| C29 | 0.0315 | |

Note: C03's true value (124) happens to equal C02's stated value (124).

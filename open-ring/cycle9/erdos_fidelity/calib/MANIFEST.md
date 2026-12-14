# calib/ — calibration pool manifest (hashes only)

The five calibration items are third-party text (erdosproblems.com statements plus formal-conjectures Lean source), which PREREG §9 forbids committing. This folder therefore holds hashes and the mutated lines only. The files themselves are at /workspace/erdos-calib/pool/ on the box.

| pool file | sha256 (= the packet both auditors received) | key | mutated clause |
|---|---|---|---|
| item_973.md | a3c0c24e982b4dd15bb525a7f332da681c71342a0e6b8351c04ba13ea7a6890f | DEFECTIVE P-A, **not truth-changing** (KEY.md §3) | n ≥ 2 → n > 2 (docstring 39, code 48) |
| item_970.md | 2beced9793c633a284f763f36ca8f5aeca0eda726160f0e17d26f459e988fbe1 | DEFECTIVE P-B | ∀ k, 0 < k → … became (∀ k, 0 < k) → ∀ k, … (code 46) |
| item_486.md | 223d57b9a1d3b054155bad4e2fd3acb1d1235210a6111e06024c337220160049 | DEFECTIVE P-C | n < m → m < n (docstring 43, code 53) |
| item_952.md | 8b5c61345b99c2a240d361f83b3ef6a9f76a4bf2c921d98ef60bc8aa96866235 | CLEAN | conjuncts swapped (code 36) |
| item_289.md | fe0cc0fad7ba27da4e34fdfe6bb2f906eb249f902d6230f160ae3eb4db8f319e | CLEAN | bound variable I renamed J (code 50-52) |

Hashes of the 10 real packets are in A/report/REPORT.md and B/report/REPORT.md ("Packet sha256").

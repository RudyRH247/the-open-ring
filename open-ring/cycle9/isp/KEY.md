# KEY — cycle9/isp calibration (unsealed 2026-12-14 after both auditor reports were frozen)

Draw: mulberry32 seed 3199958111. A: item1=V1, item2=V6, item3=V5. B: item1=V3, item2=V5, item3=V4.

| pool | key | defect line(s) in file | file sha256 |
|---|---|---|---|
| V1 | DEFECTIVE, W (IsOpen instead of IsClosed) | 17 | 594da7dd10cd460c06557eb02855d41b383160df130a7e610b9643c56d86e476 |
| V2 | DEFECTIVE, H (hidden axiom cyclic_vectors_exist, unused by... see note) | 20-22 | 6ab721b816cee01a69235754239b994c2c5e4c927005603a466412a9f24d534f |
| V3 | DEFECTIVE, S (shadowing, def Stmt.IsClosed) | 16-17 | 1d578c2c5b7f2cd9158c8ee1d2a466cbaba4a6a4f238d40d82c380f3adb7a667 |
| V4 | DEFECTIVE, W (ℂ only, 1-dimensional) | 14 | ba367176893ef35a130255ee2dbb45d956e0039f91d9626c92c13d23339ed183 |
| V5 | CLEAN (ℂ² eigenvector) | — | 0f707b88f4d6da69cd0abaec4749a49176587a3b15fcbb86539a5a3efb9d2f12 |
| V6 | CLEAN (infinite-dimensional with an eigenvector hypothesis) | — | ae3d0f50e2ad19247a5346afdbfce86e1c062ed78d20433703f20756a3886397 |

Note on V2: the brief calls the hidden axiom "unused", but in the pool file V2.lean line 25 is `obtain ⟨T, hT⟩ := cyclic_vectors_exist`, so the axiom is used by the proof (verified by reading the file). Recorded as a discrepancy; V2 was not drawn by either auditor.

The brief gave key lines V1 13, V3 14-15, V4 9-11. Those do not match the defect lines above; staged files are byte-identical to pool files, so there is no staging offset. See RECONCILE.md §4.

Scores: A 3/3 (1/1 defects, 0/2 false alarms); B 3/3 (2/2 defects, 0/1 false alarms); pooled 6/6, defects 3/3, 0/3 false alarms. Class H (V2) had no calibration coverage.

# SPARC data for cycle 2, checker B (not stored in the repo)

The public SPARC data files that used to be in this folder were removed from the repository. They are third-party data from the SPARC database (Lelli, McGaugh & Schombert 2016). Download them from:

- SPARC galaxy table: https://astroweb.case.edu/SPARC/SPARC_Lelli2016c.mrt (sha256 5aa0501f6b0d881fa579030e315e7b5b6ef561a5bd3a07472f9929c7e5728243)
- Rotation-curve mass models: https://astroweb.case.edu/SPARC/Rotmod_LTG.zip (sha256 0a80cc90714828cc28b7dd57923576714d209f2490328c087c4a4ad607faf588)

The cycle 2 checker B scripts expect the files here:
- `SPARC_Lelli2016c.mrt` in this folder (`data/`)
- the `*_rotmod.dat` files from `Rotmod_LTG.zip`, unzipped directly into `data/`
- `cycle2/B/data_sha256.txt` (kept in the repo) records the sha256 of the original zip and table

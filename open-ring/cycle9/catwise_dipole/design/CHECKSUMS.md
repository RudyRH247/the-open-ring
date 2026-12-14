# Data checksums (designer, 2026-12-14 15:5x CST)

Source of expected values: https://zenodo.org/api/records/8303800 (HTTP 200, fetched 2026-12-14 by the designer). Record title "A Test of the Cosmological Principle with Quasars", DOI 10.5281/zenodo.8303800, concept DOI 10.5281/zenodo.4431089, relations.version index 2 (= v3), is_last true, license cc-by-4.0. [VERIFIED]
Local copies: /workspace/open-ring-data/catwise/zenodo_8303800/ (third-party, CC BY 4.0, NEVER commit). [VERIFIED]

| file | bytes (API) | bytes (local) | md5 (Zenodo API) | md5 (local) | match |
|---|---|---|---|---|---|
| catwise_agns_masked_final_w1lt16p5_alpha.fits | 389880000 | 389880000 | f77df7051007c459bc8f47f418af17a4 | f77df7051007c459bc8f47f418af17a4 | YES |
| MASKS_exclude_master_final.fits | 23040 | 23040 | d7ceccae098b8fba72a6d721f02d28e2 | d7ceccae098b8fba72a6d721f02d28e2 | YES |
| Generatecode.tar.gz | 8400 | 8400 | ce3dde9577579e057d94f7e1a13dd19c | ce3dde9577579e057d94f7e1a13dd19c | YES |
| Resultscode.tar.gz | 3941396 | 3941396 | cdd8d751b1c160c2c2ad7abf4836d2d4 | cdd8d751b1c160c2c2ad7abf4836d2d4 | YES |
| secrest+21_extra.tar.gz | 1747956 | 1747956 | c4960c37e5edd982e97a000bd9f6c661 | c4960c37e5edd982e97a000bd9f6c661 | YES |

Result: 5/5 match, 0 mismatches. [VERIFIED]

sha256 (local, computed by designer; analysts must reproduce these before any run):
- catwise_agns_masked_final_w1lt16p5_alpha.fits  1fc8bcfc19da3602037dc7bdaa1a044a1d0c13cc76816b21c9e97e68f014605d
- MASKS_exclude_master_final.fits                fcacb23a6805c2c0cc2fdd64c55d546fb56343555580c100f99fca80ebab6131
- Generatecode.tar.gz                            71b49409f5c506f840791c0074cbfb39e50d52d73e91757e79e82b84d3c452f6
- Resultscode.tar.gz                             81f0f9e6b83c080a2395564d868d5c59d5d303fa04e962153c4c173e6f549c73
- secrest+21_extra.tar.gz                        8bccc4ba7d6e11d832603e47fc3aff71b86a6293e1f7dbf74a77acce4ce42a22

Authors' results repo inside Resultscode.tar.gz: CatWISEdipole, origin https://github.com/rameez3333/CatWISEdipole.git, HEAD 444a2ba6844a28a699e43510b4470362c5f39640. [VERIFIED from .git in the tarball]

# Changelog

## Version 1.0.3 (2026-12-24)
- Post-release review update: added direct certification of `Delta(S_{w_L, m_{r-1}, p_L}) = 0` inside `verification/verify_inter_zero_collision.py` for all 32 transitions across G1--G4 (`220/220` -> `252/252` checks; `--negative`: `0/252`, exit 1).
- Updated Theorem 1 item 5 so the equality `bdiff_{w_L, m_r}(g, p_L) = -Delta(S_{w_L, m_{r-1} + 1, p_L})` explicitly references the direct base-zero certification.
- Connected previously uncited references (`rosales`, `selmer`) in Section 1 and added canonical-trace lineage citations (`hhs2019`, `hhs2020`, Herzog--Hibi--Stamate).
- Renamed top-level directory and verification script to clean public names (`grand-inter-zero-collision-law-unifying-1.0.3/`, `verify_inter_zero_collision.py`), removed non-domain keywords from PDF metadata, and dropped the unshipped AST audit sentence from Section 3.

## Version 1.0.2 (2026-12-23)
- Post-release review update: restored the missing smallest generator `e = x - d` in the definition of `S_{w_L, m, p_L}` in the Abstract, Section 1, and verifier docstring. All 220 certified values unchanged.
- Added the explicit definition of `PF(S)` in Section 1.
- Aligned `README.md` and `RUN_RECORD.txt` manifest name (`SHA256SUMS`) and labeled prior version DOIs clearly.

## Version 1.0.1 (2026-12-22)
- Post-release review update: scoped title, abstract, and Open Question 1 to the four certified regions of Theorem 1 and clarified that Theorem 1 is a finite computer certification of 220 exact checks.

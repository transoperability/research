# Changelog

## Version 1.0.2 (24 December 2026)
- **Concept DOI corrected (CRITICAL):** `10.5281/zenodo.24864452` (companion ternary paper) -> `10.5281/zenodo.25316404` across `paper/main.tex`, `README.md`, and `CITATION.cff`, listing prior versions v1.0.1 (`25548259`) and v1.0.0 (`25316405`).
- **Wiese–Boche citation corrected (CRITICAL):** Updated title, volume, year, pages, and DOI in `\bibitem{WB}` and Acknowledgements to `"epsilon-Almost collision-flat universal hash functions and mosaics of designs," Des. Codes Cryptogr. 92(4) (2024), 975-998, doi:10.1007/s10623-023-01324-3`.
- **Classification completeness anchor:** Added Hölder–Young (1893) / Wild (Amer. Math. Monthly 112(1), 2005, 20–31) citation and GAP `SmallGroup(16,k)` column to Table 1.
- **Dual `4K4` definition & verifier expansion:** Defined primal vs. dual `4K4` explicitly in Section 1 and Theorem 3(4). Expanded `verification/verify_order16_acfu.py` to assert all 14 involution counts and abelian flags, Q16 omitted-set decomposition (`128+128+64x4`), primal/dual equivalence across all 512 Q16 blocks (`mismatch=0`), and added `--negative 1|2` negative controls (rejecting unknown CLI flags with exit 2).
- **Hygiene & structure:** Cleaned `pdfkeywords` (removed affiliation/ToT tags), added `https://www.transoperability.org/` on Page 1, added 4-part Open Questions, noted `D_8` vs. order-16 naming convention, and added one-line justifications for inversion closure and `M_B = N \ {e}` transversality.

## Version 1.0.1 (23 December 2026)
- Corrected ordered partition counts (`x6`, `4! = 24` per unordered partition), made verifier read-only, aligned author block and `CITATION.cff`.

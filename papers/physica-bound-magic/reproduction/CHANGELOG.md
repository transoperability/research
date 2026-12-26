# Changelog

## 1.0.2 (2026-12-15)
- Consolidated the Eriksson reference under the AIRR identifier and removed elapsed time from verifier output for reproducible comparisons.
- Separated the forward channel-to-polytope inclusion (`B_2 <= STAB_2`) and the reverse stabilizer-basis dephasing construction (`STAB_2 <= conv EB_2(D_4) <= B_2`) in Section 4.
- Added an explicit reader-computable boundary point decomposition (Example 1) for a rank-6 non-dephasing PPT_2 vertex from the 72-element orbit saturating a 240-orbit STAB_2 facet and decomposing equally into three pure stabilizer states.
- Added the boundary decomposition gate and pure-integer AST compliance (`int_gcd`, `os.path.join`, zero `ast.Div` / `float` / `assert` / `math`) to `verification/verify_bound_magic_v1.py`.
- Aligned metadata (`pdfauthor`, `pdftitle`, 4 common keywords, `.com`/`.org` websites, `CITATION.cff` `date-released: ""`).

## 1.0.1 (2026-12-08)
- Clarified attribution to Kitzinger, Eisert and Kunjwal and Lluis Eriksson, added independent-check scope in Appendix A.3, and recorded precomputation digest.

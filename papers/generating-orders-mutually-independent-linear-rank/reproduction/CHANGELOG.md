# Changelog

## Version 1.0.1

- Post-release review revision addressing scope precision, normalization, sign exposition, and verifier documentation.
- Corrected `|B_i| >= 1` to arbitrary `|B_i| >= 0` (noting `B_2` is empty in `M_1`, and adding one loop as `B_2` gives a 17-element rank-8 matroid with all `|B_i| >= 1`), and noted that `W_1`, `W_2` free expansions follow from the cited theorem rather than direct subset verification.
- Stated the Theorem 7.9 partial-move restriction explicitly (adding one of `P_1, P_2, P_3, C_1, C_2, C_3`, excluding `D`, forced by closure) in Abstract, Table 1, Section 4.2, and Open Questions #1.
- Added LP normalization (`phi_2([7]) <= 1` and `phi_2([10]) <= 1`) and explicitly noted that the four continuous-LP optima (`-2/13`, `-1/5`, `-1/4`, `-7/22`) are not reproduced by the shipped Python or C99 verifiers.
- Fixed the sign statement for `U(r)` in Section 5.1 (`U(r) <= 0` with `i`-th summand `-I(A_i; B_i | D) in [-1, 0]`, giving `U(r) >= -3` and `2r(D) - 3 >= -1` when `r(D) = 1`).
- Narrowed the 7-variable singleton matroid claim to simple rank-3 matroids (degenerate cases not certified here).
- Added a one-line equivalence note for `64,016,001` unordered pairs of nonempty subsets in Section 3.2.
- Split Section 6 verification narrative accurately between Python 3 and ISO C99, and fixed `pdftitle` typo (`textttarXiv:2507.10709v2` -> `arXiv:2507.10709v2`).
- Updated page-1 author block to list both `www.transoperability.com` and `www.transoperability.org`, cleaned `pdfkeywords`, replaced DOI banner with `Previous version (v1.0.0)`, and updated `CITATION.cff` (`version: 1.0.1`, placeholder DOI `10.5281/zenodo.25616413`, `license: "CC-BY-4.0"`, omitted `date-released`).

## Version 1.0.0

- Initial public-ready manuscript examining Open Problem 4 (Section 8, p. 47) of `arXiv:2507.10709v2` across Theorems 7.1, 7.5, and 7.9.
- Enumerated generating-order classes: 3 bounds on `X ∩ Y` for Theorem 7.1 (≤ 1 partial move, 2 fills); 21 three-full-row completions from `X_6` for Theorem 7.5; 327 bounds across 60 `S_3`-orbits for Theorem 7.9 (≤ 1 partial step, 3 fills).
- Added explicit bidirectional separating polymatroids (`psi^(1)`, `psi^(2)`, `W_1`, `W_2`) in Appendix A and our continuous LP optima (`-2/13`, `-1/5`, `-1/4`, `-7/22`).
- Added section `Separation by matroids` covering singleton 6-term submodular decompositions, 226-matroid rank-3 simple BFS on 10 variables, and Helgason–Lovász free-expansion 0/1 matroids `M_1` (16 elements, rank 8) and `M_2` (14 elements, rank 6).

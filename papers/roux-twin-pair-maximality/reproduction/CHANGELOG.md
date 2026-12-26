# Changelog

## 1.0.3 (2026-12-24)

- Post-release review fix (DOI lineage & metadata): corrected Concept DOI to `10.5281/zenodo.25301317` and previous version to `10.5281/zenodo.25548022` (v1.0.2; prior v1.0.1 `25322630`, v1.0.0 `25301318`) in `paper/main.tex` p. 1, `README.md`, `RUN_RECORD.md`, and `CITATION.cff`, keeping baseline Concept DOI `10.5281/zenodo.24729153` explicitly labeled as baseline. Removed duplicate archive DOI line in `README.md` and aligned typesetting engine description with actual build (`pdflatex`).
- Post-release review fix (citations & acknowledgements): added original Roux doubling references (Roux 1987 Ph.D. dissertation; Colbourn–Martirosyan–van Trung–Walker 2006, `doi:10.1007/s10623-006-0020-8`) in the introduction and bibliography. Updated Acknowledgements to clarify that the caps proved here are exact for `C_{29,64}` and its Roux-symmetric branch, and do not determine `CAN(3,65,2)` or `CAN(3,66,2)`.
- Post-release review fix (verifier coverage): added explicit checks in `verification/verify.py` for core containment (`A_65`/`A_66` top-left 29x64 == `C_{29,64}`), `A_65` `M_2` failure columns (`[11, 12, 14, 17, 31]`), `A_66` column 65 bottom slice (`[1, 1, 1, 1, 0, 0, 0, 0]`), symmetrized-half equality (`m22_left == m22_right`), and `is_ca2(m2_prime)`. Updated NC1 comment and error message to 1-based `x_39`/`x_7`.
- Post-release review refinements: clarified exhaustive `{0,1}^8` enumeration scope (all 256 vectors of every weight) in Theorem 2 proof and abstract; added duplicate-column exclusion phrase in Theorem 3(b) proof and wrote `M_{22}^{base}` in abstract; listed all 7 AST gate checks in Verification paragraph; removed unused `\CAK` macro; moved affiliation tags after topic keywords.

## 1.0.2 (2026-12-23)

- Post-release review correction: replaced 0-based index references (`x_6`, `x_38`, `j=6`) with 1-based indexing (`x_7`, `x_39`, `j=7`) in Theorem 3(a), its proof, §2, and Table 1 row `A66` to match the 1-based row/column convention used throughout the paper.
- Post-release review correction: clarified in the Abstract and §2 that Theorem 1 does not force `15` broken twin pairs for every `65`-column extension; rather, for the specific witness `A_65`, column 65 has bottom weight `5` and fails strength two with columns `11, 12, 14, 17, 31` of `M_2` (forcing at least those five twin breaks; the witness breaks `15`), whereas deleting column `66` from `A_66^{sym}` yields a `30`-row, `65`-column extension of `C_{29,64}` with `0` broken twin pairs.
- Updated `CITATION.cff` (`version: 1.0.2`, added `type: article`), `README.md`, and `RUN_RECORD.md`. Verification script `verification/verify.py` and witness files are unchanged.

## 1.0.1 (2026-12-17)

- Corrected binomial notation in Abstract and §2 proof from `\binom{7}{4}` to `\binom{8}{4}/2 = 35` complementary pairs of weight-4 vectors in `{0,1}^8`, and noted that no two of the 32 columns of `M_2` are bitwise complements (checked).
- Clarified Theorem 3(b) search space phrasing as `2^{22}` vectors (`2^{21}` complementary pairs).
- Replaced `int.bit_count()` with `bin(x).count("1")` in `verification/verify.py` (3 lines) for full Python 3.9+ compatibility.
- Unified author homepage to `https://www.transoperability.com/`, added `Open Questions`, placed previous-version DOI `10.5281/zenodo.25301318` on its own line, and added `RUN_RECORD.md`.

## 1.0.0 (2026-12-16)

- Exposed the Roux twin-pair decomposition $C_{29,64} = R(M_{21}, M_2)$ of the $29\times 64$ benchmark core.
- Proved the twin-pair compensation dichotomy for $0$-row and $1$-row extensions (Theorem 1).
- Proved exact $29$-row column-maximality of $C_{29,64}$ via exhaustive branch-and-bound over all $2^{21}$ top slices and $3$ complementary bottom pairs (Theorem 2).
- Proved Roux-symmetric completion of $A_{66}$ and the sharp $k=66$ barrier for its symmetrized $22$-row branch (Theorem 3).
- Added pure-integer verifier `verification/verify.py`.

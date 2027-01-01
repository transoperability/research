# Changelog

## Version 1.0.1 — January 2, 2027

### Proof Repairs
- **Lemma 1 (Base 3-tuple `(x, 2, 3)` at pivot `x`)**: Replaced the proof to fix the residue `R = 1` value (`w(1) = x + 1`), prove the upper-bound direction for `m_lb = (0, 2, 1)` explicitly, exhaust all alternatives for `x = 5` and `x = 7`, and replace the flawed sub-sum covering claim for `x >= 8` with a complete `(beta, gamma) -> (beta - 3, gamma + 2)` exchange proof.
- **Theorem 1 (Product grid `{2, 3} x {r, s}`)**: Added explicit distinctness of the four generators and full minimality proof (handling mixed `2r`/`3r` terms), and inserted the `k_min(R)` uniqueness reduction using `s >= 5 > (u - 1)v in {3, 4}`, establishing the representation bijection and feasibility equivalence with the base triple `(r, 2, 3)`.

### Terminology, References, and Scope
- Replaced non-standard `"irreducible"` with `"minimal"` throughout (At a Glance, Abstract, Corollary, Table intro, Table caption).
- Added Apéry (1946) and Rosales–García-Sánchez (2009) to References, appended `doi:10.5281/zenodo.25417327` to the `oq36` entry, and specified `Question 7382` in Sylvester (1884).
- Clarified the Corollary limit `s -> infinity` along integers with `gcd(r, s) = 1`.
- Updated Open Question 1 with the coprime base pair `{p_1, p_2}` factorization under the sharp threshold `s > (p_i - 1)p_j` and the verified boundary counterexample `(r, s) = (5, 4)` at pivot `15` (predicted `M_lb = 48, gap = 8` vs. actual `M_lb = 38, M_opt = 54, gap = 16`).

### Verification and Packaging
- Updated `verification/verify_self_w2_p01_oq37.py` docstring to version `1.0.1` and changed unknown CLI argument handling to print `UNKNOWN_ARGUMENT=<arg>` and exit with code `2`.
- Aligned the Verification Summary in `paper/main.tex` with the script's exact stdout tokens and updated `RUN_RECORD.txt` to the actual 4-page A4 PDF build.
- Switched page layout to A4 (`595.276 x 841.89 pts`), standardized the 4-line author signature, topic-first keyword order, Concept DOI metadata, and exact AI-use disclosure placement before References.
- Added `README.md`, `CITATION.cff`, and `CHANGELOG.md` and regenerated `SHA256SUMS`.

## Version 1.0.0 — December 19, 2026
- Initial public release (DOI `10.5281/zenodo.25417354`).

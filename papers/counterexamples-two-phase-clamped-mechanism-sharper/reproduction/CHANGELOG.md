# Changelog

## 1.0.4 — December 26, 2026

- Fixed Theorem 1(b) display probability constant from `39/82` to `39/79` (matching Abstract, proof, and checker).
- Fixed `D_tight` equality wording: removed false "exactly 1/2" and stated "at least 1/2, with equality only when `alpha* m = 1/2`".
- Upgraded `D_mix` `SWDIFF` constant from `0.10` (`1/10`) to `0.108` (`27/250`) in Abstract, Theorem 1(b), and `code/check_independent_dp_facility.py` (`ALL OK checks=7514`).
- Updated Section 5 (`Verification Files`) from `checks=7511` to `checks=7514`, documented the `(25, 2/25)` truncation boundary regression against `39/79`, and qualified runtime as `on the build machine`.
- Expanded Theorem 2 Phase 1 proof sketch (inactive `min(1/2, .)` cap, Lemma 7.14 rank-tail citation, `k` choice, and corrected Lemma 7.17 chain).
- Cleaned `pdfkeywords` in `paper/main.tex` to topical terms only, added `https://www.transoperability.org/` to the page-1 author header alongside `.com`, and removed the own-version DOI line from page 1.
- Distinguished candidate `pdflatex` PDF byte sizes from Tectonic/XeTeX deposited PDF byte sizes across `README.md`, `CHANGELOG.md`, and `RUN_RECORD.md` (`1.0.4` candidate: `401,187 B`; `1.0.3` deposited: `127,454 B` vs. candidate: `399,481 B`).
- Updated `RUN_RECORD.md` title to `1.0.4` and reordered `CHANGELOG.md` strictly newest-first.

## 1.0.3 — December 25, 2026
- Updated `README.md`, `CHANGELOG.md`, and `RUN_RECORD.md` with PDF byte size (`127,454 B` as deposited for v1.0.3, candidate `pdflatex` build `399,481 B`; v1.0.2 deposited PDF `125,396 B`).
- Updated `code/check_independent_dp_facility.py` (`check_A` docstring, comment, and assert) to test `D_mix` against `39/79` and added the `(n, eps) = (25, 2/25)` truncation boundary regression (`ALL OK checks=7514`, dual-mode identical).
- Added explicit `lambda >= 1/(n-1)` scope qualifier to the Abstract's `SPM_lambda` upper-bound claim.
- Upgraded `D_mix` truncation probability lower bound from `39/82` to `39/79` via monotonicity of `(F+tau)/(I+F+tau)`, added one-line crossed-agent count justification (`k/2 - 1`), clarified tie-inclusion failure scope and Table 1 `per-beta` caption, documented `verify_vadhan_2604_10443.py` Suite 1 scope, defined `[n] := {1, ..., n}`, and cleaned `CITATION.cff` keywords.

## 1.0.2 — December 25, 2026
- Post-release review updates (existing Python/C99 verifiers and Lean 4 file preserved verbatim): corrected `D_mix` truncation/crossed-agent bounds (`39/82`, `k/2 - 1`, `9 alpha* m / 20`), relabeled Table 1 CTM rows as unproved here, replaced underived literal constants `30`/`16` with `C, c_0, c_1`, added clamping median-preservation sentence and topical `pdfkeywords`, and synchronized v1.0.2 metadata (`125,396 B` deposited PDF).

## 1.0.1 — December 24, 2026
- Theorem 1(b) `D_mix` half-width fix `w = min(alpha* m/40, h/2)`, Theorem 3(b) regime fix `ln((1-beta)/beta) >= 2 eps`, Theorem 1 asymptotic quantifier and density proof, Lemma 2 layer-cake proof, Theorem 2 conditional Lemma 7.14 and `lambda >= 1/(n-1)` restriction, attribution and Table 1 caption refinements, and checker regression checks (`7,415 -> 7,511`).

## 1.0.0 — December 24, 2026
- Initial manuscript and verification package analyzing Fish, Gonczarowski, Tang, and Vadhan (FORC 2026, arXiv:2604.10443v1, PDF pp. 1–41).

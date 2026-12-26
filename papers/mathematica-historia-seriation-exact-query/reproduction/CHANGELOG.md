# Changelog

## 1.0.4 — 2026-12-25
- Abstract (iii) and Theorem 2 now list the exact bracket triples evaluated along the supplied insertion trace: `m(0,1,2)`, `m(0,2,4)`, `m(0,4,3)`, `m(2,4,3)`, and `m(0,j-1,j)` for `j >= 5`.
- Remark 1 now states the submatrix monotonicity of `g_print` and corrects the attainment location of `g_print = eps` on `S cup {b}` to the interior pair `(1,2)` (`A_{12} - A_{02} = eps`).
- Added a full `proof` environment to Corollary 1 and referenced both Corollary 1 and Remark 1 in the Abstract.
- Cleaned `pdfkeywords` to match `CITATION.cff` and the printed Keywords line verbatim, cleaned `pdftitle` to `binom(n,2)`, added dual `.com`/`.org` links and prior version `1.0.3` (`25626296`) on page 1, and removed the duplicate `g_print` definition in Section 3.
- Updated the `verify.py` comment at line 278 to remove stale "supplied-bracket" wording, added strict CLI flag rejection (exit 2) to `differences.py`, and noted in Section 5 that Corollary 1 and Remark 1 are proved analytically (not separately machine-checked in `verify.py`).

## 1.0.3 — 2026-12-25
- Added Corollary 1 (interior gap `g_print` lower bound `binom(n-2,2)`), Remark 1 (`(n-1)/3` ratio under printed-gap `Delta`-maximality), explicit ASII comparison for `{1,2,3}`, and `full_gap_ok` check in `verify.py`.

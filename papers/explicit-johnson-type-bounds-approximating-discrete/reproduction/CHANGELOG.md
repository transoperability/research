# Changelog

## Version 1.0.2 (December 25, 2026) — Post-release review revision
Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25614739`):
- **Must-Fix 1 (Constant rational functions):** Handled the `c* = 0` constant edge case (`|T| <= 1` trivially, assuming `c* >= 1` for the bounds) in Abstract (iii), Theorem 3(1), and Open Questions (Settled).
- **Must-Fix 2 (Metadata & fourth verifier):** Updated `README.md` (`Version: 1.0.2`, Concept DOI `10.5281/zenodo.25548601`, previous version `10.5281/zenodo.25614739`, removed stale `1.0.0-rc3` and mislabeled DOI), `CITATION.cff` (`version: 1.0.2`, `date-released: 2026-12-25`), and documented `verification/verify_rational_cstar.py` as the fourth archive file in Section 4 and `README.md`.
- **Must-Fix 3 (Lean header scope):** Narrowed the title and item 4 in `proof_files/DlogB2c.lean` to the `B_2[c]` counting core and arithmetic fact `p does not divide h` (polynomial non-vanishing proved in `paper.tex`).
- **Recommendations 1–5:** Upgraded Table 1 to `Quadratic (1), best m` with globally optimized rows `794` (`m=13`), `77,593` (`m=155`), and `774,609,887` (`m=16,958`); added 1-line monotonicity justifications in Theorem 1(2) and 1(3); matched KKS26 abstract notation `(1+o(1))sqrt(Dp)` and added source-scope note; restored `"for sufficiently large N"` for BFR23 `0.998 N^{1/4}`; unified Section 5 Open numbering to `(1)–(4)`.
- **House metadata:** Added `https://www.transoperability.org/` alongside `.com`, updated p. 1 date/version line, topical `pdfkeywords`, and refreshed `SHA256SUMS`.

## 1.0.1 (2026-12-23)

- Repaired Theorem 3(1) rational-function degree bound: replaced `c = d_P + d_R` with `c* = max(d_P + d_R, 2*d_R)` (handling coprime `P, R`, `P == 0`, recovering `c = d_P + d_R` when `d_P >= d_R`, and adding the `R + Q` integer ceiling for `c* <= N` and sub-interval restriction).
- Added `verification/verify_rational_cstar.py` verifying `(d_P, d_R) = (0, 1), (0, 2), (1, 3)` under `c*` (with `--negative` rejecting `c = d_P + d_R`).
- Fixed page-1 date/DOI header to `doi:10.5281/zenodo.25548602` and removed placeholder wording in `README.md`.
- Scoped Lean 4 description in Section 4 and `proof_files/DlogB2c.lean` header accurately (arithmetic facts `not (p | h)` and `not (p | r*h)`, not polynomial non-vanishing).
- Existing `verify_dlog_b2c.py` and `verify_dlog_b2c.c` are unchanged.

1.0.0-rc3 (2026-12-23)
- Restored non-empty `CITATION.cff` (with author `Henry Chan Jung` and ORCID `0009-0007-6512-3326`), `README.md`, and full `CHANGELOG.md` history.

## 1.0.0-rc2 (2026-12-23)
- Labeled the page 1 placeholder DOI line explicitly as `Preprint (Zenodo DOI pending; placeholder doi:10.5281/zenodo.25548602)`.
- Restructured Section 5 into the four-part Open Questions format (Settled / Open / Decisive step / Start here) and ordered `Acknowledgments.` immediately before `Use of AI tools.`, followed by `References`.
- Added Crossref DOIs for Coppersmith & Shparlinski (2000), Green & Tao (2017), and Niederreiter & Winterhof (2002).
- Removed internal header comment lines from `proof_files/DlogB2c.lean`.

## 1.0.0-rc1 (2026-12-23)
- Initial release candidate manuscript compiling Theorems 1–3 on explicit Szemerédi-free Johnson-type bounds for approximating the discrete logarithm over prime fields.
- Verified bibliography years against primary records: Kiltz & Winterhof (2006), Niederreiter & Winterhof (2002), Balogh, Füredi & Roy (2023, `0.998 n^{1/4}` constant).
- Neutrally named and re-executed integer-only Python 3 and C99 verifiers, noting the exact difference in univariate sample count (`26,500` in Python vs. `26,320` in C99).

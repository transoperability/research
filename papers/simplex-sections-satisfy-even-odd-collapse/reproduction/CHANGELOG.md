# Changelog

## 1.0.2 (January 1, 2027)
- **Title readability:** Shortened title to *"Simplex sections in dimensions five and six: supremum 9/8"* across `paper.tex`, `pdfinfo`, `README.md`, and `CITATION.cff` (concept DOI unchanged).
- **Citation fix (`egg1963`):** Separated `arXiv:1509.06408v2` from Eggleston's *Solutions: Plane section of a tetrahedron* and cited its actual title (*Sections of the regular simplex — Volume formulas and estimates*).
- **README & metadata hygiene:** Replaced internal release-status wording in `README.md` with `"public posting pending review"`, bumped candidate label to `1.0.2`, set `CITATION.cff` `version` to quoted `"1.0.2"`, and removed the top-level `doi:` key on this release candidate. No mathematical statements, proofs, or verifier code changed (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.1 (January 1, 2027)
- Separated directly proved algebraic results (`n = 3` Brands--Laman / Eggleston identity, `n = 4` `Delta_2` sign formula, conditional boundary-interval formula, dimension-6 `Beta(3,4)` benchmark values `15/16` and `648/625`, 5-digit pure-integer bracket for `(0,1,2,3,5,11)`, and exact-knot witnesses) from stated results backed only by companion archive certificates (even-to-odd collapse, Minkowski asymptotic converse, symbolic generality of `(2,4)` and `(3,3)` SOS decompositions, and non-attainment of `9/8`).
- Added explicit definitions (`mu_n^*`, `F_max`, `J_n(c;z)`, splits `(1,5)/(2,4)/(3,3)`, Curry--Schoenberg B-spline density `M(z|c)`, and forward divided-difference sign convention for `Delta_k`).
- Reformulated Question (b) accurately and added Brands--Laman and Walkup (1968) alongside complete Philip (1972) and Eggleston (1963) citations.
- Added hypothesis `z* in (c_1, c_2)` and `A_0 != A_1` to the boundary-interval formula with counterexample `(0,2,9,10,20,21)`.
- Documented the exact `(3,4)`-clustered `Beta(3,4)` configuration `(-1,-1,-1,1,1,1,1)` yielding `15/16` (midpoint) and `648/625` (mode `t=2/5`).
- Upgraded `verify_marichal_simplex_sections.py` to certify the 5-digit integer bracket (`+307387271680` / `-5492237471305`), `Beta(3,4)` benchmark values, boundary counterexample `Delta_2 < 0`, and strict exit code `2` for invalid `--negative` arguments.
- Added footnote linking `(-4,-3,0,1,2,12/5)` to the 5x-scaled verifier witness `(-20,-15,0,5,10,12)`, noted `O(n)` per-evaluation cost alongside `O(log n)` binary search, and added a TikZ plot of `M(z | 0,1,2,3,5,11)`.
- Removed the page-1 own-DOI banner for the release candidate and moved topic keywords before house keywords in `paper.tex`, `pdfinfo Keywords`, and `CITATION.cff`.

## 1.0.0 (December 31, 2026)
- Initial manuscript and dual-mode pure-integer Python 3 verifier plus companion C99 and Lean 4 files.

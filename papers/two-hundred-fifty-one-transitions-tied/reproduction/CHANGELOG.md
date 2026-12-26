# Changelog

## Version 1.0.3 — 2026-12-24

Revision addressing post-release review of v1.0.2 (`doi:10.5281/zenodo.25571655`):

- **Author block & README cleanup**: Restored `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on Page 1 of `main.tex` and removed the stale v1.0.2 archive placeholder line from `README.md`.
- **Section 1 dyadic enclosure derivation**: Fixed the sign-direction misstatement for odd `j` and explicitly defined `lo` and `hi` using `q_j = floor(t_j)` and `q_j + 1`, matching `verify_h172.py` (`q = (num << 128) // wc; lo_sum += q; hi_sum += q + 1`).
- **Verifier docstring alignment**: Updated the module docstring of `verify_h172.py` from exhaustive wording to recorded-table probe scope (algorithm body unchanged from v1.0.2).
- **Abstract, Theorem 1, Conjecture 4 & metadata**: Refined the shorter-tail slope statement (`o <= 208` at or below `247/121`, oscillating from `o = 209` on); clarified the start-boundary probe `m = 6, k = 2` (`c = 8..16` satisfy `S <= 0`, outer `c = 7, 17` satisfy `S > 0`); added a one-line continuity note before Conjecture 4; cleaned `pdfkeywords`; updated `CITATION.cff` (`version: "1.0.3"`, placeholder `doi: "10.5281/zenodo.25605860"`).
- `fig1_h172.png` preserved byte-identical from v1.0.2.

## Version 1.0.2 — 2026-12-23

Revision addressing post-release review of v1.0.1 (`doi:10.5281/zenodo.25560221`):

- Narrowed maximality and completeness wording to probe scope and arithmetic of the recorded table.
- Added companion origin DOIs, predecessor DOI, and Hausdorff (1921) to `References`.
- Added Section 1 finite-difference derivation and removed an unprinted retry-counter sentence.

## Version 1.0.1

- Corrected Figure 1 caption (right panel), Conjecture 4 formula, Abstract wording, Section 1 notation, and `CITATION.cff`.

## Version 1.0.0

- Initial release (`doi:10.5281/zenodo.25544421`).

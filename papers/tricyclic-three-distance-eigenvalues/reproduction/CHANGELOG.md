# Changelog

## Version 1.0.1 (December 2026)
- Corrected the article number of Zhang and Lin (2023) in Applied Mathematics and Computation 445 from 127846 to 127848 (arXiv:2112.10375).
- Hardened `check_independent_tricyclic_distance.py` so `--quick --mutate 2` and `--quick --mutate 3` (which act on Part B, skipped in `--quick`) exit with status 2 instead of silently passing, and updated Section 5 and `RUN_RECORD.md` (also fixing the `--negative 2` description to CHECK2 grid-count mismatch).
- Added canonical-set equality verification between the 8 enumerated surviving skeletons and the 8 searched skeleton definitions in both `tricyclic_distance_search.py` and `tricyclic_distance_search.c` (preserving byte-identical stdout).
- Scoped Part C in the Abstract as unconditional on the path bound and Lemma 3.6 (still assuming at most one pendant vertex).
- Expanded the `v >= 1` justification and loop-superset phrasing in the proof of Theorem 3.3 (`thm:order-bound`).
- Added the exact per-skeleton maximum order column (`Max n`, tightening `n <= 48` to `n <= 29`) to Table 1 and skeleton code key to Figure 1 caption.
- Cleaned `pdfkeywords`, added `www.transoperability.org` on page 1, standardized `SHA256SUMS.txt` matching `README.md`, and updated `CITATION.cff` to Concept DOI only (`10.5281/zenodo.25622520`).

## Version 1.0.0 (December 2026)
- Initial version (doi:10.5281/zenodo.25622521) resolving Problem 5.1 of Hayat and Khan (arXiv:2612.32925v1): unique connected tricyclic graph with three distinct distance eigenvalues is K_{2,4}.

# Changelog

## Version 1.0.2 (2026-12-26)
- **Proposition 2 (conditional `t = 1` determinant pairing)**: Explicitly defined the acute compressed `2x2` inverse parameters `a_1, a_2, a_3` and `b_1, b_2, b_3` matching `independent_check.py`; corrected `d_S` to be the product of the determinants of the two compressed inverses; replaced the numerical-only claim with the one-line pairwise proof `max(Q_1, Q_2) >= a_1(b_1 + b_2) >= 0`; kept the identification of `Q_k + d_S` with a positive multiple of the determinant decrease explicitly conditional.
- **Metadata & record consistency**: Updated page-1 author URLs to `b2agi.com · www.transoperability.com · www.transoperability.org`, bumped version to `1.0.2`, pointed Previous version DOI to `10.5281/zenodo.25645315` (v1.0.1) alongside Concept DOI `10.5281/zenodo.25643446`, fixed `README.md` PDF path to `paper/main.pdf` (8 pp. A4), updated `CITATION.cff` to v1.0.2, and documented `independent_check.py` runtime honestly in `RUN_RECORD.md` and `README.md`.
- **Attribution & bibliography**: Updated `CFHKT26` date to `23 Dec 2026`; downgraded `Inst26` (`Instanton31/fox-trapezoidal-conjecture`) from definitive attribution to reported (not independently inspected); added `Fox62`, `AJK24` (`arXiv:2406.08662`), and `Stang26` (`10.5281/zenodo.25188558`).
- **Verification alignment**: Unified `>= 4` good swaps across `verify_swap_trapezoidal.py`, `verify_swap_trapezoidal.c` (`THM3_PRETZEL3_GE4_GOOD=4096/4096`), and `paper/main.tex`; added `flush=True` on milestone prints in `independent_check.py`; noted in Section 2 that `A^(6)` is not a zeroed submatrix of `A_3`; added the `{1,3,5,7,9}^6` good-swap distribution (`4:747, 5:6456, 6:8422`) below Table 1.

## Version 1.0.1 (2026-12-26)
- Corrected bibliography entry `AlS23` (`arXiv:2303.11398`) to M. E. AlSukaiti and N. Chbili, *Alexander and Jones polynomials of weaving 3-braid links and Whitney rank polynomials of Lucas lattice*, and updated `AC21` title to *On Fox's trapezoidal conjecture for closed 3-braids*.
- Removed file write (`open(..., "w")`) in `verification/independent_check.py` line 436 (now prints to stdout only).
- Fixed link determinant evaluation point and direction throughout: `D(1) = |Delta_L(-1)|` (not `|Delta_L(1)|`), and good swaps *decrease* the determinant by `N_k + 1` in the model.
- Added explicit definitions of `Q_1, ..., Q_6` and `d_S` in Proposition 2 (conditional determinant-level pairing).
- Strengthened Theorem 1(3) from at least 3 to at least 4 good swaps via a strict-maximum contradiction on `(p_1, p_2, p_3)` (sharp at `L10a140`).
- Corrected 3-braid plateau values for `u P_{ell-2}(u)` at `ell = 2, 3, 4` to `(1,1,1)`, `(1,2,3,2,1)`, `(1,3,5,6,5,3,1)` (plateau lengths `3, 1, 1`) and explicitly marked general trapezoidality, strict unimodality (`ell <= 400`), and log-concavity (`n <= 150`) as computational observations.
- Added Concept DOI `10.5281/zenodo.25643446` and previous version (1.0.0) DOI `10.5281/zenodo.25643447` on page 1 (omitting any unminted self-DOI).

# Changelog

## Version 1.0.3 (December 2026)

Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25616810`):

- **Author block & build record**: Added `www.transoperability.org` alongside `www.transoperability.com` on page 1 of `paper/main.tex` and aligned `RUN_RECORD.md` directly with the deposited PDF build.
- **Section 5 primal/dual distinction**: Corrected the `C_4` summary in Section 5 to distinguish primal `A_3(C_4) = 40` from dual `A_3(C_4^perp) = 75 = n_4`.
- **Theorem 3.3 boundary**: Made explicit the `k = 0` trivial case and `3 <= w_max(C) <= n - 2` hypothesis before invoking Eq. (1).
- **Open-question provenance**: Clarified in the Abstract and Introduction that the companion analysis (`doi:10.5281/zenodo.25301409`) already breaks rate `1/2` in `L_3` without projectivity and reaches `13/30` with Eq. (1) enforced, and that the question resolved here is the simultaneous imposition of `A_3(C^perp) >= n_+` and Eq. (1) at rate approaching `1/2`.
- **Refinements & verifier**: Added the explicit digon-free `F_7 = Simplex(7)` oriented-graph realization (and verified it in `verification/verify_delsarte_barrier.py`), upgraded Lemma 3.2 to exact equality `k = #(pi-components)`, stated distinct-pivot counting and rank `n - k` in Theorem 4.1, tightened the Figure 1 caption, added minimizing dual indices `(r = 4, 7, 18)` to Table 2, standardized on `SHA256SUMS.txt`, and added `--mutate 1|2` controls to `verification/verify_delsarte_barrier.py`.

## Version 1.0.2 (December 2026)

Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25548693`):

- Refined Theorem 3.1, added Lemma 3.2, strengthened `verify_delsarte_barrier.py`, and cited companion series papers.

## Version 1.0.1 (December 2026)

Following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25314322`):

- Recorded the unique `n = 14` exception for `n >= 12` in Theorem 3.3 and added `--negative` control mode.

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25314322`).

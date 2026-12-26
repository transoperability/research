# Changelog

## Version 1.0.3 (21 December 2026)
- Corrected Table 1 row `(1/2, 3/20, 1/20)` following post-release review: replaced the inaccurate general infimum entry `[~0.1766, 0.24]` and `> 1.359` with `[<= 13/75, 6/25]` and `>= 18/13` (supported by the exact three-point law on `{0, 4/7, 1}` with weights `(3/20, 49/60, 1/30)`, which has `GMD = 13/75 = 0.17333... < 0.1766`), and documented this witness in Remark 1.
- Minor clarifications: noted in the Abstract that equality in Proposition 1(1) holds for the two-reach laws `ab = d(a+b)`, `a + b = 3v/d` (with the uniform law as one instance); updated Table 1 row `(1/2, 1/4, 7/100)` to `[1/4, 3/10]` since `t_- ≈ 0.188, t_+ ≈ 0.372 <= 1/2` gives attainment at `1/4` by Theorem 1.
- Added exact `fractions.Fraction` verification of the Case D three-point witness (`13/75`) and separation ratio (`18/13`) to `verify_mmv_gini_gmd_envelopes.py`; updated `CITATION.cff` (`type: article`, removed `date-released`), `README.md`, and `RUN_RECORD.txt`.

## Version 1.0.2 (20 December 2026)
- Corrected Proposition 1(2)-(3), Table 1 row 1, and Abstract: `17/60` is a feasible three-point Khintchine witness (upper bound on the unimodal minimum), not the proven minimum.
- Added the independent universal unimodal lower bound `Delta >= 4d/3` and equality classification (no priority claim; incorporates post-release review `REVIEW-20261217-1900`), placing Case A unimodal minimum in `(4/15, 17/60]`, lower-bound separation in `(4/3, 17/12]`, and compression factor in `(97/22, 388/13]`.
- Fixed Theorem 2(2): separated the degenerate endpoint `v = d^2` (unique two-atom law at `mu +/- d`, `Delta = d`) and extended symmetrization `1 - F(2*mu - x-)` and tail-integral moment identities to the full real line.
- Removed the companion concept DOI label `10.5281/zenodo.24961794` from the cover author header (kept in reference `[1]`); record DOI `10.5281/zenodo.25322834` retained.
- Extended `verify_mmv_gini_gmd_envelopes.py` with independent piecewise-linear CDF tail-integral cross-checks, the `4d/3` floor and reach obstruction check, the `v = d^2` endpoint check, and a noncentered negative control.

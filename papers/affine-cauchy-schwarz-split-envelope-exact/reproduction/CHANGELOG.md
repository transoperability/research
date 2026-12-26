# Changelog

## 1.0.3 — 2026-12-23
- Diff-only post-release review revision against Zenodo record `10.5281/zenodo.25552753` (baseline `1.0.2`).
- Updated header and README DOI from `10.5281/zenodo.25427571` to `10.5281/zenodo.25552753` (noting previous version `25427571`).
- Restricted the abstract dominance claim for `U_kc^high - U_cs = (v_2pt,R - v) * 2(w_1 + v)/d >= 0` to `v <= v_2pt,R` (noting coincidence for `v >= v_2pt,R`), clarified that "Universal Improvement" means non-worsening `W_cs <= W_kc` across the benchmark grid, and clarified that `114/3125` at `(1/5, 4/15, 2/25)` is the grid-maximum reduction.
- Added the explicit one-line equivalence `a = v/h - R <= L <=> v <= h` in the proof of Theorem 2(d).
- Added verified external peer-reviewed references: Sharma, Gupta, and Kapoor (2010, `doi:10.7153/jmi-04-32`) and Meer and Weeks (2024, `doi:10.1371/journal.pone.0297862`), and clarified that companion items `[1]-[16]` carry descriptive topic labels rather than verbatim archived titles.
- Removed internal review codes from manuscript and changelog prose, stripped non-domain branding keywords from PDF metadata and `CITATION.cff`, removed release-date field from `CITATION.cff`, added `type: article`, added the 4-part Open Questions block, and aligned `Use of AI tools.` and `Acknowledgments.` headings.

## 1.0.2 — 2026-12-20
- Updated Theorem 2(d) per the post-release review of 20 December 2026 to state the complete equality range of each half-bound: with `h = d/2`, `U_cs(L, d, v)` is sharp on the entire interval `v in [v_2pt,R, h]`, attained uniquely by the three-point law on `{-a, 0, R}` with `a = v/h - R` and masses `{h/a, 1 - h/a - h/R, h/R}` (degenerating to the two-point wall law `{-y, R}` at `v = v_2pt,R`). Symmetrically, `W_cs` equals the exact feasible width if and only if `v >= max(v_2pt,L, v_2pt,R)`.
- Added the asymmetric equality-range witness `(L, R, d, v) = (2/5, 3/5, 1/5, 9/100)` with upper law `(1/3, 1/2, 1/6)` at `(-3/10, 0, 3/5)` (`mu_3 = 27/1000`), lower law `(1/4, 11/20, 1/5)` at `(-2/5, 0, 1/2)` (`mu_3 = 9/1000`), and exact width `9/500`.
- Credited the prior equality-range derivation in post-release review and the earlier dual proof in `doi:10.5281/zenodo.25423677` Theorem 1 (as recorded in post-release review).
- Clarified in Theorem 2(c) that the wall transition is not smooth: at `v = v_2pt,R`, the left derivative in `v` is `R`, the right derivative is `2R - 4v_2pt,R/d`, and the strict downward jump is `4v_2pt,R/d - R = R(2R + d)/(2R - d) > 0` (and symmetrically at the `L`-wall, or their sum when walls coincide).
- Extended `verify_mmv_cs_affine.py` from 13 to 15 exact rational checks (adding the 150-point equality-range sweep, asymmetric witness, and 60 wall derivative jump checks).

## 1.0.1 — 2026-12-20
- Corrected the interpretation of `min(W_cs, 2*B_rad)` and H74 v1.0.1's hybrid per post-release review: the numerical minimum is not a valid width upper bound over all feasible laws (reusing the post-release review counterexample at `(1/2, 1/2, 2/9, 7/108)` where actual width >= 1/27 > `2*B_rad`). Theorems 1 and 2 (`W_cs` and its dominance/boundary equalities) remain intact.
- Added Theorem 3 proving the exact gate `C = 2a^2/(b-a) >= R` for strictly interior two-point upper extremizers on `{-a, b}` (dual coefficient matching for sufficiency; exact moment-preserving three-point perturbation `{-x, z, R}` for necessity).
- Added the lower-wall neighborhood consequence: for `d < min(L, R)`, the exact feasible width equals `2*B_rad` on a nonempty interval adjoining `v = d^2` (as `C -> infinity`), so no valid upper bound can beat it strictly throughout that neighborhood.
- Extended `verify_mmv_cs_affine.py` from 11 to 13 exact rational checks (counterexample + both sides of Theorem 3's gate).

## 1.0.0 — 2026-12-20
- Initial release resolving the open question from H74 (`10.5281/zenodo.25426957`).
- Proved the elementary two-line Cauchy-Schwarz split envelope `U_cs(L, d, v)` with `w_min = max(d^2 R / (2(2R-d)), v - Rd/2)`.
- Proved exact recovery of H73 on `v >= v_2pt,R`, exact factorization `U_kc^high - U_cs = (v_2pt,R - v) * 2(w1 + v) / d >= 0`, unit-slope affine width law `W_cs = v - C(L, d)`, and exact attainment on all 60 two-point wall laws.
- Verified dominance on 1,230/1,230 benchmark grid points with strict HIGH_V improvement on 1,109/1,133 (97.9%) and peak gain 114/3125 (57.0% tighter than H73) at `(1/5, 4/15, 2/25)`.

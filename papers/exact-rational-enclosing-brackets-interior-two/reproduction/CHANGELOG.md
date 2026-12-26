# Changelog

## 1.0.1 (2026-12-22)
- Post-release review: corrected Theorem 2(1), its proof, Abstract, Corollary 1(3), and Table 1 row `LC_REF_BE` by adding the Cauchy--Schwarz lower bound $v \ge v_{\mathrm{2pt}}^L = L^2 d/(2L-d)$ whenever $d>L$; all 13 `LEFT_CLIPPED_D_GT_SL2` points satisfy the necessary cap $v \le d/2$, with 9 globally `[0,1]`-realizable (`EXCEEDS_V2PT_L`) and 4 globally infeasible (`REF_BELOW_EDGE`, $v < v_{\mathrm{2pt}}^L$).
- Post-release review: added hypothesis $d \le R$ to Theorem 1(1) (noting $d>R \implies v/d>d>R \implies b>R$), removed vacuous clause $2L \le d$, and added exact checks for `(9/10, 3/20, 27/1000)` and `(1/5, 4/15, 424/5625)` in `verify_mmv_extended.py` (now 11/11 checks).
- Metadata: set `CITATION.cff` `type: article`, removed `date-released`, and bumped version to `1.0.1`.

## 1.0.0 (2026-12-19)
- Initial complete manuscript and pure exact-rational verifier certifying the `BELOW_EDGE_INTERIOR_2PT` (228/233 feasible, 5/233 left-support-infeasible) and `LEFT_CLIPPED_D_GT_SL2` (13 points; 9/4 reflected split) regimes from the 1,230-point sweep of `doi:10.5281/zenodo.25417826`.

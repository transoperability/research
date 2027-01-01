# Changelog

## 1.0.1 — 2027-01-02
- Following post-release review, corrected the certification range claim in the Abstract, Theorem 1, Remark, and README: global optimality holds when the doubly pinned law is feasible (`p_1, p_2, p_3 > 0`, `0 < y_2 < R`) and `Q(-L) > 0` (equivalently `v < (d - LR(1+L))/R`), not on `v in (v_2pt^L, d/2]` alone. Added counterexample `(1/2, 1/3, 1/7)` (`Q(-L) = -171/196 < 0`, `mu_3 = -3/196 < 0`).
- Corrected the interpretation of `p_3 < 0` on `j = 3..6` to infeasibility of the doubly pinned law `{0, L + y_2, 1}` rather than unpinning from `x_1 = 0`.
- Corrected degree wording in body and verifier: `q(y)` is a piecewise-quadratic dual majorant whose slack `q(y) - y^3` is piecewise cubic.
- Added external citation to Krein and Nudel'man (1977) in Section 2 and Acknowledgements, a 3-line uniqueness proof in Theorem 1, closed-form factorizations (`alpha_1`, `y_2`, `p_3`, `Q(-L)`), and all 9 exact rational rows (`j = 7..15`, exact `p_2, p_3`) in Table 1.
- Upgraded `verify_mmv_lc_dual.py` with strict pocket filter (`S_L > 0 and D > S_L^2`), 4-point + coefficient identity checks, closed-form factorization checks, the `(1/2, 1/3, 1/7)` counterexample check, interior point count reporting (`1,170` of `1,230`), and fail-closed CLI parsing (`9/9` passed, `DIFF_BYTES=0`).

## 1.0.0 — 2026-12-19
- Initial complete manuscript and pure exact-rational primal-dual verifier establishing radical-free closed-form global optimality for the left-clipped three-point law `{0, mu + y_2, 1}`.

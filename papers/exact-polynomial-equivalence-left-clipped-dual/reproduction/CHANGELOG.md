# Changelog

## 1.0.1 — 2027-01-02

- Following post-release review, restricted the equivalence claim in the Abstract, Theorem 1, and Remark to the guarded rational domain `{(L, d, v) in Q^3 : L in (0, 1), d in (0, 2LR), v < LR}` (since `y_2 + L = 2L(LR - v)/(2LR - d) > 0` iff `v < LR`, satisfied by all feasible variances) and added the counterexample `(1/5, 4/15, 4/25)` where `y_2 = -L`, `Q(-L) = 0`, and `D - S_L^2 = -64/225`.
- Added explicit closed-form identities: `y_2 = L(d - 2v)/(2LR - d)`, `S_L = R(1 + 3L) - 2d > R^2 > 0`, `v_handoff(L, d) = d/R - L(1 + L)`, and `Q(-L) = 4LR(LR - v)(v_handoff - v)/(2LR - d)^2`.
- Closed Open Question 1 by proving `v_handoff > v_2pt^L` iff `d > L(1 + L)` (so `d_crit(L) = L(1 + L)`), proved `v_handoff < v_2pt^R < LR` on `0 < L < 1, 0 < d < 2LR`, and strengthened the one-third barrier to show `Q(-L) < 0` for all `L >= 1/3` with `y_2 < R` and `y_2 + L > 0`.
- Distinguished algebraic handoff equality from a feasible handoff of optima (requiring `L < 1/3`, `d > L(1 + L)`, and the primal hypotheses of the left-clipped paper), and clarified that `7/30` of the algebraic handoff sweep pairs lie in `(0, LR)`.
- Added missing definitions (`c_1 + c_2`, `c_1 - c_2`, `v_2pt^L`, `v_2pt^R`), citations to Karlin & Studden (1966), Krein & Nudel'man (1977), and the left-clipped three-point paper (`doi:10.5281/zenodo.25419230`), and corrected the `--negative` description (`SUMMARY PASSED=9 FAILED=2`, failing `SWEEP_ID_LIN_EXACT` and `SWEEP_ID_FULL_EXACT`).
- Upgraded `verify_mmv_handoff.py` with fail-closed CLI parsing and checks for closed forms, `d_crit = L(1 + L)`, the `L = 1/3` boundary, the `y_2 = -L` counterexample, and all 5 rows of Table 1 (`11/11` passed, byte-identical `-I -B` and `-O` outputs).

## 1.0.0 — 2026-12-19

- Initial release candidate establishing the exact polynomial identities linking `Q(-L)` and `D - S_L^2`, the handoff variance `v_handoff(L, d) = (C_0 - S_L^2)/K`, the `d`-independent contact deviation `y_2*(L) = L(1+L)/(1-L)`, and the one-third exclusion barrier `L < 1/3`.
- Added pure exact-rational verifier `verify_mmv_handoff.py` (`7/7` checks passed, `1,230/1,230` sweep points, `30/30` handoff pairs).
- Generated two-panel vector figure `fig1_handoff_curve.pdf` and compiled two-page A4 manuscript.

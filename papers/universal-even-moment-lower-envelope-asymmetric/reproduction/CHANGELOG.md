# Changelog

## 1.0.0 (21 December 2026)

- Established the exact feasible variance domain on asymmetric supports `[-L, M]` for `0 < L < M` and `0 < d < d_harm(L, M)`, including the high-density Cauchy-Schwarz variance floor `v_sat = L^2 d / (2L - d)` when `L <= d < d_harm(L, M)`.
- Proved the universal even-moment lower envelope `K_{2k}^{min}(L, M, d, v)` simultaneously for every integer `k >= 2` via exact piecewise-polynomial duality and algebraic telescoping factorizations.
- Proved the universal `C^1` second-order phase transition at `v = Ld` with exact factor-2 curvature doubling.
- Verified 40 primal-dual-closed-form witness triples (`k = 2, 3, 4, 5`) and 12 phase-transition curvature-doubling checks using pure standard-library `fractions.Fraction`.

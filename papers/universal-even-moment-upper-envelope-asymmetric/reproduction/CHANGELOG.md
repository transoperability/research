# Changelog

## 1.0.0 (21 December 2026)

- Established the confluent Newton divided-difference factorization `h_{n,a,b}(u) = (u - a)^2 (u - b) Q_{n-3}(u; a, b)` with strictly positive weighted complete-homogeneous quotient `Q_{n-3}(u; a, b)` for all integers `n >= 3`.
- Proved the closed-form global upper envelope `K_{2k}^{max}(L, M, d, v)` simultaneously for every integer `k >= 2` on `[-L, M]` (`0 < d < L < M`, `d^2 <= v <= v_hi`), showing that both the switching threshold `v_R = M^2 d / (2M - d)` and the unique maximizing three-point laws are completely independent of `k`.
- Verified 40 primal-dual equality checks (`10` tuples across `k = 2, 3, 4, 5`), exact factorizations, contact sets, convexity `h_+''(L) > 0`, and `C^0` continuity at `v_R` using pure standard-library `fractions.Fraction`.

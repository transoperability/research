# Changelog

## Version 1.0.0 (20 December 2026)
- Initial release establishing sharp global fourth-moment and kurtosis bounds over bounded zero-mean three-moment domains `Omega_M = {(d, v) : 0 < d < M, d^2 < v < M d}` via exact piecewise-quartic Chebyshev-Markov dual slacks.
- Proved global minimum `kappa_min = v^3 / d^2` (`Kurt_min = v / d^2`, independent of `M`) with unique symmetric three-point attainment on `{-v/d, 0, v/d}` (`gamma = 0`).
- Proved global maximum `kappa_max = v^2 + (M + c)^2 (v - d^2)` (`c = (Md - v)/(M - d)`) attained simultaneously on `{-M, -c, c, M}` across the exact skewness interval `[-gamma_crit, +gamma_crit]`.
- Proved the exact kurtosis gap factorization `Delta Kurt = M c (v - d^2) ((M + c) d + v) / (d^2 v^2) > 0` and strict suboptimality corollary for `|gamma| > gamma_crit`.
- Verified across 6 rational witnesses including non-unit scales `M = 2, 3, 5/2, 4` and the triple junction `(2M/3, M^2/2)`.

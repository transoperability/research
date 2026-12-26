# Changelog

## 1.0.0 (21 December 2026)

- Proved the exact three-phase threshold ordering `v_sat <= v_L < v_R < v_hi` across the high-density regime `L <= d < d_harm(L, M)`, with `v_sat = v_L` iff `d = L`.
- Solved the global upper envelope `K_{2k}^{max}(L, M, d, v)` simultaneously for every integer `k >= 2` across all three phases (`{-L, b, M}`, `{-a, a, M}`, `{-L, -a, M}`), proving complete `k`-invariance of both switching thresholds `v_L = d(L + M) - LM`, `v_R = M^2 d / (2M - d)` and all three unique extremal laws.
- Verified 40 primal-dual equality checks (`10` tuples across `k = 2, 3, 4, 5`), exact divided-difference factorizations, Phase I concavity (`h_-''(L) < 0`, `h_-'(L) >= 0`), Phase III convexity (`h_+''(L) > 0`), and `C^0` continuity at `v_L` and `v_R` (`8/8`) using pure standard-library `fractions.Fraction`.

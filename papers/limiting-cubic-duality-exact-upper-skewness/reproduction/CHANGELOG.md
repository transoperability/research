# Changelog

## 1.0.0 (21 December 2026)
- Proved that the lower boundary $b = b_{\min}(a,M) := a + 2a^2/M$ of the pinned-endpoint kurtosis minimizer domain is the exact upper-skewness wall $\gamma = \gamma_{\max}(d,v;M)$, certified by the $r \to +\infty$ piecewise-cubic slack limit $C_+(u) = (M-u)(u-b)^2$ and $C_-(u) = (u+a)^2(Mb^2/a^2 - u)$.
- Proved the exact cubic $u^2$-matching defect $(a+b)[2a^2 - M(b-a)]/a^2 > 0$ on the suboptimal wedge $a < b < b_{\min}(a,M)$ and exact two-point merger identities at $b = M$ ($M/3 \leq a < M/2$).
- Added exact rational verifier `verify_kurt_gmax_cubic.py` (standard library `fractions` and `sys` only, dual-mode `-I -B` / `-O` identical, `--negative` exits 1) and illustrative figure generator `raw/make_fig1.py`.

# Changelog

## 1.0.0 (20 December 2026)
- Initial release characterizing the exact interior three-point law Y_*^gamma under fixed (s, M, d, v, gamma) with explicit feasibility condition 4 d^2 v^3 <= 4 v^4 - d^2 gamma^2.
- Proved universal simultaneous minimization across the third-derivative-monotone cone G_conv2 (strictly increasing, convex second derivative), yielding exact skewness-adjusted sharp lower bounds for |Y|^p (p >= 3), third absolute moment v^2/d + d gamma^2/(4 v^2), and kurtosis v/d^2 + 3 gamma^2/(4 v^3).
- Proved sharp failure of universality in G_inc \ G_conv2 via exact rational four-point counterexample at (d, v, gamma) = (9/25, 81/200, 567/800) with g(u) = u^3 - (1/10) u^4 (gap -113/28000 < 0).
- Added pure standard-library exact rational verifier (verify_skew_cone_minimizer.py, 12/12 checks across 40 laws, 160 dual certificates, 5,440 evaluations) and vector Figure 1 (raw/make_fig1.py).

- Corrected factor-of-2 typo in Theorem 2 proof for the boundary case $g(u)=u^3$ ($a_3=(b-a)/(a+b)$, $a_2=4ab/(a+b)$, $h_+(u)=\frac{2a}{a+b}u(u-b)^2$, $h_-(u)=\frac{2b}{a+b}u(u-a)^2$).
- Clarified cone domain $[0,\max(s,M)]$ in the Abstract and removed redundant clause in Theorem 2 statement.

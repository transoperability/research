# Changelog

## Version 1.0.0

- Derived the closed-form logarithmic defect coefficients $b_k = (-1)^{k-1}/k - 1/(k+2)$ for all $k \ge 1$ directly from $1 - c(m) = (1 - \theta_*(m))^m(1 + m\theta_*(m))$, yielding $b_1 = 2/3$, $b_2 = -3/4$, $b_3 = 2/15$, and $b_4 = -5/12$, together with $a_1 = 2/3$ and $a_2 = -19/36$.
- Proved the exact higher-order mixed-regime exponent gap hierarchy $m_0\Delta\gamma(m_0) = -1 + c_3 m_0^{-1/2} + c_4 m_0^{-1} + O(m_0^{-3/2})$ with $c_3 = 2b_1 - 1 = 1/3$ (independent of $b_2$ and $b_3$) and $c_4 = 6b_2 + 3b_1 - 1 = -7/2$.
- Verified convergence of both $c_3(s)$ and $c_4(s)$ against exact 250-digit analytic derivatives at $s = \sqrt{m_0} \in \{20, 50, 100, 200, 400\}$.
- Added exact rational verifier `verify_higher_order_gap.py` (pure `fractions.Fraction` and `sys`, dual-mode deterministic, `--negative` self-test).
- Added two-panel Figure 1 (`raw/fig1_higher_order_gap.png`).

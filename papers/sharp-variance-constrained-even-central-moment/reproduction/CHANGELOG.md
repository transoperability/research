# Changelog

## 1.0.0 (22 December 2026)
- Initial release establishing the exact closed-form lower bound $M_{2k}^{\min}(L,d,v)$ for all even central moments ($k \ge 1$) under prescribed mean, mean absolute deviation, and variance $(L,d,v)$ in the feasible variance trapezoid $\mathcal{T}_L$.
- Proved simultaneous attainment across all $k \ge 1$ by the symmetric three-point law $\tau_{d,v}$ ($v \le Sd$) and the asymmetric three-point law $\alpha_{S,d,v}$ ($v > Sd$), joining $C^1$-smoothly at $v = Sd$.
- Added exact-rational verifier `verify_var_even_min.py` (`fractions`, `sys`), two-panel vector figure `fig1_var_even_min.pdf`, and deterministic source archive.

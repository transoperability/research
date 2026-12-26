# Changelog

## 1.0.1 (22 December 2026)
- Post-release review revision regenerating Figure 1 (left panel) and updating its caption so $H_4$ is solid on $[1/25, 16/175]$ and dotted (strict upper bound, $p_{\mathrm{same}} < 0$) on $(16/175, 1/10]$, while the exact upper envelope $H^*_4$ caps the feasible band there.
- Added the closed-form sharp bound $H^*_{2k}$ and its proof for the $p_{\mathrm{same}} < 0$ regime ($T^2 d/(2T-d) < v \le d/2$, $d < 2LR$).
- Replaced the "major portion" wording in the Abstract with the exact region $\max\{v_{\min}(L,d), d-LR\} \le v \le T^2 d/(2T-d)$.
- Updated Page 1 author/version metadata (`Version 1.0.1`, full ORCID URL, `Previous public version DOI: doi:10.5281/zenodo.25516780`), structured Section 4 into the four-part Open Questions format, and harmonized Acknowledgements and `Use of AI tools.`.
- Theorem 1, Corollary 1, Table 1, and `verify_hermite_even_max.py` are unchanged.

## 1.0.0 (22 December 2026)
- Initial release proving the universal Hermite quadratic upper bound $H_{2k}(L,d,v)$ for all even central moments ($k \ge 1$) under prescribed mean, mean absolute deviation, and variance $(L,d,v)$ in the feasible variance trapezoid $\mathcal{T}_L$ (with $d < T$).
- Established simultaneous exact attainment across all $k \ge 1$ on the entire symmetric trapezoid $\mathcal{T}_{1/2}$ (4-point symmetric law) and on the asymmetric region $\{c \le S,\ p_{\mathrm{same}} \ge 0\}$ (3-point law $\{-T,-c,c\}$).
- Added exact-rational verifier `verify_hermite_even_max.py` (`fractions`, `sys`), two-panel vector figure `fig1_hermite_even_max.pdf`, and deterministic source archive.

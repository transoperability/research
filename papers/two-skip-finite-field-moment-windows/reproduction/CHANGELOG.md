# Changelog

## Version 1.0.0 (2026-12-16)
- Extended finite-field moment windows from contiguous and single-skip regimes to two-skip gapped windows $M_{s,\widehat{r_1,r_2},m}(a)$.
- Proved the two-column Jacobi–Trudi Schur determinant identity and exact rank-nullity law $\operatorname{rank} M_{s,\widehat{r_1,r_2},m}(a_J) = m - 2 + \operatorname{rank} H_{r_1,r_2}(a_J)$, including rank-2 collapse witnesses.
- Derived the closed-form degree-$(m+1)$ dual-coordinate recovery polynomial $G_i(x)$ canceling both $x^{r_1}$ and $x^{r_2}$.
- Established the three-block minimum-weight separation dichotomy and verified 3,576 determinant/rank checks and 11,976 recoveries via AST 7-Zero pure-integer `verification/verify.py`.

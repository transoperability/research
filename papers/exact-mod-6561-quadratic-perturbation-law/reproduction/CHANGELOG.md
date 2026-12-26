# Changelog

## 1.0.0 (2026-12-19)
- Initial release lifting the exact quadratic perturbation law of the odd-cycle Luce-mixture Laurent series from modulo 2187 to modulo 6561.
- Proved exact degree-8 truncation of y(sigma)^2 (mod 6561) via S_9 = 194244099/256 and exact mod-9 quadratic residue q_9(sigma) = Q_9(sigma)^2 * gamma(sigma)^(-3) (mod 9).
- Established two-digit ternary splitting on the vanishing excess-5 branch q' == 1 (mod 3): v_3 = 7 (y_{3m+1} == 2187 * b_{floor(q'/9)}) for q' == 4 (mod 9), and v_3 >= 8 (y_{3m+1} == 0) for q' == 1 (mod 9), first instance q' = 1, m = 851.
- Standalone pure-Python verifier passes 23/23 exact checks with 3 negative mutation tests.

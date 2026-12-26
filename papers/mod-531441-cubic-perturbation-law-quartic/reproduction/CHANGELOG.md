# Changelog

## 1.0.0 (2026-12-19)
- Initial release lifting the exact 3-adic odd-cycle perturbation law from modulus 177147 (3^11) to 531441 (3^12).
- Proved the quartic barrier at 3^12: T_11..T_15 vanish modulo 531441 (v_3 = 12, 12, 13, 13, 14) and the first quartic correction carries factor 27^4 = 3^12 == 0 (mod 531441), delaying simultaneous activation to 3^13 = 1594323.
- Established the quadruply-vanishing splitting across 18 blocks q' = 27s+19 (0 <= s < 27, s mod 3 != 0) and verified the exact Lucas character law y_{3m+1} == 177147 * b_t (mod 531441) on q' = 243t+73 (0 <= t < 12, up to k = 6005869), resolving v_3(y_160018) = 11.
- Added standalone read-only verifier (48/48 PASS, 0.080 s, dual-mode DIFF=0, 3 mutations exit 1).

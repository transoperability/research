# Changelog

## 1.0.1 (2026-12-21)
- Post-release review corrections: (1) added the missing upper hypothesis $D < 9R^2(R-d)^2$ to Theorem 1 (equivalently $1 < t < 2$); (2) corrected the Table 1 last-column grid brackets for `WITNESS_A` and `WITNESS_B` from $[36/100, 37/100]$ to $[43/100, 11/25]$. All identities, theorems 3 and 4, remaining table values, figure, and verifier are unchanged.

## 1.0.0 (2026-12-19)
- Corrected Section 1 opening definition to full MAD `d = E|X - mu|` and exact two-point ceiling `v_2pt^R = R^2 d / (2R - d)`.
- Corrected Remark 2 two-point bound at `(L, d, v) = (1/5, 3/10, 1/8)` to `v_2pt^R = 48/325` (confirming `D = 63/125 > 289/625 = S_L^2`).
- Updated pure-`Fraction` verifier `v2ptR` definition accordingly, expanding verified strict-interior sweep from 49 to 238 cases (35/238 strict grid improvements `k_grid* < k_width*`, 238/238 exact minimality).

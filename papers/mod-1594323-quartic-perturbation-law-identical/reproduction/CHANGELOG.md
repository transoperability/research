# Changelog

## 1.0.3 (2026-12-24)
- **CRITICAL**: Corrected Table 1 caption to remove the unsupported all-$q'<3^{10}$ verification claim; explicitly marked rows $3^7$--$3^{12}$ as imported from prior notes and row $3^{13}$ as verified only on the tested blocks ($0\le t<18$ for $d_3=1$, $0\le t<6$ for $d_3=2$, plus witnesses $t=6,18$).
- **Theorem 1 proof**: Added the explicit truncation argument ($S_k\in\mathbb{Z}[1/2] \implies v_3(T_k)\ge k-1\ge 13$ for all $k\ge 14$, plus $v_3(T_{13})=13$).
- **Theorem 2 proof**: Added Lucas's digit lemma ($b_{3t}=b_t$, $b_{3t+1}=2b_t$, $b_{3t+2}=0$), separated the residue factor $(c_0,c_1,c_2)=(1,2,0)$ from $b_a$, and handled the $r=0$ boundary ($k=7<j$ for $j\ge 8$).
- **Figure 1 caption**: Qualified "in general" to "conjectured in general".
- **Self-contained definitions**: Added the exact Hensel recurrence defining $p_{0,k}, r_{0,k}, P_k, R_k, \rho_k, S_k$, and $y(\sigma)$ directly in Section 2.
- Added `https://www.transoperability.org/` to Page 1 and updated version/date metadata to 1.0.3 (24 December 2026). Verifier `verification/verify_mod1594323_quartic.py` and figure `paper/fig_mod1594323_quartic.pdf` are unchanged (byte-identical to v1.0.2).

## 1.0.2 (2026-12-22)
- Following post-release review, corrected Table 1 row $3^7 = 2187$ ($d_0 = 2$ vanishes to $v_3 \ge 7$; $d_0 = 0$ locks at $v_3 = 6$ only when $b_{\lfloor q'/3\rfloor} \ne 0$).
- Added the exact mod-$3$ Lucas-character side condition $b_{\lfloor q'/3^{i+1}\rfloor} \ne 0$ (and $b_{\lfloor s/9\rfloor} \ne 0$, $b_{\lfloor s/27\rfloor} \ne 0$) to Table 1 rows $3^8, 3^9, 3^{11}, 3^{12}, 3^{13}$, included $d_1 = 2$ among the vanishing digits for $3^8$, defined $b_n = \binom{2n}{n}\bmod 3$ and $q' = 19 + 27s$ in the Table 1 caption, and updated the Figure 1 image title accordingly.
- Corrected Open Questions item 2 to note that the cubic term does not vanish identically on $m \equiv 2 \pmod 3$ ($[\sigma^7]Q_3^3\gamma^{-5} \equiv 1 \pmod 3$), and restated the higher-order cancellation question based on $k < 2000$ computation.

## 1.0.1 (2026-12-22)
- Following post-release review, qualified the $v_3=12$ locking condition on the $d_3=2$ sub-branches $q'=243t+154$ and $q'=243t+235$ in the Abstract, Figure 1 caption, and Table 1 to note that locking requires both $t\equiv 0\pmod 3$ and $b_{\lfloor t/3\rfloor}\ne 0$ (no digit $2$ in the base-$3$ expansion of $\lfloor t/3\rfloor$).
- Extended `verification/verify_mod1594323_quartic.py` with Section 4d verifying non-locking witnesses $t=6$ ($b_2=0$, $q'=1612,1693$) and $t=18$ ($b_6=0$, $q'=4528,4609$): `56/56 PASS`, dual-mode `DIFF=0`, 3 mutations exit 1.
- Added standalone `Acknowledgments` section before `AI Disclosure`, set `Open Questions` as an unnumbered standalone section, and updated author website URLs to full `https://www.` form.

## 1.0.0 (2026-12-19)
- Lifted exact 3-adic perturbation law to modulus 3^13 = 1594323: T_11 == T_12 == 531441 (v_3 = 12), T_13..T_16 vanish (v_3 = 13, 13, 14, 16).
- Derived the exact Catalan-weighted quartic perturbation law; proved dropping the quartic term produces 35/120 mismatches (first at k=8) while including it gives 0/120.
- Proved unconditional identical excess-5 quartic cancellation t_4(9r+7) == 0 (mod 3) for all r >= 0.
- Verified 18 d_3=1 blocks q'=81t+46 (all v_3 >= 13, up to k=3,112,468) and 12 d_3=2 blocks q'=243t+154 / 243t+235 (up to k=3,171,517), resolving v_3(y_337165) = v_3(y_514312) = 12.
- Added standalone read-only verifier (52/52 PASS, 0.281 s, dual-mode DIFF=0, 3 mutations exit 1).

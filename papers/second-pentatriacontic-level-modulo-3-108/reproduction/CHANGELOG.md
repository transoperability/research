# Changelog

## 1.0.2 (2026-12-24)
- Corrected the binomial coefficient formula from $C_{m-1} 3^{3m-2}/2^{m-1}$ to $(-1)^{m-1} C_{m-1} 3^{3m-3}/2^{m-1}$ matching the exact expansion of $D = (y - \gamma)/27$.
- Updated $c_{28}, \dots, c_{35}$ (including $c_{35} \equiv 7 \cdot 3^{103} \pmod{3^{105}}$, $v_3 = 103$, unit part $\equiv 7 \pmod{9}$, unreduced unit part $\equiv 16 \pmod{27}$) and replaced Table 1 with truncation errors measured directly against $d_{\mathrm{direct}} = ((y - \gamma)/27) \bmod 3^{105}$ ($m_{\max} = 34$: $48/120$, split $(14,17,17)$, $\{103:36, 104:12\}$).
- Added explicit definitions of the quartic Hensel system for $S(\sigma)$, $\gamma(\sigma)$, $y(\sigma)$, $D(\sigma)$, $P_0^{(22)}$, $s_1^{(22)}$, $d_{22}$, and companion citation (`10.5281/zenodo.25541140`).
- Qualified terminal vanishing in Abstract and Table 2 ($T_{109} \equiv 0 \pmod{3^{108}}$, $q_{109} \equiv 0 \pmod{3^{105}}$, replacing $\infty$ with $\ge 108$ / $\ge 105$).
- Clarified Theorem 2 sum order ($52 + \dots + 64$ for $m = 34, \dots, 28$), scoped Zhao (2008) and Rosen (2013) to prime $p \ge 5$, added Legendre citation (GKP 1994), and explained "penultimate" in Abstract (1).
- Extended verifier from $100$ to $104$ checks with `T_div_27_all`, `54q_eq_T_all`, `y_minus_gamma_div_27_all`, `c_35_unreduced_unit_mod27`, direct `d_direct` comparison, and strict CLI parsing (`--mutate {1,2,3}`, `--negative`, exit `2` on invalid arguments).
- Updated Open Questions to 4-part format and added dual house URLs plus topical `pdfkeywords`.

## 1.0.0 (2026-12-22)
- Initial release establishing the second pentatriacontic level modulo $3^{108}$ ($M_D = 3^{105}$, range $0 \le k \le 119$).

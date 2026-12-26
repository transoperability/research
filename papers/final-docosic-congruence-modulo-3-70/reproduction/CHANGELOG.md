# Changelog

## 1.0.1 (2026-12-25)

- Replaced "division-free" with "unit-division" across the title, abstract, body, proposition, open questions, and metadata, and narrowed Proposition 1 to explicitly certify $P_0(B_{r+1}) \bmod 3^L$ and the coefficients of $X^0, X^1, X^2$ in $F_{r+1}(X)$ (documenting non-certified $t \geq 6$ truncation differences at $r_{\mathrm{start}}=7, L=75, d=12$ vs. $d=28$).
- Added the explicit monic quartic Hensel factorization, coefficient definitions ($y_k, \gamma_k, S_1, e_2, u_3(n!)$), the explanation of $h = 68, 69, 70$ as the three docosic levels with $c_{23}$ activating at $h = 71$, the $v_3(q_k) \geq k - 4$ vanishing note, and the $T_{71} \equiv T_{72} \equiv 0$ remark.
- Corrected Table 2 row $m = 58$ from $(\infty, 0)/(\infty, 0)$ to $(\ge 70, -)/(\ge 70, -)$, removed unverified speedup and machine-dependent runtime claims from the manuscript, narrowed the Rosen (2013) attribution, and cited Granville (1997) and Koblitz (1984) in Section 1.
- Added `T_div_27_all_k_2_to_119` and `B14_defect_mod_3p72` to the standalone verifier (now $70$ exact checks) plus strict CLI parsing (`--mutate {1,2,3}`, `--negative`, invalid flags exit `2`).
- Updated hyperref metadata (`pdftitle`, `pdfkeywords`), author website block (`transoperability.com` and `transoperability.org`), and removed `\nolinkurl` from page 1.

## 1.0.0 (2026-12-21)

- Completed the third and final level of the docosic window ($m = 22$) at precision $3^{70} = 2503155504993241601315571986085849$ ($M_D = 3^{67}$, active modulo $27$).
- Upgraded block parameter from $B = 3^{14}$ to $B = 3^{15} = 14348907$, raising the exactness ceiling $v_3(B S_1 - B^2 e_2)$ from $69$ to $74$.
- Verified $68$ exact checks across standard and `-O` Python modes with zero mismatches.

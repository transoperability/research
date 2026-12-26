# Changelog

## 1.0.1 (25 December 2026)
- Added complete validity proof for the three-point law $\omega_{S,d,v}$ ($d \ge S$ forced, $v \ge S^2 d/(2S-d)$, $w \in [S,T)$, nonnegativity of $p_T, p_w, p_S$, and exact moments).
- Extended $H_\phi$ explicitly to the wall-constrained region in Corollary 3, proving its upper-bound property, exact $C^0$ seam agreement, and strictness $W_\phi < H_\phi$ (resp. $W_\phi > H_\phi$) via the integral kernel identity for $P_{c,T}(S) - \phi(S)$.
- Expanded bibliography with classical Chebyshev--Markov--Krein / T-system sources (Karlin--Studden 1966, Krein--Nudelman 1977, Pinelis 2011), prior feasible-region paper (doi:10.5281/zenodo.25301385), third-moment envelope paper, and DOIs for H133--H135; scoped "remained open" to this research line.
- Tightened abstract quantifiers ($\lambda > 0$, $0 < \theta < 1/T$, reverse lower bound for $\theta > 0$), cleaned regularity wording and added Rolle clause in Step 1, separated Figure 1 residual vanishing labels, and updated Open Questions with the settled odd-moment upper bound ($\max \mathbb{E}[Y^5] = -9919/337500$ at the witness).
- Updated `verify_wall_general_c3.py` to reject unsupported CLI flags with exit status 2 and added the $d=S$ boundary case (`WALL_GEN_ATT=42/42`, `DUAL_ID=42/42`, `AUX_G_MONOTONE=35/35`, `SHORT_RES_POS=245/245`, `LONG_RES_POS=315/315`, `REVERSE_LOWER=7/7`, `SEAM_C0=12/12`).
- Metadata hygiene: topical `pdfkeywords`, concept DOI `10.5281/zenodo.25522909`, all three affiliation URLs, and standard `Use of AI tools.` disclosure lead-in.

## 1.0.0 (22 December 2026)
- Initial release proving universal wall-constrained $C^3$ duality via the auxiliary monotonicity identity $Sh'(S) = g(S) - g(w) = -\int_S^w t(2a_2 - \phi''(t))\,dt \le 0$.

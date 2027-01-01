# Changelog

## 1.0.1 — 2027-01-01
- Following a post-release review, separated Suleymanov's finite Luce-mixture model (arXiv:2612.24954v1) from this series' Laurent-tower construction and added self-series citations (Zenodo 25404958, 25407259, 25416527, 25418718) plus classical references (Lucas 1878, Wolstenholme 1862, Granville 1997).
- Added explicit definitions of $S_k$, $T_k$, $q_k = T_k/54$, $Q(\sigma)$, $y_k$, $d(\sigma)$, $d_3 = 1/2$, $P_B(0)$, $S_1$, $t_5$, $t_6$, and renamed the repunit index to $u_m = (3^m - 1)/2$ to avoid symbol collision.
- Fixed the pure-sextic window off-by-one in Open Question 2 (three-level window $3^{20}, 3^{21}, 3^{22}$; septic term enters at $3^{23}$) and updated Open Question 1 ($m = 9, 10$ exactness at $3^{22}, 3^{23}$).
- Scoped Theorem 2 to the finite checked range $1 \le r \le 100$ (moving the all-$r$ question to Open Question 4).
- Added the three-line block-evaluator proof sketch in Section 3, stated $O(B)$ precomputation followed by $O(\log_3 k)$ per query, noted the distinction from classical Wolstenholme's theorem ($p \ge 5$), and marked Table 2 rows $m = 4, 5, 6$ as reproducing earlier layers.
- Applied house formatting (A4, `.com`-only 4-line signature, Keywords, Key idea box, exact verbatim `Use of AI tools.` paragraph before References).

## 1.0.0 — 2026-12-19
- Initial archived release.

### Revision (post-release review, 2027-01-02)
- Corrected Section 3 (paragraph after Table 2) to state that the leading unit modulo 3 alternates 2,1,2,1 on both branches for m=4,5,6,7 while the full residues modulo 3^20 differ for m=4,5,6 and coincide at m=7 (both vanish at m=8), and switched u_6, u_7, u_8 consistently.
- Updated Open Question 3 to ask for a closed-form deduction of the 2,1,2,1 alternation and the m=7 coincidence of the two branches (removing the 'alternating split/re-convergence' wording).

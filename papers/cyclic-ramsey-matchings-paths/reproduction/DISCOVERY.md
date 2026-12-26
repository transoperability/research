# DISCOVERY — Exact $\rc(\NM_{2k}, \MP_\ell)$ for Two Infinite Families ($k=2$ and $\ell=3$)

Kucheriya–Petr–Yan (`arXiv:2611.08375v1`, Nov 2026) resolved 12 of 15 conjectures from Bašić et al. (2026), leaving Conjecture 4.32 ($\rc(\NM_{2k}, \MP_\ell) = k\ell - k + 1 - (\ell - 2)\mathbbm{1}\{2 \mid k\}$) at `Status: LB` (`Prop. 5.7`). We prove the matching upper bound for two full infinite families:

1. **All $\ell \ge 3$ at $k = 2$: $\rc(\NM_4, \MP_\ell) = \ell + 1$.**
   At $N = \ell + 1 \ge 4$, any two vertex-disjoint boundary edges $\{i, i+1\}, \{j, j+1\}$ are non-crossing and form a red $\NM_4$. Avoiding red $\NM_4$ forces all red boundary edges to pairwise intersect, hence to be contained in the two boundary edges incident to a single vertex $v$. Deleting $v$ leaves $N-1 = \ell$ vertices with all $\ell-1$ consecutive edges blue, forming a blue $\MP_\ell$.
2. **All $k \ge 1$ at $\ell = 3$: $\rc(\NM_{2k}, \MP_3) = 2k + (k \bmod 2)$.**
   Avoiding blue $\MP_3$ forces $\Delta(B) \le 1$ ($e(B) \le \lfloor N/2 \rfloor$), while avoiding red $\NM_{2k}$ forces $e(R) \le (k-1)N$ (`Prop. 5.2`).
   - For odd $k$ ($N = 2k + 1$): $(k-1)(2k+1) + k < \binom{2k+1}{2}$ (`nm2k_mp3_odd_edge_gap`).
   - For even $k$ ($N = 2k$): equality forces $e(R) = (k-1)N$ with $k-1$ red edges in every $E_i', F_i'$, yielding a $\bmod k$ sum contradiction since $k \nmid (k-1)k/2$ (`nm2k_mp3_even_parity_obstruction`).

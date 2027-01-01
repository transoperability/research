# Changelog

## 1.0.0 (January 1, 2027)
- Post-release review repairs (5 items): (1) Theorem 3 now defines witness systems $J$ and $Q(G,J)$ explicitly, distinguishes twin distance-2 neighbors $(2t-1)q-1$ from total degree $(2t-1)q+1$ in $T_{t,q}^2$, and updates proof wording; (2) corrected the three neighborhood-count bullets in the proof of Theorem 1 for $G_6^{**}(\nu)$; (3) accurately restated Open Problem (2) of `arXiv:2612.46373v1` in Section 1 and the Key idea box (removing the misattributed $\lceil \frac{3}{2}(tr+1)\rceil$ threshold); (4) narrowed Remark 2's conclusion about the $4$-cycle analogue $G_4^{**}(2)$; and (5) updated Open Questions 'Decisive step (target)' to reference the twin-subgraph degree $5q-1$ and the known upper bound $\operatorname{degen}\,Q(G,J)\le 3r$ for $t=3$. Verifier scripts are unchanged from `1.0.0`.

## 1.0.0 (January 1, 2027)
- Post-release review repairs: replaced raw label names of `arXiv:2612.46373v1` with printed numbers (`Theorem 1.5`, `Section 5`, `Lemma 2.5`) across `paper.tex` and the Lean file comment; removed rate-limit HTTP status wording from Section 1.
- Updated title, `pdftitle`, Key idea, and abstract to focus on Part A of Open Problem (1) (`G_6**(nu)` for `K_4`-minor-free graphs) and the `T_{t,q}` witness-degeneracy lower bound; converted the unproved bounded-treewidth degeneracy claim into an open Question, updated the last sentence of Theorem 2 (`T_{t,q}`), and removed the unproved diameter-threshold theorem (noting that Liu and Wu already establish the `(t+1)r+1` quadratic diameter bound after Corollary 4.5 of `arXiv:2612.46373v1`).
- Clarified that `m_r(G)` requires `R_k^r(G)` to be nonempty and connected for all `k >= k_0`, and that verifier items (iii) and (v) are not used as proof support.

## 1.0.0 (January 1, 2027)
- Initial release candidate manuscript addressing `arXiv:2612.46373v1` (*r-Hued Coloring Reconfiguration Graphs for Sparse Graph Classes*, L. Liu and B. Wu, December 29, 2026):
  - Theorem 1: Negative resolution of Open Problem (1), Part A via the explicit `K_4`-minor-free family `G_6**(nu)` (`6(nu+1)` vertices, `12nu+3` edges, frozen `(3nu+3, 2nu+1)`-coloring), proving `m_r(K) = floor(3r/2) + 3 = chi_r(K) + 2` for every odd `r >= 5`. Includes TikZ figure and `G_4**(2)` non-frozen contrast (`14` valid moves).
  - Theorem 2: Partial resolution of Open Problem (1), Part B proving `degen(Q(G, J)) <= (t-1)r + t` and `m_r(T_t) <= (t-1)r + t + 2 < tr + 2` for `t >= 3, r >= t + 1`.
  - Theorem 3: Lower-bound family `T_{t,q}` (`r = tq`) with twin square degree `(2t-1)q - 1`, bracketing the `t = 3` slope in `[5/3, 2]`.
  - Theorem 4: Lowered linear-diameter (`2((t-1)r+t)+2 < 2tr+2`) and quadratic-diameter (`3r+6` at `t=3`, `(t+1)r+1` at `t>=4`) thresholds for Open Problem (2).
  - Includes dual-mode pure-integer Python 3 verifier, byte-identical ISO C99 verifier, and bundled Lean 4 formalization.

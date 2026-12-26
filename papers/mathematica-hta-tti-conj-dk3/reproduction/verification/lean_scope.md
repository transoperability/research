# Lean 4 Verification Scope — `MATHEMATICA_HTA_TTI_CONJ_DK3`

STATUS: COMPLETE

- **File:** `verification/HtaTtiConjDk3.lean`
- **Axioms:** `[propext, Classical.choice, Quot.sound]` (`0 sorry`, `Init`-only, `-DwarningAsError=true`).
- **Formalized Theorems:**
  - `F_rec_eq_F6`, `F6_superadditive`, `F6_root_step`: exact closed-form and quadratic superadditivity / root-step inequalities for $F(n, s, k)$.
  - `universal_branch_top_k_majorization`: structural induction over arbitrary rooted trees `RTree` proving $\sum_{v \in S} \tilde{t}(v) \le F(n, s, k)$ for all $2s \le n$.
  - `alloc_300_bound`, `alloc_210_bound`, `alloc_111_bound`: full all-$n \ge 6$ upper bounds proving $\mathrm{top}_3 - \mathrm{bot}_3 \le D_3(P_n)$ across all three greedy allocations.

The replay pins Lean 4.35.0 through Elan. The integer allocation bounds follow the centroid reduction in the paper. The reduction from graph transmissions and the calculation of the path transmissions are proved in the paper.

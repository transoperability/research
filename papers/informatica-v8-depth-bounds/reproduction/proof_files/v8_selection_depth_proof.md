# Horizon-Truncated Kraft–Fussenegger–Gabow Selection Lower Bounds and Exact `R_{16}` Accounting

**Target:** `INFORMATICA-v8-16-selection` (`arXiv:2610.18740v1`, §4 `R_{16}` Figure 1, §5 Lemma 4, Theorems 5–6, Corollary 7, Proposition 8, Remark 9).  

---

## 1. Horizon-Truncated Tree Potential $\Upsilon_k(P, i; b)$ Beyond Proposition 8

Cremer (`arXiv:2610.18740v1` Proposition 8) proved that within the static down-set-additive family $\Psi_{F,G}(P) = |C(P)| + \sum_{L\in\mathcal{D}_{i-1}(P)} F(b_P(L)) + \sum_{A\in\mathcal{D}_i(P)} G(a_P(A))$ with $F(0)=G(0)=0$, the Fussenegger–Gabow combination $\Phi^*(P)$ ($F(t)=G(t)=2^t - t - 1$) is globally maximal. Moreover, Remark 9 proved that any pure leaf-count bound cannot certify $V_8(16) \ge 29$, because Cremer's 252-function 29-comparison algorithm unfolds into `248,381,440 < 2^28` syntactic leaves (`DepthWeightedSelectionLB.remark9_and_r16_arithmetic`).

To bypass the static Proposition 8 ceiling using depth/path structure, define for any finite comparison tree `t` solving poset `P` within depth `b` and horizon `k <= b` the truncated Kraft-weighted potential (`DepthWeightedSelectionLB.treeWeight`):
$$\mathrm{treeWeight}(\Phi, t, k) \;=\; \begin{cases} \Phi(P) & \text{if } k = 0, \\ 2^k & \text{if } k > 0 \text{ and } t = \mathrm{done}, \\ \mathrm{treeWeight}(\Phi, t_1, k-1) + \mathrm{treeWeight}(\Phi, t_2, k-1) & \text{if } k > 0 \text{ and } t = \mathrm{node}(t_1, t_2). \end{cases}$$

### Theorem (Horizon-Truncated Sandwich & Budget Guard — Formalized)
Under sub-additivity $\Phi(P) \le \Phi(P_1) + \Phi(P_2)$ (`Cremer Thm. 5`), leaf normalization $\Phi(Q) \le 1$, and remaining-budget validity $\Phi(Q) \le 2^r$, `DepthWeightedSelectionLB.treeWeight_sandwich` proves for **every** valid $b$-step decision tree `t` and horizon `k <= b`:
$$\Phi^*(P) \;\le\; \mathrm{treeWeight}(\Phi^*, t, k) \;\le\; 2^b.$$
Filtering every internal node at remaining depth $r$ by the necessary feasibility guard $\max(\lceil\log_2 \Phi^*(Q)\rceil, \mathrm{KEY}(Q)) \le r$ (and discarding dominated elements with $|\mathrm{succ}(u)| \ge n-i+1$ or $|\mathrm{pred}(u)| \ge i$) yields $\Upsilon_k(P, i; b) \le \mathrm{treeWeight}(\Phi^*, t, k) \le 2^b$: whenever $\Upsilon_k(P, i; b) > 2^b$, no $b$-comparison tree exists (`V_i(P) >= b + 1`).

### Separation Outside Proposition 8 (`E(7, 4)`)
- On `(E_7, 4)` (`V_4(7) = 10`), Cremer's static `Phi*(E_7, 4) = 420 < 512 = 2^9` and `KEY(E_7, 4) = 6 <= 9` yield only lower bound `9`.
- Static horizons `k = 1, 2, 3` give `460 < 488 < 504 < 512` (`e7_4_strict_horizon_chain`), whereas at `k = 4`, budget-guarded `Upsilon_4(E_7, 4; 9) = INF` (`232` memoized states, `< 0.5s`) **certifies `V_4(7) >= 10`**.
- Similarly on `(E_5, 3)` (`Phi*: 50 -> 52`) and `(E_6, 3)` (`140 -> 148 -> 152`), multi-step depth coupling strictly sharpens $\Phi^*$.

---

## 2. Exact `R_{16}` Accounting for `(16, 7)` and `(16, 8)`

Cremer's 15-comparison opening $R_{16}$ (`4` groups `{w_X < b_X, w_X < r_X < d_X}` plus `r_A < r_B < r_C < r_D`) has **exactly `781` down-sets total** ($\sum_{k=0}^4 4^k 3^{4-k} = 781$). Computing exact down-set statistics (`verify_v8_selection_v1.py`):
1. **`R_{16}` Calibration (`i = 7`, Figure 1(c)):** `|C| = 216`, `Phi* = 836` (`ceil_log2 = 10`), `KEY = 9`, `Upsilon_1 = 880`, `Upsilon_2 = 936`. Splitting `r_B < b_C` immediately drops `{w_A, r_D, d_D}` cleanly into `(13, 6)` (`|C| = 161`, `Phi* = 652`).
2. **Free Root Reduction for `i = 8` (`(R_{16}, 8) -> (14, 7)`):** Because `w_A` already has `9 >= 16 - 8 + 1` elements strictly above it and `d_D` already has `8 >= 8` elements strictly below it, `(R_{16}, 8)` reduces with **0 comparisons** to a `14`-element `(14, 7)` poset (`|D_6| = 63`, `|D_7| = 73`, `|C| = 262`) in which `b_A` is isolated!
3. **Exact `k = 1, 2` Horizon Bounds & Honest Gap on `(R_{16}, 8)`:** `Phi*(R_{16}, 8) = 1,161` (`ceil_log2 = 11`), `KEY = 9`, rising via `Upsilon_1 = 1,214` to `Upsilon_2 = 1,298` (`< 2^{13} = 8,192`). Horizon `k = 3, 4` hits an `8s` timeout in Python (`> 94,000` nodes), honestly leaving whether `(R_{16}, 8)` admits a `13`-comparison completion (`V_8(16) = 28` vs `29`) open at `k >= 3` while establishing the exact reduced `(14, 7)` benchmark target.

# Proof Certificate: Simultaneous `PAV` + `MES` Core Failure & Sharp `n = 3` Threshold

## 1. Definitions (Hare & Droop Core, `PAV`, `MES`, Priceability)
Given an approval profile $P = (A_1, \dots, A_n)$ over $m$ candidates $C$ and committee size $k$:
- **PAV score:** $\mathrm{PAV}(W) = \sum_{i=1}^n H_{|A_i \cap W|}$, where $H_r = \sum_{j=1}^r 1/j$.
- **Method of Equal Shares (`MES`):** Each voter begins with budget $b_i = 1$, target candidate price $p = n/k$, and each round selects an unselected candidate $c$ minimizing $\rho$ such that $\sum_{i : c \in A_i} \min(b_i, \rho) = p$ (stopping if no remaining candidate has total voter budget $\ge p$). Zero leftover budget (`rem = 0`) eliminates any Phragmén completion stage.
- **Hare / Droop core deviation:** A nonempty $T \subseteq C$ with $|T| \le k$ blocks $W$ in Hare core iff $|\{i : |A_i \cap T| > |A_i \cap W|\}| \ge |T| \cdot \frac{n}{k}$, and in Droop core iff $|\{i : |A_i \cap T| > |A_i \cap W|\}| > |T| \cdot \frac{n}{k+1}$.

## 2. Construction A — Simultaneous `PAV` and `MES` Core Failure (`Disjoint Marginal-Interval Gluing`)
1. **Compressed `Peters–Skowron Prop 4` Block `P_B*`:** For positive integers `(p, a1, a2, g3, n1', v32)` satisfying `a2 >= a1 + 1`, `g3 < a2`, `v32 * a2 = g3 * p`, `n1' + v32 < a1 * p`, and `2*n1' + g3*p >= 2*a2*p`, `kB = 2*a1 + g3`, `mB = kB + 2*a2`, and `nB = kB * p`, exact `MES` buys all `kB` candidates of `C1` (`rem = 0`, `C2` unbought and blocking both Hare and Droop core with support `2*n1' + n3 >= 2*a2*p > (2*a2)/(k+1) * n`).
2. **Tuned `Peters` Gadget `P_A*(u, t3, p)`:** Two coalitions of `g1 = (u+2)*p/2` voters approve `{0..u-1, u}` and `{0..u-1, u+1}`, plus `g3A = (t3-2)*p` voters on clique `C3` of size `t3` (`kA = u + t3`, `nA = kA * p`, `mA = u + 2 + t3`). Removing one `C3` seat loses `((t3-2)/t3)*p` in `PAV`, whereas adding `u` or `u+1` gains `((u+2)/(2u+2))*p`. Choosing `t3` so `(u+2)/(2u+2) < mg_B(kB)/p` and `mg_B(kB+1)/p < (t3-2)/t3` forces the disjoint union `P_A* \sqcup P_B*` to attain a **strict unique optimal seat split** `(kA, kB)` for global `PAV`, with unique `A`-component selection `W_A* = {0..u-1} \cup C3`. Thus EVERY global `PAV` winner fails Hare & Droop core via `T_A = {0..u+1}` (`sup = (u+2)*p = |T_A| * p`), while EVERY `MES` tie-breaking outcome (`rem = 0`, zero cross-class ties) buys `C_A \setminus \{u, u+1\} \cup C1_B` (or fails equally on `C2_B`) with `C2_B` blocking both Hare and Droop core.
3. **Instantiated Witnesses:**
   - **Smallest `k, m`:** `(n=130, k=26, m=38, p=5)`, gap `1/42`, `sup(T_A)=20 >= 20` (`Droop > 520/27`), `sup(C2)=50 >= 50` (`Droop > 1300/27`).
   - **Smallest `n`:** `(n=66, k=33, m=51, p=2)`, gap `1/70`, `sup(T_A)=6 >= 6`, `sup(C2)=32 >= 32`.
   - Further witnesses: `(87, 29, 43, p=3)` and `(90, 30, 44, p=3)`.

## 3. Construction B — Sharp `n = 3` Threshold (`k <= 11` Impossible vs `k = 12` Unique Global `PAV`)
- **`k = 12, m = 14, n = 3` Witness & Infinite Even Family:** `v0: {0..5, 12}`, `v1: {0..5, 13}`, `v2: {6..11}`. Over all `C(14, 12) = 91` committees, `W = {0..11}` strictly uniquely maximizes `PAV` (`147/20`, gap `1/42`) and is blocked by `T = {0..5, 12, 13}` (`sup = 2 >= 2` Hare, `> 24/13` Droop). Replacing `{0..5}` and `{6..11}` by size-`r` blocks yields a unique/failed `PAV` family for every even `k = 2r >= 12` (`m = 2r+2`, blocker size `r+2 <= floor(4r/3)`).
- **Exact Sharpness `k <= 11`:** For `|N_T| = 1`, no 1-swap `PAV` committee fails Hare core for any `k`: `u_0 <= floor(k/3)-1` cannot hold with `1/u_1 + 1/u_2 <= 2/(k-u_0) < 1/(u_0+1)`. For `|N_T| = 2`, exhaustive `Fraction` check across all valid `(u_0, u_1, u_2)` and 7 candidate types proves no strict 1-swap `PAV` committee on `n=3` fails Hare core for any `k in {2..11}` (arbitrary `m`).
- **Tie-dependent `n = 3, k = 9, m = 17` `MES` witness:** Clone-first tie yields `u = [6, 6, 3]` Pareto-dominated by `T = {8..16}` (`u = [7, 7, 4]`, `sup = 3 >= 3`), whereas reverse tie gives `u = [6, 6, 5]` in Hare core.

# Strict Exponential Improvement for Reticulation-Visible Phylogenetic Networks (`d(N) < (35/2)^{(n-1)/3}`)

**Target:** `RV_NETWORK_EXP_35_2` (`arXiv:2612.00047v1`, Miquel Pons Viver, 27 Nov 2026)  
**Main Theorem:** For every binary reticulation-visible (RV) phylogenetic network $N$ with $n \ge 2$ labelled leaves,
$$d(N) < \left(\frac{35}{2}\right)^{(n-1)/3} \approx 2.5962470509^{n-1}.$$
Consequently, in `Theorem 6.3` of `arXiv:2612.00047v1`, the uniform term $\lceil 18^{(n-1)/3}\rceil - 1$ (`18^{1/3} \approx 2.6207413942`) is strictly tightened to $\lceil (35/2)^{(n-1)/3}\rceil - 1$ for all $n \ge 5$, reducing the peak upper bound from `47 -> 45` (`n=5`), `123 -> 117` (`n=6`), `323 -> 306` (`n=7`), `849 -> 795` (`n=8`), ..., `1,889,567 -> 1,641,308` (`n=16`), and saving $\approx 24.6\%$ already at $n = 20$.

---

## 1. Why Pons Viver's `18^{1/3}` Barrier Occurred

In `arXiv:2612.00047v1` Section 2, reducing parallel arcs if needed gives a simple binary RV network $N'$ with the same display set (`d(N) = d(N')`) and $r' \le r$, normalized skeleton $H$ (`\kappa` external reticulations joining distinct components), and $t$ local components $v$ with external/ordinary port counts $(a_v, b_v)$ satisfying $b_v \ge 1$, $a_v + b_v \ge 2$, $\sum_v a_v = 2\kappa$, $m := n - 1 = \kappa + \sum_v (b_v - 1) = \sum_v m_v$ where $m_v := a_v/2 + b_v - 1$.

Decoupling **every** external reticulation (`Lemma 2.1`) gave $d(N) \le \prod_v (2^{a_v/2} \mathbb{E}F_v)$, whose local decoupled base $(2^{a_v/2}\mathbb{E}F_v)^{1/m_v}$ equals:
- $(3, 1)$: $\mathbb{E}F = 3/2$, base $18^{1/3} = 2.620741\dots$
- $(4, 1)$: $\mathbb{E}F = 27/16$, base $(27/4)^{1/2} = 2.598076\dots$
- Every $(a, b) \notin \{(3, 1), (4, 1)\}$: strictly below $(5,1)$ at $2.537121\dots < (35/2)^{1/3} = 2.596247\dots$!

## 2. Structural Proof via Partial Star-Cluster Decoupling

1. **Super-threshold set & conflict multigraph:** Define $V_{34} = \{v \in V(H) : (a_v, b_v) \in \{(3,1), (4,1)\}\}$ and let $G[V_{34}]$ be the undirected multigraph on $V_{34}$ whose edges are external reticulations with both parents in $V_{34}$.
2. **Vertex-disjoint star partition of `G[V_{34}]`:** In any connected component $C$ of $G[V_{34}]$ with $|C| \ge 2$, pick a spanning tree $T_C$ ($\Delta(T_C) \le 4$). Root $T_C$ at an arbitrary $\rho$. Repeatedly pick a vertex $p$ of maximum depth having $\ge 1$ leaf child $C(p)$:
   - If $p = \rho$, $\{p\} \cup C(p)$ is a star $K_{1, s}$ ($1 \le s \le 4$).
   - If $p \neq \rho$ and its parent $q$ has another neighbor outside $\{p\} \cup C(p)$, delete $\{p\} \cup C(p)$ as a star $K_{1, s}$ ($1 \le s \le 3$), leaving $|V(T')| \ge 2$.
   - Otherwise $q = \rho$ has unique child $p$, so $T_C = \{q, p\} \cup C(p)$ is a single star $K_{1, 1+|C(p)|}$ centered at $p$ ($2 \le s \le 4$).
3. **Attachment of isolated `V_{34}` vertices:** Let $I \subseteq V_{34}$ be the isolated vertices of $G[V_{34}]$ ($|C|=1$). Every $u \in I$ sends all $a_u \in \{3, 4\}$ external reticulation arcs to $V \setminus V_{34}$. (If $V = V_{34}$, $I = \emptyset$ automatically.) Assign each $u \in I$ to one external neighbor $w(u) \in V \setminus V_{34}$ along a distinct reticulation $e_u = (u, w(u))$. Setting $C(w) = \{u \in I : w(u) = w\}$ gives $|C(w)| \le a_w$ because each $e_u$ consumes a distinct external port at $w$.
4. **Partial Decoupling (`Lemma 2.1`):** All clusters $Q$ (either stars $K_{1, s}$ in $G[V_{34}]$ or $\{w\} \cup C(w)$ for $w \in V \setminus V_{34}$) are vertex-disjoint and each holds a spanning star of internal edges $E(Q)$. Decoupling all external reticulations outside $E^* = \bigsqcup_Q E(Q)$ one at a time preserves monotonicity (`decoupling_step_nonneg`), giving
   $$d(N) \le \prod_Q \left( 2^{\kappa_Q} \mathbb{E}\!\left[\prod_{v \in Q} f_v\right] \right), \qquad \kappa_Q := \frac{1}{2}\sum_{v \in Q} a_v.$$
5. **Infinite Tail (`a + 2(b - 1) >= 6`):** With constant $f_w \le 2^b$ and all $c_3 + c_4 \le a$ neighbors decoupled (`a_0 = a - c_3 - c_4`), clearing denominators yields exact contractions $r_0 = 16/35 < r_4 = 12397455648/26891200000 < r_3 = 746496/1500625 < 1/2$ and $64 \cdot r_3^6 < 1$ (`tail_cluster_bound_universal` in Lean 4).
6. **Finite Cluster Core (`23 + 54 = 77` exact certificates):**
   - All `23` `V_{34}` stars `K_{1, s}` satisfy `<= (35/2)^{m_Q / 3}` (`v34_stars_all_certified`), strictly except at the single case `Q = K_{1,1}` of `(3,1)-(3,1)` where `2^3 \cdot (35/16) = 35/2`.
   - All `54` small-box non-`V_{34}` clusters (`a + 2(b-1) <= 5`, `(a,b) \notin \{(3,1),(4,1)\}`, `0 <= c_3 + c_4 <= a`) are strictly below `(35/2)^{m_Q / 3}` (`small_box_all_strict`).
7. **Strictness (`<`):** If any cluster fails strictness, every component in $N$ is `(3,1)` paired into `(3,1)-(3,1)` `K_{1,1}` clusters with $f_v(S) = 1 + \mathbf{1}_{\{|S|\ge 2\}}$, so $t = 2m/3$ is even ($t \ge 2$). Each `K_{1,1}` has $4$ external incidences not in $E^*$. Thus at least one external reticulation $R \notin E^*$ remains (if $t = 2$, $2$ parallel reticulations between the two vertices; if $t \ge 4$, any inter-cluster or parallel reticulation outside $E^*$). Decoupling all reticulations outside $E^* \cup \{R\}$ first and decoupling $R$ last finds a positive-probability assignment of the remaining incidences where both endpoint clusters satisfy $A_1 - A_0 \ge 1 > 0$ and $B_1 - B_0 \ge 1 > 0$, giving a strict increase (`decoupling_step_strict`).

## 3. Exact Verification Summary

- **Lean 4 (`Init`-only, `-DwarningAsError=true`, `0 sorryAx`):** `RvNetworkExp35.lean` compiles clean and certifies `decoupling_step_nonneg`, `decoupling_step_strict`, `tail_cluster_bound_universal`, `v34_stars_all_certified`, `small_box_all_strict`, `k11_33_exact_eq`, `thm63_improvement_n5`, `thm63_improvement_n6`.
- **Zero-float, zero-assert Python (`verify_rv_exp35.py`):** Passes `15/15` checks (`fails=0`, `v34_stars=23`, `small_box=54`, `tail_grid=3196`, `posctrl=5`, `negctrl=4`), reproducing exact `Theorem 6.3` improvements (`47->45`, `123->117`, `323->306`, `849->795`, ..., `1889567->1641308`) and exact 3-regular multigraph sums (`Theta3=16`, `K4=272`, `Ladder2=272`, `K33=4480`, `Prism=4480`).
- **Open Front:** Whether the true asymptotic exponential supremum of $d(N)^{1/(n-1)}$ over all binary RV networks equals $(35/2)^{1/3} \approx 2.596247$, lies near $2.54506$ (cubic multigraphs of `(3,1)`), or reaches $\le 2.50$ under global DAG + visibility constraints remains open (`C4 OPEN`).

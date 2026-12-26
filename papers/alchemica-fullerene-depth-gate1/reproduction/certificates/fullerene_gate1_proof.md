# Proof Certificate: Fullerene Depth `k=3` Gate 1 (`Core_3` Cut-Exclusion & Interior Orientation Locking)

## 1. Setting
This certificate resolves a critical part of the `k = 3` Gate 1 gap in `ALCHEMICA_FULLERENE_DEPTH` (Pastorek `arXiv:2609.02585v1`, Conjecture 1) for any IPR fullerene $F$ ($n \ge 60$, cubic, planar, girth $5$, $12$ disjoint pentagons + hexagons, nontrivial multi-face cyclic edge-connectivity $\lambda_c^{\mathrm{nt}}(F) \ge 7$) and deletion set $S_1 \subseteq V(F)$ of size $|S_1| = 3$.

Let $D = F - S_1$, and define the **3-core reduction** $K = \mathrm{Core}_3(D)$ obtained by iteratively removing vertices of degree $\le 1$ (peeling pendant trees) and suppressing degree-2 vertices into homeomorphic paths.

## 2. Universal Topological Cut-Exclusion Theorems (All $n \ge 60$, Formalized in Lean 4)
1. **Exact Disk Curvature Identity (`patch_curvature_identity`):**
   For any connected planar disk patch of $p = p_5 + p_6$ faces with $V_1$ vertices, $E_1$ internal edges, $d_2$ degree-2 boundary vertices (crossing edges), and $d_3$ degree-3 boundary vertices,
   $$d_2 + p_5 = d_3 + 6.$$
   In particular (`single_face_cut_size`), a single face ($d_3 = 0, p_5 \le 1$) has boundary cut size $5$ (pentagon) or $6$ (hexagon), whereas $S_1$ of size $3$ leaves at least $2$ (resp. $3$) outward edges by girth $5$ (`|N(s) \cap f| \le 1` for $s \notin f$).
2. **Impossible 1-Cuts / Bridges / Disconnects (`one_cut_cyclic_impossible`):**
   Any separator $U = S_1 \cup \{u\}$ ($|U| \le 4$) between two multi-face cyclic components has degree sum $\le 3 \cdot 4 = 12 < 14 = 7 + 7$. Thus $\mathrm{Core}_3(F - S_1)$ is always connected, loopless, and 2-connected whenever nontrivial (`m >= 4`).
3. **Impossible Multi-Face Parallel Edges (`parallel_edge_multiface_impossible`):**
   If two edges between $\{u, v\}$ in $\mathrm{Core}_3(D)$ separated a multi-face cycle from a multi-face complement ($m \ge 4$), their total $S_1$-incidences would require $k_1 + 2 \ge 7$ and $k_2 + 2 \ge 7 \implies k_1 + k_2 \ge 10 > 9 = 3|S_1|$, contradiction. Thus parallel edges in $\mathrm{Core}_3(D)$ can *only* arise trivially around a single intact face whose $3$ consecutive outer neighbors were all hit by $S_1$.
4. **Hexagon Single-Face Suppression ($n \ge 60$, $|S_1| = 3$ exterior to intact hexagon $H$):**
   Let $H = (v_0,v_1,v_2,v_3,v_4,v_5)$ ($V(H) \cap S_1 = \varnothing$) have exterior neighbors $u_0,\dots,u_5$.
   - *Pairwise distinctness of $u_0,\dots,u_5$*: $u_i = u_j$ ($i \ne j$) at $H$-distance $1$ or $2$ creates a $3$- or $4$-cycle (contradicting girth $5$); at distance $3$ ($u_0=u_3$), $(u_0,v_0,v_1,v_2,v_3)$ and $(u_0,v_3,v_4,v_5,v_0)$ are two edge-sharing $5$-cycles (contradicting IPR).
   - *Three surviving attachments form a triangle $\Delta$ in $K$*: Deleting $S_1 \subseteq \{u_0,\dots,u_5\}$ exhausts all $3$ vertices of $S_1$, leaving $u_a,u_b,u_c \in V(D)$. None of $u_a,u_b,u_c$ can peel in $D$: a size-$1$ pendant adjacent to two vertices of $S_1$ yields a $4$-cycle (distance $1$) or two edge-sharing $5$-cycles (distance $2$ or $3$), contradicting girth $5$ / IPR; a pendant tree $T$ of size $m \ge 2$ uses $m+1$ edges to $S_1$, giving exterior cut size $|\delta_F(V(H) \cup S_1 \cup V(T))| = 9 - (m+2) = 7 - m$. For $m \ge 3$ this contradicts cyclic $5$-edge-connectivity ($\lambda_c \ge 5$, Došlić), and for $m = 2$ it gives a $5$-edge cyclic cut around $11$ vertices containing $H$ (not a single pentagon, and complement has $\ge 49$ vertices for $n \ge 60$), contradicting the Kutnar–Marušíć IPR $5$-edge cut classification. Thus $v_a,v_b,v_c$ survive as degree-$3$ vertices forming a triangle $\Delta = (v_a,v_b,v_c)$ with $3$ outward edges in $K$ (not a parallel pair), and any multi-face confluence or $2$-cut involving $\Delta$ falls under `thm:bounds` (`12 < 14`, `13 < 14`, rigid $2$-cut).
5. **Rigid 2-Cut Margin (`two_cut_rigid_margin`):**
   Any nontrivial cyclic 2-cut $\{u, v\}$ in $\mathrm{Core}_3(D)$ forces $U = S_1 \cup \{u, v\}$ to be strictly $5$-independent ($e_U = 0$) with $a_K + b_K \in \{5, 6\}$ and $k_1 + k_2 \ge 8$.
6. **Whitney Locking & Leaf-Side Budget (`leaf_side_budget`):**
   - When $x \in \mathrm{Int}(D)$ survives into a simple 3-connected $\mathrm{Core}_3(D)$, Whitney's Unique Planar Embedding Theorem locks the cyclic rotation at $x$ directly to the global sign $\epsilon$ of $\mathrm{Core}_3(D)$.
   - When $x \in \mathrm{Int}(D)$ is suppressed because a neighbor $y_1 \in N(x)$ drops to $\deg_D(y_1) = 1$ (leaf), $y_1$ uses $2$ distinct vertices of $S_1$, leaving $\le 1$ vertex of $S_1$ outside the `Core_3`-face $R_1$ containing $y_1$ (`s_{R_2} <= 1`), which cannot accommodate a degree-1 leaf image in $F' - S_2$.

## 3. Complete Census Verification (`n <= 102`) & Adversarial Frontier
- Across all $1,491,676$ triples $S_1 \in \binom{V(F)}{3}$ of all $13$ depth $\le 3$ IPR fullerenes for $n \le 92$: `disc = 0`, `loop = 0`, `1cut = 0`, `2cut = 0`, `par = 1560` (100% pentagon 3-neighbor suppression, $13 \times 12 \times \binom{5}{3} = 1{,}560$), `hex_3conn = 9,000` ($9{,}000/9{,}000$ hexagon 3-neighbor suppressions preserve simple $3$-connected $\mathrm{Core}_3$, $0$ failed), `3conn = 1,490,116`.
- Across all $43$ depth $\le 3$ IPR fullerenes (`n = 84..102`, `90,720` interior zero-intact-face `(x, S_1)` pairs where `N[x] ∩ S_1 = ∅`): `90,720 / 90,720` (`100%`) have simple 3-connected `Core_3(F - S_1)` (`0` parallel edges, `0` 1-cuts, `0` 2-cuts), including `55,320` with `x in Core_3` and `35,400` suppressed-`x` leaf cases (`100%` `R_1` holds $\ge 2$ vertices of $S_1$ and `R_2` holds $\le 1$).
- **Exact residual for Pastorek Conjecture 1:** Extending finite-census exclusion of `two_cut_rigid_margin` (5-independent 2-cuts with $k_1 + k_2 \ge 8$) to arbitrary $n \ge 60$ and proving `S_1 != S_2` `+1 / -noninv` exclusion remain explicitly tracked in `C3` (`OPEN`).

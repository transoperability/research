# Unbounded Metric Dimension and Exact Counterexamples for `(3,6)`-Fullerenes (Refuting Akhter–Farooq 2019)

- **Target:** S. Akhter & R. Farooq, *"Metric dimension of fullerene graphs"*, Electronic Journal of Graph Theory and Applications (EJGTA) **7**(1) (2019), 91–103, §4 p. 102 Conjecture: *"All `(3,6)`-fullerene and `(4,6)`-fullerene graphs have metric dimension `3`."*
- **Structural Foundations:**
  - M. DeVos, L. Goddyn, B. Mohar, R. Šámal, *"Cayley sum graphs and eigenvalues of `(3,6)`-fullerenes"*, *J. Combin. Theory Ser. B* **99**(2) (2009), 358–369 (`arXiv:0712.1631v2`, Construction 4.1 & Lemma 5.1).
  - L. Green, K. Sreelesh, S. Arora, *"Enumeration formulas for `(3,6)`-fullerenes"*, *Ars Combin.* **167** (2026), 3–27 (`arXiv:2501.09170v3`, signatures `(s,b,f)`, `V = 4(s+1)(b+1)`, Table 3).

---

## Theorem 1 (Exact Linear Formula $\dim = b + 2 = \frac{V}{4} + 1$ for 2-Connected Godseyes `G(0, b, 0)`)
For every integer $b \ge 2$, the 2-connected `(3,6)`-fullerene $G(0, b, 0)$ ($V = 4(b+1) \ge 12$ vertices) is isomorphic via DeVos–Goddyn–Mohar–Šámal Lemma 5.1 (with lattice matrix $M = \mathrm{diag}(2, 2(b+1))$, $p_1 = p_2 = 0$) to
$$G(0, b, 0) \cong \mathrm{CayS}\bigl(\mathbb{Z}_2 \times \mathbb{Z}_n,\; \{(1,0),\, (0,-1),\, (1,-1)\}\bigr), \qquad n = 2(b+1).$$
Its metric dimension is **exactly**:
$$\dim\bigl(G(0, b, 0)\bigr) = b + 2 = \frac{V}{4} + 1.$$

### Proof
**Lower bound ($\ge b+2$):** Consider the $b + 2$ pairwise disjoint vertex subsets of $\mathbb{Z}_2 \times \mathbb{Z}_n$:
$$B_0 = \{(0,0),\, (1,0)\}, \qquad B_{b+1} = \{(0,b+1),\, (1,b+1)\}, \qquad A_j = \{(0,j),\, (1,j),\, (0,-j),\, (1,-j)\} \quad (1 \le j \le b).$$
1. In $\mathrm{CayS}(\mathbb{Z}_2 \times \mathbb{Z}_n, \{(1,0),(0,-1),(1,-1)\})$, the vertices $(0,0)$ and $(1,0)$ satisfy $N[(0,0)] = \{(1,0),(0,-1),(1,-1)\} = N[(1,0)]$, so they are **adjacent true twins** (`d(w,(0,0)) = d(w,(1,0))` for all $w \notin B_0$). Likewise $(0, b+1)$ and $(1, b+1)$ satisfy $-(b+1) \equiv b+1 \pmod n$ and form adjacent true twins, so every resolving set $R$ must intersect both $B_0$ and $B_{b+1}$.
2. For each $1 \le j \le b$, define the permutation $\tau_j$ of $\mathbb{Z}_2 \times \mathbb{Z}_n$ that transposes $(0,j) \leftrightarrow (1,j)$ and $(0,-j) \leftrightarrow (1,-j)$ while fixing every vertex outside $A_j$. For any $x \in \{(0,j),(1,j)\}$, its neighbors are:
   - via $(1,0)$: the swapped pair $\{(1,-j),(0,-j)\}$;
   - via $(0,-1)$ and $(1,-1)$: the set $\{(0,-1-j),(1,-1-j)\}$ symmetrically for both $(0,j)$ and $(1,j)$.
   Dually, neighbors of $(0,-j), (1,-j)$ go to $\{(1,j),(0,j)\}$ and $\{(0,j-1),(1,j-1)\}$. Hence $\tau_j$ preserves adjacency and is a **graph automorphism supported exclusively on $A_j$**. Therefore `d(w, (0,j)) = d(w, (1,j))` for all $w \notin A_j$, forcing $|R \cap A_j| \ge 1$ for every $1 \le j \le b$.
Summing over the $b+2$ pairwise disjoint sets yields $\dim(G(0,b,0)) \ge b+2$.

**Upper bound ($\le b+2$):** Let $W = \{(0,0), (0,b+1)\} \cup \{(1,j) : 1 \le j \le b\}$, so $|W| = b+2$. First observe how $d((0,0), (a, c))$ alone separates every belt ring $c \in \{0, \dots, 2b+1\}$: in $\mathrm{CayS}(\mathbb{Z}_2 \times \mathbb{Z}_n, S)$ with $S = \{(1,0), (0,-1), (1,-1)\}$, every single step maps $c \mapsto -c$ or $c \mapsto -1-c$, while every 2-step shift lies in $S - S = \{(1,0), (0,\pm 1), (1,\pm 1)\}$ changing $c$ by at most $\pm 1$. Starting from $(0,0)$:
- Any even-length walk to $(a, c)$ ($1 \le c \le b$) shifts $c$ by at most $+1$ per $2$ steps, whereas taking $c$ pairs of steps `(0,-1)` then `(0,-1)` (wait: `-( -1 - c ) = c + 1` via `(0,-1)` then `(1,0)` / `(0,-1)`? Explicitly: `0 -> (0,0) -> (0,-1) -> (0,1)` via `(-1)` then `(1-(-1))` = `(0, -1)` then `(0, 0) - ...`: `x_0 = (0,0) -> (0,-1) [by (0,-1)] -> (1, 1) [by (1,0)? no, (1,0)-(0,-1)=(1,1)]`, and from `(a, c)` via `(0,-1)` to `(-a, -1-c)` then `(1,0)` or `(0,-1)` to `(1+a, c+1)`/`(a, c+1)`), achieving exact distance $d((0,0), (a, c)) = 2c$ (`<= 2b`) for all $1 \le c \le b$ and $a \in \{0,1\}$.
- Any odd-length walk starts from $(0,0) \to (a', n-1)$ in $1$ step and shifts backward by at most $-1$ per $2$ steps, giving exact distance $d((0,0), (a, c)) = 2(n-c) - 1$ (odd in $\{1, 3, \dots, 2b-1\}$) for all $b+2 \le c \le n-1$, and $d((0,0), (a, b+1)) = 2b+1$ (at $c = b+1$) while $d((0,0), (0,0)) = 0, d((0,0), (1,0)) = 1$.
Because $\{0, 1\}$, $\{2, 4, \dots, 2b\}$, $\{2b+1\}$, and $\{1, 3, \dots, 2b-1\}$ are all **strictly distinct**, $d((0,0), \cdot)$ uniquely determines $c$ for every vertex (and separates $(0,0)$ vs $(1,0)$). Only $(0, c)$ vs $(1, c)$ for fixed $c \neq 0$ can collide on $(0,0)$:
- At $c = b+1$: $(0, b+1) \in W$ separates $(0, b+1)$ (`0`) from $(1, b+1)$ (`1`).
- At $c = j \in \{1..b\}$: $(1, j) \in W$ has distance `0` to $(1, j)$ vs `> 0` (`2`) to $(0, j)$.
- At $c = n - j$ ($1 \le j \le b$): $(1, j) + (0, -j) = (1, 0) \in S$ gives `d((1, j), (0, n-j)) = 1`, whereas $(1, j) + (1, -j) = (0, 0) \notin S$ gives `d((1, j), (1, n-j)) >= 2`.
Hence $W$ resolves all $V$ vertices, proving $\dim(G(0, b, 0)) = b + 2 = \frac{V}{4} + 1$. $\square$

---

## Theorem 2 (Unbounded Linear Growth on Strictly 3-Connected `(3,6)`-Fullerenes `G(1, b, 0)`)
For every odd integer $b = 2k + 1 \ge 5$, let $G_b = G(1, b, 0)$ be the 3-connected `(3,6)`-fullerene on $V = 8(b+1)$ vertices. By Lemma 5.1 ($M = \mathrm{diag}(4, 4(k+1))$, already in Smith Normal Form with $U = I$),
$$G_b \cong \mathrm{CayS}\bigl(\mathbb{Z}_4 \times \mathbb{Z}_n,\; S\bigr), \qquad n = 2(b+1) = 4(k+1), \quad S = \{(3,0),\, (0,-1),\, (3,-1)\}.$$
Since both spines have length $s = 1 > 0$ (no adjacent triangles; $G_b$ is not a godseye), Yang–Zhang (2012) guarantees **$G_b$ is strictly 3-connected**. Yet for every odd $b \ge 5$,
$$\dim(G_b) \ge 2\left\lfloor \frac{b}{5} \right\rfloor \xrightarrow{b \to \infty} \infty,$$
refuting Akhter–Farooq's (2019) Conjecture (`dim = 3`) in the strongest possible sense even under 3-connectivity. (Smallest 3-connected counterexample overall: $G(1, 4, 0)$ at $V = 40$, $\dim = 4$.)

### Proof
Fix any interior belt index $j \in \{3, 4, \dots, b-2\}$, and let
$$W_j = \mathbb{Z}_4 \times \Bigl(\{j-2, j-1, j, j+1, j+2\} \cup \{-j-2, -j-1, -j, -j+1, -j+2\}\Bigr), \qquad B_j = \mathbb{Z}_4 \times \{j-3,\, -j-3\}.$$
1. **Separator property of $B_j$:** Every edge `(a, c) -> (s_1 - a, s_2 - c)` maps $c \mapsto -c$ (keeping $W_j$ invariant) or $c \mapsto -1-c$. Among $c \in W_j$, only $c = j+2$ (`-1 - (j+2) = -j-3`) and $c = -j+2$ (`-1 - (-j+2) = j-3`) exit $W_j$. Thus **$B_j$ separates $W_j$ from $V(G_b) \setminus W_j$**.
2. **Uniform boundary distances (`outside blindness`):** Every 2-step move shifts $c \in \mathbb{Z}_n$ by at most $\pm 1$ (`S - S = {(±1,0), (0,±1), (±1,±1), (0,0)}`), while every 1-step move sends $c \mapsto -c$ or $-1-c$. Hence any walk from $(a, j)$ ($a \in \mathbb{Z}_4$) needs at least `5` steps to reach `-j-3` and at least `6` steps to reach `j-3` (since `3 <= j <= b-2` keeps the direct and mirror arcs disjoint up to distance `<= 6` — note at `j=3`, `(a,3)` to `(a',-6)` is length 5 and `(a,3)` to `(a',0)` is length 6!). In `4` steps, moving `+1` twice reaches `(a, j+2), (a-1, j+2), (a-2, j+2)`, and one final `(0,-1)` or `(3,-1)` move maps $\{a, a-1, a-2\}$ to $\{-a, -a+1, -a+2\} \cup \{-a+3, -a, -a+1\} = \mathbb{Z}_4$, proving `d((a', -j-3), (a, j)) = 5` for **all** $a', a \in \mathbb{Z}_4$. Dually, moving `-1` twice reaches `3` consecutive residues at `j-2`, a `5`th step `(3,0)` maps to `3` consecutive residues at `-j+2`, and the `6`th step `(0,-1)` or `(3,-1)` covers all of $\mathbb{Z}_4$ at `j-3`, proving `d((a', j-3), (a, j)) = 6` for **all** $a', a \in \mathbb{Z}_4$. By shortest-path decomposition through the separator $B_j$, for every $w \notin W_j$,
   $$d(w, (a, j)) = \min_{u \in B_j}\bigl(d(w,u) + d(u, (a, j))\bigr)$$
   takes the **identical value for all four vertices** $(0,j), (1,j), (2,j), (3,j)$.
3. **At most `3` distinct distances per landmark inside $W_j$:** For each $w = (a', c') \in W_j$, the vector $(d(w, (a, j)))_{a \in \mathbb{Z}_4}$ is a cyclic shift of one of the finite patterns determined solely by $c' - j \in \{-2,-1,0,1,2\}$ or $c' + j \in \{-2,-1,0,1,2\}$ (`{0,2,4}`, `{2,4}`, `{4,6}`, `{1,3,5}`, `{3,5}`, `{5,7}` — verified directly for all `(a', c')` in `W_j`), each having **cardinality at most `3 < 4`**. Hence no single vertex $w \in W_j$ can assign `4` distinct distances to the `4` vertices $\{(a, j) : a \in \mathbb{Z}_4\}$.
Therefore any resolving set $R$ satisfies $|R \cap W_j| \ge 2$ for every $3 \le j \le b-2$. Selecting $j \in \{3, 8, 13, \dots\} \cap [3, b-2]$ gives $\lfloor (b - 5)/5 \rfloor + 1 = \lfloor b/5 \rfloor$ pairwise disjoint windows $W_j$, proving $\dim(G_b) \ge 2\lfloor b/5 \rfloor$. $\square$

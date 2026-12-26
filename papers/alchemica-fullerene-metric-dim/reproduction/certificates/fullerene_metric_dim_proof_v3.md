# Unbounded Metric Dimension and Exact Counterexamples for `(3,6)`-Fullerenes (Refuting Akhter–Farooq 2019) — v3 (repaired after an independent audit)

- **Target:** S. Akhter & R. Farooq, *"Metric dimension of fullerene graphs"*, Electronic Journal of Graph Theory and Applications (EJGTA) **7**(1) (2019), 91–103, §4 p. 102 Conjecture: *"All `(3,6)`-fullerene and `(4,6)`-fullerene graphs have metric dimension `3`."*
- **Structural Foundations:**
  - M. DeVos, L. Goddyn, B. Mohar, R. Šámal, *"Cayley sum graphs and eigenvalues of `(3,6)`-fullerenes"*, *J. Combin. Theory Ser. B* **99**(2) (2009), 358–369 (`arXiv:0712.1631v2`, Construction 4.1 & Lemma 5.1).
  - L. Green, K. Sreelesh, S. Arora, *"Enumeration formulas for `(3,6)`-fullerenes"*, *Ars Combin.* **167** (2026), 3–27 (`arXiv:2501.09170v3`, signatures `(s,b,f)`, `V = 4(s+1)(b+1)`, Table 3).
- **Revision v3 Note (incorporating an independent audit):**
  1. Resolves the Theorem 1 distance-`1` collision between `(1,0)` and `(0,-1), (1,-1)` from `(0,0)` via exact distances `(2, 1, 3)` to landmark `(1,1)` (`b >= 2`).
  2. Replaces the finite computer-checked case list in Theorem 2 (`|d(w, W_j)| <= 3`) with a self-contained elementary analytical proof via monotone belt coordinates, label-shift rule across two-choice boundaries, and 2-step round-trip label shifts.
  3. Explicitly clarifies that Akhter–Farooq (§1, §4) and Green–Sreelesh–Arora (§1–2) define fullerenes to be **3-connected**, so Theorem 2 (`G(1,b,0)`, odd `b >= 5`) and `G(1,4,0)` (`V=40`, `dim=4`) directly refute the `(3,6)` half of the conjecture, while Theorem 1 (`G(0,b,0)`) characterizes the broader 2-connected class; `(4,6)`-fullerenes and global literature priority remain `OPEN`.

---

## Common Belt Coordinates and Monotone Label-Shift Lemma

Let $n = 2(b+1)$ and take $m = 2$ for $G(0,b,0)$ or $m = 4$ for $G(1,b,0)$ ($b \ge 2$ for $m=2$, odd $b \ge 5$ for $m=4$). Setting rotation centers on lattice points in DeVos–Goddyn–Mohar–Šámal Construction 4.1 / Lemma 5.1 with $M = \operatorname{diag}(m, n)$ and offset $0$ gives
$$G \cong \operatorname{CayS}\bigl(\mathbb{Z}_m \times \mathbb{Z}_n,\; S\bigr), \qquad S = \{(-1,0),\, (0,-1),\, (-1,-1)\} \equiv \{(m-1,0),\, (0,-1),\, (m-1,-1)\}.$$
Order the second coordinate $\mathbb{Z}_n$ into belt positions $p = 0, 1, \dots, 2b+1$ along the sequence
$$0,\, -1,\, 1,\, -2,\, 2,\, \dots,\, -b,\, b,\, b+1,$$
and re-index the first coordinate $a \in \mathbb{Z}_m$ at position $p$ by the alternating label
$$x = \begin{cases} a \pmod m & \text{if } p \text{ is even}, \\ -1 - a \pmod m & \text{if } p \text{ is odd}. \end{cases}$$
In these coordinates, every right-moving edge from an even position $p \to p+1$ transitions labels by $x \mapsto x$ or $x \mapsto x - 1 \pmod m$ (a **two-choice boundary**), whereas every right-moving edge from an odd position $p \to p+1$ transitions rigidly by $x \mapsto x \pmod m$ (a **single-choice boundary**); leftward steps use the inverse moves, and each end position $p = 0$ and $p = 2b+1$ has internal matching edges $a \mapsto -1-a$ (shifting alternating labels at position $0$ or $2b+1$).
Consequently, if a monotone path across belt positions crosses $r \ge 0$ two-choice boundaries, the reachable destination labels from starting label $x_0$ are precisely $\{x_0 \pm s : s \in \{0, \dots, r\}\}$ (the sum of $r$ binary residues), giving at least $\min(m, r+1)$ distinct reachable labels in minimum belt distance.

---

## Theorem 1 (Exact Formula $\dim(G(0, b, 0)) = b + 2 = \frac{V}{4} + 1$ for 2-Connected Godseyes)

For every integer $b \ge 2$, $G(0, b, 0) \cong \operatorname{CayS}(\mathbb{Z}_2 \times \mathbb{Z}_{2(b+1)}, S)$ on $V = 4(b+1) \ge 12$ vertices satisfies
$$\dim\bigl(G(0, b, 0)\bigr) = b + 2 = \frac{V}{4} + 1.$$

### Proof
**Lower bound ($\ge b+2$):** Consider the $b+2$ pairwise disjoint subsets
$$B_0 = \{(0,0), (1,0)\}, \qquad B_{b+1} = \{(0,b+1), (1,b+1)\}, \qquad A_j = \{(0,j), (1,j), (0,-j), (1,-j)\} \quad (1 \le j \le b).$$
1. Both vertices in $B_0$ have identical closed neighborhood $\{(0,0), (1,0), (0,-1), (1,-1)\}$, and likewise both vertices in $B_{b+1}$ (`-(b+1) \equiv b+1 \pmod n`) have identical closed neighborhoods. Thus every resolving set $R$ meets both $B_0$ and $B_{b+1}$.
2. For each $1 \le j \le b$, simultaneously transposing the first coordinate on $\{(0,\pm j), (1,\pm j)\}$ while fixing $V \setminus A_j$ preserves the one-to-one edges across the rigid boundaries and preserves the complete bipartite $K_{2,2}$ two-choice matchings between positions $\pm j$ and $\mp j - 1$. Hence this transposition is a graph automorphism supported on $A_j$, forcing $|R \cap A_j| \ge 1$.
Summing over the $b+2$ disjoint sets yields $\dim(G(0,b,0)) \ge b+2$.

**Upper bound ($\le b+2$):** Let $W = \{(0,0), (0,b+1)\} \cup \{(1,j) : 1 \le j \le b\}$, so $|W| = b+2$.
- **Belt separation from $(0,0)$:** From $(0,0)$ ($p=0$), the very first boundary $p=0 \to 1$ is a two-choice boundary reaching both labels at $p=1$; hence for every $p > 0$, the minimum distance from $(0,0)$ to BOTH vertices at belt position $p$ equals $p$.
- **Resolving same-distance pairs:**
  - At distance $1$ from $(0,0)$, the three vertices $(1,0)$ (at $p=0$), $(0,-1)$ (at $p=1$), and $(1,-1)$ (at $p=1$) all have distance $1$ to $(0,0)$. Landmark $(1,1) \in W$ separates all three by distances **`2`, `1`, and `3`** respectively: $(0,-1)+(1,1)=(1,0) \in S$ gives $d((1,1),(0,-1))=1$; $(1,0)$ shares neighbor $(0,-1)$ with $(1,1)$ while $(1,0)+(1,1)=(0,1)\notin S$ gives $d((1,1),(1,0))=2$; and for $b \ge 2$ ($n \ge 6$, $-2 \not\equiv 0, 1 \pmod n$), neighbors of $(1,1)$ and $(1,-1)$ are disjoint while $(1,-1) \to (1,0) \to (0,-1) \to (1,1)$ has length $3$, so $d((1,1),(1,-1))=3$ (equivalently, reaching $(1,-1)$ from $(1,1)$ in two steps would require crossing from $p=2$ to $p=1$ in two steps, which is impossible without bouncing at an even boundary).
  - For every $p \ge 2$ ($c \in \{j : 1 \le j \le b\}$ or $c = b+1$ or $c = -j : 2 \le j \le b$): if $c = j$ or $c = b+1$, the designated landmark at that position separates its two vertices (`0` vs `2`); if $c = -j$ ($1 \le j \le b$), $(1,j) \in W$ is adjacent to $(0,-j)$ (`(1,j)+(0,-j)=(1,0) \in S`, distance `1`) and non-adjacent to $(1,-j)$ (`(1,j)+(1,-j)=(0,0) \notin S`, distance `>= 2`).
Hence $W$ resolves all $V$ vertices, proving $\dim(G(0,b,0)) = b+2 = V/4 + 1$. $\square$

---

## Theorem 2 (Unbounded Linear Growth on Strictly 3-Connected `(3,6)`-Fullerenes `G(1, b, 0)`)

For every odd integer $b \ge 5$, $G(1, b, 0) \cong \operatorname{CayS}(\mathbb{Z}_4 \times \mathbb{Z}_{2(b+1)}, S)$ on $V = 8(b+1)$ vertices is strictly 3-connected and satisfies
$$\dim\bigl(G(1, b, 0)\bigr) \ge 2\left\lfloor \frac{b}{5} \right\rfloor \xrightarrow{b \to \infty} \infty.$$
(Smallest 3-connected counterexample overall: $G(1,4,0)$ on $V = 40$ vertices with $\dim = 4$.)

### Proof
1. **Strict 3-connectivity (direct proof for $m=4$):** Between consecutive belt positions $2i, 2i+1$, the two matchings form an $8$-cycle, and adjacent $8$-cycles are joined by a $4$-edge matching. Deleting any two vertices leaves at least two intact edges across every boundary: if the two deleted vertices lie in different $8$-cycles each remains connected; if both lie in the same $8$-cycle, any remaining vertex in an interior $8$-cycle attaches to an intact neighboring $8$-cycle, while at an end $8$-cycle ($i=0$ or $b$) an isolated outer vertex can occur only if both inner-side neighbors were deleted, leaving the end's internal matching edge intact to connect it to a surviving outer vertex. Hence $G(1,b,0)$ is 3-connected.
2. **Outside blindness of width-4 separator windows:** Fix any interior even position $p = 2j$ with $3 \le j \le b - 2$ (so $p \in [6, 2b-4]$). Let the center quartet be $C_p = \{(a, j) : a \in \mathbb{Z}_4\}$, the window be the belt positions $W_j = [p-5, p+4]$, and its separator boundary be the positions $\{p-6, p+5\}$ (`0 <= p-6` and `p+5 <= 2b+1`). Every path exiting $W_j$ must cross either position $p-6$ or position $p+5$.
   Along monotone paths from center position $p$ to left boundary $p-6$ (`6` steps, crossing two-choice boundaries at $p-1 \to p-2$, $p-3 \to p-4$, $p-5 \to p-6$) and to right boundary $p+5$ (`5` steps, crossing two-choice boundaries at $p \to p+1$, $p+2 \to p+3$, $p+4 \to p+5$), there are **exactly $3$ two-choice boundaries** in each direction. By the Monotone Label-Shift Lemma (`r = 3`, `min(4, 3+1) = 4`), every vertex in $C_p$ reaches **every** vertex of position $p-6$ in exact minimum distance `6` and **every** vertex of position $p+5$ in exact minimum distance `5`. Therefore every external vertex $w \notin W_j$ satisfies
   $$d(w, u) = \min\bigl(d(w, p-6) + 6,\; d(w, p+5) + 5\bigr)$$
   identically for all four vertices $u \in C_p$. Thus no vertex outside $W_j$ separates any pair in $C_p$.
3. **No single vertex inside $W_j$ resolves $C_p$:** Consider any vertex $w \in W_j$:
   - **Case 1 ($w$ at position $q \notin \{p, p-1\}$):** Any shortest monotone path from $q$ to center position $p$ crosses at least one two-choice boundary (`r >= 1`), reaching at least $\min(4, r+1) \ge 2$ distinct vertices of $C_p$ at the minimum distance `|p - q|`. Thus the vector $(d(w, u))_{u \in C_p}$ assumes at most $3 < 4$ distinct values.
   - **Case 2 ($w$ at position $p$ or $p-1$):** Let its starting alternating label be $x$ (`base_dist = 0` if $q = p$, `1` if $q = p-1$). Stepping back-and-forth once across the two-choice boundary $p \to p+1$ immediately to the right of $p$ (taking one right step `(x -> x)` or `(x -> x-1)` and one left step `(x -> x)` or `(x -> x+1)`) reaches **both** labels $x - 1$ and $x + 1 \pmod 4$ at position $p$ in `base_dist + 2` steps. Because $p \in [6, 2b-4]$ ($j \ge 3$, $b - j \ge 2$), the total distance `<= 3` is strictly too short to reach either end of the fullerene (`0` or `2b+1`, distance `>= 5` out and back) and apply an end internal matching, and one step alone changes parity of $p$. Hence the two center vertices at $p$ with alternating labels $x - 1$ and $x + 1$ lie at the exact equal distance `base_dist + 2` from $w$.
   Therefore no single landmark $w \in W_j$ resolves all four vertices of $C_p$, forcing $|R \cap W_j| \ge 2$.
4. **Linear lower bound:** Choosing indices $j \in \{3, 8, 13, \dots\} \cap [3, b-2]$ yields $\lfloor (b - 5)/5 \rfloor + 1 = \lfloor b/5 \rfloor$ pairwise disjoint windows $W_j$, proving $\dim(G(1,b,0)) \ge 2\lfloor b/5 \rfloor$. $\square$

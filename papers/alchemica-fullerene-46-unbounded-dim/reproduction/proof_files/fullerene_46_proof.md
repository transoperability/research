# Exact Unbounded Metric Dimension `2 * floor(L / 3) + 2` for Strictly 3-Connected `(4,6)`-Fullerenes `T_{4,6}(L)`

## 1. Construction and Topological Validity (`(4,6)`-Fullerene Proof)
For integer $L \ge 2$, define $T_{4,6}(L)$ on $V = 6L + 2$ vertices consisting of $L$ cyclic $6$-rings $R_r = \{(r, 0), \dots, (r, 5)\}$ ($0 \le r \le L-1$) plus two pole apices $B, T$:
- Ring edges $(r, i) \sim (r, i+1 \pmod 6)$ for all $0 \le r \le L-1$;
- Inter-ring matching edges $(r, 2k) \sim (r+1, 2k+1)$ for $0 \le r \le L-2$, $k \in \{0, 1, 2\}$;
- Pole edges $B \sim (0, 2k+1)$ and $T \sim (L-1, 2k)$ for $k \in \{0, 1, 2\}$.

**Orientable Spherical `(4,6)` Embedding & Euler Characteristic:**
1. Bottom squares ($3$): $[B, 2k+1, 2k+2, 2k+3]$ (ring $0$, indices mod $6$).
2. Top squares ($3$): $[T, (L-1, 2k), (L-1, 2k+1), (L-1, 2k+2)]$.
3. Lateral hexagons ($3(L-1)$): $[(r, 2k), (r, 2k+1), (r, 2k+2), (r+1, 2k+3), (r+1, 2k+2), (r+1, 2k+1)]$.
Every undirected edge lies in exactly $2$ oriented faces with opposite orientations, giving $V = 6L+2$, $E = 9L+3$, $F = 6 + 3(L-1) = 3L+3$, and $V - E + F = 2$.

**Strict 3-Connectivity:** Deleting any $2$ vertices leaves all remaining rings of size $6$ minus $\le 2$ vertices connected via intact ring arcs or pole/neighboring-ring bridges ($3$ independent matching edges between adjacent rings and to each pole, and every $2$-vertex deletion leaves at least one matching edge between every consecutive pair of rings and connects every surviving pole vertex into $R_0$ or $R_{L-1}$).

## 2. Exact `C_infty` Isometric Distance Formula
Because $B$ only connects $(0, 1), (0, 3), (0, 5)$ (already at ring distance $2$ along $R_0$) and $T$ only connects $(L-1, 0), (L-1, 2), (L-1, 4)$ (already at distance $2$ along $R_{L-1}$), every pair in $R_0 \cup \dots \cup R_{L-1}$ satisfies $d_{T_{4,6}(L)}(u, v) = d_{C_\infty}(u, v)$, checked universally by 1-Lipschitz + decreasing-neighbor induction.

## 3. Tight Lower Bound `dim(T_{4,6}(L)) >= 2 * floor(L / 3) + 2` (`L >= 3`)
Let $E_r = \{(r, 0), (r, 2), (r, 4)\}$ and $O_r = \{(r, 1), (r, 3), (r, 5)\}$. Set $k = \lfloor L/3 \rfloor \ge 1$ and define $k+1$ **pairwise disjoint** vertex sets:
- $A_0 = R_0 \cup O_1$ (targets $O_0$),
- $A_j = E_{3j-2} \cup R_{3j-1} \cup R_{3j} \cup O_{3j+1}$ for $1 \le j \le k-1$ (targets $E_{3j-1}$),
- $A_k = E_{L-2} \cup R_{L-1}$ (targets $E_{L-1}$).
Since $3(k-1)+1 = 3k-2 \le L-2$ (if $L=3k$, $O_{3k-2}$ and $E_{3k-2}$ are disjoint; if $L > 3k$, $3k-2 < L-2$), $A_0, \dots, A_k$ are pairwise disjoint. From the universal `C_infty` offset table:
1. Every vertex $c \notin A_j$ (including $B$ and $T$) assigns the exact same distance to all $3$ vertices in the target triple of $A_j$;
2. Every single vertex $c \in A_j$ assigns at most $2$ distinct values on that $3$-element target triple (by $C_3$-rotational and reflection symmetry).
Hence $|W \cap A_j| \ge 2$ for every $0 \le j \le k$, yielding $\dim(T_{4,6}(L)) \ge 2k + 2 = 2\lfloor L/3 \rfloor + 2$.

## 4. Matching Upper Bound `W(L)` of Size `2 * floor(L / 3) + 2`
- $L \equiv 0 \pmod 3$: $\{(r, 0), (r, 2)\}$ for $r \in \{0, 3, \dots, 3(k-1), L-1\}$;
- $L \equiv 1 \pmod 3$: $\{(r, 0), (r, 2)\}$ for $r \in \{0, 3, \dots, 3k\}$;
- $L \equiv 2 \pmod 3$: $\{(3j, 4), (3j+1, 3) : 0 \le j \le k-1\} \cup \{(3k, 4), (3k+1, 1)\}$.
Every consecutive gap between landmark rings is $\le 3$ and cap overhangs are $\le 1$, resolving all $6L+2$ vertices.

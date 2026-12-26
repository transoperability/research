# Proof Certificate: Universal MFHG Ceiling (`|C| <= 3`) & Symmetric Complexity Collapse

## 1. Theorem 1 — Complement-Involution Bipartition Sum Identity (`ALL n >= 2, ALL W in R^{n x n}`)
Let $N = \{0, \dots, n-1\}$ ($n \ge 2$) and let $W = (w_{ij})_{i,j \in N}$ be any valuation matrix with entries in a linearly ordered abelian group $(G, +, 0, <)$ (including $\mathbb{Z}, \mathbb{Q}, \mathbb{R}$, symmetric or directed, arbitrary signs).
For each coalition $C \ni i$:
$$u_i^{\mathrm{MFHG}}(C) = \begin{cases} 0 & |C| = 1, \\ \frac{1}{|C| - 1}\sum_{j \in C \setminus \{i\}} w_{ij} & |C| \ge 2. \end{cases}$$
Let $S_i := \sum_{j \neq i} w_{ij} = (n-1) u_i^{\mathrm{MFHG}}(N)$ and define centered entries $a_{ij} := S_i - (n-1) w_{ij}$ for $j \neq i$. Then $\sum_{j \neq i} a_{ij} = (n-1)S_i - (n-1)S_i = 0$ unconditionally, and for every $C \ni i$ with $|C| \ge 2$:
$$\mathrm{sgn}\big(u_i^{\mathrm{MFHG}}(N) - u_i^{\mathrm{MFHG}}(C)\big) = \mathrm{sgn}\Big((|C|-1)S_i - (n-1)\sum_{j \in C \setminus \{i\}} w_{ij}\Big) = \mathrm{sgn}\Big(\sum_{j \in C \setminus \{i\}} a_{ij}\Big).$$

Consider the sum of majority margins $\phi_W((N), \{A, B\})$ over all $2^{n-1} - 1$ unordered bipartitions $\{A, B\} \in \mathcal{B}_n$ (equivalently $\frac{1}{2}\sum_{c \in \{0,1\}^n}$ in `MfhgCeilingCollapse.lean`). Fix agent $i \in N$. For each proper non-empty subset $T \subsetneq N$ with $i \in T$ and $2 \le |T| \le n-1$, the map $\tau_i(T) := (N \setminus T) \cup \{i\}$ is a fixed-point-free involution on $\{T \ni i : 2 \le |T| \le n-1\}$ satisfying $(T \setminus \{i\}) \sqcup (\tau_i(T) \setminus \{i\}) = N \setminus \{i\}$. Thus:
$$\sum_{j \in T \setminus \{i\}} a_{ij} + \sum_{j \in \tau_i(T) \setminus \{i\}} a_{ij} = 0 \implies \mathrm{sgn}\big(u_i(N) - u_i(T)\big) + \mathrm{sgn}\big(u_i(N) - u_i(\tau_i(T))\big) = 0.$$
Every bipartition $\{A, B\}$ with $2 \le |T_i| \le n-1$ therefore cancels in pairs, leaving only the single split $(\{i\}, N \setminus \{i\})$ where $T_i = \{i\}$ contributes $\mathrm{sgn}(u_i(N))$. Summing over $i \in N$:
$$\sum_{\{A, B\} \in \mathcal{B}_n} \phi_W((N), \{A, B\}) = \sum_{i \in N} \mathrm{sgn}\big(u_i^{\mathrm{MFHG}}(N)\big) \le n.$$
*(Lean 4 formalized for all `OrderedAbGroup α` and all `n >= 2` in `MfhgCeiling.grandBipartMargin_sum_invariant`, `0 sorryAx`.)*

## 2. Corollary (`Universal |C| <= 3 Ceiling`)
Since $|\mathcal{B}_n| = 2^{n-1} - 1 > n$ for all $n \ge 4$, no $n \ge 4$ grand coalition can achieve $\phi_W((N), \{A, B\}) \ge 1$ for all bipartitions (`MfhgCeiling.no_grand_sp_ge_4`). By the **Subgame Restriction Lemma** (`π*` strongly popular implies `(C)` strongly popular on $\langle C, W|_C\rangle$ for every $C \in \pi^*$), **every strongly popular MFHG partition $\pi^*$ over arbitrary real valuations satisfies $\max_{C \in \pi^*} |C| \le 3$!**

## 3. the symmetric triple criterion — Symmetric 3-Agent Uniformity (`ALL symmetric W`)
On a 3-agent symmetric game with weights $a = w_{12}, b = w_{02}, c = w_{01}$ in any `OrderedAbGroup`, $(N)$ beats the three singleton splits iff $a = b = c > 0$ (`MfhgCeiling.sym3_grand_sp_iff_uniform_pos`, `0 sorryAx`). Indeed if two differ, take the maximum edge; the singleton opposite it receives vote $\le +1$ while both endpoints strictly prefer their edge ($-1, -1$ or $-1, 0$), giving margin $\le 0$.

## 4. Factor characterization — Exact Graph-Theoretic Collapse of Symmetric `{0,1}` and `{-1,0,+1}` MFHG
For any symmetric matrix $W \in \{-1, 0, +1\}^{n \times n}$, let $G^+ = (V, E^{+1})$ and $I^+ = \{v \in V : \deg_{G^+}(v) = 0\}$, $M = V \setminus I^+$.
A partition $\pi^*$ is strongly popular in MFHG **if and only if**:
1. Every distinct pair $u \neq v$ in $I^+$ has weight $w_{uv} = -1$ (no $0$-edges inside $I^+$; for `sym {0,1}`, this specializes to $|I^+| \le 1$); AND
2. $G^+[M]$ admits a **unique** partition into cliques of size $\ge 2$ (equivalently, a unique $\{K_2, K_3\}$-factor).

*Proof:*
- ($\Rightarrow$) By Theorem 1 and the symmetric triple criterion, every block $C \in \pi^*$ of size $\ge 2$ has $|C| \in \{2, 3\}$ and is a $+1$-clique, giving utility $u_x(\pi^*) = 1$ for every $x \in M^*$. Any vertex $v$ outside $M^*$ has singleton block $\{v\}$ ($u_v = 0$). Could $v$ have a $+1$ edge to $y$?
  - If $y$ is also a singleton, $\{y, v\}$ improves both ($-2$).
  - If $y \in K_2 = \{y, z\}$, switching $\{y, z\}, \{v\} \to \{y, v\}, \{z\}$ gives votes $v:-1, y:0, z:+1 \implies \phi = 0 \not\ge 1$.
  - If $y \in K_3 = \{y, z_1, z_2\}$, switching $\{y, z_1, z_2\}, \{v\} \to \{y, v\}, \{z_1, z_2\}$ gives $v:-1, y,z_1,z_2:0 \implies \phi = -1 \not\ge 1$.
  Hence every singleton lies in $I^+$ and $M^* = M$. Any distinct clique-$\ge 2$-partition $\sigma \neq \pi^*|_M$ (or $K_{\ge 4}$ block, which splits into cliques $\ge 2$) matches utility $1$ everywhere on $M$ and $0$ on $I^+$, tying $\pi^*$ ($\phi = 0$). Any pair $u, v \in I^+$ with $w_{uv} = 0$ forms $\{u, v\}$ tying $\pi^*$ ($\phi = 0$).
- ($\Leftarrow$) Let $\pi^*$ be the unique $\{K_2, K_3\}$-factor on $M$ plus singletons $I^+$. Every $x \in M$ attains global maximum $u_x(\pi^*) = 1$, and every $v \in I^+$ attains $u_v(\pi^*) = 0 \ge \max_S u_v(S)$. Hence NO agent ever votes against $\pi^*$ in any $\pi' \neq \pi^*$. Ties ($\phi = 0$) require $u_x(\pi') = 1$ on all $x \in M$, forcing $\pi'|_M$ to be a $+1$-clique cover of $M$ (`>=2`), hence $\pi'|_M = \pi^*_M$ by uniqueness; then $\pi' \neq \pi^*$ merges some $C \subseteq I^+$ (`|C| >= 2`), where $w_{uv} = -1$ gives $u_v(C) = -1 < 0$ for all $v \in C$, yielding $\phi(\pi^*, \pi') \ge |C| \ge 2 > 0$.

## 5. Self-Reduction Complexity Collapse (`sym {0,1}`)
Let `HAS_K2_K3_FACTOR(H)` be an oracle deciding if $H$ admits a $\{K_2, K_3\}$-factor.
1. Construct one candidate $\pi^*$ greedily in $O(n^3)$ calls (`HAS(M \ B)` for candidate $K_2/K_3$ blocks containing the first uncovered vertex).
2. Uniqueness check: for each $B \in \pi^*$, a second factor $\pi' \neq \pi^*$ omitting $B$ exists iff:
   - for $B = \{u, v\}$, either `HAS(G[M] - uv)` is YES, or for some common neighbor $z \in N(u) \cap N(v)$, `HAS(G[M \ {u,v,z}])` is YES;
   - for $B = \{u, v, w\}$, for at least one of the 3 choices of 2 edges $\{e_1, e_2\} \subset E(B)$, `HAS(G[M] - {e_1, e_2})` is YES (because any block of $\pi'$ of size $\le 3$ unequal to $B$ can contain at most $1$ edge of $B$).
Total oracle calls: $O(n^3)$. Thus `Unique-{K_2, K_3}-Factor` lies in `DP` unconditionally, and via **Hell & Kirkpatrick (1984, *Discrete Math.* 49, 45–59)** (`{K_2, K_3}-Factor` in **`P`**), deciding strong popularity in symmetric `{0, 1}` MFHG lies in **`P`**.

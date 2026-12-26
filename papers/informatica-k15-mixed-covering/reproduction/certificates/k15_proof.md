# Proof Note: DRAT-Certified `A_3(5,3)=18`, Spanning-Tree Overlap Excess, and Concave-Fiber Haas Bounds (`K(1,5)`)

## 1. Exact Upper & Lower Bounds Verified in `verify_k15_v1.py`
1. **Exact Ternary Constant-Radius Packing $A_3(5, 3) = 18$:**
   - Every codeword in $\mathbb{Z}_3^5$ covers $|B_1(u)| = 1 + 2 \cdot 5 = 11$ points, and $d(u, v) \le 2 \iff B_1(u) \cap B_1(v) \neq \emptyset$.
   - Sequential-counter SAT encoding (`inputs/a3_5_3_ge19.cnf`, pinned with $0 \in C$ by translation symmetry) forbids two codewords in the same $B_1(w)$ and requires $\ge 19$ codewords (`seq_counter_atmost` on negated literals $\le 243 - 19$). `kissat --plain` proves `UNSAT`, certified `s VERIFIED` by `drat-trim` (`certificates/a3_5_3_ge19.drat`), while $|C| = 18$ is `SAT` (`A_3(5, 3) = 18`, matching Brouwer's ternary packing table).
2. **Baseline Mixed Coverings & `Z_3`-Shift Barrier:**
   - Exact coverings verified: `K(0,4) = 9`, non-Hamming `K(2,4) = 36`, `K(0,5) = 27`, `K(1,4) = 18` (`exact HiGHS MILP`), and `K(1,5) <= 54` (doubled `K(0,5)` witness). Under any weight-`1` or weight-`2` $\mathbb{Z}_3$-shift invariance (`162` orbits), exact HiGHS MILP proves minimum size `18` orbits (`54` codewords).
3. **Lower Bounds `K(1, 5) >= 44`:**
   - **Mixed van Wee Star LP:** Over $\mathbb{Z}_2 \times \mathbb{Z}_3^5$ (`486` vertices, ball size `1 + 1 + 10 = 12`) with parity cuts on $(n_{00}, n_{10}, n_{01}, n_{11}, n_{02})$ yields continuous LP minimum `43.063291`, forcing `K(1,5) >= 44`.
   - **Concave-Fiber `Haas(1, 5, k=3)` MILP:** Projecting $\mathbb{Z}_2 \times \mathbb{Z}_3^5$ onto `54` fibers along the first binary and `3` ternary coordinates ($B_1$ size `1 + 1 + 6 + ... = 9` points across fiber neighbors), diminishing marginal coverage in each ternary fiber is modeled exactly by concave indicators $5 z_1 + 3 z_2 + z_3$ (instead of linear $5 n_\beta$). Integer HiGHS proves `M <= 43` infeasible (`K(1,5) >= 44`).

## 2. Spanning-Tree Component Overlap Excess Theorem (`M = 45` Split `(20, 25)` Elimination)
Let $C = (\{0\} \times C_0) \cup (\{1\} \times C_1) \subseteq \mathbb{Z}_2 \times \mathbb{Z}_3^5$ be any covering code of total size $M = 45$ with $|C_0| = m \le 22$.
- Covering `{0} x Z_3^5` requires $|\bigcup_{u \in C_0} B_1(u)| + |C_1| \ge 243$, so the allowed binary-0 ball overlap excess is $E_{\text{allow}}(m) = 11m + (45 - m) - 243 = 10m - 198$.
- Pairwise ternary radius-1 ball intersections satisfy $|B_1(u) \cap B_1(v)| = 3$ if $d(u,v)=1$, $2$ if $d(u,v)=2$, and $0$ if $d(u,v) \ge 3$ (verified exhaustively in `verify_k15_v1.py`).
- Form the distance-$\le 2$ graph $G_{\le 2}$ on $C_0$. Selecting one representative per connected component produces a code of pairwise distance $\ge 3$ in $\mathbb{Z}_3^5$, so the number of components $c$ satisfies $c \le A_3(5, 3) = 18$. Any spanning forest on $C_0$ has $m - c \ge m - 18$ edges; adding codewords along each spanning tree one leaf at a time, each tree edge $\{u, v\}$ satisfies $d(u,v) \le 2$ and thus overlaps the already covered neighborhood in $\ge 2$ points, giving $E_{\text{ball}}(C_0) = 11m - |\bigcup_{u \in C_0} B_1(u)| \ge 2(m - 18)$.
- At $m = 20$ (`split (20, 25)`), $E_{\text{ball}} \ge 2(20 - 18) = 4 > 2 = E_{\text{allow}}(20)$, eliminating `(20, 25)` cleanly and leaving only `(21, 24)` (`6 <= 12`) and `(22, 23)` (`8 <= 22`).

# Proof Certificate — `MFHG_DIR01_ORIENTED_COLLAPSE`

## 1. Local 2-Block & 3-Block Deviation Formalization (`Dir01OrientedCollapse.lean`)

All cross-block impossibility theorems act on a finite subset of blocks while holding every external vertex $v \notin B$ in its original block in $\pi$, contributing $0$ to $\mathrm{margin}(\pi', \pi)$. Defining exact rational comparison `voteFrac(a1, d1, a2, d2) = sgn(a1/d1 - a2/d2)` (`(0,0)` for singletons):

1. **Singleton Total Isolation (`singleton_c3_out_tie`, `singleton_c3_in_win`, `singleton_d2_*_tie`, `singleton_k3_*_tie`):**
   - $\{s\} + C_3^\to$: splitting into $\{\{s, x\}, \{y, z\}\}$ gives margin $\ge 0$ (`0` for $s \to x$, $+1$ for $x \to s$).
   - $\{s\} + 2(1,0)$: moving $s$ with $a$ or $z$ (`\{\{s, a\}, \{z\}\}` or `\{\{s, z\}, \{a\}\}`) gives margin $0$ for all four arc directions $s \to a, s \to z, a \to s, z \to s$.
   - $\{s\} + K_3$: `\{\{s, x\}, \{y, z\}\}` gives margin $0$ for $s \to x$ or $x \to s$.
   Thus in any oriented `dir01` digraph (`0` 2-cycles, hence `0` $K_2$ blocks), any singleton $\{s\}$ is strictly isolated ($\deg^+(s) = \deg^-(s) = 0$).

2. **$C_3^\to$ Sink-Isolation & Mutual Pair Attack Exclusion (`c3_d2_xa_tie`, `c3_d2_xz_tie`, `c3_d2_mutual_attack_tie`, `c3_k3_out_tie`):**
   - Outgoing arc $x \to a$ or $x \to z$ from $C_3^\to$ to $2(1,0)$ creates tie deviation `{{x, a}, {y, z_c}, {z}}` or `{{x, z}, {y, z_c}, {a}}`.
   - Outgoing arc $x \to a$ from $C_3^\to$ to $K_3$ creates tie deviation `{{x, a}, {y, z_c}, {b, c}}`.
   - Mutual attack $a \to x$ and $z \to x$ from $(a \to z)$ onto $x \in C_3^\to$ yields `voteFrac(u_x, 2, 1, 2) + voteFrac(u_a, 2, 1, 1) + voteFrac(u_z, 2, 0, 1) + 1 - 1 >= 0` in `{{x, a, z}, {y, z_c}}` (`u_a >= 2`, `u_z >= 1`).

3. **2-Cycle, Apex, and Grand Sink Obstructions for `{2(1,0)}` Matchings:**
   - Any bidirected cross-edge between $(a_1 \to z_1)$ and $(a_2 \to z_2)$ yields a $0$-margin deviation (`{{a_1, a_2}, {z_1}, {z_2}}`, `{{a_1, z_2}, {a_2}, {z_1}}`, or `{{z_1, z_2}, {a_1}, {a_2}}`).
   - Apex collision ($a_1 \to a_2$ and $z_1 \to a_2$) yields margin $\ge 0$ in `{{a_1, z_1, a_2}, {z_2}}`.
   - **`grand_coalition_sink_necessity`:** For any $m \ge 2$ pairs $(a_i, z_i)$ where every $z_i$ has global out-degree $u_i \ge 1$ in $V$, summing `votePairZWin(ua_i, uz_i, m) = voteFrac(ua_i, 2m-1, 1, 1) + voteFrac(uz_i, 2m-1, 0, 1)` over all $m$ pairs is unconditionally $\ge 0$ (since every `voteFrac >= -1` and `uz_i >= 1` gives $+1$).

## 2. Exhaustive `n=4, 5` & Adversarial `n=6` Empirical Verification (`verify_dir01_oriented.py`)
- Across all `4,096` `dir01` digraphs at $n = 4$ (`2,223` SP): `0` violations of singleton non-$K_2$ isolation or $C_3^\to$ non-$K_2$ sink-isolation.
- Across all `59,049` oriented `dir01` digraphs at $n = 5$: `2,100` SP split into `1,020` `1+D2+D2` (`60 * 17`, `0` singleton arcs) and `1,080` `C3+D2` (`40 * 27`, `0` out-arcs and `0` mutual attacks).
- `17/256` valid `n = 4` `D2+D2` patterns: `100%` oriented, `100%` contain a global sink in $Z$, `0` apex collisions.
- `3/3` positive controls and `5/5` negative controls pass cleanly in `8.08s` (`-I -B -O`).

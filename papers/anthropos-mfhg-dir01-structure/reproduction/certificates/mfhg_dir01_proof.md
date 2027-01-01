# Proof Certificate — `MFHG_DIR01_STRUCTURE`

## 1. Symmetric Weighted Collapse Over Arbitrary Real/Ordered Weights
- From `MFHG_CEILING_COLLAPSE C1`, every strongly popular (SP) MFHG partition $\pi$ over arbitrary ordered weights obeys $|C| \le 3$.
- **`sym_3block_equilateral_pos`:** In any symmetric weighted graph ($w_{ij} = w_{ji}$), let $T = \{a, b, c\} \in \pi$ have edge weights $x = w_{ab}, y = w_{ac}, z = w_{bc}$ with $x = \max(x, y, z)$. Comparing $T$ against splitting into $\{\{a, b\}, \{c\}\}$ (`2x` for $a,b$, `0` for $c$):
  $$\mathrm{margin}(T \text{ vs } \{\{a,b\},\{c\}\}) = \mathrm{cmp}(x+y, 2x) + \mathrm{cmp}(x+z, 2x) + \mathrm{cmp}(y+z, 0) > 0 \implies x = y = z > 0.$$
  Thus EVERY 3-block in a symmetric weighted SP partition is an **equilateral positive triangle**, every 2-block has $w_{ab} > 0$, and every distinct pair of singletons has $w_{ab} < 0$.

## 2. Complete Universal Block Classification for Directed `{0, 1}` MFHGs (`dir01`, all $n \ge 1$)
Let $D = (V, A)$ be any directed `{0, 1}` graph (`w_{ij} \in \{0, 1\}`), and let $\pi$ be any SP partition of $D$.
1. **At Most One Singleton (`|I| <= 1`, `nonneg_singleton_merge_blocks`):** Any two singletons $\{a\}, \{b\}$ satisfy $w_{ab}, w_{ba} \ge 0$, so merging $\{a, b\}$ achieves $\mathrm{margin} \le 0$ (`tie` or strictly beats $\pi$).
2. **Exact 2-Block & 3-Block Classification (`dir01_3block_exhaustive_dichotomy`):**
   - Every 2-block $\{a, b\}$ has $w_{ab} + w_{ba} \ge 1$ (`K_2` = $2(1,1)$ or oriented arc `2(1,0)`).
   - Over all $2^6 = 64$ three-vertex digraphs, checking $\pi$ against all $4$ proper subpartitions (`{{a,b},{c}}, {{a,c},{b}}, {{b,c},{a}}, {{a},{b},{c}}`) proves that **ONLY** bidirected triangles $K_3$ ($u \equiv 1$) and directed 3-cycles $C_3^\to$ ($u \equiv 1/2$) can appear in any `dir01` SP partition; all $14$ other isomorphism classes fail (`margin <= 0` internally).
3. **Zero-Cross-Arc Law for $C_3^\to$ (`dir01_c3_c3_cross_arc_impossible`):**
   For ANY two $C_3^\to$ blocks $C_1 = (u \to a \to b \to u)$ and $C_2 = (v \to c \to d \to v)$ in $\pi$, if ANY cross arc $u \to v$ exists, replacing $C_1, C_2$ with $\{\{u, v\}, \{a, b\}, \{c, d\}\}$ gives $\mathrm{margin}(\pi \text{ vs } \pi') \le 0$ (`0` if oriented cross/internal, strictly `< 0` if $w_{vu}=1$ or $w_{ba}=1$ or $w_{dc}=1$). Thus no two $C_3^\to$ blocks in $\pi$ can share even a single cross-arc.
4. **Conservation Law & DAG Cycle Obstruction (`dir01_block_vote_conservation`, `dir01_cycle_in_Z_blocks`):**
   When $\pi$ uses `{K_2, K_3, 2(1,0)}`, partition $V$ into $A$ ($u = 1$) and $Z$ ($u = 0$). Any alternative $\pi'$ satisfies
   $$\mathrm{margin}(\pi', \pi) = \sum_{C \in \pi'} \big(|A_0(C)| - |Z^0(C)|\big) + \sum_{C \in \pi'} (|C \cap Z| - |C \cap A|),$$
   where $A_0(C)$ are sources retaining utility $1$ in $C$ and $Z^0(C)$ are sinks with out-degree $0$ inside $C$. In particular, if $D[Z]$ contains ANY directed cycle $S \subseteq Z$, placing $S$ into one block and its $A$-partners as singletons gives `margin = 0` (`dir01_cycle_in_Z_blocks`), violating SP. For balanced bipartite $A \to Z$ (`|A|=|Z|=m`), a `2(1,0)` matching $\pi$ is SP iff it is the **unique perfect matching** (`in P`).

## 3. Empirical Census Across $n \le 6$
- **$n = 4$ (all `4,096` `dir01` digraphs):** Exactly `2,223` SP digraphs (`2,211` `(2,2)` = `675` $K_2+K_2$ + `1,332` $2(1,0)+K_2$ + `204` $2(1,0)+2(1,0)$; `12` `(1,3)` = `4` $K_3+1$ + `8` $C_3^\to+1$ — `0` cross-arcs to the singleton in all `12/12`!).
- **$n = 5$ (all `59,049` oriented digraphs, `0` 2-cycles):** `2,100` SP digraphs = `1,020` `(1) + 2(1,0) + 2(1,0)` (`17/6561` cross-edge patterns, `0` singleton arcs) + `1,080` `2(1,0) + C_3^\to` (`27/729` cross-edge patterns, `0` $C_3^\to \to Z$ sink arcs).
- **$n = 6$ $C_3^\to + C_3^\to$:** `True` with $0$ cross-arcs, `0/500` with random oriented cross-arcs, confirming `dir01_c3_c3_cross_arc_impossible`.

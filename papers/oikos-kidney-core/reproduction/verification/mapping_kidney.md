# Mapping: arXiv:2602.10725v1 Core Stability <-> Kidney2_21.lean

- **Family H_a (`|V| = 21a`, `5a` disjoint odd cliques)**:
  `cliques(H_a) = 2a * K_{1,1,1} (K_3) + a * K_{2,2,1} (K_5) + a * K_{1,2,2} (K_5) + a * K_{2,1,2} (K_5)`.
  Vertices are partitioned into 3 preference-equivalent type sets `T_0, T_1, T_2` (each of size `7a`).
  Every edge inside a clique of `H_a` is valid (`{2, 3}`-way core blocking includes every cross-type pair `{u, v}` inside any clique `K_c` or `K_5`, or any 3-cycle inside `K_c`).
- **From any matching M + altruistic donor budget d <= 2a - 2 to Lean's `kidney_2_21_empty`**:
  Let `u_0, u_1, u_2` count unmatched non-altruist vertices in types `T_0, T_1, T_2`.
  1. Total vertices `21a`; altruistic donors cover at most `d` extra chains/pairs? Wait: strictly per arXiv:2602.10725v1 §3, even under maximum matched count `16a` (leaving `u0 + u1 + u2 >= 5a - d`? Wait: check parity of cliques: each `K_{1,1,1}` has 3 vertices, each `K_{2,2,1}`/`K_{1,2,2}`/`K_{2,1,2}` has 5 vertices -> `5a` odd cliques => at most `16a` vertices match within cliques -> wait `21a - 16a = 5a`, minus `d` vertices matched via altruistic donors!).
  2. By Lean's `hs0 : u_0 <= 3*a`, `hs1`, `hs2`: if any `u_i > 3*a`, check single-clique blocking `(p_0,p_1,p_2)`? Strictly: in `H_a`, single-type blocking cannot exceed `3a` without forming a blocking triple inside a single clique/sector, OR wait: check cross-sector edges between `T_0, T_1, T_2` (`pairBlocks a ui uj : exists pi pj, pi + pj = 2a /\ pi < ui /\ pj < uj`): any unmatched pair `(x in T_i, y in T_j)` from compatible cross-sectors forms a blocking 2-cycle if `(u_i, u_j)` allows matching `(pi, pj)` exceeding clique caps!
  - **Scope note**: `Kidney2_21.lean` proves the pure arithmetic core-blocking bound `pairBlocks a u0 u1 \/ pairBlocks a u0 u2 \/ pairBlocks a u1 u2` under hypotheses `d <= 2a - 2`, `5a - d <= u0 + u1 + u2`, `u_i <= 3a`. Formalizing the full graph-to-type-count reduction lemma (`matching(H_a) -> u_i <= 3a \/ graph_blocking_pair`) inside Lean remains open.

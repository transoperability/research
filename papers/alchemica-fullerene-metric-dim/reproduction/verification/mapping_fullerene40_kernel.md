# Mapping: `Fullerene40_kernel_v2.lean` <-> `G(1,4,0)` Metric Dimension 4 (`ALCHEMICA_FULLERENE_METRIC_DIM`)

STATUS: COMPLETE

- **Target Finite Object (`C2_KERNEL`):** Strictly 3-connected (3,6)-fullerene $G(1,4,0)$ on $V = 40$ vertices (`Cay(\mathbb{Z}_4 \times \mathbb{Z}_{10})` representation relabeled `0..39` from the 22 planar spherical faces in `witnesses/v40_spherical_faces.json`).
- **Lean Kernel Symbols (`verification/Fullerene40_kernel_v2.lean`, Lean 4.35.0 Init-only, zero `Mathlib`, zero `sorryAx`, axiom `[propext]` only):**
  - `adj : List (List Nat)` / `dist : List (List Nat)` <-> 3-regular adjacency list & $40 \times 40$ all-pairs shortest-path distance matrix (`V40` fullerene $G(1,4,0)$).
  - `theorem cubic_symmetric` <-> every vertex has degree 3 and adjacency is undirected symmetric (`3`-regularity).
  - `theorem dist_table_is_graph_distance` <-> `dist` equals exact graph shortest-path distance via triangle inequality & neighbor predecessor condition (`local BFS optimality`).
  - `theorem witness_resolves` <-> resolving 4-set `[0, 1, 2, 25]` separates all 40 vertices (`metric_dim(G(1,4,0)) <= 4`).
  - `theorem no_three_resolve` + `theorem all_triples_covered` <-> exhaustive verification over all $\binom{40}{3} = 9{,}880$ strictly increasing 3-subsets `{a, b, c}` with an explicit colliding vertex pair `(u, v)` (`metric_dim(G(1,4,0)) > 3`).
- **Scope Boundary:** Lean kernel checks the exact finite statement `dim(G(1,4,0)) = 4` on `V=40` (`C2_KERNEL FORMALIZED`); the full `V = 4..100` 132-fullerene census (`C2 WITNESS_VERIFIED`), CP-SAT bounds `V <= 100` (`C3 SOLVER_OPTIMAL`), and infinite linear lower bound `dim(G(1,b,0)) >= 2 * floor(b/5)` (`C1 REPORTED`) remain cleanly scoped to their own ledger entries.

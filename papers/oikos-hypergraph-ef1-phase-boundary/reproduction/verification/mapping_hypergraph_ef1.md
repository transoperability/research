# Mapping: HypergraphEF1.lean <-> OIKOS Hypergraph EF1 Characterization & Sharp m=6 vs m=7 Phase Boundary

STATUS: COMPLETE

## Claim C1 (k=2 Dichotomy, Minimax Farkas Characterization, and Universal R^6_+ Coverage)
1. **k=2 Dichotomy (Delta(G) <= 1):**
   - Sufficiency (`k2_matching_step`, `greedyMatchingEF1`, `greedyMatchingEF1_sound` in `HypergraphEF1.lean`): every finite collection of disjoint vertex pairs `(u, w)` and isolated items `(u, 0)` (i.e., every graph with maximum degree `<= 1`) admits a greedy proper 2-coloring satisfying `isEF1 r.1 r.2.1 r.2.2.1 r.2.2.2` over `Nat`. By `isEF1_scale`, scaling holds for all nonnegative integers and hence by density and closedness of `EF1(A)` for all `v in R^{V}_{>=0}`.
   - Necessity (`k2_two_same_color_obstruction` in `HypergraphEF1.lean` + `verify_hypergraph_ef1.py`): any bipartite balanced graph with `Delta(G) >= 2` contains a connected component of size `>= 3`, forcing two vertices `u, w` to share a color class in every proper 2-coloring; setting `v(u)=v(w)=1` and all other weights `0` yields `(2, 0)` with max item `1`, proving `Not (isEF1 2 0 1 0)`.
2. **Exact R^6_+ Coverage Across All 3 S_6-Orbits of Minimal m=6, k=3 Hypergraphs:**
   - `orbit1_cyclic_ef1` & `orbit1_rep_ef1`: formalizes Orbit 1 (`60` cyclic-interval families of size `3`) over all `v0..v5 : Nat`.
   - `orbit2_noncyclic_ef1`: formalizes Orbit 2 (`360` non-cyclic 4-coloring families `{0,1}|{2,3,4,5}, {0,2}|{1,3,4,5}, {0,1,3}|{2,4,5}, {0,2,4}|{1,3,5}`) over all `Nat^6`.
   - `orbit3_noncyclic_ef1`: formalizes Orbit 3 (`180` non-cyclic 5-coloring families) over all `Nat^6`.
   - Combined with `isEF1_scale` (scale invariance for `c > 0`) and closedness of each polyhedral cone `EF1(A)`, these establish coverage over all `Q^6_{>=0}` and `R^6_{>=0}` without gaps.

## Claim C2 (Exhaustive m=3..6 vs m=7 Phase Transition for 0/1-EF1 vs Additive EF1)
- `h7_weighted_separation` in `HypergraphEF1.lean` proves `Not (isEF1 ...)` for all `6` proper 2-colorings of `H_7` on `v = (1, 2, 0, 1, 0, 1, 2)`.
- `verify_hypergraph_ef1.py` verifies exhaustively over all `2 + 16 + 1,024 + 1,048,576` 3-uniform hypergraphs on `m in {3, 4, 5, 6}`, certifies exact `Fraction` Farkas duals on all `1 + 1 + 60` (`m <= 5`) and `56/56` orientation cones of the `3` `S_6`-orbits (`m = 6`), confirms `H_7` satisfies all `127/127` nonempty `0/1` subsets while failing `v = (1, 2, 0, 1, 0, 1, 2)`, and checks `4/4` negative controls.

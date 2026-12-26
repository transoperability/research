# Mapping — `MIXED_COVERING_KOLEV`

- **Target:** `mixed-covering-kolev` (`K(1, 5) = K_{32}(5,1,1) \in [45, 54]`, `K(1, 4) = 18`, `K(2, 4) = 36`)
STATUS: COMPLETE

## Lean 4 Formalization (`verification/MixedCoveringBounds.lean`, pure `Init`, `0 sorryAx`)

1. `MixedCoveringBounds.half_cut_c0_ge_20`: Half-cut projection `11*c0 + c1 >= 243` with `c0 + c1 <= 45` forces `c0 >= 20`.
2. `MixedCoveringBounds.half_cut_splits_45`: Exact feasible half-splits at `|C| = 45` (`c0 <= c1`) are `(20, 25)`, `(21, 24)`, and `(22, 23)`.
3. `MixedCoveringBounds.allV5_length`, `ballSize_zero`, `inter_zero_e1`, `inter_zero_e12`: Exact cardinality of `\mathbb{F}_3^5` (`243`), radius-1 ball (`11`), distance-1 intersection (`3`), and distance-2 intersection (`2`).
4. `MixedCoveringBounds.ball_disjoint_of_dist_ge_3`, `inter_d1_agrees_elsewhere`, `inter_d2_confined`, `triple_d2_unique_point`: Universal metric bounds on `V5` showing `d >= 3` balls are disjoint, `d = 1` intersection lies on a 3-point line, `d = 2` intersection lies on the 2-point swap box, and any `d = 2` triangle has `|B_1(u) ∩ B_1(v) ∩ B_1(w)| <= 1`.
5. `MixedCoveringBounds.two_conflict_edges_of_alpha_le_18` & `two_edges_classify`: On any `20`-element subset whose conflict graph `d <= 2` satisfies `alpha <= 18` (certified by `A_3(5,3) = 18` DRAT), there exist at least two distinct conflict edges falling into one of four exact overlap topologies.
6. `MixedCoveringBounds.union_cap_d1_20`, `union_cap_2disj_20`, `union_cap_path2_20`, `union_cap_tri2_20`, `split_20_25_shortfall`: Across all four topologies, `|Union_{c in C0} B_1(c)| <= 217 < 218 = 243 - 25`, eliminating `(20, 25)` (`217 + 25 = 242 < 243`).

## Witness & DRAT Certificates (`certificates/`, `witnesses/`, `verification/verify_mixed_covering.py`)

- `certificates/a3_5_3_19.cnf` + `certificates/a3_5_3_19.drat`: `kissat --plain` UNSAT proof (`67,036` core lemmas, `drat-trim` `s VERIFIED`) establishing `A_3(5, 3) <= 18`, paired with explicit `18`-word `(5, 18, 3)_3` code (`A_3(5, 3) = 18`).
- `POSCTRL`: Verified explicit codes for `K(0,4)=9`, `K(1,4)=18`, Kolev Prop. 2 non-appended-Hamming `K(2,4)=36`, `K(0,5)=27`, `K(1,5) <= 54`.
- `OPEN`: Remaining splits `(21, 24)`, `(22, 23)` and upper-bound improvement `K(1,5) <= 53` stay explicitly `OPEN`.

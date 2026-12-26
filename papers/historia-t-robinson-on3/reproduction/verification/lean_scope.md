# Lean 4 statement and dependency transcript

The `Init`-only declarations in `TRobinsonON3.lean` certify universally over arbitrary sizes `n : Nat`, arbitrary `RootedTree n`, and arbitrary ball families `balls : List (Nat -> Bool)`:
1. `tree_edges_in_sub_le_card_minus_one`: for every nonempty subset `S`, `edgesInS T S <= cardS n S - 1`.
2. `treeWeight_eq_sum_edgesInS`: exact double-counting identity equating edge-intersection tree weight `treeWeight T balls` to `sumMap balls (edgesInS T)`.
3. `tree_ball_weight_le_target`: `treeWeight T balls <= targetSum n balls` universally.
4. `tree_ball_weight_eq_target_iff`: equality holds if and only if every ball attains `edgesInS T S = cardS n S - 1`.
5. `connected_ball_contains_ancestors`: attaining `edgesInS T S = cardS n S - 1` forces a unique minimum-depth local root in `S` and keeps every ancestor path in `S` inside `S`.
6. Concrete `decide` certificates: `fig1_t_robinson_6_of_6`, `eq2_star_6_of_6_vs_path_5_of_6`, `c4_not_t_robinson_lt_6`.

Output from Lean 4.35.0 (`-DwarningAsError=true`, `0 sorryAx`):

```text
'TRobinsonON3.tree_edges_in_sub_le_card_minus_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'TRobinsonON3.treeWeight_eq_sum_edgesInS' depends on axioms: [propext, Quot.sound]
'TRobinsonON3.tree_ball_weight_le_target' depends on axioms: [propext, Classical.choice, Quot.sound]
'TRobinsonON3.tree_ball_weight_eq_target_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'TRobinsonON3.connected_ball_contains_ancestors' depends on axioms: [propext, Classical.choice, Quot.sound]
'TRobinsonON3.fig1_t_robinson_6_of_6' depends on axioms: [propext]
'TRobinsonON3.eq2_star_6_of_6_vs_path_5_of_6' depends on axioms: [propext]
```

STATUS: COMPLETE

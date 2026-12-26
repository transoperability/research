# Lean 4 statement and dependency transcript

The `Init`-only declarations in `RvNetworkExp35.lean` certify the universal integer/natural decoupling monotonicity and strictness identities, universal component-mass conservation, the universal infinite-tail contraction across all `(a0, db, c3, c4) : Nat` with `a0 + 2*db + c3 + c4 >= 6`, and all `23 + 54 = 77` finite star-cluster inequalities (`v34_stars_all_certified`, `small_box_all_strict`, `k11_33_exact_eq`, `thm63_improvement_n5`, `thm63_improvement_n6`). Output from Lean 4.35.0 (`-DwarningAsError=true`, `0 sorryAx`):

```text
'RvNetworkExp35.decoupling_step_nonneg' depends on axioms: [propext, Quot.sound]
'RvNetworkExp35.decoupling_step_strict' depends on axioms: [propext, Quot.sound]
'RvNetworkExp35.tail_cluster_bound_universal' depends on axioms: [propext, Classical.choice, Quot.sound]
'RvNetworkExp35.v34_stars_all_certified' does not depend on any axioms
'RvNetworkExp35.small_box_all_strict' does not depend on any axioms
'RvNetworkExp35.thm63_improvement_n5' does not depend on any axioms
```

STATUS: COMPLETE

# Lean 4 statement and dependency transcript

The `Init`-only declarations in `GomoryCornerEdges4N.lean` certify universally over `Nat`/`Int`:
1. `dyadic_box_2p_ge_q` & `midpoint_reducible_identity`: for all `s, p, q : Nat` in the same dyadic box `B(s) = [2^s - 1, 2^(s+1) - 2]`, `q <= 2 * p`, establishing universal `2p - q >= 0` midpoint reducibility.
2. `equiv_class_bound_universal`: `(L + 1)^n <= L^n + n * (L + 1)^(n - 1)` for all `n >= 1, L >= 0`.
3. `step2_diff_universal`: `(L + 2)^n <= L^n + 2 * n * (L + 2)^(n - 1)` for all `n >= 1, L >= 0`.
4. `n_mul_two_pow_le_three_pow` & `low_terms_universal` & `u_star_strictly_beats_chirkov_universal`: for all `n >= 2` and `L >= 2`, the cleared-denominator two-term upper bound `U*_cleared(n, L)` strictly satisfies `U*_cleared(n, L) < 2 * 6^n * L^n`.

Output from Lean 4.35.0 (`-DwarningAsError=true`, `0 sorryAx`):

```text
'GomoryCornerEdges4N.dyadic_box_2p_ge_q' depends on axioms: [propext, Quot.sound]
'GomoryCornerEdges4N.midpoint_reducible_identity' depends on axioms: [propext, Quot.sound]
'GomoryCornerEdges4N.equiv_class_bound_universal' depends on axioms: [propext, Quot.sound]
'GomoryCornerEdges4N.step2_diff_universal' depends on axioms: [propext, Quot.sound]
'GomoryCornerEdges4N.u_star_strictly_beats_chirkov_universal' depends on axioms: [propext, Quot.sound]
```

STATUS: COMPLETE

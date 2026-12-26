# Lean 4 statement and dependency transcript

The `Init`-only declarations in `OrbitCoverNonAffine.lean` certify universally over all `t >= 2` (`n = 8 * t`, `k = 4 * t - 1`):
1. `pi_lt`, `pi_mod4`, `pi_invol`: piecewise coset-4 involution bijection `pi t x = if x % 4 < 2 then x else (x + 4 * t) % (8 * t)` on `Z_{8t}`.
2. `gcd_8t_4tm1`: `Nat.gcd (8 * t) (4 * t - 1) = 1` unconditionally for all `t >= 1` (every member defines a primitive orbit cover).
3. `nerve_iso_universal`: `b2Mem t (modDiff (8 * t) (pi t x) (pi t j)) = b1Mem t (modDiff (8 * t) x j)` for all `t >= 2` and all `x, j < 8 * t` (exact nerve complex isomorphism).
4. `non_affine_universal`: for all `t >= 2` and all `u, v` with `u % 2 = 1`, `¬ (∀ x < 8 * t, b1Mem t x = b2Mem t ((u * x + v) % (8 * t)))`.
5. Concrete `decide` certificates: `minimal_free_n8_k4_counterexample`, `minimal_primitive_n16_k5_counterexample`, `concrete_t2_n16_k7_counterexample`, `theorem_4_1_n7_k3_intact`.

Output from Lean 4.35.0 (`-DwarningAsError=true`, `0 sorryAx`):

```text
'OrbitCoverNonAffine.pi_invol' depends on axioms: [propext, Quot.sound]
'OrbitCoverNonAffine.gcd_8t_4tm1' depends on axioms: [propext, Quot.sound]
'OrbitCoverNonAffine.nerve_iso_universal' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrbitCoverNonAffine.non_affine_universal' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrbitCoverNonAffine.minimal_primitive_n16_k5_counterexample' depends on axioms: [propext]
```

STATUS: COMPLETE

The declaration `odd_primitive_n27_k5` checks the coprime size-five sets [0,1,3,10,19] and [0,1,10,12,19]. It checks injectivity on the 27 listed images of the common point/index permutation, all 729 incidence entries, and the absence of an affine equivalence. Its printed axioms are [propext]. The manuscript proves the general odd-cube construction.

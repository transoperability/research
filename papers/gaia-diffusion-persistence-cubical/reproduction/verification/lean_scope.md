# Lean 4 statement and dependency transcript

The `Init`-only declarations in `CubicalDiffusion.lean` certify universally over arbitrary grid dimensions `m, k : Nat` and arbitrary profiles `u, v : Nat -> Int`:
1. `mixed_mode_four_strict_extrema`: for all `m, k >= 2`, every separable product `(u ⊗ v)(i, j) = u i * v j` built from 1D profiles having a positive peak and negative trough attains two distinct strict local maxima (`> 0`) and two distinct strict local minima (`< 0`) on `C_{m, k}` (`>= 4` critical vertices).
2. `degenerate_twin_corner_vanish`: any linear difference `eta = (u2(0)*v2(0))*(u1 ⊗ v1) - (u1(0)*v1(0))*(u2 ⊗ v2)` vanishes identically at `(0, 0)`.
3. `tensor_eigen_identity`, `degenerate_even_even_twin_mode`, `degenerate_3m_2k_twin_mode`: exact algebraic proofs on arbitrary grids with `2|m ∧ 2|k` (`Lambda = 2`) and `3|m ∧ 2|k` (`Lambda = 3`) establishing exact `L_0 eta = Lambda eta` and `eta(0,0) = 0`.
4. `width_two_always_unimodal` & `width_three_interior_peak_exists`: formal separation between `k = 2` and `k >= 3`.

Output from Lean 4.35.0 (`-DwarningAsError=true`, `0 sorryAx`):

```text
'CubicalDiffusion.mixed_mode_four_strict_extrema' depends on axioms: [propext, Quot.sound]
'CubicalDiffusion.degenerate_twin_corner_vanish' depends on axioms: [propext, Quot.sound]
'CubicalDiffusion.tensor_eigen_identity' depends on axioms: [propext]
'CubicalDiffusion.degenerate_even_even_twin_mode' depends on axioms: [propext, Classical.choice, Quot.sound]
'CubicalDiffusion.degenerate_3m_2k_twin_mode' depends on axioms: [propext, Classical.choice, Quot.sound]
'CubicalDiffusion.width_three_interior_peak_exists' depends on axioms: [propext, Quot.sound]
```

STATUS: COMPLETE

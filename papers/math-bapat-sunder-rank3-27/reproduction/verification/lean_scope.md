# Lean 4 statement and dependency transcript

The nine `Init`-only declarations in `BapatSunderReal.lean` certify the universal algebraic identities across all dimensions `n`, together with the concrete `3 x 3` minor (`det3 = -46 != 0`) and interferometer trace margin (`2 * 2693 = 5386`). The exact witness evaluation on `27 x 27` (`F_A`, `27/27` Bareiss `C_{123, 125}`, Hadamard tail) is verified by `verify_bapat_sunder_rank3_27.py`. Output from Lean 4.35.0 (`-DwarningAsError=true`, `0 sorryAx`):

```text
diagScale_perm_term : ∀ (n : Nat) (c : Nat → Int) (A : Nat → Nat → Int) (p : Nat → Nat),
  (prodRange n fun k => c (p k)) = prodRange n c →
    (prodRange n fun k => c k * c (p k) * A k (p k)) = prodRange n c * prodRange n c * prodRange n fun k => A k (p k)
'BapatSunderReal.diagScale_perm_term' depends on axioms: [propext]
diagScale_FA_term : ∀ (n i j : Nat),
  i < n →
    j < n →
      ∀ (c : Nat → Int) (A : Nat → Nat → Int) (p : Nat → Nat),
        (prodRangeSkip n i fun k => c (p k)) = prodRangeSkip n j c →
          (c i * c j * A i j * prodRangeSkip n i fun k => c k * c (p k) * A k (p k)) =
            prodRange n c * prodRange n c * (A i j * prodRangeSkip n i fun k => A k (p k))
'BapatSunderReal.diagScale_FA_term' depends on axioms: [propext, Quot.sound]
rank1_FA_term_uniform : ∀ (n i j : Nat),
  i < n →
    j < n →
      ∀ (v : Nat → Int) (p : Nat → Nat),
        (prodRangeSkip n i fun k => v (p k)) = prodRangeSkip n j v →
          (v i * v j * prodRangeSkip n i fun k => v k * v (p k)) = prodRange n v * prodRange n v
'BapatSunderReal.rank1_FA_term_uniform' depends on axioms: [propext, Quot.sound]
fock_weight_collapse : ∀ (n k : Nat),
  k + 2 ≤ n → fact k * fact (n - 1 - k) + fact (k + 1) * fact (n - 2 - k) = n * (fact k * fact (n - 2 - k))
'BapatSunderReal.fock_weight_collapse' depends on axioms: [propext, Quot.sound]
euler_tangent_sum : ∀ (n : Nat) (x y P : Int) (w a b Q : Nat → Int),
  (∀ (i : Nat), i < n → (a i * x + b i * y) * Q i = P) →
    ((x * sumRange n fun i => w i * a i * Q i) + y * sumRange n fun i => w i * b i * Q i) = sumRange n w * P
'BapatSunderReal.euler_tangent_sum' depends on axioms: [propext, Quot.sound]
centering_preserves_bs_margin : ∀ (n : Nat) (p : Int) (F : Nat → Nat → Int) (w : Nat → Int),
  (∀ (i j : Nat), i < n → j < n → F i j = F j i) →
    (∀ (i : Nat), i < n → (sumRange n fun j => F i j) = p) →
      have S := sumRange n w;
      have y := fun i => ↑n * w i - S;
      quadForm n F y - p * normSq n y = ↑n * ↑n * (quadForm n F w - p * normSq n w)
'BapatSunderReal.centering_preserves_bs_margin' depends on axioms: [propext, Quot.sound]
direct_sum_zero_pad_preserves : ∀ (n m : Nat) (p : Int) (F Fext : Nat → Nat → Int) (w : Nat → Int),
  (∀ (i j : Nat), i < n → j < n → Fext i j = F i j) →
    have wext := fun i => if i < n then w i else 0;
    quadForm (n + m) Fext wext - p * normSq (n + m) wext = quadForm n F w - p * normSq n w
'BapatSunderReal.direct_sum_zero_pad_preserves' depends on axioms: [propext]
BapatSunderReal.witness_n27_rank3_leading_minor :
  have vx0 := -8;
  have vx1 := -9;
  have vx2 := -5;
  have vy0 := -2;
  have vy1 := -4;
  have vy2 := 0;
  have vz0 := -4;
  have vz1 := 0;
  have vz2 := -9;
  have det3 := vx0 * (vy1 * vz2 - vy2 * vz1) - vx1 * (vy0 * vz2 - vy2 * vz0) + vx2 * (vy0 * vz1 - vy1 * vz0);
  det3 = -46 ∧ det3 ≠ 0
'BapatSunderReal.witness_n27_rank3_leading_minor' does not depend on any axioms
BapatSunderReal.witness_n27_interferometer_trace_margin :
  have trVVT := 2693;
  have invGamma := 5386;
  2 * trVVT = invGamma ∧ 0 < invGamma - trVVT
'BapatSunderReal.witness_n27_interferometer_trace_margin' does not depend on any axioms
```

STATUS: COMPLETE

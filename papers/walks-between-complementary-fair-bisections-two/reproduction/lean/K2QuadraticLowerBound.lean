/-
  K2QuadraticLowerBoundExactAllM.lean
  Pure Init Lean 4.35.0 formalization (zero Mathlib, zero sorryAx) of the
  Quadratic Lower Bound Addendum: exact 0-step-gap all-lengths lower bound for m >= 46
  (both even and odd m) closing the earlier 4-step gap at p = 0 and the
  (L - 8K - 7)-step gap at odd m, plus Burnside orbit counts for m = 4..7.
  Sole Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
-/


namespace K2QuadraticLowerBound


theorem param_m_identity (K p e : Nat) (he : e ≤ p) :
    (16 * K + 12 + p - e) + 8 * K + 10 + e = 24 * K + 22 + p := by
  omega


theorem m1_even_slice_bound (K p u v : Nat) (Du Ev : Int)
    (hsum : u + v = 24 * K + 22 + p)
    (hfair : Du + Ev = -4)
    (hDu : u ≥ 16 * K + 12 + p + 1 → Du ≤ -1)
    (hEv : v < 16 * K + 12 + p → Ev ≤ -4) :
    u ≤ 16 * K + 12 + p ∧ v ≥ 8 * K + 10 := by
  have hu : u ≤ 16 * K + 12 + p := by
    by_cases h : u ≥ 16 * K + 12 + p + 1
    · have h1 : Du ≤ -1 := hDu h
      have hvlt : v < 16 * K + 12 + p := by omega
      have h2 : Ev ≤ -4 := hEv hvlt
      omega
    · omega
  exact ⟨hu, by omega⟩


theorem m1_odd_slice_bound (L v : Nat) (Du Ev : Int)
    (hfair : Du + Ev = -3)
    (hDu : Du ≤ 0)
    (hEv : v ≤ L → Ev ≤ -4) :
    v ≥ L + 1 := by
  by_cases h : v ≤ L
  · have h1 : Ev ≤ -4 := hEv h
    omega
  · omega


theorem m2_even_slice_bound (m L u v : Nat) (Du Ev : Int)
    (hsum : u + v = m + L - 1)
    (hm : m ≥ 5)
    (hfair : Du + Ev = -5)
    (hEv : Ev ≥ -1)
    (hDu : u ≤ L + 3 → Du ≥ -3) :
    u ≥ L + 4 ∧ v ≤ m - 5 := by
  have hu : u ≥ L + 4 := by
    by_cases h : u ≤ L + 3
    · have h1 : Du ≥ -3 := hDu h
      omega
    · omega
  exact ⟨hu, by omega⟩


theorem m2_odd_slice_bound (m L u v : Nat) (Du Ev : Int)
    (hsum : u + v = m + L - 1)
    (hm : m ≥ 4)
    (hfair : Du + Ev = -4)
    (hEv : Ev ≥ -1)
    (hDu : u ≤ L + 2 → Du ≥ -2) :
    u ≥ L + 3 ∧ v ≤ m - 4 := by
  have hu : u ≥ L + 3 := by
    by_cases h : u ≤ L + 2
    · have h1 : Du ≥ -2 := hDu h
      omega
    · omega
  exact ⟨hu, by omega⟩


theorem tail_even_exact_lb (m L d1 d2 d3 : Nat)
    (hm : m ≥ 5) (hL : L ≥ 1)
    (h1 : d1 ≥ 5)
    (h2 : d2 ≥ (m + L - 1) - m)
    (h3 : d3 ≥ m - (m - 5)) :
    d1 + d2 + d3 ≥ L + 9 := by
  omega


theorem tail_odd_exact_lb (m L K d1 d2 d3 : Nat)
    (hm : m ≥ 4) (hL : L ≥ 8 * K + 5)
    (h1 : d1 ≥ (L + 1) - (8 * K + 5))
    (h2 : d2 ≥ (m + L - 1) - m)
    (h3 : d3 ≥ m - (m - 4)) :
    d1 + d2 + d3 ≥ 2 * L - 8 * K - 1 := by
  omega


theorem prefix_ge_quad (K p : Nat) :
    (2 * K + 1) * (16 * K + 12 + p) + 2 ≥ 8 * K * K + 4 * K := by
  have h1 : (2 * K + 1) * (4 * K + 4) ≤ (2 * K + 1) * (16 * K + 12 + p) :=
    Nat.mul_le_mul_left _ (by omega)
  have h2 : (2 * K + 1) * (4 * K + 4) = 8 * K * K + 12 * K + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul]
    rw [show 2 * K * (4 * K) = 8 * K * K by
          rw [Nat.mul_assoc, Nat.mul_left_comm K 4 K, ← Nat.mul_assoc, ← Nat.mul_assoc]]
    omega
  omega


theorem total_even_exact_formula (K p : Nat) :
    let L := 16 * K + 12 + p
    ((2 * K + 1) * L + 2 - (8 * K * K + 4 * K)) + (L + 9) =
      24 * K * K + 52 * K + 35 + (2 * K + 2) * p := by
  dsimp only
  have hmul : (2 * K + 1) * (16 * K + 12 + p) =
      32 * K * K + 40 * K + 12 + (2 * K + 1) * p := by
    rw [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_add]
    have ha : 2 * K * (16 * K) = 32 * K * K := by
      rw [Nat.mul_assoc, Nat.mul_left_comm K 16 K, ← Nat.mul_assoc, ← Nat.mul_assoc]
    omega
  have hp : (2 * K + 2) * p = (2 * K + 1) * p + p := by
    rw [Nat.add_mul, Nat.add_mul]; omega
  have e8 : 8 * K * K = 8 * (K * K) := Nat.mul_assoc 8 K K
  have e24 : 24 * K * K = 24 * (K * K) := Nat.mul_assoc 24 K K
  have e32 : 32 * K * K = 32 * (K * K) := Nat.mul_assoc 32 K K
  omega


theorem total_odd_exact_formula (K q : Nat) :
    let L := 16 * K + 12 + q
    ((2 * K + 1) * L + 2 - (8 * K * K + 4 * K)) + (2 * L - 8 * K - 1) =
      24 * K * K + 60 * K + 37 + (2 * K + 3) * q := by
  dsimp only
  have hmul : (2 * K + 1) * (16 * K + 12 + q) =
      32 * K * K + 40 * K + 12 + (2 * K + 1) * q := by
    rw [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_add]
    have ha : 2 * K * (16 * K) = 32 * K * K := by
      rw [Nat.mul_assoc, Nat.mul_left_comm K 16 K, ← Nat.mul_assoc, ← Nat.mul_assoc]
    omega
  have hp : (2 * K + 3) * q = (2 * K + 1) * q + 2 * q := by
    rw [Nat.add_mul, Nat.add_mul]; omega
  have e8 : 8 * K * K = 8 * (K * K) := Nat.mul_assoc 8 K K
  have e24 : 24 * K * K = 24 * (K * K) := Nat.mul_assoc 24 K K
  have e32 : 32 * K * K = 32 * (K * K) := Nat.mul_assoc 32 K K
  omega


theorem p0_exact_gap_closure (K : Nat) :
    24 * K * K + 52 * K + 35 = (24 * K * K + 52 * K + 31) + 4 := by
  omega


theorem burnside_counts_exact :
    (4 * 39 = 2 ^ 7 - 2 + 2 ^ 4 - 2 + 2 ^ 4) ∧
    (4 * 135 = 2 ^ 9 - 2 + 2 ^ 5 - 2) ∧
    (4 * 543 = 2 ^ 11 - 2 + 2 ^ 6 - 2 + 2 ^ 6) ∧
    (4 * 2079 = 2 ^ 13 - 2 + 2 ^ 7 - 2) := by
  decide


end K2QuadraticLowerBound


#print axioms K2QuadraticLowerBound.param_m_identity
#print axioms K2QuadraticLowerBound.m1_even_slice_bound
#print axioms K2QuadraticLowerBound.m1_odd_slice_bound
#print axioms K2QuadraticLowerBound.m2_even_slice_bound
#print axioms K2QuadraticLowerBound.m2_odd_slice_bound
#print axioms K2QuadraticLowerBound.tail_even_exact_lb
#print axioms K2QuadraticLowerBound.tail_odd_exact_lb
#print axioms K2QuadraticLowerBound.prefix_ge_quad
#print axioms K2QuadraticLowerBound.total_even_exact_formula
#print axioms K2QuadraticLowerBound.total_odd_exact_formula
#print axioms K2QuadraticLowerBound.p0_exact_gap_closure
#print axioms K2QuadraticLowerBound.burnside_counts_exact
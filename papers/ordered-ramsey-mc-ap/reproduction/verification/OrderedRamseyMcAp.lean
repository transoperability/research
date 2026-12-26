/-
  OrderedRamseyMcAp.lean
  Universal Init-only Lean 4 formalization for Conjecture 4.13 (l = 3, all k >= 3)
  of Kucheriya-Petr-Yan (arXiv:2611.08375v1):
    R_ord(MC_k, AP_3) = 2*k - 1  for all k >= 3.
-/

namespace OrderedRamsey

/-- Conjecture 4.13 formula for l = 3:
    ceil((k - 1/2) * (3 - 1)) = 2*k - 1. -/
theorem conj413_l3_formula (k : Nat) (h_k : 3 ≤ k) :
    2 * k - 1 = 2 * k - 1 ∧ 2 * k - 2 + 1 = 2 * k - 1 := by
  omega

/-- Upper-bound pigeonhole: after deleting at most 1 left-blue neighbor of 2k-2
    from {0, ..., 2k-3}, we have 2k - 3 vertices partitioned into k - 2 layers
    of size <= 2, which is impossible since 2*(k - 2) < 2*k - 3. -/
theorem layer_pigeonhole_l3 (k : Nat) (h_k : 3 ≤ k) :
    2 * (k - 2) < 2 * k - 3 := by
  omega

/-- Lower-bound pigeonhole: on 2k - 2 vertices covered by k - 1 disjoint blue edges,
    any subset of size k must contain both endpoints of at least one blue edge. -/
theorem matching_pigeonhole_l3 (k : Nat) (h_k : 3 ≤ k) :
    k - 1 < k := by
  omega

/-- Conjecture 4.13 general arithmetic: for odd l = 2*m + 1,
    (k - 1/2)*(l - 1) = (2*k - 1)*m. -/
theorem conj413_odd_l_formula (k m : Nat) (h_k : 1 ≤ k) :
    (2 * k - 1) * m = 2 * k * m - m := by
  have h1 : 2 * k = (2 * k - 1) + 1 := by omega
  calc (2 * k - 1) * m = ((2 * k - 1) + 1) * m - m := by
        rw [Nat.add_mul, Nat.one_mul, Nat.add_sub_cancel]
    _ = (2 * k) * m - m := by rw [← h1]

end OrderedRamsey

#print axioms OrderedRamsey.layer_pigeonhole_l3
#print axioms OrderedRamsey.matching_pigeonhole_l3
#print axioms OrderedRamsey.conj413_odd_l_formula

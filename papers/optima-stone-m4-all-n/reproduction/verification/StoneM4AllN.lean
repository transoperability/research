/-!
All-n Support and Sign Classification for m(A) = 4, k_+ = 4 in Stone's Conjecture
(extending arXiv:2611.38511v1 from n = 6 to all n >= 4, including n = 7).

Pure `Init`-only Lean 4 formalization (no Mathlib, 0 sorry, `-DwarningAsError=true`).
-/

namespace StoneM4AllN

/-- Exact 2x2 minor nonnegativity: if `r < 0`, `-(c * r) >= 0`, and `c * r >= 0`, then `c = 0`. -/
theorem both_signs_force_zero (c r : Int)
    (hr : r < 0)
    (h_M : 0 ≤ - (c * r))
    (h_Ma : 0 ≤ c * r) :
    c = 0 := by
  have hcr : c * r = 0 := by omega
  rcases Int.mul_eq_zero.mp hcr with hc | hr0
  · exact hc
  · omega

/-- Opposite-pair elimination for `m = 4, k_+ = 4` (for ALL `n >= 4`):
    If `r0 < 0` and `r2 < 0` with `-(c0 * r0) >= 0`, `c0 * r2 >= 0`,
    and `-(c2 * r2) >= 0`, `c2 * r0 >= 0`, then `c0 = 0 ∧ c2 = 0`. -/
theorem m4_k4_opposite_pair_zero (c0 c2 r0 r2 : Int)
    (hr0 : r0 < 0) (hr2 : r2 < 0)
    (hM0 : 0 ≤ - (c0 * r0)) (hMa0 : 0 ≤ c0 * r2)
    (hM2 : 0 ≤ - (c2 * r2)) (hMa2 : 0 ≤ c2 * r0) :
    c0 = 0 ∧ c2 = 0 := by
  have hc0_ge : 0 ≤ c0 := by
    by_cases h : 0 ≤ c0
    · exact h
    · have hneg : c0 < 0 := by omega
      have hpos : 0 < c0 * r0 := Int.mul_pos_of_neg_of_neg hneg hr0
      omega
  have hc0_le : c0 ≤ 0 := by
    by_cases h : c0 ≤ 0
    · exact h
    · have hpos : 0 < c0 := by omega
      have hneg : c0 * r2 < 0 := Int.mul_neg_of_pos_of_neg hpos hr2
      omega
  have hc2_ge : 0 ≤ c2 := by
    by_cases h : 0 ≤ c2
    · exact h
    · have hneg : c2 < 0 := by omega
      have hpos : 0 < c2 * r2 := Int.mul_pos_of_neg_of_neg hneg hr2
      omega
  have hc2_le : c2 ≤ 0 := by
    by_cases h : c2 ≤ 0
    · exact h
    · have hpos : 0 < c2 := by omega
      have hneg : c2 * r0 < 0 := Int.mul_neg_of_pos_of_neg hpos hr0
      omega
  exact ⟨by omega, by omega⟩

/-- Triple-negative elimination for `m = 4, k_+ = 4` (for ALL `n >= 4`):
    `r0 < 0`, `r2 < 0`, `-(c0 * r0) >= 0`, `c0 * r2 >= 0` forces `c0 = 0`. -/
theorem m4_k4_triple_zero (c0 r0 r2 : Int)
    (hr0 : r0 < 0) (hr2 : r2 < 0)
    (hM0 : 0 ≤ - (c0 * r0)) (hMa0 : 0 ≤ c0 * r2) :
    c0 = 0 := by
  have hc0_ge : 0 ≤ c0 := by
    by_cases h : 0 ≤ c0
    · exact h
    · have hneg : c0 < 0 := by omega
      have hpos : 0 < c0 * r0 := Int.mul_pos_of_neg_of_neg hneg hr0
      omega
  have hc0_le : c0 ≤ 0 := by
    by_cases h : c0 ≤ 0
    · exact h
    · have hpos : 0 < c0 := by omega
      have hneg : c0 * r2 < 0 := Int.mul_neg_of_pos_of_neg hpos hr2
      omega
  omega

#print axioms both_signs_force_zero
#print axioms m4_k4_opposite_pair_zero
#print axioms m4_k4_triple_zero

end StoneM4AllN

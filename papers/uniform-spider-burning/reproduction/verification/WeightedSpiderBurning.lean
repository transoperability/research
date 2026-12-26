/-!
Vertex-Weighted Spider Burning (arXiv:2612.02839v1 §6 Open Problem):
Universal Weighted Capacity Bound and Center-Shaving Remaining-Legs Bound.

Pure `Init`-only Lean 4 formalization (no Mathlib, 0 sorry, `-DwarningAsError=true`).
-/

namespace WeightedSpiderBurning

/-- Exact algebraic capacity identity for `R = q * W + s` with `0 <= s < W`:
    `W * (W * q^2 + 2 * s * q + s) = (q * W + s)^2 + s * (W - s)`. -/
theorem capacity_algebraic_identity (W q s : Int) :
    W * (W * q * q + 2 * s * q + s) = (q * W + s) * (q * W + s) + s * (W - s) := by
  grind

/-- Universal capacity lower bound: if `n * W <= R^2`, `R = q * W + s`, `0 <= s < W`, `W >= 1`,
    then `n <= W * q^2 + 2 * s * q + s`. -/
theorem weighted_capacity_ge_n (n W q s R : Int)
    (hW : 1 ≤ W) (hs0 : 0 ≤ s) (hsW : s < W)
    (hR : R = q * W + s) (hn : n * W ≤ R * R) :
    n ≤ W * q * q + 2 * s * q + s := by
  have hid := capacity_algebraic_identity W q s
  have hs_nonneg : 0 ≤ s * (W - s) := Int.mul_nonneg hs0 (by omega)
  have h1 : n * W ≤ W * (W * q * q + 2 * s * q + s) := by
    rw [hid, ← hR]
    omega
  have h2 : n * W ≤ (W * q * q + 2 * s * q + s) * W := by
    rw [Int.mul_comm W (W * q * q + 2 * s * q + s)] at h1; exact h1
  exact Int.le_of_mul_le_mul_right h2 hW

/-- Center-shaving remaining-legs bound:
    If `m` legs survive center-shaving with radius `r1`, each having length `>= r1 + 1`,
    then `m * (r1 + 1) + 1 <= n`. Combined with `n * W <= R^2` and `R <= W * (r1 + 1)`
    (which holds for `r1 = (R - 1) / W` since `R - 1 < W * ((R - 1)/W + 1)`),
    we must have `m < R` (i.e. `m <= R - 1`) for ALL `n, W >= 1`. -/
theorem spider_remaining_legs_lt_R (m r1 n W R : Int)
    (hW : 1 ≤ W) (hR : 1 ≤ R) (hr1 : 0 ≤ r1)
    (h_legs : m * (r1 + 1) + 1 ≤ n)
    (h_nW : n * W ≤ R * R)
    (h_div : R ≤ W * (r1 + 1)) :
    m < R := by
  have h_pos : 0 < W * (r1 + 1) := Int.mul_pos hW (by omega)
  have h_chain : m * W * (r1 + 1) + W ≤ R * R := by
    have h1 : (m * (r1 + 1) + 1) * W ≤ n * W := Int.mul_le_mul_of_nonneg_right h_legs (by omega)
    have h2 : m * W * (r1 + 1) + W = (m * (r1 + 1) + 1) * W := by grind
    omega
  have h_contra : ¬ (R ≤ m) := by
    intro hm
    have h3 : R * R ≤ m * (W * (r1 + 1)) := by
      have ha : R * R ≤ m * R := Int.mul_le_mul_of_nonneg_right hm (by omega)
      have hb : m * R ≤ m * (W * (r1 + 1)) := Int.mul_le_mul_of_nonneg_left h_div (by omega)
      omega
    have h4 : m * (W * (r1 + 1)) = m * W * (r1 + 1) := by grind
    omega
  omega

#print axioms capacity_algebraic_identity
#print axioms weighted_capacity_ge_n
#print axioms spider_remaining_legs_lt_R

end WeightedSpiderBurning

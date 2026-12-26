import Mathlib.Tactic

theorem runner_endpoint_positive (k r : ℤ) (hk : 2 ≤ k) (hr : 2 ≤ r) :
    k + 2 ≤ k ^ 2 + (2 * r - k) * (k + 1) := by
  have h : 0 ≤ (r - 2) * (k + 1) := mul_nonneg (by omega) (by omega)
  nlinarith

theorem runner_constant_comparison : 2 * (256 : Nat) ^ 2 < 375 ^ 2 := by
  decide

#print axioms runner_endpoint_positive
#print axioms runner_constant_comparison

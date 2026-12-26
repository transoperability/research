import Mathlib.Tactic

theorem deletion_slack_identity (w : ℤ) :
    20 - (8 * (9 - w) - (9 - w) * (8 - w)) = (w - 4) * (w - 5) := by
  ring

theorem deletion_slack_nonnegative (w : ℤ) : 0 ≤ (w - 4) * (w - 5) := by
  by_cases h : w ≤ 4
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

theorem deletion_slack_empty_clique : (0 - 4 : ℤ) * (0 - 5) = 20 := by
  norm_num

#print axioms deletion_slack_identity
#print axioms deletion_slack_nonnegative
#print axioms deletion_slack_empty_clique

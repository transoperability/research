-- Init-only Lean 4 formalization of the arithmetic & transfer inequalities for
-- Finite-Window Translation-Invariance Farkas Transfer in (k, n)-Consecutive Secret Sharing.
-- Zero Mathlib imports, zero sorry.

namespace ConsecutiveSSShiftTransfer

/-- Exact improvement over the prior infinite-family lower bound 7/4 = 1.75:
    17/9 > 7/4 (since 17 * 4 = 68 > 63 = 7 * 9). -/
theorem seventeen_ninths_gt_seven_fourths : 17 * 4 > 7 * 9 := by
  decide

/-- Gap to the universal F_3-linear upper bound 2 is exactly 1/9 (5.56%):
    17/9 < 2 (since 17 < 18). -/
theorem seventeen_ninths_lt_two : 17 < 2 * 9 := by
  decide

/-- Sharp finite-n crossing threshold for L_{3, n} from the (3, 8) certificate
    (B = 17/9, K = 739/36):
    68*(n - 7) / (36*n + 487) > 7/4  <=>  4 * 68 * (n - 7) > 7 * (36 * n + 487)
    <=>  272*n - 1904 > 252*n + 3409  <=>  20*n > 5313  <=>  n >= 266. -/
theorem line_3_n_beats_seven_fourths_all_ge_266 (n : Nat) (hn : n ≥ 266) :
    4 * (68 * (n - 7)) > 7 * (36 * n + 487) := by
  omega

/-- Sharpness at n = 265: the transfer bound does not yet exceed 7/4. -/
theorem line_3_265_le_seven_fourths :
    4 * (68 * (265 - 7)) ≤ 7 * (36 * 265 + 487) := by
  decide

/-- Algebraic reduction of the sliding-window transfer denominator:
    For any n >= 8, (17/9) / (1 + (739/36)/(n-7)) = 68*(n-7) / (36*n + 487).
    Cross-multiplied integer identity: 68 * (n - 7) * 9 = 17 * (36 * (n - 7)). -/
theorem transfer_fraction_identity (n : Nat) (hn : n ≥ 8) :
    68 * (n - 7) * 9 = 17 * (36 * (n - 7)) ∧ 36 * (n - 7) + 739 = 36 * n + 487 := by
  omega

/-- Abstract rational transfer lemma (cleared denominators in Nat):
    If S * (D + K) >= B * D with D > 0, then for every target ratio P/Q with
    B * Q * D > P * (D + K), we get S * Q > P (i.e. S > P/Q). -/
theorem abstract_window_transfer_gt
    (S B K D P Q : Nat)
    (h_dual : S * (D + K) ≥ B * D)
    (h_thresh : B * D * Q > P * (D + K)) :
    S * Q > P := by
  have h1 : (S * Q) * (D + K) ≥ B * D * Q := by
    calc (S * Q) * (D + K)
        = (S * (D + K)) * Q := by
            rw [Nat.mul_right_comm]
      _ ≥ (B * D) * Q := Nat.mul_le_mul_right Q h_dual
  have h2 : (S * Q) * (D + K) > P * (D + K) := Nat.lt_of_lt_of_le h_thresh h1
  exact Nat.lt_of_mul_lt_mul_right h2

/-- Wrap-around exclusion index bound: for any W >= 1 and n >= W + 1,
    every subset of {0, ..., W - 1} misses vertex W < n, so cyclic blocks
    cannot wrap across vertex W. -/
theorem circle_window_misses_W (W n : Nat) (h : n ≥ W + 1) : W < n := by
  omega

#print axioms seventeen_ninths_gt_seven_fourths
#print axioms line_3_n_beats_seven_fourths_all_ge_266
#print axioms abstract_window_transfer_gt
#print axioms circle_window_misses_W

end ConsecutiveSSShiftTransfer

-- Lean 4 arithmetic for contraction sizes and threshold comparisons
-- in consecutive secret sharing.

namespace UniversalConsecutiveSS

/-- 79/36 strictly exceeds 2 (79 > 72). -/
theorem universal_79_36_gt_two : 79 > 2 * 36 := by
  decide

/-- 79/36 strictly beats Herranz-Saez (DCC 2025, Thm. 10) bound (2k - 1)/k for ALL k >= 1. -/
theorem universal_79_36_beats_hs25 (k : Nat) (hk : k ≥ 1) :
    79 * k > (2 * k - 1) * 36 := by
  omega

/-- Key quadratic inequality for k >= 8 and n >= 2k + 1: n*(k - 4) >= k*k. -/
theorem quad_threshold_k_ge_8 (k n : Nat) (hk : k ≥ 8) (hn : n ≥ 2 * k + 1) :
    n * (k - 4) ≥ k * k := by
  have h1 : n * (k - 4) ≥ (2 * k + 1) * (k - 4) := Nat.mul_le_mul_right (k - 4) hn
  have h2 : (2 * k + 1) * (k - 4) ≥ k * k := by
    have hk_eq : k = (k - 8) + 8 := by omega
    generalize hm : k - 8 = m at hk_eq
    subst hk_eq
    have h_sub : (m + 8) - 4 = m + 4 := by omega
    rw [h_sub]
    have h_lhs : (2 * (m + 8) + 1) * (m + 4) = 2 * (m * m) + 25 * m + 68 := by
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc]
      omega
    have h_rhs : (m + 8) * (m + 8) = m * m + 16 * m + 64 := by
      simp only [Nat.mul_add, Nat.add_mul]
      omega
    rw [h_lhs, h_rhs]
    have hmm : 2 * (m * m) ≥ m * m := by omega
    omega
  exact Nat.le_trans h2 h1

/-- Core arithmetic witness for Balanced Contraction from k0 = 4 to any k >= 8, n >= 2k + 1:
    n0 := (5 * n) / (k + 1) satisfies n0 >= 9, 4 * n <= n0 * k, and n0 * (k + 1) <= 5 * n. -/
theorem balanced_contraction_witness_k_ge_8 (k n : Nat) (hk : k ≥ 8) (hn : n ≥ 2 * k + 1) :
    let n0 := (5 * n) / (k + 1)
    n0 ≥ 9 ∧ 4 * n ≤ n0 * k ∧ n0 * (k + 1) ≤ 5 * n := by
  intro n0
  have hk_pos : 0 < k + 1 := by omega
  have h_upper : n0 * (k + 1) ≤ 5 * n := by
    simpa [n0] using Nat.div_mul_le_self (5 * n) (k + 1)
  have h_n0_ge_9 : n0 ≥ 9 := by
    have h9 : 9 * (k + 1) ≤ 5 * n := by omega
    exact (Nat.le_div_iff_mul_le hk_pos).2 h9
  have h_mod : n0 * (k + 1) + (5 * n) % (k + 1) = 5 * n := by
    have hdm := Nat.div_add_mod (5 * n) (k + 1)
    rw [Nat.mul_comm] at hdm
    simpa [n0] using hdm
  have h_mod_lt : (5 * n) % (k + 1) < k + 1 := Nat.mod_lt (5 * n) hk_pos
  have h_lower_mul : n0 * (k + 1) + k ≥ 5 * n := by omega
  have h_mul_k : (n0 * k) * (k + 1) + k * k ≥ 5 * n * k := by
    have h_step : (n0 * (k + 1) + k) * k ≥ (5 * n) * k := Nat.mul_le_mul_right k h_lower_mul
    have h_assoc : (n0 * (k + 1) + k) * k = (n0 * k) * (k + 1) + k * k := by
      rw [Nat.add_mul, Nat.mul_right_comm n0 (k + 1) k]
    rw [h_assoc] at h_step
    exact h_step
  have h_split : 5 * n * k = 4 * n * (k + 1) + n * (k - 4) := by
    have hk4 : k = (k - 4) + 4 := by omega
    have hnk : n * k = n * (k - 4) + 4 * n := by
      calc
        n * k = n * ((k - 4) + 4) := congrArg (fun i => n * i) hk4
        _ = n * (k - 4) + 4 * n := by rw [Nat.mul_add, Nat.mul_comm n 4]
    calc
      5 * n * k = 5 * (n * k) := Nat.mul_assoc 5 n k
      _ = 4 * (n * k) + 4 * n + n * (k - 4) := by omega
      _ = 4 * n * (k + 1) + n * (k - 4) := by simp [Nat.mul_add, Nat.mul_assoc]
  have h_quad : n * (k - 4) ≥ k * k := quad_threshold_k_ge_8 k n hk hn
  have h_cancel : (n0 * k) * (k + 1) ≥ (4 * n) * (k + 1) := by
    omega
  have h_4n : 4 * n ≤ n0 * k := Nat.le_of_mul_le_mul_right h_cancel hk_pos
  exact ⟨h_n0_ge_9, h_4n, h_upper⟩

/-- Stronger witness for 79/36 (n0 >= 12) whenever k >= 8 and 5 * n >= 12 * (k + 1). -/
theorem balanced_contraction_79_36_k_ge_8 (k n : Nat) (hk : k ≥ 8) (hn : 5 * n ≥ 12 * (k + 1)) :
    let n0 := (5 * n) / (k + 1)
    n0 ≥ 12 ∧ 4 * n ≤ n0 * k ∧ n0 * (k + 1) ≤ 5 * n := by
  intro n0
  have hk_pos : 0 < k + 1 := by omega
  have h_2k1 : n ≥ 2 * k + 1 := by omega
  have h_base := balanced_contraction_witness_k_ge_8 k n hk h_2k1
  have h_n0_ge_12 : n0 ≥ 12 := (Nat.le_div_iff_mul_le hk_pos).2 hn
  exact ⟨h_n0_ge_12, h_base.2.1, h_base.2.2⟩

/-- Prop. 6 finite-n line threshold where 79*(n - (k - 1)) / (36*n) > 2. -/
theorem prop6_line_beats_two (k n : Nat) (_hk : k ≥ 1) (hn : 7 * n > 79 * (k - 1)) :
    79 * (n - (k - 1)) > 2 * (36 * n) := by
  omega

#print axioms universal_79_36_gt_two
#print axioms universal_79_36_beats_hs25
#print axioms quad_threshold_k_ge_8
#print axioms balanced_contraction_witness_k_ge_8
#print axioms balanced_contraction_79_36_k_ge_8
#print axioms prop6_line_beats_two

end UniversalConsecutiveSS

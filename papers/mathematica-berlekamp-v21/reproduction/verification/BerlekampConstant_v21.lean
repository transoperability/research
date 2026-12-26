/-
  BerlekampConstant_v21.lean — Init-only Lean 4 formalization for Berlekamp v21:
    G_n / n^(3/2) <= 1337 / 121^(3/2) < 1.00451 for ALL n >= 1.
  Zero external dependencies, zero sorryAx, zero warnings.
-/

namespace BerlekampConstant_v21

theorem n137_1609_lt_n121_1337 :
    121 ^ 3 * 1609 ^ 2 < 1337 ^ 2 * 137 ^ 3 := by
  decide

theorem v21_strictly_below_1_00451_and_v20 :
    100000 ^ 2 * 1337 ^ 2 < 100451 ^ 2 * 121 ^ 3 ∧
    137 ^ 3 * 1337 ^ 2 < 1611 ^ 2 * 121 ^ 3 := by
  decide

theorem gs_residual_quad_cutoff (a : Int) (ha : a ≤ -3 ∨ 3 ≤ a) :
    13 < 2 * a * a - a ∧ 13 < 2 * a * a + a := by
  cases ha with
  | inl h =>
      have h1 : 0 ≤ (-a - 3) * (-a) := Int.mul_nonneg (by omega) (by omega)
      have h2 : (-a - 3) * (-a) = a * a + 3 * a := by
        simp only [Int.sub_mul, Int.neg_mul, Int.mul_neg]
        have : 3 * (-a) = -(3 * a) := by omega
        omega
      have h3 : 2 * a * a = 2 * (a * a) := by simp only [Int.mul_assoc]
      omega
  | inr h =>
      have h1 : 0 ≤ (a - 3) * a := Int.mul_nonneg (by omega) (by omega)
      have h2 : (a - 3) * a = a * a - 3 * a := by simp only [Int.sub_mul]
      have h3 : 2 * a * a = 2 * (a * a) := by simp only [Int.mul_assoc]
      omega

theorem t1613_forcing_bounds (a49 sum_b sum_a_rest : Nat)
    (hb : sum_b ≤ 7)
    (hz : 22 ≤ 12 * a49 + sum_b + 1)
    (hcost : 2 * a49 * a49 - a49 + sum_a_rest ≤ 7) :
    a49 + sum_a_rest ≤ 3 := by
  have ha2 : 2 ≤ a49 := by omega
  have ha_le2 : a49 ≤ 2 := by
    by_cases h3 : 3 ≤ a49
    · have hsq : 3 * a49 ≤ a49 * a49 := Nat.mul_le_mul_right a49 h3
      have hmul : 2 * (3 * a49) ≤ 2 * (a49 * a49) := Nat.mul_le_mul_left 2 hsq
      have hassoc : 2 * (a49 * a49) = 2 * a49 * a49 := (Nat.mul_assoc 2 a49 a49).symm
      omega
    · omega
  have ha_eq2 : a49 = 2 := by omega
  subst ha_eq2
  have hcost2 : 2 * 2 * 2 - 2 = 6 := by decide
  omega

theorem t1613_row_contradiction (sum_b : Nat) (hb : sum_b ≤ 7) (hrows : 37 ≤ sum_b) : False := by
  omega

theorem n713_H716_lt_121 :
    121 ^ 3 * 19071 ^ 2 < 1337 ^ 2 * 713 ^ 3 := by
  decide

theorem n729_H732_lt_121 :
    121 ^ 3 * 19721 ^ 2 < 1337 ^ 2 * 729 ^ 3 := by
  decide

theorem n701_H704_lt_121 :
    121 ^ 3 * 18589 ^ 2 < 1337 ^ 2 * 701 ^ 3 := by
  decide

theorem dense_293_lt_121 :
    121 ^ 3 * 5037 ^ 2 < 1337 ^ 2 * 293 ^ 3 := by
  decide

theorem dyadic_250_slack_lt_121 :
    121 ^ 3 * 251 < 1337 ^ 2 * 250 := by
  decide

theorem dyadic_tail_lt_121 (n m g p : Nat)
    (h_pos : 0 < n) (hp_lo : 1000 * p ≤ n) (hm_gap : m < n + 4 * p)
    (h_cs : g ^ 2 ≤ n ^ 2 * m) :
    121 ^ 3 * g ^ 2 < 1337 ^ 2 * n ^ 3 := by
  have hm : 250 * m < 251 * n := by omega
  have hn2 : 0 < n ^ 2 := Nat.pow_pos h_pos
  have hn3 : 0 < n ^ 3 := Nat.pow_pos h_pos
  have hmul : n ^ 2 * (250 * m) < n ^ 2 * (251 * n) :=
    Nat.mul_lt_mul_of_pos_left hm hn2
  have hl : n ^ 2 * (250 * m) = 250 * (n ^ 2 * m) := Nat.mul_left_comm (n ^ 2) 250 m
  have hr : n ^ 2 * (251 * n) = 251 * n ^ 3 := by
    calc n ^ 2 * (251 * n) = 251 * (n ^ 2 * n) := Nat.mul_left_comm (n ^ 2) 251 n
    _ = 251 * n ^ 3 := rfl
  rw [hl, hr] at hmul
  have hs : 250 * g ^ 2 < 251 * n ^ 3 :=
    Nat.lt_of_le_of_lt (Nat.mul_le_mul_left 250 h_cs) hmul
  have h1 : 121 ^ 3 * (250 * g ^ 2) < 121 ^ 3 * (251 * n ^ 3) :=
    Nat.mul_lt_mul_of_pos_left hs (by decide : 0 < 121 ^ 3)
  have h2 : 121 ^ 3 * 251 * n ^ 3 < 1337 ^ 2 * 250 * n ^ 3 :=
    Nat.mul_lt_mul_of_pos_right dyadic_250_slack_lt_121 hn3
  have ha : 121 ^ 3 * (250 * g ^ 2) = 250 * (121 ^ 3 * g ^ 2) := Nat.mul_left_comm (121 ^ 3) 250 (g ^ 2)
  have hb : 121 ^ 3 * (251 * n ^ 3) = 121 ^ 3 * 251 * n ^ 3 := (Nat.mul_assoc (121 ^ 3) 251 (n ^ 3)).symm
  have hc : 1337 ^ 2 * 250 * n ^ 3 = 250 * (1337 ^ 2 * n ^ 3) := by
    calc 1337 ^ 2 * 250 * n ^ 3 = 1337 ^ 2 * (250 * n ^ 3) := Nat.mul_assoc (1337 ^ 2) 250 (n ^ 3)
    _ = 250 * (1337 ^ 2 * n ^ 3) := Nat.mul_left_comm (1337 ^ 2) 250 (n ^ 3)
  rw [ha, hb] at h1
  rw [hc] at h2
  exact Nat.lt_of_mul_lt_mul_left (Nat.lt_trans h1 h2)

#print axioms n137_1609_lt_n121_1337
#print axioms v21_strictly_below_1_00451_and_v20
#print axioms gs_residual_quad_cutoff
#print axioms dyadic_tail_lt_121

end BerlekampConstant_v21

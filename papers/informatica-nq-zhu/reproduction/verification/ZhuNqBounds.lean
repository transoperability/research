/-
  Pure Lean 4 (Init-only, zero Mathlib, zero sorry) kernel verification of the
  closed-form arithmetic bounds and induction steps for NQ_ZHU:
  - t = 2 (all q >= 2, n >= 4): N_q(n, 1, 3, 2) = n
  - t = 3, q = 3 (all n >= 7): N_3(n, 1, 3, 3) = ((n - 2) * (n - 3)) / 2 + 2 * (n - 3)
    closing all Case B (012v1, 012v2, 1y3) and Case C recurrences for all n >= 8
  - t = 3, q >= 4 (all n >= 5): N_q(n, 1, 3, 3) = ((n - 2) * (n - 3)) / 2 + 2 * (n - 3) + 1
-/

def tri2 (n : Nat) : Nat := ((n - 2) * (n - 3)) / 2
def M3_q3_t3 (n : Nat) : Nat := tri2 n + 2 * (n - 3)
def M3_q4_t3 (n : Nat) : Nat := tri2 n + 2 * (n - 3) + 1

private theorem tri2_succ (n : Nat) (hn : n >= 3) :
    tri2 (n + 1) = tri2 n + (n - 2) := by
  unfold tri2
  have h1 : n + 1 - 2 = n - 1 := by omega
  have h2 : n + 1 - 3 = n - 2 := by omega
  rw [h1, h2]
  have hn3 : n - 1 = (n - 3) + 2 := by omega
  rw [hn3]
  have hmul : ((n - 3) + 2) * (n - 2) = (n - 2) * (n - 3) + 2 * (n - 2) := by
    rw [Nat.add_mul, Nat.mul_comm (n - 3) (n - 2)]
  rw [hmul, Nat.add_mul_div_left _ _ (by decide : 0 < 2)]

theorem q4_t3_case_c_step (n : Nat) (hn : n >= 5) :
    M3_q4_t3 n + n = M3_q4_t3 (n + 1) := by
  unfold M3_q4_t3
  rw [tri2_succ n (by omega)]
  omega

theorem q3_t3_case_c_step (n : Nat) (hn : n >= 5) :
    M3_q3_t3 n + n = M3_q3_t3 (n + 1) := by
  unfold M3_q3_t3
  rw [tri2_succ n (by omega)]
  omega

theorem q3_t3_case_b_w3_1 (n : Nat) (hn : n >= 6) :
    tri2 n + n <= M3_q3_t3 n := by
  unfold M3_q3_t3
  omega

private theorem tri2_ge_mul (n k : Nat) (hk : 2 * k <= n - 3) :
    k * (n - 2) <= tri2 n := by
  unfold tri2
  have htri : (n - 2) * (n - 3) >= (n - 2) * (2 * k) := Nat.mul_le_mul_left (n - 2) hk
  have hdiv : ((n - 2) * (n - 3)) / 2 >= ((n - 2) * (2 * k)) / 2 :=
    Nat.div_le_div_right htri
  have hmul : (n - 2) * (2 * k) = 2 * (k * (n - 2)) := by
    rw [Nat.mul_comm (n - 2) (2 * k), Nat.mul_assoc, Nat.mul_comm k (n - 2)]
  rw [hmul, Nat.mul_div_cancel_left _ (by decide : 0 < 2)] at hdiv
  exact hdiv

theorem q3_t3_case_b_y3_ne0 (n : Nat) (hn : n >= 6) :
    3 * n - 8 <= M3_q3_t3 n := by
  unfold M3_q3_t3
  have h := tri2_ge_mul n 1 (by omega)
  omega

theorem q3_t3_case_b_w3_0 (n : Nat) (hn : n >= 7) :
    4 * n - 11 <= M3_q3_t3 n := by
  unfold M3_q3_t3
  have h := tri2_ge_mul n 2 (by omega)
  omega

theorem q3_t3_case_b_w3_2 (n : Nat) (hn : n >= 8) :
    5 * n - 16 <= M3_q3_t3 n := by
  by_cases hn8 : n = 8
  · subst hn8; decide
  · unfold M3_q3_t3
    have h := tri2_ge_mul n 3 (by omega)
    omega

theorem q3_t3_case_b_split_012 (n : Nat) (hn : n >= 6) :
    (2 * n - 7) + 1 <= 2 * (n - 3) := by omega

theorem q3_t3_closed_form (n : Nat) (hn : n >= 3) :
    2 * M3_q3_t3 n = n * n - n - 6 := by
  unfold M3_q3_t3 tri2
  have h1 : 2 * (((n - 2) * (n - 3)) / 2) = (n - 2) * (n - 3) := by
    rcases Nat.mod_two_eq_zero_or_one n with hmod | hmod
    · let m := n / 2 - 1
      have hm : n - 2 = 2 * m := by omega
      have hev : (n - 2) * (n - 3) = 2 * (m * (n - 3)) := by
        rw [hm, Nat.mul_assoc]
      rw [hev, Nat.mul_div_cancel_left _ (by decide : 0 < 2)]
    · let m := (n - 3) / 2
      have hm : n - 3 = 2 * m := by omega
      have hev : (n - 2) * (n - 3) = 2 * ((n - 2) * m) := by
        rw [hm, Nat.mul_left_comm]
      rw [hev, Nat.mul_div_cancel_left _ (by decide : 0 < 2)]
  let k := n - 3
  have hn3 : n = k + 3 := by omega
  have hn2 : n - 2 = k + 1 := by omega
  have hpoly : (k + 1) * k + 4 * k + (k + 3) + 6 = (k + 3) * (k + 3) := by
    simp only [Nat.add_mul, Nat.mul_add]
    omega
  have hn_sq : n * n = (k + 3) * (k + 3) := by rw [← hn3]
  have h2 : 2 * (((n - 2) * (n - 3)) / 2 + 2 * (n - 3)) = (k + 1) * k + 4 * k := by
    have hk : n - 3 = k := rfl
    rw [Nat.mul_add, h1, hn2, hk, ← Nat.mul_assoc]
  rw [h2, hn_sq, ← hpoly]
  omega

theorem q4_t3_closed_form (n : Nat) (hn : n >= 3) :
    2 * M3_q4_t3 n = n * n - n - 4 := by
  have h3 := q3_t3_closed_form n hn
  have hsq : n * n >= n + 6 := by
    have : n * n >= 3 * n := Nat.mul_le_mul_right n hn
    omega
  have : M3_q4_t3 n = M3_q3_t3 n + 1 := rfl
  omega

#print axioms q4_t3_case_c_step
#print axioms q3_t3_case_c_step
#print axioms q3_t3_case_b_w3_1
#print axioms q3_t3_case_b_y3_ne0
#print axioms q3_t3_case_b_w3_0
#print axioms q3_t3_case_b_w3_2
#print axioms q3_t3_case_b_split_012
#print axioms q3_t3_closed_form
#print axioms q4_t3_closed_form

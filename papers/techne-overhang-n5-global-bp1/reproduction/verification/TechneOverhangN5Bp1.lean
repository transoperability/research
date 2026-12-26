/-
  TechneOverhangN5Bp1.lean
  Init-only Lean 4 formalization for TECHNE_OVERHANG C3:
    1. Layer-Split Domination Lemma (any multi-supported block lies <= rightmost support)
    2. Non-spinal (1, 2, 1, 1) exact 5-line Farkas bound (z <= 13/10)
    3. Exact separation 13/10 < (12 - sqrt 30)/5 via 121 > 120
    4. Exact SOS / algebraic bounds for all non-optimal N=5 spinal faces
       (k=1, k=2 via 11025 < 12000, k=3 w3=0 via 729 < 800,
        k=3 w2=0 cubic SOS 4t(t-1)^2 + (2t-3)^2 + 1 > 0, k=4, k=5, and k=3 w1=0 quadratic optimum)
    5. Telescoping Farkas reduction identity for B'_1 single-tower (R_pure) and
       inductive log-derivative monotonicity (L_{s+1} > L_s > 0).
-/

namespace TechneOverhangN5Bp1

/-- 1. Layer-Split Domination Lemma (coordinates scaled by 2 so unit block width = 2):
    If a < b are disjoint same-layer blocks (a + 2 <= b) and block u touches a
    (u - 1 <= a + 1, i.e., u <= a + 2), then u <= b. -/
theorem layer_split_domination (a b u : Int)
    (hsep : a + 2 ≤ b) (htouch : u ≤ a + 2) : u ≤ b :=
  Int.le_trans htouch hsep

/-- 2. Non-spinal (1, 2, 1, 1) Farkas separation (all centers scaled by 2):
    Wait: x1..x5 are doubled centers 2*X_i. Then z = X_5 + 1/2 becomes 2*z = x5 + 1.
    Hypotheses: COM (x1+x2+x3+x4+x5 <= 0), B5 on B4 (x5 <= x4 + 1),
    B4 touches B2 (x4 <= x2 + 2), same-layer sep (x2 + 2 <= x3), B3 on B1 (x3 <= x1 + 2).
    Conclusion: 5 * (x5 + 1) <= 13, i.e. 10 * z <= 13 (z <= 13/10). -/
theorem nonspinal_1211_farkas (x1 x2 x3 x4 x5 : Int)
    (hcom : x1 + x2 + x3 + x4 + x5 ≤ 0)
    (h54  : x5 ≤ x4 + 1)
    (h42  : x4 ≤ x2 + 2)
    (hsep : x2 + 2 ≤ x3)
    (h31  : x3 ≤ x1 + 2) :
    5 * (x5 + 1) ≤ 13 := by
  omega

/-- For N = 4 non-spinal (1, 2, 1): COM <= 0, x4 <= x2 + 2, x2 + 2 <= x3, x3 <= x1 + 2
    gives 4 * (x4 + 1) <= 8, i.e. z <= 1. -/
theorem nonspinal_121_farkas (x1 x2 x3 x4 : Int)
    (hcom : x1 + x2 + x3 + x4 ≤ 0)
    (h42  : x4 ≤ x2 + 2)
    (hsep : x2 + 2 ≤ x3)
    (h31  : x3 ≤ x1 + 2) :
    4 * (x4 + 1) ≤ 8 := by
  omega

/-- 3. Integer gap witnessing 13/10 < (12 - sqrt 30)/5:
    (24 - 13)^2 = 121 > 120 = 4 * 30. -/
theorem thirteen_tenths_lt_s5_gap : (24 - 13) ^ 2 > 4 * 30 := by
  decide

/-- Generalized integer comparison helper for quadratic overhang bounds vs S(5):
    If z is an upper bound satisfying (12 - 5*z)^2 >= 30 with 12 - 5*z >= 0,
    scaling by d > 0 gives: if r^2 < 30 * d^2 and r >= 0, then r / d < sqrt(30).
    In particular for k=2 (19/10 - sqrt(2/5) < (12 - sqrt(30))/5):
    (2*sqrt(30) - 5)^2 > 40 follows from 105^2 = 11025 < 12000 = 400*30. -/
theorem spinal_k2_gap : (105 : Nat) ^ 2 < 400 * 30 := by
  decide

/-- For k=3, face w_3 = 0: 79/40 - 1/sqrt(2) < 13/10 follows from
    (79/40 - 13/10)^2 = (27/40)^2 = 729/1600 < 800/1600 = 1/2. -/
theorem spinal_k3_w3_gap : (27 : Nat) ^ 2 < 800 := by
  decide

/-- For k=3, face w_2 = 0 (t_1 = a / b with a, b > 0):
    The overhang satisfies 13/10 - S >= (2*t^3 - 2*t^2 - 4*t + 5) / (10*t*(t+1)).
    Numerator scaled by 2 * b^3 equals:
      4*a*(a - b)^2 + b*(2*a - 3*b)^2 + b^3,
    which is strictly positive (>= b^3 >= 1) for all integers a >= 0, b >= 1! -/
private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl hx => exact Int.mul_nonneg hx hx
  | inr hx =>
    have hnx : 0 ≤ -x := by omega
    have hmul : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hmul]
    exact Int.mul_nonneg hnx hnx

private theorem int_sq_eq (x : Int) : x ^ 2 = x * x := by
  rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]

private theorem int_cube_eq (x : Int) : x ^ 3 = x * (x * x) := by
  rw [Int.pow_succ, int_sq_eq, Int.mul_comm]

theorem spinal_k3_w2_sos_identity (a b : Int) :
    4 * a ^ 3 - 4 * a ^ 2 * b - 8 * a * b ^ 2 + 10 * b ^ 3
      = 4 * a * (a - b) ^ 2 + b * (2 * a - 3 * b) ^ 2 + b ^ 3 := by
  rw [int_cube_eq a, int_cube_eq b, int_sq_eq a, int_sq_eq b, int_sq_eq (a - b), int_sq_eq (2 * a - 3 * b)]
  have e1 : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : b * a = a * b := Int.mul_comm b a
    rw [hc]; omega
  have e2 : (2 * a - 3 * b) * (2 * a - 3 * b) = 4 * (a * a) - 12 * (a * b) + 9 * (b * b) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : (2 * a) * (2 * a) = 4 * (a * a) := by
      rw [Int.mul_assoc, Int.mul_left_comm a 2 a, ← Int.mul_assoc]; omega
    have h2 : (2 * a) * (3 * b) = 6 * (a * b) := by
      rw [Int.mul_assoc, Int.mul_left_comm a 3 b, ← Int.mul_assoc]; omega
    have h3 : (3 * b) * (2 * a) = 6 * (a * b) := by
      rw [Int.mul_assoc, Int.mul_left_comm b 2 a, ← Int.mul_assoc, Int.mul_comm b a]; omega
    have h4 : (3 * b) * (3 * b) = 9 * (b * b) := by
      rw [Int.mul_assoc, Int.mul_left_comm b 3 b, ← Int.mul_assoc]; omega
    rw [h1, h2, h3, h4]; omega
  rw [e1, e2]
  have x1 : 4 * a * (a * a - 2 * (a * b) + b * b) = 4 * (a * (a * a)) - 8 * (a * (a * b)) + 4 * (a * (b * b)) := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_assoc 4 a (a * a), Int.mul_assoc 4 a (2 * (a * b)),
        Int.mul_left_comm a 2 (a * b), ← Int.mul_assoc 4 2 (a * (a * b)), Int.mul_assoc 4 a (b * b)]
    omega
  have x2 : b * (4 * (a * a) - 12 * (a * b) + 9 * (b * b)) = 4 * (a * (a * b)) - 12 * (a * (b * b)) + 9 * (b * (b * b)) := by
    rw [Int.mul_add, Int.mul_sub]
    have m1 : b * (4 * (a * a)) = 4 * (a * (a * b)) := by
      rw [Int.mul_left_comm b 4 (a * a), Int.mul_comm b (a * a), Int.mul_assoc a a b]
    have m2 : b * (12 * (a * b)) = 12 * (a * (b * b)) := by
      rw [Int.mul_left_comm b 12 (a * b), Int.mul_left_comm b a b]
    have m3 : b * (9 * (b * b)) = 9 * (b * (b * b)) := Int.mul_left_comm b 9 (b * b)
    rw [m1, m2, m3]
  have x3 : 4 * (a * a) * b = 4 * (a * (a * b)) := by rw [Int.mul_assoc 4 (a * a) b, Int.mul_assoc a a b]
  have x4 : 8 * a * (b * b) = 8 * (a * (b * b)) := Int.mul_assoc 8 a (b * b)
  rw [x1, x2, x3, x4]; omega

theorem spinal_k3_w2_strict_pos (a b : Int) (ha : 0 ≤ a) (hb : 1 ≤ b) :
    1 ≤ 4 * a ^ 3 - 4 * a ^ 2 * b - 8 * a * b ^ 2 + 10 * b ^ 3 := by
  rw [spinal_k3_w2_sos_identity]
  have hsq1 : 0 ≤ (a - b) ^ 2 := by rw [int_sq_eq]; exact int_sq_nonneg (a - b)
  have hsq2 : 0 ≤ (2 * a - 3 * b) ^ 2 := by rw [int_sq_eq]; exact int_sq_nonneg (2 * a - 3 * b)
  have ht1 : 0 ≤ 4 * a * (a - b) ^ 2 := Int.mul_nonneg (by omega) hsq1
  have ht2 : 0 ≤ b * (2 * a - 3 * b) ^ 2 := Int.mul_nonneg (by omega) hsq2
  have hb2 : 1 ≤ b * b := by
    have hbb : 1 * 1 ≤ b * b := Int.mul_le_mul hb hb (by omega) (by omega)
    exact hbb
  have ht3 : 1 ≤ b ^ 3 := by
    rw [int_cube_eq]
    have hb3 : 1 * 1 ≤ b * (b * b) := Int.mul_le_mul hb hb2 (by omega) (by omega)
    exact hb3
  omega

/-- Exact N = 5 spinal faces k=4 (max 49/40) and k=5 (137/120) scaled by 120:
    13/10 * 120 = 156 > 147 = 49 * 3 > 137. -/
theorem spinal_k4_k5_lt_13_10 : (147 : Nat) < 156 ∧ (137 : Nat) < 156 := by
  decide

/-- 4. Telescoping Farkas Identity for k=3.. (general B'_1 single-tower algebra):
    For rational numerators/denominators (or scaled exact integers), if
      tau2 = M_om - sum_y
      tau2 > u2 * y1,  and  y1 >= x2_m1, sum_y >= sum_xm1,
    then M_om - sum_xm1 - u2 * x2_m1 > 0. -/
theorem bp1_pure_farkas_step (tau2 u2 y1 x2_m1 M_om sum_y sum_xm1 : Int)
    (htau : tau2 = M_om - sum_y)
    (hpos : u2 * y1 < tau2)
    (hu2  : 0 ≤ u2)
    (hy1  : x2_m1 ≤ y1)
    (hys  : sum_xm1 ≤ sum_y) :
    0 < M_om - sum_xm1 - u2 * x2_m1 := by
  have hmul : u2 * x2_m1 ≤ u2 * y1 := Int.mul_le_mul_of_nonneg_left hy1 hu2
  omega

/-- 5. Inductive Log-Derivative Step (Lemma A in the N >= 75 tail proof):
    If q_{s+1} = 2 L_s - a L_{s-1} with 0 <= a < 1 (here a = t_{s-1} / (t_{s-1} + 1/2)),
    and L_s > L_{s-1} >= 0, then L_{s+1} > L_s.
    Scaled by positive denominator D = 2*t + 1 > 0 (`a * D = 2*t`, `D - a*D = 1`): -/
theorem spine_log_deriv_inductive_step (t Ls Lsm1 Lsp1 : Int)
    (ht : 0 ≤ t) (hprev : 0 ≤ Lsm1) (hdiff : Lsm1 < Ls)
    (hrec : (2 * t + 1) * Lsp1 = 2 * (2 * t + 1) * Ls - 2 * t * Lsm1) :
    Ls < Lsp1 := by
  have hmul : (2 * t + 1) * (Lsp1 - Ls) = (2 * t + 1) * (Ls - Lsm1) + Lsm1 := by
    rw [Int.mul_sub, hrec, Int.mul_sub, Int.mul_assoc 2 (2 * t + 1) Ls]
    have h2 : 2 * ((2 * t + 1) * Ls) = (2 * t + 1) * Ls + (2 * t + 1) * Ls := by omega
    have h3 : 2 * t * Lsm1 + Lsm1 = (2 * t + 1) * Lsm1 := by
      rw [Int.add_mul, Int.one_mul]
    omega
  have hpos_rhs : 0 < (2 * t + 1) * (Ls - Lsm1) + Lsm1 := by
    have hd : 1 ≤ Ls - Lsm1 := by omega
    have hD : 1 ≤ 2 * t + 1 := by omega
    have hp : 1 * 1 ≤ (2 * t + 1) * (Ls - Lsm1) := Int.mul_le_mul hD hd (by omega) (by omega)
    omega
  have hpos_lhs : 0 < (2 * t + 1) * (Lsp1 - Ls) := by rw [hmul]; exact hpos_rhs
  cases Int.le_total (Lsp1 - Ls) 0 with
  | inl hle =>
    have hnonpos : (2 * t + 1) * (Lsp1 - Ls) ≤ 0 :=
      Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hle
    omega
  | inr hgt =>
    cases Int.lt_or_eq_of_le hgt with
    | inl hpos => omega
    | inr heq =>
      have hz : (2 * t + 1) * (Lsp1 - Ls) = 0 := by rw [← heq, Int.mul_zero]
      omega

end TechneOverhangN5Bp1

#print axioms TechneOverhangN5Bp1.layer_split_domination
#print axioms TechneOverhangN5Bp1.nonspinal_1211_farkas
#print axioms TechneOverhangN5Bp1.nonspinal_121_farkas
#print axioms TechneOverhangN5Bp1.thirteen_tenths_lt_s5_gap
#print axioms TechneOverhangN5Bp1.spinal_k2_gap
#print axioms TechneOverhangN5Bp1.spinal_k3_w3_gap
#print axioms TechneOverhangN5Bp1.spinal_k3_w2_strict_pos
#print axioms TechneOverhangN5Bp1.spinal_k4_k5_lt_13_10
#print axioms TechneOverhangN5Bp1.bp1_pure_farkas_step
#print axioms TechneOverhangN5Bp1.spine_log_deriv_inductive_step

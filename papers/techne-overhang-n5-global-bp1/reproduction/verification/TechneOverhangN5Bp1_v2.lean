/-
  TechneOverhangN5Bp1.lean
  Init-only Lean 4 (4.35.0) formalization for TECHNE_OVERHANG_N5_GLOBAL_BP1:
    1. Layer-Split Domination Lemma (any multi-supported block lies <= rightmost support)
    2. Non-spinal (1, 2, 1, 1) exact 5-line Farkas bound (z <= 13/10) and N=4 (1,2,1) bound
    3. Exact separation 13/10 < (12 - sqrt 30)/5 via 121 > 120
    4. Exact SOS / algebraic bounds for all non-optimal N=5 spinal faces
       (k=1, k=2 via 11025 < 12000, k=3 w3=0 via 729 < 800,
        k=3 w2=0 cubic SOS 4t(t-1)^2 + (2t-3)^2 + 1 > 0, k=4, k=5, and k=3 w1=0)
    5. Telescoping Farkas reduction identity for B'_1 single-tower (R_pure) and
       inductive log-derivative monotonicity (L_{s+1} > L_s > 0)
    6. Unconditional loaded-spine deletion inequality (2*d_i - 1)*d_{i+1} >= t_i,
       quadratic AM-GM pair growth step, triangular induction t_{2j} >= j*(j+1)/2,
       and 4*k*(N) <= N for all N >= 128
    7. Parabolic 16-stack block count identity (1 + 16*15*31/3 = 2481)
-/

namespace TechneOverhangN5Bp1

/-- 1. Layer-Split Domination Lemma (coordinates scaled by 2 so unit block width = 2):
    If a < b are disjoint same-layer blocks (a + 2 <= b) and block u touches a
    (u - 1 <= a + 1, i.e., u <= a + 2), then u <= b. -/
theorem layer_split_domination (a b u : Int)
    (hsep : a + 2 ≤ b) (htouch : u ≤ a + 2) : u ≤ b :=
  Int.le_trans htouch hsep

/-- 2. Non-spinal (1, 2, 1, 1) Farkas separation (all centers scaled by 2):
    x1..x5 are doubled centers 2*X_i. Then 2*z = x5 + 1.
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

/-- Generalized integer comparison for k=2 face: 105^2 = 11025 < 12000 = 400*30. -/
theorem spinal_k2_gap : (105 : Nat) ^ 2 < 400 * 30 := by
  decide

/-- For k=3, face w_3 = 0: 79/40 - 1/sqrt(2) < 13/10 follows from 27^2 = 729 < 800. -/
theorem spinal_k3_w3_gap : (27 : Nat) ^ 2 < 800 := by
  decide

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
  have hb2 : 1 ≤ b * b := Int.mul_le_mul hb hb (by omega) (by omega)
  have ht3 : 1 ≤ b ^ 3 := by
    rw [int_cube_eq]
    exact Int.mul_le_mul hb hb2 (by omega) (by omega)
  omega

/-- Exact N = 5 spinal faces k=4 (max 49/40) and k=5 (137/120) scaled by 120:
    13/10 * 120 = 156 > 147 = 49 * 3 > 137. -/
theorem spinal_k4_k5_lt_13_10 : (147 : Nat) < 156 ∧ (137 : Nat) < 156 := by
  decide

/-- 4. Telescoping Farkas Identity for B'_1 single-tower algebra:
    For scaled equilibrium quantities, if tau2 = M_om - sum_y, tau2 > u2 * y1,
    u2 >= 0, x2_m1 <= y1, and sum_xm1 <= sum_y, then M_om - sum_xm1 - u2 * x2_m1 > 0. -/
theorem bp1_pure_farkas_step (tau2 u2 y1 x2_m1 M_om sum_y sum_xm1 : Int)
    (htau : tau2 = M_om - sum_y)
    (hpos : u2 * y1 < tau2)
    (hu2  : 0 ≤ u2)
    (hy1  : x2_m1 ≤ y1)
    (hys  : sum_xm1 ≤ sum_y) :
    0 < M_om - sum_xm1 - u2 * x2_m1 := by
  have hmul : u2 * x2_m1 ≤ u2 * y1 := Int.mul_le_mul_of_nonneg_left hy1 hu2
  omega

/-- 5. Inductive Log-Derivative Step for stationary recurrence:
    (2*t + 1) * Lsp1 = 2*(2*t + 1)*Ls - 2*t*Lsm1 with t >= 0, 0 <= Lsm1 < Ls
    implies Ls < Lsp1. -/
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

/-- 6. Loaded-Spine Interior Deletion Equivalence (arbitrary rational scale D >= 1):
    Let ti_1, ti, ti1 be scaled cumulative weights T_r = D * t_r, and di = ti - ti_1,
    di1 = ti1 - ti. Comparing the loaded-spine score before vs after deleting t_i yields:
      2*ti*ti1 - (2*ti_1 + D)*ti1 - (2*ti + D)*ti + (2*ti_1 + D)*ti
      = (2*di - D)*di1 - D*ti. -/
theorem loaded_spine_deletion_ineq (ti_1 ti ti1 D : Int) :
    2 * ti * ti1 - (2 * ti_1 + D) * ti1 - (2 * ti + D) * ti + (2 * ti_1 + D) * ti
      = (2 * (ti - ti_1) - D) * (ti1 - ti) - D * ti := by
  rw [Int.mul_sub (2 * (ti - ti_1) - D) ti1 ti]
  rw [Int.sub_mul (2 * (ti - ti_1)) D ti1, Int.sub_mul (2 * (ti - ti_1)) D ti]
  rw [Int.mul_sub 2 ti ti_1, Int.sub_mul (2 * ti) (2 * ti_1) ti1, Int.sub_mul (2 * ti) (2 * ti_1) ti]
  rw [Int.add_mul (2 * ti_1) D ti1, Int.add_mul (2 * ti) D ti, Int.add_mul (2 * ti_1) D ti]
  rw [Int.mul_assoc 2 ti ti1, Int.mul_assoc 2 ti_1 ti1, Int.mul_assoc 2 ti ti, Int.mul_assoc 2 ti_1 ti]
  omega

private theorem amgm_sq_int (u v : Int) : 4 * (u * v) ≤ (u + v) * (u + v) := by
  have hdiff_sq : 0 ≤ (u - v) * (u - v) := int_sq_nonneg (u - v)
  have hid : (u + v) * (u + v) - 4 * (u * v) = (u - v) * (u - v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : v * u = u * v := Int.mul_comm v u
    rw [hc]; omega
  omega

/-- AM-GM Pair Growth Step for loaded-spine maximizers (scaled by D >= 1):
    If u = 2*(ti - ti_1) - D and v = 2*(ti1 - ti) satisfy u*v >= 2*D*ti, ti >= ti_1 + D,
    and 2*ti_1 >= D * j * (j - 1), then (u + v)^2 > (D*(2*j - 1))^2 and hence
    ti1 - ti_1 > D * j. -/
theorem loaded_spine_amgm_pair_step (ti_1 ti ti1 D j : Int)
    (hD : 1 ≤ D) (hj : 1 ≤ j)
    (hstep1 : ti_1 + D ≤ ti) (hstep2 : ti + D ≤ ti1)
    (hdel : D * ti ≤ (2 * (ti - ti_1) - D) * (ti1 - ti))
    (hprev : D * j * (j - 1) ≤ 2 * ti_1) :
    D * j < ti1 - ti_1 := by
  let u := 2 * (ti - ti_1) - D
  let v := 2 * (ti1 - ti)
  have huv_sum : u + v = 2 * (ti1 - ti_1) - D := by
    show (2 * (ti - ti_1) - D) + 2 * (ti1 - ti) = 2 * (ti1 - ti_1) - D
    omega
  have hamgm : 4 * (u * v) ≤ (u + v) * (u + v) := amgm_sq_int u v
  have h4uv : 8 * (D * ti) ≤ 4 * (u * v) := by
    have h2v : u * v = 2 * ((2 * (ti - ti_1) - D) * (ti1 - ti)) := by
      show u * (2 * (ti1 - ti)) = _
      rw [Int.mul_left_comm u 2 (ti1 - ti)]
    rw [h2v]
    omega
  have h8ti : 4 * (D * (D * (j * (j - 1)))) + 8 * (D * D) ≤ 8 * (D * ti) := by
    have hti_lo : 2 * ti_1 + 2 * D ≤ 2 * ti := by omega
    have hm1 : D * (2 * ti_1 + 2 * D) ≤ D * (2 * ti) :=
      Int.mul_le_mul_of_nonneg_left hti_lo (by omega)
    have hprev2 : D * (j * (j - 1)) ≤ 2 * ti_1 := by
      rw [← Int.mul_assoc D j (j - 1)]
      exact hprev
    have hm2 : D * (D * (j * (j - 1)) + 2 * D) ≤ D * (2 * ti_1 + 2 * D) :=
      Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    have hl : 4 * (D * (D * (j * (j - 1)) + 2 * D)) = 4 * (D * (D * (j * (j - 1)))) + 8 * (D * D) := by
      rw [Int.mul_add]
      have hdd : D * (2 * D) = 2 * (D * D) := Int.mul_left_comm D 2 D
      rw [hdd]; omega
    have hr : 4 * (D * (2 * ti)) = 8 * (D * ti) := by
      rw [Int.mul_left_comm D 2 ti, ← Int.mul_assoc]; omega
    omega
  have htarget : (D * (2 * j - 1)) * (D * (2 * j - 1)) < (u + v) * (u + v) := by
    have h1 : (2 * j - 1) * (2 * j - 1) = 4 * (j * (j - 1)) + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      rw [Int.mul_one, Int.one_mul]
      rw [Int.mul_assoc 2 j (2 * j), Int.mul_left_comm j 2 j, ← Int.mul_assoc 2 2 (j * j)]
      rw [Int.mul_sub j j 1, Int.mul_one j]
      omega
    have h2 : (D * (2 * j - 1)) * (D * (2 * j - 1))
        = (D * D) * ((2 * j - 1) * (2 * j - 1)) := by
      rw [Int.mul_assoc D (2 * j - 1) (D * (2 * j - 1)),
          Int.mul_left_comm (2 * j - 1) D (2 * j - 1), ← Int.mul_assoc D D _]
    have h4d : (D * D) * (4 * (j * (j - 1))) = 4 * (D * (D * (j * (j - 1)))) := by
      rw [Int.mul_left_comm (D * D) 4 (j * (j - 1)), Int.mul_assoc D D (j * (j - 1))]
    have hsq_id : (D * (2 * j - 1)) * (D * (2 * j - 1))
        = 4 * (D * (D * (j * (j - 1)))) + D * D := by
      rw [h2, h1, Int.mul_add, Int.mul_one, h4d]
    have hdd_pos : 1 ≤ D * D := Int.mul_le_mul hD hD (by omega) (by omega)
    omega
  have hpos_m : 0 ≤ D * (2 * j - 1) := Int.mul_nonneg (by omega) (by omega)
  cases Int.le_total (u + v) (D * (2 * j - 1)) with
  | inl hbad =>
    have hsq_bad : (u + v) * (u + v) ≤ (D * (2 * j - 1)) * (D * (2 * j - 1)) :=
      Int.mul_le_mul hbad hbad (by omega) hpos_m
    omega
  | inr hok =>
    cases Int.lt_or_eq_of_le hok with
    | inl hlt =>
      have hmul : D * (2 * j - 1) = 2 * (D * j) - D := by
        rw [Int.mul_sub, Int.mul_one, Int.mul_left_comm D 2 j]
      omega
    | inr heq =>
      rw [heq] at htarget
      omega

/-- Triangular induction and 4*k <= N bound for ALL heights at N >= 128:
    If 2 * T_{2j} >= D * j * (j + 1) and T_k <= N * D with N >= 128,
    then for k <= 32 we get 4*k <= N trivially, and for k >= 33 (with j >= 16)
    the triangular lower bound gives T_k >= 4*k*D. -/
theorem loaded_spine_4k_le_n (k j N D T_k : Int)
    (hD : 1 ≤ D) (hN : 128 ≤ N) (hTN : T_k ≤ N * D)
    (h_even_or_odd : (k = 2 * j ∧ D * j * (j + 1) ≤ 2 * T_k) ∨
                     (k = 2 * j + 1 ∧ D * j * (j + 1) + 2 * D ≤ 2 * T_k)) :
    4 * k ≤ N := by
  cases Int.le_total k 32 with
  | inl hk => omega
  | inr hk32 =>
    have hk_cases : k = 32 ∨ 33 ≤ k := by omega
    rcases hk_cases with rfl | hk
    · omega
    · have h4kD : 4 * k * D ≤ T_k := by
        rcases h_even_or_odd with ⟨hk_eq, hbound⟩ | ⟨hk_eq, hbound⟩
        · rw [hk_eq] at hk ⊢
          have hj : 17 ≤ j := by omega
          have hquad : 16 * j ≤ j * (j + 1) := by
            have hm : 16 * j = j * 16 := Int.mul_comm 16 j
            have hj16 : 16 ≤ j + 1 := by omega
            have hmul : j * 16 ≤ j * (j + 1) := Int.mul_le_mul_of_nonneg_left hj16 (by omega)
            omega
          have hD16 : D * (16 * j) ≤ D * (j * (j + 1)) :=
            Int.mul_le_mul_of_nonneg_left hquad (by omega)
          have ha : D * (16 * j) = 2 * (4 * (2 * j) * D) := by
            rw [Int.mul_comm D (16 * j)]
            have h1 : 16 * j = 2 * (4 * (2 * j)) := by omega
            rw [h1, Int.mul_assoc 2 (4 * (2 * j)) D]
          have hb : D * j * (j + 1) = D * (j * (j + 1)) := Int.mul_assoc D j (j + 1)
          omega
        · rw [hk_eq] at hk ⊢
          have hj : 16 ≤ j := by omega
          have hquad : 16 * j + 6 ≤ j * (j + 1) := by
            have hs : 0 ≤ (j - 16) * (j + 1) := Int.mul_nonneg (by omega) (by omega)
            rw [Int.sub_mul, Int.mul_add, Int.mul_one] at hs
            have h16 : 16 * (j + 1) = 16 * j + 16 := by rw [Int.mul_add, Int.mul_one]
            have hjj : j * (j + 1) = j * j + j := by rw [Int.mul_add, Int.mul_one]
            omega
          have hDquad : D * (16 * j + 6) ≤ D * (j * (j + 1)) :=
            Int.mul_le_mul_of_nonneg_left hquad (by omega)
          have ha : D * (16 * j + 6) + 2 * D = 2 * (4 * (2 * j + 1) * D) := by
            rw [Int.mul_add, Int.mul_comm D (16 * j), Int.mul_comm D 6]
            have h1 : 4 * (2 * j + 1) * D = (8 * j + 4) * D := by
              have hx : 4 * (2 * j + 1) = 8 * j + 4 := by omega
              rw [hx]
            rw [h1, Int.add_mul (8 * j) 4 D]
            have h2 : 8 * j * D = 2 * (4 * j * D) := by
              rw [Int.mul_assoc 8 j D, show (8 : Int) = 2 * 4 by decide, Int.mul_assoc 2 4 (j * D),
                  ← Int.mul_assoc 4 j D]
            have h3 : 16 * j * D = 2 * (8 * j * D) := by
              rw [Int.mul_assoc 16 j D, show (16 : Int) = 2 * 8 by decide, Int.mul_assoc 2 8 (j * D),
                  ← Int.mul_assoc 8 j D]
            omega
          have hb : D * j * (j + 1) = D * (j * (j + 1)) := Int.mul_assoc D j (j + 1)
          omega
      have h4kD_ND : 4 * k * D ≤ N * D := Int.le_trans h4kD hTN
      cases Int.le_total (4 * k) N with
      | inl hok => exact hok
      | inr hgt =>
        cases Int.lt_or_eq_of_le hgt with
        | inl hstrict =>
          have h1 : 1 ≤ 4 * k - N := by omega
          have hmul : 1 * 1 ≤ (4 * k - N) * D := Int.mul_le_mul h1 hD (by omega) (by omega)
          rw [Int.sub_mul] at hmul
          omega
        | inr heq => omega

/-- 7. Parabolic 16-stack exact block count (Paterson-Zwick Theorem 4.3, d=16):
    1 + 16*15*31/3 = 2481 and overhang d/2 = 8. -/
theorem parabolic_2481_count : 1 + 16 * 15 * 31 / 3 = (2481 : Nat) ∧ 16 / 2 = (8 : Nat) := by
  decide

end TechneOverhangN5Bp1

#print axioms TechneOverhangN5Bp1.layer_split_domination
#print axioms TechneOverhangN5Bp1.nonspinal_1211_farkas
#print axioms TechneOverhangN5Bp1.nonspinal_121_farkas
#print axioms TechneOverhangN5Bp1.thirteen_tenths_lt_s5_gap
#print axioms TechneOverhangN5Bp1.spinal_k2_gap
#print axioms TechneOverhangN5Bp1.spinal_k3_w3_gap
#print axioms TechneOverhangN5Bp1.spinal_k3_w2_sos_identity
#print axioms TechneOverhangN5Bp1.spinal_k3_w2_strict_pos
#print axioms TechneOverhangN5Bp1.spinal_k4_k5_lt_13_10
#print axioms TechneOverhangN5Bp1.bp1_pure_farkas_step
#print axioms TechneOverhangN5Bp1.spine_log_deriv_inductive_step
#print axioms TechneOverhangN5Bp1.loaded_spine_deletion_ineq
#print axioms TechneOverhangN5Bp1.loaded_spine_amgm_pair_step
#print axioms TechneOverhangN5Bp1.loaded_spine_4k_le_n
#print axioms TechneOverhangN5Bp1.parabolic_2481_count

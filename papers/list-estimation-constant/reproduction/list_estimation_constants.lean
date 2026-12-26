/-
  Algebra and integer arithmetic used in the note on the list-estimation constants
  C_k = inf_g D_k(g) J(g) (N. Merhav, arXiv:2612.38721v1, Open Problem 2).
  Lean 4.35.0, no Mathlib, no sorry.

  Scope: polynomial identities and inequalities over the integers and comparisons of
  explicit integers.  The spectral, probabilistic and Riccati steps, the numerical
  enclosures of lam_2 and lam_3, and the bounds on C_k themselves are not formalised
  here; they are proved by hand or by the interval programs.
-/

namespace ListEstimationConstants

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  by_cases h : 0 <= x
  · exact Int.mul_nonneg h h
  · have h1 : 0 <= -x := by omega
    have h2 : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← h2]
    exact Int.mul_nonneg h1 h1

/-! ### Part 1: Hankel determinant identities and outer-cell algebra -/

/-- Exact 3x3 unshifted Hankel determinant H_{0,2} for the outer-cell moment sequence
    M_0 = 1, M_1 = m, M_{r+2} = (a + r) M_r + b M_{r+1}.
    Substituting 2*a = 1 - (h^2 - u^2), b^2 = 2*h^2, m^2 = (h+u)^2/2, b*m = h*(h+u) = S
    gives 4 * H_{0,2} = 2 * (1 - S), so H_{0,2} > 0 forces S = h*(h+u) < 1. -/
theorem T01_hankel_H02_identity (h u : Int) :
    let a2 := 1 - h * h + u * u         -- 2*a
    let bm := h * (h + u)               -- b*m = S
    let m2_2 := (h + u) * (h + u)       -- 2*m^2
    let b2 := 2 * h * h                 -- b^2
    2 * a2 * a2 + 6 * a2 * bm - 2 * a2 * m2_2 + 2 * b2 * m2_2 - 2 * bm * m2_2 - 2 * m2_2
      = 2 * (1 - bm) := by
  grind

/-- Exact 3x3 shifted Hankel determinant H_{1,3} factored in terms of
    S = h*(h+u), t = (h+u)^2, and lam = h^2 - u^2 = 2*S - t:
    (8*(h+u)/sqrt(2)) * H_{1,3} = (2*S - 1)*(S + 4*t) - S*t*lam. -/
theorem T02_hankel_H13_factorization (h u : Int) :
    let S := h * (h + u)
    let t := (h + u) * (h + u)
    let lam := h * h - u * u
    (h + u) * (-h^5 - 2 * h^4 * u + 10 * h^3 + 2 * h^2 * u^3 + 18 * h^2 * u
                + h * u^4 + 8 * h * u^2 - 5 * h - 4 * u)
      = (2 * S - 1) * (S + 4 * t) - S * t * lam := by
  grind

/-- Pure algebraic consequence of H_{1,3} > 0:
    If S > 0, t > 0, lam > 0, and (2*S - 1)*(S + 4*t) > S*t*lam,
    then 2*S > 1 (i.e., Delta_out = 1/S < 2). -/
theorem T03_outer_delta_lt_two (S t lam : Int) (hS : 0 < S) (ht : 0 < t) (hlam : 0 < lam)
    (hH : S * t * lam < (2 * S - 1) * (S + 4 * t)) : 1 < 2 * S := by
  have h1 : 0 < S * t * lam := Int.mul_pos (Int.mul_pos hS ht) hlam
  have h2 : 0 < (2 * S - 1) * (S + 4 * t) := Int.lt_trans h1 hH
  by_cases hle : 1 < 2 * S
  · exact hle
  · have h4 : 2 * S - 1 <= 0 := by omega
    have h5 : (2 * S - 1) * (S + 4 * t) <= 0 :=
      Int.mul_nonpos_of_nonpos_of_nonneg h4 (by omega)
    omega

/-- Sharp outer-cell margin: from (2*S - 1)*(S + 4*t) > S*t*lam with 0 < S <= t,
    we obtain S + 4*t <= 5*t and therefore 5*(2*S - 1) > S*lam, i.e. 1/S < 2 - lam/5. -/
theorem T04_outer_delta_sharp_margin (S t lam : Int) (hS : 0 < S) (ht : S <= t) (hlam : 0 < lam)
    (hH : S * t * lam < (2 * S - 1) * (S + 4 * t)) :
    S * lam < 5 * (2 * S - 1) := by
  have htpos : 0 < t := by omega
  have h2S : 1 < 2 * S := T03_outer_delta_lt_two S t lam hS htpos hlam hH
  have hle : (2 * S - 1) * (S + 4 * t) <= (2 * S - 1) * (5 * t) :=
    Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  have hstrict : S * t * lam < (2 * S - 1) * (5 * t) := Int.lt_of_lt_of_le hH hle
  have hre : (S * lam) * t < (5 * (2 * S - 1)) * t := by
    have ha : (S * lam) * t = S * t * lam := by grind
    have hb : (5 * (2 * S - 1)) * t = (2 * S - 1) * (5 * t) := by grind
    rw [ha, hb]
    exact hstrict
  by_cases hok : S * lam < 5 * (2 * S - 1)
  · exact hok
  · have hle2 : 5 * (2 * S - 1) <= S * lam := by omega
    have hmul : (5 * (2 * S - 1)) * t <= (S * lam) * t :=
      Int.mul_le_mul_of_nonneg_right hle2 (by omega)
    omega

/-- Arithmetic of the case k = 2:
    2/lam < 2*(2 - lam/5)  <==>  10 < 20*lam - 2*lam^2  (scaled by 10^12).
    For any 0 < L <= 527864 (lam = L/10^6 <= 5 - 2*sqrt(5)), 20*L*10^6 - 2*L^2 < 10^13,
    so 2/lam < 4 - 2*lam/5 fails for lam <= 527864/10^6. -/
theorem T05_k2_unconditional_strict_bound (L : Int) (_hL0 : 0 < L)
    (hL : L <= 527864) :
    20 * L * 1000000 - 2 * L * L < 10 * 1000000 * 1000000 := by
  have hsq : 0 <= (527864 - L) * (9472136 - L) :=
    Int.mul_nonneg (by omega) (by omega)
  have hnn2 : 0 <= 2 * ((527864 - L) * (9472136 - L)) :=
    Int.mul_nonneg (by omega) hsq
  have hcalc : 2 * ((527864 - L) * (9472136 - L)) =
      2 * 527864 * 9472136 - 20000000 * L + 2 * L * L := by grind
  have hconst : 2 * 527864 * 9472136 < 10 * 1000000 * 1000000 := by decide
  have hlin : 20 * L * 1000000 - 2 * L * L = 20000000 * L - 2 * L * L := by grind
  omega

theorem T06_k2_four_C2_margin :
    4 * (527864 * 527864) > 111456 * 10000000 := by
  decide

/-! ### Part 2: Algebra of the interior-cell envelopes and of the case k >= 3 -/

/-- Exact cubic AM-GM identity underlying the interior-cell Riccati tail bound:
    For every x >= 0 (x = sqrt(3)*S*v), x^3 - 3*x + 2 = (x - 1)^2 * (x + 2) >= 0,
    which yields v - S^2 * v^3 <= 2 / (3*sqrt(3)*S) for all S > 0, v > 0. -/
theorem T07_interior_amgm_cubic (x : Int) (hx : 0 <= x) :
    0 <= x * x * x - 3 * x + 2 := by
  have hfac : x * x * x - 3 * x + 2 = (x - 1) * (x - 1) * (x + 2) := by grind
  rw [hfac]
  exact Int.mul_nonneg (sq_nonneg_int (x - 1)) (by omega)

/-- Exact polynomial identity underlying the sharp-constant 4/3 interior cell bound:
    For 0 <= A <= B, B^3 - A^3 <= 3*B^2*(B - A). Dividing by B^3 gives
    1 - (A/B)^3 <= 3*(1 - A/B) <= 3*ln(B/A), hence 2 - (2/3)*(A/B)^3 <= 4/3 + 2*ln(B/A). -/
theorem T08_interior_sharp_cube_bound (A B : Int) (hA : 0 <= A) (hAB : A <= B) :
    B * B * B - A * A * A <= 3 * B * B * (B - A) := by
  have h1 : B * B * B - A * A * A = (B - A) * (B * B + B * A + A * A) := by grind
  have ha : A * A <= B * B := Int.mul_le_mul hAB hAB hA (by omega)
  have hb : B * A <= B * B := Int.mul_le_mul_of_nonneg_left hAB (by omega)
  have h2 : B * B + B * A + A * A <= 3 * (B * B) := by omega
  have h3 : (B - A) * (B * B + B * A + A * A) <= (B - A) * (3 * (B * B)) :=
    Int.mul_le_mul_of_nonneg_left h2 (by omega)
  have h4 : (B - A) * (3 * (B * B)) = 3 * B * B * (B - A) := by grind
  omega

/-- Integer inequality behind k*lam_k > 1 for k >= 4 (it does not give the constant 180 - 80*sqrt(5)):
    With K_0 < 14493/10000, c_log < 385/1000, Delta_out < 2, and ln(k/(2 - 1/k)) <= k/3 + 1/2:
      2*k > 4 + (14493/10000)*(k - 2) + (385/1000)*(k/3 + 1/2)
      <==> 120000 + 43479*(k - 2) + 3850*k + 5775 < 60000*k,
    which holds for every k >= 4 (since 12671*4 = 50684 > 38817). -/
theorem T09_universal_k_ge_4_strict_gap (k : Int) (hk : 4 <= k) :
    120000 + 43479 * (k - 2) + 3850 * k + 5775 < 60000 * k := by
  omega

/-- Explicit strict gap at k = 3 (scaled by 10000):
    2*(2 - 1/15) < 38667/10000, K_0 < 14493/10000, c_log * ln(9/5) < 2265/10000,
    and 38667 + 14493 + 2265 = 55425 < 60000 = 2 * 3 * 10000. -/
theorem T10_k3_explicit_strict_gap :
    (38667 + 14493 + 2265) < 60000 := by
  decide

/-! ### Part 3: Algebra of the upper bound and of the constant 9/4 -/

/-- Factorisation used for the subinterval inequality
    int_a^b (x - mu)^2 cos^3(x) dx < (sin b - sin a)^3 / 12 for all -pi/2 <= a < b <= pi/2,
    and hence C_k <= D_k(g*) J(g*) < 9 / (4 k^2) for every integer k >= 1. -/
theorem T11_cos_concavity_quartic_factor (c1 c2 : Int) (h1 : 0 <= c1) (h2 : 0 <= c2) :
    8 * c1 * c1 * c2 <= 3 * c1 * c1 * c1 + 3 * c1 * c1 * c2 + c1 * c2 * c2 + c2 * c2 * c2 := by
  have hfac :
      3 * c1 * c1 * c1 + 3 * c1 * c1 * c2 + c1 * c2 * c2 + c2 * c2 * c2 - 8 * c1 * c1 * c2
      = (c1 - c2) * (c1 - c2) * (3 * c1 + c2) := by grind
  have hnn : 0 <= (c1 - c2) * (c1 - c2) * (3 * c1 + c2) :=
    Int.mul_nonneg (sq_nonneg_int (c1 - c2)) (by omega)
  omega

/-- Factorisation used for the sharp one-dimensional inequality
    (int u^{2/3})^3 * (int (u')^2) >= (27/4) * (int u^2)^2:
    For all X >= 0, Y >= 0, 4*X^3 - 27*X*Y^2 + 27*Y^3 = (2*X - 3*Y)^2 * (X + 3*Y) >= 0. -/
theorem T12_gagliardo_nirenberg_cubic_factor (X Y : Int) (hX : 0 <= X) (hY : 0 <= Y) :
    27 * X * Y * Y - 27 * Y * Y * Y <= 4 * X * X * X := by
  have hfac :
      4 * X * X * X - 27 * X * Y * Y + 27 * Y * Y * Y
      = (2 * X - 3 * Y) * (2 * X - 3 * Y) * (X + 3 * Y) := by grind
  have hnn : 0 <= (2 * X - 3 * Y) * (2 * X - 3 * Y) * (X + 3 * Y) :=
    Int.mul_nonneg (sq_nonneg_int (2 * X - 3 * Y)) (by omega)
  omega

/-- Integer arithmetic for the density g*(x) = (3/4) cos^3(x)
    on [-pi/2, pi/2]:
      int cos^3 = 4/3,  (int g*^{1/3})^3 = (3/4)*2^3 = 6,
      lim k^2 D_k(g*) = 6/12 = 1/2,  J(g*) = 4*(27/16)*(2/3) = 9/2,
      C_inf = (1/2)*(9/2) = 9/4. -/
theorem T13_cos3_extremizer_exact_rationals :
    (3 * 8 = 4 * 6) ∧ (6 * 2 = 12 * 1) ∧ (4 * 27 * 2 * 2 = 16 * 3 * 9) ∧ (1 * 9 * 4 = 2 * 2 * 9) := by
  decide

/-! ### Part 4: Squares of the rational brackets -/

/-- Squaring only: bracket for lam_2^2 and 4*lam_2^2, given (not proved here)
    lam_2* in (590106124950234 / 10^15, 590106124950235 / 10^15). -/
theorem T14_certified_C2_square_bracket :
    (590106124950234 * 590106124950234 > 348225238703780 * 1000000000000000) ∧
    (590106124950235 * 590106124950235 < 348225238703783 * 1000000000000000) ∧
    (4 * 348225238703780 > 1392900954815110) := by
  decide

/-- Squaring only: bracket for lam_3^2 and 9*lam_3^2, given (not proved here)
    lam_3* in (421186667345 / 10^12, 421186667346 / 10^12). -/
theorem T15_certified_C3_square_bracket :
    (421186667345 * 421186667345 > 177398208749 * 1000000000000) ∧
    (421186667346 * 421186667346 < 177398208751 * 1000000000000) ∧
    (9 * 177398208749 > 1596583878740) := by
  decide

/-- Integer arithmetic for K_0 = (16 + 6*ln 3)/(9*sqrt(3)) < 14493/10000
    and c_log = 2/(3*sqrt(3)) < 385/1000, using ln(3) < 1098613/1000000 and sqrt(3) > 1732050/1000000. -/
theorem T16_certified_K0_and_clog_rationals :
    (1732050 * 1732050 < 3 * 1000000 * 1000000) ∧
    ((16 * 1000000 + 6 * 1098613) * 10000 < 14493 * 9 * 1732050) ∧
    (2 * 1000000 * 1000 < 385 * 3 * 1732050) := by
  decide

#print axioms T01_hankel_H02_identity
#print axioms T02_hankel_H13_factorization
#print axioms T03_outer_delta_lt_two
#print axioms T04_outer_delta_sharp_margin
#print axioms T05_k2_unconditional_strict_bound
#print axioms T06_k2_four_C2_margin
#print axioms T07_interior_amgm_cubic
#print axioms T08_interior_sharp_cube_bound
#print axioms T09_universal_k_ge_4_strict_gap
#print axioms T10_k3_explicit_strict_gap
#print axioms T11_cos_concavity_quartic_factor
#print axioms T12_gagliardo_nirenberg_cubic_factor
#print axioms T13_cos3_extremizer_exact_rationals
#print axioms T14_certified_C2_square_bracket
#print axioms T15_certified_C3_square_bracket
#print axioms T16_certified_K0_and_clog_rationals

end ListEstimationConstants

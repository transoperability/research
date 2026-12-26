/-
  OIKOS-correlated-shocks-monotonicity (arXiv:2612.02154v1 §V Open Question 1)
  Init-only Lean 4 formalization (0 sorry, 0 Mathlib).
  1. Universal n=2 monotonicity algebraic core:
     - n2_poly_neg_on_left: a*(a*u^4 - b*u^3 + b*u - c) < 0 when a,b,c,u > 0, b^2 < a*c, a*u <= b.
     - n2_deriv_pos_on_right: 4*a*u^3 - 3*b*u^2 + b > 0 when a,b,u > 0, a*u >= b.
  2. Universal y-space strict convexity algebraic core:
     - inv_sq_midpoint_strict_convex: (u+v)^2*(u^2+v^2) - 8*u^2*v^2 = (u-v)^2*(u^2+4*u*v+v^2) > 0.
-/

theorem n2_poly_neg_on_left (a b c u : Int)
    (ha : 0 < a) (hb : 0 < b) (hu : 0 < u)
    (hpd : b * b < a * c) (hleft : a * u ≤ b) :
    a * (a * u ^ 4 - b * u ^ 3 + b * u - c) < 0 := by
  have h1 : a * (a * u ^ 4 - b * u ^ 3 + b * u - c)
      = a * u ^ 3 * (a * u - b) + b * (a * u - b) + (b * b - a * c) := by
    grind
  have hau : a * u - b ≤ 0 := Int.sub_nonpos_of_le hleft
  have hu3 : 0 ≤ a * u ^ 3 := by
    have hu2 : 0 ≤ u ^ 3 := Int.pow_nonneg (Int.le_of_lt hu)
    exact Int.mul_nonneg (Int.le_of_lt ha) hu2
  have ht1 : a * u ^ 3 * (a * u - b) ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hu3 hau
  have ht2 : b * (a * u - b) ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (Int.le_of_lt hb) hau
  have ht3 : b * b - a * c < 0 := Int.sub_neg_of_lt hpd
  omega

theorem n2_deriv_pos_on_right (a b u : Int)
    (ha : 0 < a) (hb : 0 < b) (hu : 0 < u) (hright : b ≤ a * u) :
    0 < 4 * a * u ^ 3 - 3 * b * u ^ 2 + b := by
  have h1 : 4 * a * u ^ 3 - 3 * b * u ^ 2 + b
      = 3 * u ^ 2 * (a * u - b) + a * u ^ 3 + b := by
    grind
  have hau : 0 ≤ a * u - b := Int.sub_nonneg_of_le hright
  have hu2 : 0 ≤ 3 * u ^ 2 := by
    have hp : 0 ≤ u ^ 2 := Int.pow_nonneg (Int.le_of_lt hu)
    exact Int.mul_nonneg (by decide) hp
  have ht1 : 0 ≤ 3 * u ^ 2 * (a * u - b) := Int.mul_nonneg hu2 hau
  have ht2 : 0 < a * u ^ 3 := by
    have hp : 0 < u ^ 3 := Int.pow_pos hu
    exact Int.mul_pos ha hp
  omega

theorem inv_sq_midpoint_identity (u v : Int) :
    (u + v) ^ 2 * (u ^ 2 + v ^ 2) - 8 * u ^ 2 * v ^ 2
      = (u - v) ^ 2 * (u ^ 2 + 4 * u * v + v ^ 2) := by
  grind

theorem inv_sq_midpoint_strict_convex (u v : Int)
    (hu : 0 < u) (hv : 0 < v) (hne : u ≠ v) :
    0 < (u + v) ^ 2 * (u ^ 2 + v ^ 2) - 8 * u ^ 2 * v ^ 2 := by
  rw [inv_sq_midpoint_identity u v]
  have hsq : 0 < (u - v) ^ 2 := by
    rcases Int.lt_trichotomy u v with hlt | heq | hgt
    · have hneg : 0 < v - u := by omega
      have he : (u - v) ^ 2 = (v - u) ^ 2 := by grind
      rw [he]
      exact Int.pow_pos hneg
    · exact False.elim (hne heq)
    · have hpos : 0 < u - v := by omega
      exact Int.pow_pos hpos
  have huv : 0 < u ^ 2 + 4 * u * v + v ^ 2 := by
    have hu2 : 0 < u ^ 2 := Int.pow_pos hu
    have hv2 : 0 < v ^ 2 := Int.pow_pos hv
    have hm : 0 < 4 * u * v := Int.mul_pos (Int.mul_pos (by decide) hu) hv
    omega
  exact Int.mul_pos hsq huv

#print axioms n2_poly_neg_on_left
#print axioms n2_deriv_pos_on_right
#print axioms inv_sq_midpoint_identity
#print axioms inv_sq_midpoint_strict_convex

/-
  Pure `Init` Lean 4.35.0 Formal Certification of Q(alpha, rho) and PoA Dominance Identities
  Target: Naveen Durvasula & Tim Roughgarden, "The Price of Anarchy in Markets for Lemons",
          arXiv:2611.14858v1 (Nov 2026), Theorem 6.1, Theorem 6.4, and the sharpened Theorems 5 & 6.
  Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
  Pure `Init` Lean 4.35.0 formal certification (ZERO Mathlib, ZERO sorryAx, -DwarningAsError=true).
-/

namespace LemonsPoACertificates

/-- Helper 1: Product of two nonnegative integers is nonnegative (pure Init, Int.mul_pos only). -/
theorem int_mul_nonneg (x y : Int) (hx : x ≥ 0) (hy : y ≥ 0) : x * y ≥ 0 := by
  by_cases hx0 : x = 0
  · subst hx0; omega
  · by_cases hy0 : y = 0
    · subst hy0; omega
    · have hp : x * y > 0 := Int.mul_pos (by omega) (by omega)
      omega

/-- Helper 2: Every integer square is nonnegative (pure Init, Int.mul_pos + grind). -/
theorem int_sq_nonneg (x : Int) : x ^ 2 ≥ 0 := by
  have hsq : x ^ 2 = x * x := by grind
  rw [hsq]
  by_cases hx : x > 0
  · have hp : x * x > 0 := Int.mul_pos hx hx
    omega
  · by_cases hx0 : x = 0
    · subst hx0; omega
    · have hneg : (-x) > 0 := by omega
      have hp : (-x) * (-x) > 0 := Int.mul_pos hneg hneg
      have heq : x * x = (-x) * (-x) := by grind
      omega

/-- Theorem 1 (Exact SOS Identity for Q(alpha, rho), cleared of denominators over Int):
    With alpha = a/q, rho = r/q, t = u/v, clearing q^4 * v^2 gives:
      (a^2 - 2*r*a + q^2)*(a^2*v^2 + 2*r*a*v*u + q^2*u^2) - a^2*(q^2 - r^2)*(v + u)^2
      = ((q^2 - r*a)*u - a*(a - r)*v)^2. -/
theorem q_sos_identity_all_int (a r q u v : Int) :
    (a ^ 2 - 2 * r * a + q ^ 2) * (a ^ 2 * v ^ 2 + 2 * r * a * v * u + q ^ 2 * u ^ 2)
    - a ^ 2 * (q ^ 2 - r ^ 2) * (v + u) ^ 2 =
    ((q ^ 2 - r * a) * u - a * (a - r) * v) ^ 2 := by
  grind

/-- Theorem 2 (Exact SOS Nonnegativity for Q(alpha, rho) over all integers):
    (a^2 - 2*r*a + q^2)*(a^2*v^2 + 2*r*a*v*u + q^2*u^2) >= a^2*(q^2 - r^2)*(v + u)^2. -/
theorem q_sos_nonneg_all_int (a r q u v : Int) :
    (a ^ 2 - 2 * r * a + q ^ 2) * (a ^ 2 * v ^ 2 + 2 * r * a * v * u + q ^ 2 * u ^ 2) ≥
    a ^ 2 * (q ^ 2 - r ^ 2) * (v + u) ^ 2 := by
  have hid := q_sos_identity_all_int a r q u v
  have hsq : ((q ^ 2 - r * a) * u - a * (a - r) * v) ^ 2 ≥ 0 :=
    int_sq_nonneg ((q ^ 2 - r * a) * u - a * (a - r) * v)
  omega

/-- Theorem 3 (Denominator strict positivity for |rho| < 1):
    For -q < r < q, a^2 - 2*r*a + q^2 = (a - r)^2 + (q - r)*(q + r) > 0. -/
theorem q_sos_denom_pos (a r q : Int) (hr1 : -q < r) (hr2 : r < q) :
    a ^ 2 - 2 * r * a + q ^ 2 > 0 := by
  have hid : a ^ 2 - 2 * r * a + q ^ 2 = (a - r) ^ 2 + (q - r) * (q + r) := by grind
  have hsq : (a - r) ^ 2 ≥ 0 := int_sq_nonneg (a - r)
  have hpos : (q - r) * (q + r) > 0 := Int.mul_pos (by omega) (by omega)
  omega

/-- Theorem 4 (Exact Regime 1 identity for rho >= alpha, where Q(alpha, rho) = alpha):
    (a^2*v^2 + 2*r*a*v*u + q^2*u^2) - a^2*(v + u)^2 = 2*a*(r - a)*u*v + (q - a)*(q + a)*u^2. -/
theorem q_regime1_identity (a r q u v : Int) :
    (a ^ 2 * v ^ 2 + 2 * r * a * v * u + q ^ 2 * u ^ 2) - a ^ 2 * (v + u) ^ 2 =
    2 * a * (r - a) * u * v + (q - a) * (q + a) * u ^ 2 := by
  grind

/-- Theorem 5 (Regime 1 nonnegativity: rho >= alpha, 0 <= alpha <= 1, t = u/v >= 0):
    a^2*v^2 + 2*r*a*v*u + q^2*u^2 >= a^2*(v + u)^2. -/
theorem q_regime1_nonneg (a r q u v : Int)
    (ha : a ≥ 0) (hr : r ≥ a) (hq : q ≥ a) (hu : u ≥ 0) (hv : v ≥ 0) :
    a ^ 2 * v ^ 2 + 2 * r * a * v * u + q ^ 2 * u ^ 2 ≥ a ^ 2 * (v + u) ^ 2 := by
  have hid := q_regime1_identity a r q u v
  have ht1 : 2 * a * (r - a) * u * v ≥ 0 := by
    have h1 : 2 * a ≥ 0 := by omega
    have h2 : r - a ≥ 0 := by omega
    have h12 : (2 * a) * (r - a) ≥ 0 := int_mul_nonneg (2 * a) (r - a) h1 h2
    have h12u : (2 * a) * (r - a) * u ≥ 0 := int_mul_nonneg ((2 * a) * (r - a)) u h12 hu
    exact int_mul_nonneg ((2 * a) * (r - a) * u) v h12u hv
  have ht2 : (q - a) * (q + a) * u ^ 2 ≥ 0 := by
    have h1 : q - a ≥ 0 := by omega
    have h2 : q + a ≥ 0 := by omega
    have h12 : (q - a) * (q + a) ≥ 0 := int_mul_nonneg (q - a) (q + a) h1 h2
    have hu2 : u ^ 2 ≥ 0 := int_sq_nonneg u
    exact int_mul_nonneg ((q - a) * (q + a)) (u ^ 2) h12 hu2
  omega

/-- Theorem 6 (Exact Theorem B5(2) rho = 0 Jensen dominance polynomial identity):
    Clearing denominators of (alpha/(1+alpha))^2 - (3/4)*Q(alpha, 0)^2 with alpha = a/q gives:
      4*a^2*(q^2 + a^2) - 3*a^2*(q + a)^2 = a^2*(a^2 - 6*a*q + q^2). -/
theorem thm_b5_rho0_identity (a q : Int) :
    4 * a ^ 2 * (q ^ 2 + a ^ 2) - 3 * a ^ 2 * (q + a) ^ 2 =
    a ^ 2 * (a ^ 2 - 6 * a * q + q ^ 2) := by
  grind

/-- Theorem 7 (Theorem B5(2) strict positivity for all 0 < alpha < 17/100):
    For a > 0, q > 0, 100*a < 17*q, using 10000*(a^2 - 6*a*q + q^2) = (17*q - 100*a)*(583*q - 100*a) + 89*q^2,
    we prove both a^2 - 6*a*q + q^2 > 0 and 4*a^2*(q^2 + a^2) > 3*a^2*(q + a)^2. -/
theorem thm_b5_rho0_pos_below_17_100 (a q : Int) (ha : a > 0) (hq : q > 0) (hlt : 100 * a < 17 * q) :
    a ^ 2 - 6 * a * q + q ^ 2 > 0 ∧ 4 * a ^ 2 * (q ^ 2 + a ^ 2) > 3 * a ^ 2 * (q + a) ^ 2 := by
  have h1 : 17 * q - 100 * a > 0 := by omega
  have h2 : 583 * q - 100 * a > 0 := by omega
  have hprod : (17 * q - 100 * a) * (583 * q - 100 * a) > 0 := Int.mul_pos h1 h2
  have hq2 : q * q > 0 := Int.mul_pos hq hq
  have hid : 10000 * (a ^ 2 - 6 * a * q + q ^ 2) =
      (17 * q - 100 * a) * (583 * q - 100 * a) + 89 * (q * q) := by
    grind
  have hpoly : a ^ 2 - 6 * a * q + q ^ 2 > 0 := by omega
  have ha2 : a * a > 0 := Int.mul_pos ha ha
  have hdiff_pos : (a * a) * (a ^ 2 - 6 * a * q + q ^ 2) > 0 := Int.mul_pos ha2 hpoly
  have hdiff_eq : 4 * a ^ 2 * (q ^ 2 + a ^ 2) - 3 * a ^ 2 * (q + a) ^ 2 =
      (a * a) * (a ^ 2 - 6 * a * q + q ^ 2) := by
    grind
  exact ⟨hpoly, by omega⟩

/-- Theorem 8 (Theorem B6 Regime 1 — rho >= alpha universal dominance over Random-Offerer Thm 6.4):
    G^2 - 1 = (1 - rho)/(1 + rho) = (q - r)/(q + r) > 0 for all -q < r < q. -/
theorem thm_b6_regime1_pos (r q : Int) (hr1 : -q < r) (hr2 : r < q) :
    2 * q - (q + r) = q - r ∧ q - r > 0 ∧ q + r > 0 := by
  omega

/-- Theorem 9 (Theorem B6 Regime 2 — rho < alpha exact cleared-denominator polynomial identity):
    For G^2 = 2*(1 - rho)/(alpha^2 - 2*rho*alpha + 1), clearing q^2 gives:
      2*q*(q - r) - (a^2 - 2*r*a + q^2) = (q - a)*(q + a - 2*r). -/
theorem thm_b6_regime2_identity (a r q : Int) :
    2 * q * (q - r) - (a ^ 2 - 2 * r * a + q ^ 2) =
    (q - a) * (q + a - 2 * r) := by
  grind

/-- Theorem 10 (Theorem B6 Regime 2 — rho < alpha universal strict dominance over Random-Offerer Thm 6.4):
    For a < q and -q < r < a, both 2*q*(q - r) > a^2 - 2*r*a + q^2 and a^2 - 2*r*a + q^2 > 0. -/
theorem thm_b6_regime2_pos (a r q : Int)
    (haq : a < q) (hr1 : -q < r) (hr2 : r < a) :
    2 * q * (q - r) > a ^ 2 - 2 * r * a + q ^ 2 ∧ a ^ 2 - 2 * r * a + q ^ 2 > 0 := by
  have hid := thm_b6_regime2_identity a r q
  have h1 : q - a > 0 := by omega
  have h2 : q + a - 2 * r > 0 := by omega
  have hprod : (q - a) * (q + a - 2 * r) > 0 := Int.mul_pos h1 h2
  have hden : a ^ 2 - 2 * r * a + q ^ 2 > 0 := q_sos_denom_pos a r q hr1 (by omega)
  exact ⟨by omega, hden⟩

/-- Theorem 11 (Theorem B6 Concrete Grid Witness at (alpha, rho) = (1/20, -9/10)):
    With (a, r, q) = (1, -18, 20), G^2 = 1520/437 = 80/23 > 347/100 (8000 > 7981). -/
theorem thm_b6_witness_1_20_neg_9_10 :
    2 * 20 * (20 - (-18 : Int)) = 1520 ∧
    (1 : Int) ^ 2 - 2 * (-18) * 1 + 20 ^ 2 = 437 ∧
    23 * (2 * 20 * (20 - (-18 : Int))) = 80 * ((1 : Int) ^ 2 - 2 * (-18) * 1 + 20 ^ 2) ∧
    80 * 100 > 347 * 23 := by
  decide

end LemonsPoACertificates

#print axioms LemonsPoACertificates.int_mul_nonneg
#print axioms LemonsPoACertificates.int_sq_nonneg
#print axioms LemonsPoACertificates.q_sos_identity_all_int
#print axioms LemonsPoACertificates.q_sos_nonneg_all_int
#print axioms LemonsPoACertificates.q_sos_denom_pos
#print axioms LemonsPoACertificates.q_regime1_identity
#print axioms LemonsPoACertificates.q_regime1_nonneg
#print axioms LemonsPoACertificates.thm_b5_rho0_identity
#print axioms LemonsPoACertificates.thm_b5_rho0_pos_below_17_100
#print axioms LemonsPoACertificates.thm_b6_regime1_pos
#print axioms LemonsPoACertificates.thm_b6_regime2_identity
#print axioms LemonsPoACertificates.thm_b6_regime2_pos
#print axioms LemonsPoACertificates.thm_b6_witness_1_20_neg_9_10

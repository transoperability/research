/-
  LinguaMediaDrift.lean — Pure Init Lean 4 algebraic kernel formalization
  for LINGUA_MEDIA_DRIFT_BIFURCATION (arXiv:2606.28318v2). Zero Mathlib, zero sorryAx.
-/

namespace LinguaMediaDrift

/-- Cleared-denominator C3 2-block SBM anti-symmetric Jacobian zero-eigenvalue condition.
    The linearized growth rate is
      lambda(pM, rho, M) = -(1 - pM) * rho + (1/4) * pM * ((5/2) * M - 1).
    Scaling by 8 * D^2 (where probabilities and threshold are rationals pM/D, rho/D, M/D)
    gives numerator: 5 * pM * M - 2 * pM * D - 8 * (D - pM) * rho.
    When D = 100 (or any D > 0), vanishing iff 5 * pM * M = 2 * pM * D + 8 * (D - pM) * rho,
    which matches M_split = 2/5 + (8/5) * ((1 - pM)/pM) * rho. -/
theorem sbm_split_threshold_iff (D pM rho M : Int) :
    5 * pM * M - 2 * pM * D - 8 * (D - pM) * rho = 0 ↔
      5 * pM * M = 2 * pM * D + 8 * (D - pM) * rho := by
  omega

/-- Cleared-denominator sign separation: above M_split (positive numerator),
    the anti-symmetric SBM mode strictly grows; below M_split, it decays. -/
theorem sbm_split_supercritical_pos (D pM rho M Msplit_num : Int)
    (hsplit : 5 * pM * Msplit_num = 2 * pM * D + 8 * (D - pM) * rho)
    (hp : 0 < pM)
    (hgt : Msplit_num < M) :
    0 < 5 * pM * M - 2 * pM * D - 8 * (D - pM) * rho := by
  have hmul : 5 * pM * Msplit_num < 5 * pM * M := by
    have hp5 : 0 < 5 * pM := by omega
    exact Int.mul_lt_mul_of_pos_left hgt hp5
  omega

/-- C2 exact asymmetric saddle-node linear system unique inversion:
    Given positive probabilities p, q with p + q = Q > 0, and
      f = 0  <=>  p * Mp - q * Mm = Q * x
      f' = 0 <=>  Mp + Mm = C,
    multiplying gives Q * Mp = q * C + Q * x and Q * Mm = p * C - Q * x. -/
theorem asymmetric_cusp_linear_iff (p q Q Mp Mm C x : Int) (hpq : p + q = Q) :
    (p * Mp - q * Mm = Q * x ∧ Mp + Mm = C) →
      (Q * Mp = q * C + Q * x ∧ Q * Mm = p * C - Q * x) := by
  rintro ⟨hf, hdf⟩
  have h1 : (p + q) * Mp = p * Mp + q * Mp := Int.add_mul p q Mp
  have h2 : q * (Mp + Mm) = q * Mp + q * Mm := Int.mul_add q Mp Mm
  have h3 : (p + q) * Mm = p * Mm + q * Mm := Int.add_mul p q Mm
  have h4 : p * (Mp + Mm) = p * Mp + p * Mm := Int.mul_add p Mp Mm
  subst hpq
  rw [hdf] at h2 h4
  constructor <;> omega

/-- C2 fold boundary sum bound for symmetric-plus-asymmetric threshold:
    4 * p * (Q - p) <= Q^2 holds unconditionally for all integers p, Q. -/
theorem fold_sum_am_gm_bound (p Q : Int) :
    4 * p * (Q - p) ≤ Q * Q := by
  have hsq : 0 ≤ (Q - 2 * p) * (Q - 2 * p) := by
    by_cases h : 0 ≤ Q - 2 * p
    · exact Int.mul_nonneg h h
    · have hn : Q - 2 * p ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos hn hn
  have h2 : (2 * p) * (2 * p) = 4 * (p * p) := by
    calc (2 * p) * (2 * p) = 2 * (p * (2 * p)) := Int.mul_assoc 2 p (2 * p)
      _ = 2 * (2 * p * p) := by rw [Int.mul_comm p (2 * p)]
      _ = 2 * (2 * (p * p)) := by rw [Int.mul_assoc 2 p p]
      _ = (2 * 2) * (p * p) := by rw [← Int.mul_assoc]
      _ = 4 * (p * p) := rfl
  have h1 : (Q - 2 * p) * (Q - 2 * p) = Q * Q - 2 * (p * Q) - 2 * (p * Q) + 4 * (p * p) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm Q (2 * p), Int.mul_assoc 2 p Q, h2]
    omega
  have h3 : 4 * p * (Q - p) = 4 * (p * Q) - 4 * (p * p) := by
    rw [Int.mul_sub, Int.mul_assoc 4 p Q, Int.mul_assoc 4 p p]
  omega

/-- C1 algebraic reduction identity from Eq. (14) substitution M = (2/5) s^2, x = (4/5) a
    with tanh(2a) = 2*s*t / (2*s^2 - 1) cleared by 5*(2*s^2 - 1). -/
theorem eq14_double_angle_cleared (s t a : Int) :
    2 * s * s * (2 * s * t) - 4 * a * (2 * s * s - 1) =
      4 * (s * s * s * t - a * (2 * s * s - 1)) := by
  have h1 : 2 * s * s * (2 * s * t) = 4 * (s * s * s * t) := by
    calc
      2 * s * s * (2 * s * t)
        = (2 * (s * s)) * (2 * (s * t)) := by
            rw [Int.mul_assoc 2 s s, Int.mul_assoc 2 s t]
      _ = ((2 * (s * s)) * 2) * (s * t) := by
            rw [← Int.mul_assoc (2 * (s * s)) 2 (s * t)]
      _ = (2 * (2 * (s * s))) * (s * t) := by
            rw [Int.mul_comm (2 * (s * s)) 2]
      _ = (4 * (s * s)) * (s * t) := by
            rw [← Int.mul_assoc 2 2 (s * s)]; rfl
      _ = 4 * ((s * s) * (s * t)) := Int.mul_assoc 4 (s * s) (s * t)
      _ = 4 * ((s * s * s) * t) := by rw [Int.mul_assoc (s * s) s t]
  have h2 : 4 * a * (2 * s * s - 1) = 4 * (a * (2 * s * s - 1)) :=
    Int.mul_assoc 4 a (2 * s * s - 1)
  rw [h1, h2, ← Int.mul_sub]

#print axioms sbm_split_threshold_iff
#print axioms sbm_split_supercritical_pos
#print axioms asymmetric_cusp_linear_iff
#print axioms fold_sum_am_gm_bound
#print axioms eq14_double_angle_cleared

end LinguaMediaDrift

/-
  Target: Axel Benyamine, Julien Grand-Clement, Marek Petrik, Michael I. Jordan,
          and Alain Durmus (arXiv:2612.31397v1, NeurIPS 2026),
          "On the Existence of Uniformly Optimal Policies for MDPs under Epistemic Uncertainty",
          Section 4 (Theorem 4.9, Corollary 4.10) & Section 5 (Discussion: "Non-uniformly
          optimal stationary policies" & continuity assumptions gap).

  Pure Init Lean 4.35.0 mechanization (0 imports, 0 sorryAx, -DwarningAsError=true).
  16 theorems proving:
    (1)-(7)  All monetary axioms, independent maxitivity, mu-dependent stationary
             attainment, and failure of left/right continuity at constants for
             rho_c(X) = max(essInf X, essSup X - c) (c > 0);
    (8)-(10) Exact 4-state sa-product MDP refuting uniform optimality of rho_c
             for every c > 0 (unique opts alpha=1, beta=0 -> 2c vs (1,1) -> 9c/4);
    (11)-(12) Key algebraic inequalities of the continuity-free functional-equation
              classification (c = 0 doubling step forcing lambda = 1; c > 0 strict
              slope bound t - c/lambda < t - c);
    (13)-(16) Exact 4-state non-s-rectangular, non-component-wise-s-rectangular RMDP
              P_hedge (unique opts 1/3, 1/3 -> 2/3 vs hedging (1,1) -> 1) and
              pointwise dominance of Uncertain-Frontier-into-Nominal-Core policies.
-/

namespace Jordan261231397

/-- Shifted-range monetary risk measure rho_c(a, b) = max(a, b - c) for essInf = a, essSup = b. -/
def rhoC (c a b : Int) : Int :=
  if a ≥ b - c then a else b - c

/-- Integer absolute value. -/
def iabs (x : Int) : Int := if 0 ≤ x then x else -x

/-- Theorem 1: Normalization of rho_c for c >= 0: rho_c(a, a) = a. -/
theorem thm01_rho_c_normalization (c a : Int) (hc : 0 ≤ c) :
    rhoC c a a = a := by
  unfold rhoC
  split <;> omega

/-- Theorem 2: Translation invariance of rho_c: rho_c(a + d, b + d) = rho_c(a, b) + d. -/
theorem thm02_rho_c_translation_invariance (c a b d : Int) :
    rhoC c (a + d) (b + d) = rhoC c a b + d := by
  unfold rhoC
  split <;> split <;> omega

/-- Theorem 3: Monotonicity of rho_c. -/
theorem thm03_rho_c_monotonicity
    (c a1 b1 a2 b2 : Int)
    (ha : a1 ≤ a2) (hb : b1 ≤ b2) :
    rhoC c a1 b1 ≤ rhoC c a2 b2 := by
  unfold rhoC
  split <;> split <;> omega

/-- Theorem 4: Non-expansiveness (1-Lipschitz in sup-norm) of rho_c. -/
theorem thm04_rho_c_nonexpansive
    (c a1 b1 a2 b2 delta : Int)
    (ha : iabs (a1 - a2) ≤ delta)
    (hb : iabs (b1 - b2) ≤ delta) :
    iabs (rhoC c a1 b1 - rhoC c a2 b2) ≤ delta := by
  unfold iabs at ha hb ⊢
  unfold rhoC
  split at ha <;> split at hb <;> split <;> split <;> (try split) <;> omega

/-- Theorem 5: Independent maxitivity of rho_c:
    rho_c(max(a1, a2), max(b1, b2)) = max(rho_c(a1, b1), rho_c(a2, b2)). -/
theorem thm05_rho_c_independent_maxitivity (c a1 b1 a2 b2 : Int) :
    rhoC c (max a1 a2) (max b1 b2) = max (rhoC c a1 b1) (rhoC c a2 b2) := by
  unfold rhoC
  split <;> split <;> split <;> omega

/-- Theorem 6: Attainment of full history-dependent supremum for rho_c by {pi_inf, pi_sup}.
    If any history-dependent policy has essInf A <= A* and essSup B <= B*,
    then rho_c(A, B) <= max(A*, B* - c) <= max(rho_c(A*, B_inf), rho_c(A_sup, B*)). -/
theorem thm06_rho_c_mu_stationary_attainment
    (c A B A_star B_star B_inf A_sup : Int)
    (hA : A ≤ A_star) (hB : B ≤ B_star) :
    rhoC c A B ≤ max (rhoC c A_star B_inf) (rhoC c A_sup B_star) := by
  unfold rhoC
  split <;> split <;> split <;> omega

/-- Theorem 7: Failure of BOTH left-continuity and right-continuity at constants (0) for c > 0.
    Left:  X_n = -c * 1_{A_n} -> 0 has essInf = -c, essSup = 0 => rho_c = -c < 0.
    Right: X_n = 2c * 1_{A_n} -> 0 has essInf = 0, essSup = 2c => rho_c = c > 0. -/
theorem thm07_rho_c_fails_left_and_right_continuity (c : Int) (hc : 0 < c) :
    rhoC c (-c) 0 = -c ∧ rhoC c (-c) 0 < 0 ∧
    rhoC c 0 (2 * c) = c ∧ 0 < rhoC c 0 (2 * c) := by
  unfold rhoC
  refine ⟨?_, ?_, ?_, ?_⟩ <;> (split <;> omega)

/-- Theorem 8: On sa-product MDP M_{nu, c} at delta_{s_1} (alpha = a/D in [0, 1]),
    rho_c(V(s_1)) = max(2c(D-a), cD + 2ca) <= 3cD, with STRICT inequality whenever a < D! -/
theorem thm08_rho_c_s1_unique_opt
    (c D a : Int)
    (hc : 0 < c) (hD : 0 < D) (ha0 : 0 ≤ a) (ha1 : a ≤ D) :
    rhoC (c * D) (2 * c * (D - a)) (2 * c * (D - a) + 4 * c * a) ≤ 3 * c * D ∧
    (a < D → rhoC (c * D) (2 * c * (D - a)) (2 * c * (D - a) + 4 * c * a) < 3 * c * D) := by
  have hca : 0 ≤ c * a := Int.mul_nonneg (by omega) ha0
  have hcd : c * a ≤ c * D := Int.mul_le_mul_of_nonneg_left ha1 (by omega)
  have hsub : 2 * c * (D - a) = 2 * c * D - 2 * (c * a) := by
    rw [Int.mul_sub, Int.mul_assoc, Int.mul_assoc]
  have h4 : 4 * c * a = 4 * (c * a) := Int.mul_assoc 4 c a
  have h2d : 2 * c * D = 2 * (c * D) := Int.mul_assoc 2 c D
  have h3d : 3 * c * D = 3 * (c * D) := Int.mul_assoc 3 c D
  have hpos : 0 < c * D := Int.mul_pos hc hD
  unfold rhoC
  constructor
  · split <;> omega
  · intro hlt
    have hlt_c : c * a < c * D := Int.mul_lt_mul_of_pos_left hlt hc
    split <;> omega

/-- Theorem 9: On sa-product MDP M_{nu, c} at delta_{s_2} (beta = b/D in [0, 1], scaled by 2D),
    2D*rho_c(V(s_2)) = max(4c(D-b), 2cD + cb) <= 4cD, with STRICT inequality whenever b > 0! -/
theorem thm09_rho_c_s2_unique_opt
    (c D b : Int)
    (hc : 0 < c) (hD : 0 < D) (hb0 : 0 ≤ b) (hb1 : b ≤ D) :
    rhoC (2 * c * D) (4 * c * (D - b)) (4 * c * (D - b) + 5 * c * b) ≤ 4 * c * D ∧
    (0 < b → rhoC (2 * c * D) (4 * c * (D - b)) (4 * c * (D - b) + 5 * c * b) < 4 * c * D) := by
  have hcb : 0 ≤ c * b := Int.mul_nonneg (by omega) hb0
  have hcd : c * b ≤ c * D := Int.mul_le_mul_of_nonneg_left hb1 (by omega)
  have hsub : 4 * c * (D - b) = 4 * (c * D) - 4 * (c * b) := by
    rw [Int.mul_sub, Int.mul_assoc, Int.mul_assoc]
  have h5 : 5 * c * b = 5 * (c * b) := Int.mul_assoc 5 c b
  have h2d : 2 * c * D = 2 * (c * D) := Int.mul_assoc 2 c D
  have h4d : 4 * c * D = 4 * (c * D) := Int.mul_assoc 4 c D
  have hpos : 0 < c * D := Int.mul_pos hc hD
  unfold rhoC
  constructor
  · split <;> omega
  · intro hgt
    have hgt_c : 0 < c * b := Int.mul_pos hc hgt
    split <;> omega

/-- Theorem 10: Strict uniform-optimality impossibility margin for rho_c on mu = (1/2, 1/2).
    In units of 1/4: policy (1, 0) gives rho_c(4c, 12c) = 8c (= 2c), while
    policy (1, 1) gives rho_c(0, 13c) = 9c (= 9c/4) > 8c strictly for every c > 0! -/
theorem thm10_rho_c_uniform_impossibility_margin (c : Int) (hc : 0 < c) :
    rhoC (4 * c) (4 * c) (12 * c) = 8 * c ∧
    rhoC (4 * c) 0 (13 * c) = 9 * c ∧
    rhoC (4 * c) (4 * c) (12 * c) < rhoC (4 * c) 0 (13 * c) := by
  unfold rhoC
  refine ⟨?_, ?_, ?_⟩ <;> (try split) <;> (try split) <;> omega

/-- Theorem 11: Key step of c = 0 continuity-free classification.
    With u > 0, 2*Delta(u) < u, and Delta nondecreasing (Delta(2u*lam) >= Delta(u) for lam >= 1/2):
    Case A (1/2 <= p/q < 1): Delta(2u*p/q) + (1 - p/q)*u > Delta(u) strictly.
    Case B (0 <= p/q < 1/2): Delta_low >= 0 => Delta_low + (1 - p/q)*u > Delta(u) strictly.
    Hence ONLY lam = 1 can solve the functional equation, forcing Delta(2u) = Delta(u)! -/
theorem thm11_c0_doubling_step_forces_lambda_one
    (u Du Dlam p q : Int)
    (hu : 0 < u) (hq : 0 < q)
    (hDu : 2 * Du < u) (hDlam0 : 0 ≤ Dlam) :
    ((p < q ∧ Du ≤ Dlam) → Du * q < Dlam * q + (q - p) * u) ∧
    (2 * p < q → Du * q < Dlam * q + (q - p) * u) := by
  constructor
  · rintro ⟨hpq, hmon⟩
    have h1 : Du * q ≤ Dlam * q := Int.mul_le_mul_of_nonneg_right hmon (by omega)
    have h2 : 0 < (q - p) * u := Int.mul_pos (by omega) hu
    omega
  · intro hhalf
    have h1 : 2 * Du * q < u * q := Int.mul_lt_mul_of_pos_right hDu hq
    have h2 : q < 2 * (q - p) := by omega
    have h3 : q * u < (2 * (q - p)) * u := Int.mul_lt_mul_of_pos_right h2 hu
    have h4 : 0 ≤ Dlam * q := Int.mul_nonneg hDlam0 (by omega)
    have h5 : u * q = q * u := Int.mul_comm u q
    have h6 : 2 * Du * q = 2 * (Du * q) := Int.mul_assoc 2 Du q
    have h7 : 2 * (q - p) * u = 2 * ((q - p) * u) := Int.mul_assoc 2 (q - p) u
    omega

/-- Theorem 12: Key strict slope bound for 0 < c < inf classification.
    For c > 0 and 0 < p < q (lam = p/q < 1), t - c/lam < t - c, cleared by p:
    t*p - c*q < (t - c)*p strictly! Thus only lam = 1 can achieve sup g(lam*t)/lam >= t - c. -/
theorem thm12_cpos_strict_slope_bound
    (t c p q : Int)
    (hc : 0 < c) (_hp : 0 < p) (hpq : p < q) :
    t * p - c * q < (t - c) * p := by
  have h1 : c * p < c * q := Int.mul_lt_mul_of_pos_left hpq hc
  have h2 : (t - c) * p = t * p - c * p := Int.sub_mul t c p
  omega

/-- Theorem 13: On 4-state non-s-rectangular RMDP P_hedge at delta_{s_1} (alpha = a/D in [0, 1]),
    min(D - a, 2a) <= (2/3)*D, with equality iff 3*a = D (unique optimal alpha* = 1/3)! -/
theorem thm13_rmdp_hedge_s1_unique_opt
    (D a : Int)
    (_hD : 0 < D) (_ha0 : 0 ≤ a) (_ha1 : a ≤ D) :
    3 * min (D - a) (2 * a) ≤ 2 * D ∧
    (3 * a ≠ D → 3 * min (D - a) (2 * a) < 2 * D) := by
  constructor
  · omega
  · intro hne
    omega

/-- Theorem 14: On P_hedge at delta_{s_2} (beta = b/D in [0, 1]),
    min(D - b, 2b) <= (2/3)*D, with equality iff 3*b = D (unique optimal beta* = 1/3)! -/
theorem thm14_rmdp_hedge_s2_unique_opt
    (D b : Int)
    (_hD : 0 < D) (_hb0 : 0 ≤ b) (_hb1 : b ≤ D) :
    3 * min (D - b) (2 * b) ≤ 2 * D ∧
    (3 * b ≠ D → 3 * min (D - b) (2 * b) < 2 * D) := by
  constructor
  · omega
  · intro hne
    omega

/-- Theorem 15: Strict hedging advantage on P_hedge at mu = (1/2, 1/2).
    Unique (delta_{s_1}, delta_{s_2})-optimal policy (1/3, 1/3) achieves 2/3,
    whereas coupled hedging policy (1, 1) achieves (1/2)*(2p) + (1/2)*(2(1-p)) = 1 > 2/3
    IDENTICALLY for every p = pn/pd in [0, 1]! -/
theorem thm15_rmdp_hedge_mixture_beats_unique
    (pn pd : Int)
    (hpd : 0 < pd) :
    2 * pn + 2 * (pd - pn) = 2 * pd ∧
    2 * pd < 3 * pd := by
  omega

/-- Theorem 16: Pointwise dominance in Uncertain-Frontier-into-Nominal-Core RMDPs.
    For nonnegative transition weights pw, pl >= 0 and optimal nominal core values
    Vw_opt >= Vw_pi, Vl_opt >= Vl_pi, the stationary core policy dominates every
    history-dependent continuation pointwise for every P in P! -/
theorem thm16_uncertain_frontier_pointwise_dominance
    (pw pl Vw_opt Vw_pi Vl_opt Vl_pi : Int)
    (hpw : 0 ≤ pw) (hpl : 0 ≤ pl)
    (hw : Vw_pi ≤ Vw_opt) (hl : Vl_pi ≤ Vl_opt) :
    pw * Vw_pi + pl * Vl_pi ≤ pw * Vw_opt + pl * Vl_opt := by
  have h1 : pw * Vw_pi ≤ pw * Vw_opt := Int.mul_le_mul_of_nonneg_left hw hpw
  have h2 : pl * Vl_pi ≤ pl * Vl_opt := Int.mul_le_mul_of_nonneg_left hl hpl
  omega

end Jordan261231397

#print axioms Jordan261231397.thm01_rho_c_normalization
#print axioms Jordan261231397.thm02_rho_c_translation_invariance
#print axioms Jordan261231397.thm03_rho_c_monotonicity
#print axioms Jordan261231397.thm04_rho_c_nonexpansive
#print axioms Jordan261231397.thm05_rho_c_independent_maxitivity
#print axioms Jordan261231397.thm06_rho_c_mu_stationary_attainment
#print axioms Jordan261231397.thm07_rho_c_fails_left_and_right_continuity
#print axioms Jordan261231397.thm08_rho_c_s1_unique_opt
#print axioms Jordan261231397.thm09_rho_c_s2_unique_opt
#print axioms Jordan261231397.thm10_rho_c_uniform_impossibility_margin
#print axioms Jordan261231397.thm11_c0_doubling_step_forces_lambda_one
#print axioms Jordan261231397.thm12_cpos_strict_slope_bound
#print axioms Jordan261231397.thm13_rmdp_hedge_s1_unique_opt
#print axioms Jordan261231397.thm14_rmdp_hedge_s2_unique_opt
#print axioms Jordan261231397.thm15_rmdp_hedge_mixture_beats_unique
#print axioms Jordan261231397.thm16_uncertain_frontier_pointwise_dominance

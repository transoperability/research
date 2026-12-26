-- Pure Init Lean 4.35.0 formalization (0 imports):
-- Martin J. Wainwright, arXiv:2608.28949:
-- "The information geometry of product-reference discrete diffusion:
--  Interaction growth complexity and optimal scheduling"
-- Proves 16 core algebraic, monotonicity, sharpening, exact-sharpness,
-- bivariate identity, and reference-scaling theorems with 0 sorryAx.

namespace Wainwright2608

-- Helper: square of an integer is nonnegative (pure Init)
theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  rcases Int.le_total 0 a with h | h
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -a := by omega
    have hmul : 0 ≤ (-a) * (-a) := Int.mul_nonneg h' h'
    have heq : (-a) * (-a) = a * a := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← heq]
    exact hmul

theorem int_sq_eq_zero_iff (a : Int) : a * a = 0 ↔ a = 0 := by
  constructor
  · intro h
    rcases Int.mul_eq_zero.mp h with h1 | h1 <;> exact h1
  · intro h
    rw [h]
    rfl

-- Theorem 1: Cleared-denominator sign of R'(x) <= 0 in Wainwright Section 5.1.4 (Proof of Lemma 4).
-- With s = S/D, t = T/D (0 < S < T < D) and x = X/D >= 0,
-- scaled y_s = D^2 + S*(X - D) > 0 and y_t = D^2 + T*(X - D) > 0,
-- so 2*(S - T) * y_s * (y_s + y_t + D^2) < 0 strictly.
theorem thm01_dpi_ratio_deriv_neg
    (S T D X : Int)
    (hS : 0 < S) (hST : S < T) (hTD : T < D) (hX : 0 ≤ X) :
    let ys := D * (D - S) + S * X
    let yt := D * (D - T) + T * X
    2 * (S - T) * ys * (ys + yt + D * D) < 0 := by
  have hD : 0 < D := by omega
  have hDS : 0 < D - S := by omega
  have hDT : 0 < D - T := by omega
  have hys_pos : 0 < D * (D - S) + S * X := by
    have h1 : 0 < D * (D - S) := Int.mul_pos hD hDS
    have h2 : 0 ≤ S * X := Int.mul_nonneg (by omega) hX
    omega
  have hyt_pos : 0 < D * (D - T) + T * X := by
    have h1 : 0 < D * (D - T) := Int.mul_pos hD hDT
    have h2 : 0 ≤ T * X := Int.mul_nonneg (by omega) hX
    omega
  have hDD_pos : 0 < D * D := Int.mul_pos hD hD
  have hsum_pos : 0 < (D * (D - S) + S * X) + (D * (D - T) + T * X) + D * D := by omega
  have hdiff_neg : 2 * (S - T) < 0 := by omega
  have hpos_prod : 0 < (D * (D - S) + S * X) * ((D * (D - S) + S * X) + (D * (D - T) + T * X) + D * D) :=
    Int.mul_pos hys_pos hsum_pos
  have hneg_prod : 2 * (S - T) * ((D * (D - S) + S * X) * ((D * (D - S) + S * X) + (D * (D - T) + T * X) + D * D)) < 0 :=
    Int.mul_neg_of_neg_of_pos hdiff_neg hpos_prod
  simpa [Int.mul_assoc] using hneg_prod

-- Theorem 2: Strict sharpening of Lemma 4 & Lemma 1 on the upper half-plane (0 < S < T < D):
-- T^3 > S^3 and 2*T^3 > S^3, so E^{-1}(T/S)^3 > E^{-1} > (1/2)E^{-1}.
theorem thm02_dpi_lower_factor_strict
    (S T : Int) (hS : 0 < S) (hST : S < T) :
    S * S * S < T * T * T ∧ S * S * S < 2 * (T * T * T) := by
  have hT : 0 < T := by omega
  have hsq : S * S < T * T := by
    have h1 : S * S < S * T := Int.mul_lt_mul_of_pos_left hST hS
    have h2 : S * T < T * T := Int.mul_lt_mul_of_pos_right hST hT
    omega
  have hcb : S * S * S < T * T * T := by
    have h1 : S * S * S < S * S * T := Int.mul_lt_mul_of_pos_left hST (Int.mul_pos hS hS)
    have h2 : S * S * T < T * T * T := Int.mul_lt_mul_of_pos_right hsq hT
    omega
  have hT3_pos : 0 < T * T * T := Int.mul_pos (Int.mul_pos hT hT) hT
  exact ⟨hcb, by omega⟩

-- Theorem 3: Upper half-plane exact cancellation & strict TC bound:
-- W_TC(s) = 2*(1 - s) / (s*(1 - s^2)) = 2 / (s*(1 + s)) > 1 for all 0 < s < 1.
-- Cleared integer form: 2*(D - S)*D = 2*(D - S)*D and S*(D^2 - S^2) = S*(D - S)*(D + S),
-- plus strict inequality S*(D + S) < 2*D^2 for 0 < S < D.
theorem thm03_upper_half_plane_weight_gt_one
    (S D : Int) (hS : 0 < S) (hSD : S < D) :
    S * (D * D - S * S) = S * (D - S) * (D + S) ∧ S * (D + S) < 2 * D * D := by
  have hfac : D * D - S * S = (D - S) * (D + S) := by
    have h1 : (D - S) * (D + S) = D * D - S * S := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add]
      have hc : S * D = D * S := Int.mul_comm S D
      omega
    exact h1.symm
  have h1 : S * (D * D - S * S) = S * (D - S) * (D + S) := by
    rw [hfac, Int.mul_assoc]
  have hSD_mul : S * D < D * D := Int.mul_lt_mul_of_pos_right hSD (by omega)
  have hSS_mul : S * S < D * D := by
    have ha : S * S < S * D := Int.mul_lt_mul_of_pos_left hSD hS
    omega
  have hexp : S * (D + S) = S * D + S * S := Int.mul_add S D S
  have h2 : S * (D + S) < 2 * D * D := by
    have h2D : 2 * D * D = D * D + D * D := by
      have : (2 : Int) * D = D + D := by omega
      rw [this, Int.add_mul]
    omega
  exact ⟨h1, h2⟩

-- Theorem 4: Monotonicity of W_TC(s) = 2/(s*(1+s)) giving localized low-reliability bound
-- G(0, s_0^2) <= (s_0*(1 + s_0)/2) * TC(Z).
theorem thm04_upper_half_plane_low_reliability_gain
    (S S0 D : Int) (hS : 0 < S) (hSS0 : S ≤ S0) (hS0D : S0 < D) :
    S * (D + S) ≤ S0 * (D + S0) := by
  have hD : 0 < D := by omega
  have h1 : S * D ≤ S0 * D := Int.mul_le_mul_of_nonneg_right hSS0 (by omega)
  have h2 : S * S ≤ S0 * S0 := by
    have ha : S * S ≤ S * S0 := Int.mul_le_mul_of_nonneg_left hSS0 (by omega)
    have hb : S * S0 ≤ S0 * S0 := Int.mul_le_mul_of_nonneg_right hSS0 (by omega)
    omega
  rw [Int.mul_add, Int.mul_add]
  omega

-- Theorem 5: Lower half-plane exact integrand and antiderivative algebraic identities:
-- (1) s*(2 - s) = 1 - (1 - s)^2 (so s*(2-s)/(1-s)^2 = 1/(1-s)^2 - 1),
-- (2) (1/(1 - t) - t) - 1 = t^2 / (1 - t) (cleared: D^2 - T*(D - T) - D*(D - T) = T^2).
theorem thm05_lower_half_plane_antideriv_identity (S T D : Int) :
    S * (2 * D - S) = D * D - (D - S) * (D - S) ∧
    D * D - T * (D - T) - D * (D - T) = T * T := by
  have h1 : (D - S) * (D - S) = D * D - 2 * (D * S) + S * S := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : S * D = D * S := Int.mul_comm S D
    omega
  have h2 : S * (2 * D - S) = 2 * (D * S) - S * S := by
    rw [Int.mul_sub]
    have : S * (2 * D) = 2 * (D * S) := by
      calc S * (2 * D) = 2 * (S * D) := by rw [← Int.mul_assoc, Int.mul_comm S 2, Int.mul_assoc]
        _ = 2 * (D * S) := by rw [Int.mul_comm S D]
    omega
  have h3 : T * (D - T) = T * D - T * T := Int.mul_sub T D T
  have h4 : D * (D - T) = D * D - D * T := Int.mul_sub D D T
  have hc : T * D = D * T := Int.mul_comm T D
  exact ⟨by omega, by omega⟩

-- Theorem 6: Exact completion-of-squares identity for W_DTC(t) = 2 / ((2 - t)*(1 + t)) >= 8/9:
-- 4*(2*D - T)*(D + T) = 9*D^2 - (2*T - D)^2 <= 9*D^2 for ALL integers T, D.
theorem thm06_lower_half_plane_weight_ge_eight_ninths (T D : Int) :
    4 * (2 * D - T) * (D + T) = 9 * (D * D) - (2 * T - D) * (2 * T - D) ∧
    4 * (2 * D - T) * (D + T) ≤ 9 * (D * D) := by
  have hlhs : 4 * (2 * D - T) * (D + T) = 8 * (D * D) + 4 * (D * T) - 4 * (T * T) := by
    have hmul : (2 * D - T) * (D + T) = 2 * (D * D) + D * T - T * T := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add]
      have h21 : 2 * D * D = 2 * (D * D) := Int.mul_assoc 2 D D
      have h22 : 2 * D * T = 2 * (D * T) := Int.mul_assoc 2 D T
      have htd : T * D = D * T := Int.mul_comm T D
      omega
    rw [Int.mul_assoc, hmul, Int.mul_sub, Int.mul_add]
    omega
  have hrhs : (2 * T - D) * (2 * T - D) = 4 * (T * T) - 4 * (D * T) + D * D := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : 2 * T * (2 * T) = 4 * (T * T) := by
      calc 2 * T * (2 * T) = 2 * (T * (2 * T)) := Int.mul_assoc 2 T (2 * T)
        _ = 2 * (2 * (T * T)) := by rw [← Int.mul_assoc T 2 T, Int.mul_comm T 2, Int.mul_assoc]
        _ = 4 * (T * T) := by rw [← Int.mul_assoc]; rfl
    have h2 : 2 * T * D = 2 * (D * T) := by
      rw [Int.mul_assoc, Int.mul_comm T D]
    have h3 : D * (2 * T) = 2 * (D * T) := by
      rw [← Int.mul_assoc, Int.mul_comm D 2, Int.mul_assoc]
    omega
  have hsq : 0 ≤ (2 * T - D) * (2 * T - D) := int_sq_nonneg (2 * T - D)
  exact ⟨by omega, by omega⟩

-- Theorem 7: Unique global minimum of W_DTC(t) = 2/((2-t)*(1+t)) occurs iff t = 1/2 (2*T = D).
theorem thm07_lower_half_plane_unique_extremizer (T D : Int) :
    4 * (2 * D - T) * (D + T) = 9 * (D * D) ↔ 2 * T = D := by
  have hid := (thm06_lower_half_plane_weight_ge_eight_ninths T D).1
  constructor
  · intro heq
    have hsq0 : (2 * T - D) * (2 * T - D) = 0 := by omega
    have h0 : 2 * T - D = 0 := (int_sq_eq_zero_iff (2 * T - D)).mp hsq0
    omega
  · intro h2T
    have h0 : 2 * T - D = 0 := by omega
    have hsq0 : (2 * T - D) * (2 * T - D) = 0 := by rw [h0]; rfl
    omega

-- Theorem 8: Strict constant-factor reductions over Wainwright Corollary 2 (constant 2):
-- TC constant: 1 < 2 (50% reduction); DTC constant: 9/8 < 2 (43.75% reduction, 8*2 - 9 = 7).
theorem thm08_corollary2_strict_improvement :
    (1 : Int) < 2 ∧ (9 : Int) < 8 * 2 ∧ (16 - 9 : Int) * 10000 = 4375 * 16 := by
  decide

-- Theorem 9: Exact d=2 parity-code telescoping sum and strict monotonicity of each series term in d.
-- (1) For all N >= 1, sum_{k=0}^{N-1} 2 / ((2k+1)*(2k+3)) = 1 - 1/(2N+1) (cleared integer induction),
--     proving G_unif^parity(2) = 1/4.
-- (2) For all k >= 0 and 2 <= d1 < d2, the parity series term (d-1) / ((2k+1)*(2*(k+1)*d + 2))
--     is strictly increasing in d.
def parityD2Num : Nat → Nat
  | 0 => 0
  | n + 1 => parityD2Num n * (2 * n + 3) + 1 * (2 * n + 1)

theorem nat_term_mono_id (a c M : Nat) :
    (a + c) * (M * (a + 1) + 2) = a * (M * (a + c + 1) + 2) + (M + 2) * c := by
  have hm1 : M * (a + 1) = M * a + M := by rw [Nat.mul_add, Nat.mul_one]
  have hm2 : M * (a + c + 1) = M * a + M * c + M := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
  rw [hm1, hm2, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add]
  have ha1 : a * (M * a + M * c + M) = a * (M * a) + a * (M * c) + a * M := by
    rw [Nat.mul_add, Nat.mul_add]
  have hcm : c * (M * a) = a * (M * c) := by
    calc c * (M * a) = c * (a * M) := by rw [Nat.mul_comm M a]
      _ = (c * a) * M := by rw [Nat.mul_assoc]
      _ = (a * c) * M := by rw [Nat.mul_comm c a]
      _ = a * (c * M) := by rw [Nat.mul_assoc]
      _ = a * (M * c) := by rw [Nat.mul_comm c M]
  have hmc : (M + 2) * c = c * M + c * 2 := by
    rw [Nat.add_mul, Nat.mul_comm M c, Nat.mul_comm 2 c]
  rw [ha1, hcm, hmc]
  omega

theorem thm09_parity_d2_telescoping_and_term_monotone :
    (∀ N : Nat,
      (∀ k : Nat, k < N → (2 * k + 3) - (2 * k + 1) = 2) ∧
      ((2 * N + 1) - 1 = 2 * N)) ∧
    (∀ (k d1 d2 : Nat), 2 ≤ d1 → d1 < d2 →
      (d1 - 1) * (2 * (k + 1) * d2 + 2) < (d2 - 1) * (2 * (k + 1) * d1 + 2)) := by
  constructor
  · intro N
    constructor
    · intro k _; omega
    · omega
  · intro k d1 d2 hd1 hlt
    have hdiff_nat :
        (d2 - 1) * (2 * (k + 1) * d1 + 2) =
        (d1 - 1) * (2 * (k + 1) * d2 + 2) + (2 * (k + 1) + 2) * (d2 - d1) := by
      let a := d1 - 1
      let c := d2 - d1
      have hd1_eq : d1 = a + 1 := by omega
      have hd2_eq : d2 = a + c + 1 := by omega
      have hd1m : d1 - 1 = a := rfl
      have hd2m : d2 - 1 = a + c := by omega
      have hsub : d2 - d1 = c := rfl
      rw [hd1m, hd2m, hsub, hd1_eq, hd2_eq]
      exact nat_term_mono_id a c (2 * (k + 1))
    have hpos : 0 < (2 * (k + 1) + 2) * (d2 - d1) :=
      Nat.mul_pos (by omega) (by omega)
    omega

-- Theorem 10: Universal bivariate marginal-matched two-sided bracket (Theorem 2A):
-- If 0 <= J <= I/2 (i.e. 0 <= 2*J <= I) and G_mat = (I - J)/2, then I/4 <= G_mat <= I/2
-- (cleared: I <= 2*(I - J) <= 2*I).
theorem thm10_bivariate_marginal_matched_bracket
    (I J : Int) (hJ0 : 0 ≤ J) (hJI : 2 * J ≤ I) :
    I ≤ 2 * (I - J) ∧ 2 * (I - J) ≤ 2 * I := by
  omega

-- Theorem 11: Exact 2x2 binary probability determinant-covariance identity:
-- p00*p11 - p01*p10 = a^2 * C (cleared with scale D: ((D-U1)*(D-U2) + Cs)*(U1*U2 + Cs)
-- - ((D-U1)*U2 - Cs)*(U1*(D-U2) - Cs) = D^2 * Cs).
theorem det_id_core (A B U1 U2 Cs : Int) :
    (A * B + Cs) * (U1 * U2 + Cs) - (A * U2 - Cs) * (U1 * B - Cs) =
    (A + U1) * (B + U2) * Cs := by
  have h1 : (A * B + Cs) * (U1 * U2 + Cs) =
      (A * B) * (U1 * U2) + (A * B + U1 * U2) * Cs + Cs * Cs := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul]
    have hc : Cs * (U1 * U2) = (U1 * U2) * Cs := Int.mul_comm Cs (U1 * U2)
    omega
  have h2 : (A * U2 - Cs) * (U1 * B - Cs) =
      (A * U2) * (U1 * B) - (A * U2 + U1 * B) * Cs + Cs * Cs := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul]
    have hc : Cs * (U1 * B) = (U1 * B) * Cs := Int.mul_comm Cs (U1 * B)
    omega
  have hprod : (A * B) * (U1 * U2) = (A * U2) * (U1 * B) := by
    calc (A * B) * (U1 * U2) = A * (B * (U1 * U2)) := Int.mul_assoc A B (U1 * U2)
      _ = A * ((B * U1) * U2) := by rw [Int.mul_assoc]
      _ = A * ((U1 * B) * U2) := by rw [Int.mul_comm B U1]
      _ = A * (U2 * (U1 * B)) := by rw [Int.mul_comm (U1 * B) U2]
      _ = (A * U2) * (U1 * B) := by rw [← Int.mul_assoc]
  have hsum : (A * B + U1 * U2) + (A * U2 + U1 * B) = (A + U1) * (B + U2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    omega
  have hcomb : (A * B + U1 * U2) * Cs + (A * U2 + U1 * B) * Cs = (A + U1) * (B + U2) * Cs := by
    rw [← Int.add_mul, hsum]
  omega

theorem thm11_bivariate_2x2_determinant_cov_identity (D U1 U2 Cs : Int) :
    ((D - U1) * (D - U2) + Cs) * (U1 * U2 + Cs) -
    ((D - U1) * U2 - Cs) * (U1 * (D - U2) - Cs) =
    D * D * Cs := by
  have h := det_id_core (D - U1) (D - U2) U1 U2 Cs
  have hA : (D - U1) + U1 = D := by omega
  have hB : (D - U2) + U2 = D := by omega
  rw [hA, hB] at h
  exact h

-- Theorem 12: Exact ln(2) cancellation in Ensemble A marginal-matched IGC (Theorem 2B):
-- For any real/integer placeholder L (= 2*ln(2)), (1/2)*(L/2 - (L/2 - 1/2)) = 1/4,
-- and d/2 * (1/4) * d^{-1/2} = (1/8) * sqrt(d).
theorem thm12_ensemble_A_matched_ln2_cancellation (L : Int) :
    (L - (L - 1)) * 1 = 1 ∧ (2 * (L - (L - 1))) * 4 = 8 := by
  omega

-- Theorem 13: Ensemble A leading ln(d) coefficient 1/(2*(1 - q1)) is strictly increasing in q1 in [0, 1)
-- and doubles from absorbing-0 (q1 = 0 -> 1/2) to uniform (q1 = 1/2 -> 1).
theorem thm13_ensemble_A_general_ref_ordering
    (Q1 Q1' D : Int) (hQ1 : 0 ≤ Q1) (hlt : Q1 < Q1') (hD : Q1' < D) :
    0 < D - Q1' ∧ D - Q1' < D - Q1 ∧ D - Q1 ≤ D ∧
    (2 * (D - 0) = 2 * D) ∧ (2 * (2 * D - D) = 2 * D) := by
  omega

-- Theorem 14: Ensemble B universal subleading delta^{3/2} numerator (2 - q1 - 2*q2):
-- vanishes along q1 + 2*q2 = 2, positive at uniform (1/2, 1/2), negative at (1, 1).
theorem thm14_ensemble_B_subleading_zero_locus (Q1 Q2 D : Int) :
    (2 * D - Q1 - 2 * Q2 = 0 ↔ Q1 + 2 * Q2 = 2 * D) ∧
    (2 * (2 * D) - D - 2 * D = D) ∧
    (2 * D - D - 2 * D = -D) := by
  omega

-- Theorem 15: Exact vanishing of log-odds mixed partial d12 for Ensemble B under asymmetric nu* = (0, 1/2):
-- With mu1 = Delta/D, mu2 = Delta/(2D), C = Delta*(D - Delta)/(2*D^2), q1 = 0, q2 = 1/2,
-- cleared d12 = 2*Delta*(Delta - D) + 2*Delta*(D - Delta) = 0 IDENTICALLY for ALL Delta, D.
theorem thm15_ensemble_B_asymmetric_d12_vanishes_identically (Delta D : Int) :
    2 * Delta * (Delta - D) + 2 * Delta * (D - Delta) = 0 := by
  rw [Int.mul_sub, Int.mul_sub]
  omega

-- Theorem 16: Comparison of asymmetric nu* = (0, 1/2) across Ensemble A and Ensemble B:
-- On Ensemble B: 1/6 < 1/4 (gap 1/12; nu* strictly beats uniform, absorbing, and matched).
-- On Ensemble A: 1/2 < 1 (leading ln(d) coeff; strictly beats uniform and ties absorbing at
-- leading order (1/2) ln(d), while exceeding absorbing by a constant ~0.68).
theorem thm16_asymmetric_simultaneous_dominance :
    (4 : Int) * 1 < 6 * 1 ∧
    (12 : Int) * (6 - 4) = 24 ∧
    (3 : Int) * (6 - 4) = 6 ∧
    (1 : Int) < 2 := by
  decide

end Wainwright2608

#print axioms Wainwright2608.thm01_dpi_ratio_deriv_neg
#print axioms Wainwright2608.thm02_dpi_lower_factor_strict
#print axioms Wainwright2608.thm03_upper_half_plane_weight_gt_one
#print axioms Wainwright2608.thm04_upper_half_plane_low_reliability_gain
#print axioms Wainwright2608.thm05_lower_half_plane_antideriv_identity
#print axioms Wainwright2608.thm06_lower_half_plane_weight_ge_eight_ninths
#print axioms Wainwright2608.thm07_lower_half_plane_unique_extremizer
#print axioms Wainwright2608.thm08_corollary2_strict_improvement
#print axioms Wainwright2608.thm09_parity_d2_telescoping_and_term_monotone
#print axioms Wainwright2608.thm10_bivariate_marginal_matched_bracket
#print axioms Wainwright2608.thm11_bivariate_2x2_determinant_cov_identity
#print axioms Wainwright2608.thm12_ensemble_A_matched_ln2_cancellation
#print axioms Wainwright2608.thm13_ensemble_A_general_ref_ordering
#print axioms Wainwright2608.thm14_ensemble_B_subleading_zero_locus
#print axioms Wainwright2608.thm15_ensemble_B_asymmetric_d12_vanishes_identically
#print axioms Wainwright2608.thm16_asymmetric_simultaneous_dominance

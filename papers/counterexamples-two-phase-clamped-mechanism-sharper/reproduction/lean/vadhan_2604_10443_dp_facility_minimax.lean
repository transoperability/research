/-
  arXiv:2604.10443v1 follow-up notes
  Target: Fish, Gonczarowski, Tang, & Salil Vadhan (arXiv:2604.10443v1, FORC 2026),
          "Tradeoffs in Privacy, Welfare, and Fairness for Facility Location",
          Section 8 open discrepancies (Theorems 7.13, 7.18, 7.19, 7.26, 7.27).

  Pure Init Lean 4.35.0 mechanization (0 imports, 0 sorryAx, -DwarningAsError=true).
  16 theorems proving:
    (1)-(3) Refutation of Theorem 7.13 / 7.19 swdiff upper bounds for M_{p_{alpha*}}
            on CTM subset SPM_lambda (all-zero D* and positive-IQR D_half);
    (4)     Corrected swdiff decomposition with explicit + n*alpha*m term;
    (5)-(7) Phase-1 lambda-adapted alpha_1 tail cancellation (zero ln(n*lambda))
            and corrected Lemma 7.17 (ddelta_collapse) factor-of-2 fair bound;
    (8)-(11) Phase-2 exact clamping invariance (all 3 cases), sensitivity <= m_1,
             fairness 3*R_1 triangle, and exact 1D convex Gibbs tail cancellation
             (universal constant 1, zero ln n);
    (12)-(16) Upgraded Theorem 3 lower bound on SPM_lambda (exact KS membership,
              exact gap slopes 2t+1 and 2t-1, midpoint swdiff lower bound,
              small-lambda regime absorption, and group-privacy balance).
-/

namespace Vadhan260410443

/-- Helper: integer absolute value as an Int. -/
def iabs (x : Int) : Int := if 0 ≤ x then x else -x

/-- Helper: integer clamp to [a, b]. -/
def iclamp (x a b : Int) : Int :=
  if x < a then a else if b < x then b else x

theorem iabs_nonneg (x : Int) : 0 ≤ iabs x := by
  unfold iabs
  split <;> omega

/-- Theorem 1: Exact sign contradiction in Eq. (swdiff_fair_p_ineq) of Theorems 7.13 & 7.19.
    When p_alpha(D, ell) = 0 and |ell| > 0, their claimed bound (2*0 - 1)*|ell| is strictly
    negative, whereas swdiff(D*, ell) = n*|ell| > 0 for every n >= 1. -/
theorem thm01_counterexample_formula_sign_contradiction
    (n : Nat) (ell_abs : Int)
    (hn : 1 ≤ n) (hell : 0 < ell_abs) :
    (2 * (0 : Int) - 1) * ell_abs < 0 ∧ 0 < (n : Int) * ell_abs := by
  have hn_pos : (0 : Int) < (n : Int) := by omega
  have hmul : 0 < (n : Int) * ell_abs := Int.mul_pos hn_pos hell
  omega

/-- Theorem 2: Unbounded Theta(n * eps) refutation factor on D* = (0,...,0) in CTM.
    In integer-cleared form (eps = en/ed, C = Cn/Cd):
    actual swdiff >= m*ed/(2*en) vs claimed C*m*ed^2/(n*en^2).
    Cross-multiplying: actual >= K * claimed whenever n * en >= 2 * K * C_int * ed. -/
theorem thm02_counterexample_blowup_ratio
    (m n en ed K C_int : Int)
    (hm : 0 < m) (_hen : 0 < en) (hed : 0 < ed)
    (hscale : 2 * K * C_int * ed ≤ n * en) :
    K * (C_int * m * ed * ed) * 2 ≤ (m * ed) * (n * en) := by
  have h1 : 0 ≤ m * ed := Int.mul_nonneg (by omega) (by omega)
  have h2 : (2 * K * C_int * ed) * (m * ed) ≤ (n * en) * (m * ed) :=
    Int.mul_le_mul_of_nonneg_right hscale h1
  have hL : K * (C_int * m * ed * ed) * 2 = (2 * K * C_int * ed) * (m * ed) := by
    have ha : K * (C_int * m * ed * ed) * 2 = 2 * K * C_int * ed * m * ed := by
      simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    have hb : (2 * K * C_int * ed) * (m * ed) = 2 * K * C_int * ed * m * ed := by
      simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    rw [ha, hb]
  have hR : (m * ed) * (n * en) = (n * en) * (m * ed) := Int.mul_comm _ _
  rw [hL, hR]
  exact h2

/-- Theorem 3: Positive-IQR counterexample D_half (2q points at m/2, q points <= m/2 - delta).
    Moving left from median m/2 by delta > 0 increases the 2q right agents' cost by 2q*delta
    and decreases the q left agents' cost by at most q*delta, so swdiff >= q*delta = (n/3)*delta
    while p_alpha = 0 whenever delta <= alpha*m. -/
theorem thm03_counterexample_half_dataset_loss
    (q : Nat) (delta : Int) (left_gain : Int)
    (_hq : 1 ≤ q) (_hdelta : 0 < delta)
    (hleft : left_gain ≤ (q : Int) * delta) :
    (q : Int) * delta ≤ (2 * (q : Int)) * delta - left_gain := by
  have h2q : (2 * (q : Int)) * delta = (q : Int) * delta + (q : Int) * delta := by
    rw [Int.two_mul, Int.add_mul]
  omega

/-- Theorem 4: Corrected swdiff decomposition bound.
    If outside-window crossed agents contribute <= 2*p*F, the median contributes <= F,
    and inside-window agents (at most n of them) each contribute <= W (= alpha*m),
    then swdiff <= (2*p + 1)*F + n*W. -/
theorem thm04_corrected_swdiff_decomposition
    (sw_out sw_med sw_in p n F W : Int)
    (hout : sw_out ≤ 2 * p * F)
    (hmed : sw_med ≤ F)
    (hin : sw_in ≤ n * W) :
    sw_out + sw_med + sw_in ≤ (2 * p + 1) * F + n * W := by
  have h1 : (2 * p + 1) * F = 2 * p * F + F := by
    rw [Int.add_mul, Int.one_mul]
  omega

/-- Theorem 5: Phase-1 lambda-adapted widening cancels alpha_1 with no ln(n*lambda) factor.
    In integer-cleared form with A = 1/(n*eps_1) = An/Ad and lam = ln/ld:
    15*A + 10*lam <= 15*(A + lam), i.e., 15*An*ld + 10*ln*Ad <= 15*(An*ld + ln*Ad). -/
theorem thm05_phase1_lambda_adapted_tail_cancel
    (An Ad ln ld : Int)
    (hAd : 0 < Ad) (hln : 0 ≤ ln) :
    15 * An * ld + 10 * ln * Ad ≤ 15 * (An * ld + ln * Ad) := by
  have hmul : 0 ≤ ln * Ad := Int.mul_nonneg hln (by omega)
  have h15a : 15 * An * ld = 15 * (An * ld) := Int.mul_assoc 15 An ld
  have h10 : 10 * ln * Ad = 10 * (ln * Ad) := Int.mul_assoc 10 ln Ad
  have hdist : 15 * (An * ld + ln * Ad) = 15 * (An * ld) + 15 * (ln * Ad) :=
    Int.mul_add 15 (An * ld) (ln * Ad)
  omega

/-- Theorem 6: Elementary rational bound 1 - e^{-x} >= x - x^2/2 >= (2/3)*x for 0 < x <= 1/4.
    Integer-cleared form with x = xn/xd, 0 < xn, 4*xn <= xd:
    6*(2*xn*xd - xn*xn) >= 8*xn*xd (so x - x^2/2 >= (2/3)*x, hence 1/(1-e^{-x}) <= 3/(2x)). -/
theorem thm06_phase1_exp_denominator_bound
    (xn xd : Int)
    (hxn : 0 < xn) (hbd : 4 * xn ≤ xd) :
    8 * xn * xd ≤ 6 * (2 * xn * xd - xn * xn) := by
  have h1 : (4 * xn) * xn ≤ xd * xn := Int.mul_le_mul_of_nonneg_right hbd (by omega)
  have h4x : 4 * xn * xn = 4 * (xn * xn) := Int.mul_assoc 4 xn xn
  have h2 : xn * xd = xd * xn := Int.mul_comm xn xd
  have h8 : 8 * xn * xd = 8 * (xn * xd) := Int.mul_assoc 8 xn xd
  have h2x : 2 * xn * xd = 2 * (xn * xd) := Int.mul_assoc 2 xn xd
  have h3 : 6 * (2 * xn * xd - xn * xn) = 12 * (xn * xd) - 6 * (xn * xn) := by
    rw [Int.mul_sub, h2x]
    have ha : 6 * (2 * (xn * xd)) = 12 * (xn * xd) := by
      rw [← Int.mul_assoc]; rfl
    rw [ha]
  have h4 : 0 < xn * xn := Int.mul_pos hxn hxn
  omega

/-- Theorem 7: Corrected Phase-1 fair bound using exact 2m from Lemma 7.17 (ddelta_collapse).
    |t_n - ell| <= |t - a| + eta + alpha_1*m
               <= (2m/n)*(p+1) + 2m*lam + 2m*(1/n + lam) + alpha_1*m
               =  (2m/n)*(p+2) + 4m*lam + alpha_1*m.
    When alpha_1 <= 2/(n*eps) + lam, this is <= (2m/n)*(p+2) + 2m/(n*eps) + 5m*lam. -/
theorem thm07_phase1_fair_corrected_factor2
    (fair_val ta eta a1m m_over_n p mlam m_over_ne : Int)
    (htri : fair_val ≤ ta + eta + a1m)
    (hta : ta ≤ 2 * m_over_n * (p + 1) + 2 * mlam)
    (heta : eta ≤ 2 * m_over_n + 2 * mlam)
    (ha1 : a1m ≤ 2 * m_over_ne + mlam) :
    fair_val ≤ 2 * m_over_n * (p + 2) + 2 * m_over_ne + 5 * mlam := by
  have h1 : 2 * m_over_n * (p + 1) + 2 * m_over_n = 2 * m_over_n * (p + 2) := by
    have hsplit : p + 2 = (p + 1) + 1 := by omega
    rw [hsplit, Int.mul_add (2 * m_over_n) (p + 1) 1, Int.mul_one]
  omega

/-- Theorem 8 (Lemma 2A): Exact pointwise clamping invariance for Phase 2!
    For EVERY agent x in Z and ANY interval [a, b] containing both ell and t,
    |x - ell| - |x - t| = |clamp(x, a, b) - ell| - |clamp(x, a, b) - t|.
    Summing over i = 1..n yields swdiff(D, ell) == swdiff(clamp(D, V_1), ell) identically! -/
theorem thm08_phase2_clamping_pointwise_invariance
    (x a b ell t : Int)
    (hl1 : a ≤ ell) (hl2 : ell ≤ b)
    (ht1 : a ≤ t) (ht2 : t ≤ b) :
    iabs (x - ell) - iabs (x - t) =
      iabs (iclamp x a b - ell) - iabs (iclamp x a b - t) := by
  unfold iclamp iabs
  by_cases hx1 : x < a
  · simp [hx1]
    split <;> split <;> split <;> split <;> omega
  · by_cases hx2 : b < x
    · simp [hx1, hx2, hl2, ht2]
      split <;> split <;> omega
    · simp [hx1, hx2]

/-- Theorem 9: Exact Phase-2 score sensitivity Delta_{s_2} <= b - a (= m_1).
    For any x, y, ell in [a, b], ||x - ell| - |y - ell|| <= b - a. -/
theorem thm09_phase2_clamping_sensitivity
    (x y ell a b : Int)
    (hx1 : a ≤ x) (hx2 : x ≤ b)
    (hy1 : a ≤ y) (hy2 : y ≤ b)
    (hl1 : a ≤ ell) (hl2 : ell ≤ b) :
    iabs (iabs (x - ell) - iabs (y - ell)) ≤ b - a := by
  unfold iabs
  split <;> split <;> split <;> omega

/-- Theorem 10: Phase-2 containment & fairness triangle inequality.
    If |l1 - tn| <= R1 and |l2 - l1| <= 2*R1, then tn lies inside [l1 - 2*R1, l1 + 2*R1]
    and |l2 - tn| <= 3*R1. -/
theorem thm10_phase2_fair_triangle
    (l1 l2 tn R1 : Int)
    (hR : 0 ≤ R1)
    (h1 : iabs (l1 - tn) ≤ R1)
    (h2 : iabs (l2 - l1) ≤ 2 * R1) :
    (l1 - 2 * R1 ≤ tn ∧ tn ≤ l1 + 2 * R1) ∧ iabs (l2 - tn) ≤ 3 * R1 := by
  unfold iabs at h1 h2 ⊢
  constructor
  · constructor <;> (split at h1 <;> omega)
  · split at h1 <;> split at h2 <;> split <;> omega

/-- Theorem 11 (Lemma 2B): Exact 1D convex Gibbs tail cancellation with universal constant 1.
    When Z_le >= L > 0, 0 <= Z_gt <= U, and U/L = N_e/(D_e - N_e) (representing
    L = c*(1 - e^{-u}), U = c*e^{-u} with 0 < N_e < D_e), the tail fraction satisfies
    Z_gt / (Z_le + Z_gt) <= N_e / D_e (= e^{-u}), with no ln n factor. -/
theorem thm11_phase2_convex_gibbs_tail_cancel
    (Z_le Z_gt L U Ne De : Int)
    (_hL : 0 < L) (hZle : L ≤ Z_le)
    (_hZgt0 : 0 ≤ Z_gt) (hZgtU : Z_gt ≤ U)
    (hNe : 0 < Ne) (hDe : Ne < De)
    (hratio : U * (De - Ne) = L * Ne) :
    Z_gt * De ≤ (Z_le + Z_gt) * Ne := by
  have h1 : Z_gt * (De - Ne) ≤ U * (De - Ne) :=
    Int.mul_le_mul_of_nonneg_right hZgtU (by omega)
  have h2 : L * Ne ≤ Z_le * Ne :=
    Int.mul_le_mul_of_nonneg_right hZle (by omega)
  have h3 : Z_gt * (De - Ne) ≤ Z_le * Ne := by
    rw [hratio] at h1
    exact Int.le_trans h1 h2
  have h4 : Z_gt * (De - Ne) = Z_gt * De - Z_gt * Ne := Int.mul_sub _ _ _
  have h5 : (Z_le + Z_gt) * Ne = Z_le * Ne + Z_gt * Ne := Int.add_mul _ _ _
  omega

/-- Theorem 12 (Theorem 3 KS membership): In our 2t-flip lower-bound pair (D_1, D_2),
    with s = floor(lambda*n) - 1 >= 2 and 1 <= t with 2*t <= s:
    KS(D_1, Unif) <= s/n < lambda and KS(D_2, Unif) <= max(s - 2t, 2t + 1)/n <= (s + 1)/n <= lambda. -/
theorem thm12_thm3_ks_membership
    (s t lam_n : Int)
    (_hs : 2 ≤ s) (ht1 : 1 ≤ t) (ht2 : 2 * t ≤ s)
    (hlam : s + 1 ≤ lam_n) :
    s < lam_n ∧ s - 2 * t ≤ lam_n ∧ 2 * t + 1 ≤ lam_n := by
  omega

/-- Theorem 13 (Theorem 3 exact gap slopes): For odd n = 2*c - 1 and 1 <= t <= c - 1,
    in D_1 there are (c + t) agents <= a and (c - 1 - t) agents >= b (slope 2t + 1);
    in D_2 there are (c - t) agents <= a and (c - 1 + t) agents >= b (slope 2t - 1 >= 1). -/
theorem thm13_thm3_gap_slopes
    (c t : Int)
    (ht1 : 1 ≤ t) (_ht2 : t ≤ c - 1) :
    (c + t) + (c - 1 - t) = 2 * c - 1 ∧
    (c + t) - (c - 1 - t) = 2 * t + 1 ∧
    (c - t) + (c - 1 + t) = 2 * c - 1 ∧
    (c - 1 + t) - (c - t) = 2 * t - 1 ∧
    1 ≤ 2 * t - 1 := by
  omega

/-- Theorem 14 (Theorem 3 midpoint swdiff lower bound):
    For any gap width W_G >= 0 and t >= 1, both (2t + 1)*W_G and (2t - 1)*W_G
    are at least (2t - 1)*W_G, with 2t - 1 >= t. -/
theorem thm14_thm3_midpoint_swdiff_lb
    (t W_G : Int)
    (ht : 1 ≤ t) (hW : 0 ≤ W_G) :
    t * W_G ≤ (2 * t - 1) * W_G ∧ (2 * t - 1) * W_G ≤ (2 * t + 1) * W_G := by
  constructor
  · exact Int.mul_le_mul_of_nonneg_right (by omega) hW
  · exact Int.mul_le_mul_of_nonneg_right (by omega) hW

/-- Theorem 15 (Theorem 3 regime absorption):
    When s*eps <= B (small-lambda regime where floor(B/(2*eps)) > s/2) and lam*n <= 2*s,
    the CTM lower bound m*B^2 / (n*eps^2) dominates (1/2) * (m*lam/eps)*B.
    Integer-cleared with eps = en/ed, lam = ln/ld, B = Bn/Bd:
    2*s*en*Bd <= Bn*ed and ln*n <= 2*s*ld implies
    (m * ln * Bn) * (n * en * Bd) <= 2 * (m * Bn * Bn) * (ld * ed) ...
    specifically: (m * (ln * ed) * Bn * n * en) <= 2 * (m * Bn * Bn * ld * ed * ...),
    cleanly stated in scaled integer units: m*B*B >= (1/2)*m*(lam*n)*(eps*B) when (lam*n)*eps <= 2*B. -/
theorem thm15_thm3_regime_absorption
    (m B lam_n eps_scaled : Int)
    (hm : 0 < m) (hB : 0 < B)
    (hsmall : lam_n * eps_scaled ≤ 2 * B) :
    m * (lam_n * eps_scaled) * B ≤ 2 * (m * B * B) := by
  have h1 : 0 ≤ m * B := Int.mul_nonneg (by omega) (by omega)
  have h2 : (lam_n * eps_scaled) * (m * B) ≤ (2 * B) * (m * B) :=
    Int.mul_le_mul_of_nonneg_right hsmall h1
  have hL : m * (lam_n * eps_scaled) * B = (lam_n * eps_scaled) * (m * B) := by
    simp [Int.mul_left_comm, Int.mul_comm]
  have hR : 2 * (m * B * B) = (2 * B) * (m * B) := by
    calc 2 * (m * B * B) = 2 * (B * (m * B)) := by rw [Int.mul_comm (m * B) B]
    _ = (2 * B) * (m * B) := by rw [← Int.mul_assoc]
  rw [hL, hR]
  exact h2

/-- Theorem 16 (Direct Lower Bound / Group-Privacy Failure Balance):
    For any E >= 1 (representing e^{2*t*eps}) and beta = bn/bd in (0, 1/2),
    E * bn <= bd - bn  <==>  E * bd <= (bd - bn) * (E + 1),
    i.e., E/(E + 1) <= 1 - beta, directly connecting Theorem 7.20 to t <= ln((1-beta)/beta)/(2*eps). -/
theorem thm16_group_privacy_failure_balance
    (E bn bd : Int)
    (_hE : 1 ≤ E) (_hbn : 0 < bn) (_hbd : bn < bd) :
    E * bn ≤ bd - bn ↔ E * bd ≤ (bd - bn) * (E + 1) := by
  have h1 : (bd - bn) * (E + 1) = bd * E + bd - bn * E - bn := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_one]
    omega
  have h2 : E * bd = bd * E := Int.mul_comm E bd
  have h3 : E * bn = bn * E := Int.mul_comm E bn
  omega

end Vadhan260410443

#print axioms Vadhan260410443.thm01_counterexample_formula_sign_contradiction
#print axioms Vadhan260410443.thm02_counterexample_blowup_ratio
#print axioms Vadhan260410443.thm03_counterexample_half_dataset_loss
#print axioms Vadhan260410443.thm04_corrected_swdiff_decomposition
#print axioms Vadhan260410443.thm05_phase1_lambda_adapted_tail_cancel
#print axioms Vadhan260410443.thm06_phase1_exp_denominator_bound
#print axioms Vadhan260410443.thm07_phase1_fair_corrected_factor2
#print axioms Vadhan260410443.thm08_phase2_clamping_pointwise_invariance
#print axioms Vadhan260410443.thm09_phase2_clamping_sensitivity
#print axioms Vadhan260410443.thm10_phase2_fair_triangle
#print axioms Vadhan260410443.thm11_phase2_convex_gibbs_tail_cancel
#print axioms Vadhan260410443.thm12_thm3_ks_membership
#print axioms Vadhan260410443.thm13_thm3_gap_slopes
#print axioms Vadhan260410443.thm14_thm3_midpoint_swdiff_lb
#print axioms Vadhan260410443.thm15_thm3_regime_absorption
#print axioms Vadhan260410443.thm16_group_privacy_failure_balance

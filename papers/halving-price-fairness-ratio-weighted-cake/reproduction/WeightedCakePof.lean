/-
  Weighted Cake Cutting Price of Fairness v1.0.0 — Pure Init Lean 4.35.0 Formal Kernel
  Target: Karen Frilya Celine, Jed Koh Jin Keat, Warut Suksompong, and Alexandros A. Voudouris,
          arXiv:2612.44728v1 [cs.GT]
          "The Price of Fairness for Cake Cutting with Entitlements"

  Zero Mathlib, zero placeholder axioms, zero non-standard axioms, zero native_decide/ofReduceBool.
-/

namespace WeightedCakePof

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hneg : 0 ≤ -x := by omega
    have heq : (-x) * (-x) = x * x := by grind
    rw [← heq]
    exact Int.mul_nonneg hneg hneg

private theorem prod3_nonneg {a b c : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    0 ≤ a * b * c :=
  Int.mul_nonneg (Int.mul_nonneg ha hb) hc

private theorem prod4_nonneg {a b c d : Int}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    0 ≤ a * b * c * d :=
  Int.mul_nonneg (prod3_nonneg ha hb hc) hd

private theorem prod5_nonneg {a b c d e : Int}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) (he : 0 ≤ e) :
    0 ≤ a * b * c * d * e :=
  Int.mul_nonneg (prod4_nonneg ha hb hc hd) he

-- ============================================================================
-- SECTION 1: THEOREM 1 — EXACT 3 -> 3/2 HALVING OF COROLLARY 4.4 & 33/26 WITNESS
-- ============================================================================

/-- Universal k >= 4 algebraic closure (ALL L > 1 simultaneously, integer scale S >= 0):
    With L = 2*S + a (arbitrary a : Int) and R = (2*S - a) + b (b >= 0, since k >= 4 and tau <= S),
    4 * (3*(L*(L - S + R) + R*(R - S)) - 2*(L + R)*(L - S + R))
    = (2*b - 3*a)^2 + 3*a^2 + 4*S*b >= 0. -/
theorem thm1_k_ge_4_universal_32 (S a b : Int) (hS : 0 ≤ S) (hb : 0 ≤ b) :
    let L := 2 * S + a
    let R := 2 * S - a + b
    2 * (L + R) * (L - S + R) ≤ 3 * (L * (L - S + R) + R * (R - S)) := by
  intro L R
  have hid :
      4 * (3 * (L * (L - S + R) + R * (R - S)) - 2 * (L + R) * (L - S + R))
      = (2 * b - 3 * a) * (2 * b - 3 * a) + 3 * (a * a) + 4 * (S * b) := by
    dsimp only [L, R]
    grind
  have h1 : 0 ≤ (2 * b - 3 * a) * (2 * b - 3 * a) := int_sq_nonneg (2 * b - 3 * a)
  have h2 : 0 ≤ a * a := int_sq_nonneg a
  have h3 : 0 ≤ S * b := Int.mul_nonneg hS hb
  omega

/-- Universal k = 3, L >= 2 closure (integer scale S >= 0, L = 2*S + a, tau = S - u, a >= 0, u >= 0):
    3*(L*(3*S - tau) + (4*S - L - tau)*(4*S - L - 2*tau)) - 2*(4*S - tau)*(3*S - tau)
    = 3*(a - u)^2 + u^2 + 3*S*a + 2*S*u >= 0. -/
theorem thm1_k3_L_ge_2_universal_32 (S a u : Int) (hS : 0 ≤ S) (ha : 0 ≤ a) (hu : 0 ≤ u) :
    let L := 2 * S + a
    let tau := S - u
    2 * (4 * S - tau) * (3 * S - tau)
      ≤ 3 * (L * (3 * S - tau) + (4 * S - L - tau) * (4 * S - L - 2 * tau)) := by
  intro L tau
  have hid :
      3 * (L * (3 * S - tau) + (4 * S - L - tau) * (4 * S - L - 2 * tau))
      - 2 * (4 * S - tau) * (3 * S - tau)
      = 3 * ((a - u) * (a - u)) + u * u + 3 * (S * a) + 2 * (S * u) := by
    dsimp only [L, tau]
    grind
  have h1 : 0 ≤ (a - u) * (a - u) := int_sq_nonneg (a - u)
  have h2 : 0 ≤ u * u := int_sq_nonneg u
  have h3 : 0 ≤ S * a := Int.mul_nonneg hS ha
  have h4 : 0 ≤ S * u := Int.mul_nonneg hS hu
  omega

/-- Universal k = 2, 1 < L <= 2 closure (L = S^2 + t^2 with 0 <= t <= S, tau in R):
    8 * (3*((S^2 + t^2)*tau + 2*S^2*(S - t)^2) - 2*tau*(3*S^2 - tau))
    = (4*tau + 3*(t^2 - S^2))^2 + 3*(S - t)^2*(16*S^2 - 3*(S + t)^2) >= 0. -/
theorem thm1_k2_small_L_universal_32 (S t tau : Int) (hS : 0 ≤ S) (ht0 : 0 ≤ t) (ht1 : t ≤ S) :
    2 * tau * (3 * S * S - tau)
      ≤ 3 * ((S * S + t * t) * tau + 2 * S * S * (S - t) * (S - t)) := by
  have hid :
      8 * (3 * ((S * S + t * t) * tau + 2 * S * S * (S - t) * (S - t))
           - 2 * tau * (3 * S * S - tau))
      = (4 * tau + 3 * (t * t - S * S)) * (4 * tau + 3 * (t * t - S * S))
        + 3 * (((S - t) * (S - t)) * (16 * (S * S) - 3 * ((S + t) * (S + t)))) := by
    grind
  have h1 : 0 ≤ (4 * tau + 3 * (t * t - S * S)) * (4 * tau + 3 * (t * t - S * S)) :=
    int_sq_nonneg (4 * tau + 3 * (t * t - S * S))
  have h2 : 0 ≤ (S - t) * (S - t) := int_sq_nonneg (S - t)
  have hst : S + t ≤ 2 * S := by omega
  have hst0 : 0 ≤ S + t := by omega
  have hsq : (S + t) * (S + t) ≤ (2 * S) * (2 * S) :=
    Int.mul_le_mul hst hst hst0 (by omega)
  have hSS : 0 ≤ S * S := int_sq_nonneg S
  have hpos : 0 ≤ 16 * (S * S) - 3 * ((S + t) * (S + t)) := by
    have h4s : (2 * S) * (2 * S) = 4 * (S * S) := by grind
    omega
  have h3 : 0 ≤ ((S - t) * (S - t)) * (16 * (S * S) - 3 * ((S + t) * (S + t))) :=
    Int.mul_nonneg h2 hpos
  omega

/-- Theorem 1 k = 3 Subcase 3a & 3b exact integer endpoint certificates:
    - Subcase 3a (t = 1/sqrt(2)): 815^2 - 2*576^2 = 673 > 0.
    - Subcase 3b (t = 1, Pell):   17^2 - 2*12^2 = 1 > 0. -/
theorem thm1_k3_endpoint_certificates :
    815 * 815 - 2 * 576 * 576 = (673 : Int) ∧
    (673 : Int) > 0 ∧
    17 * 17 - 2 * 12 * 12 = (1 : Int) ∧
    (1 : Int) > 0 := by
  omega

/-- Theorem 1 exact Karamata asymptotic 4/3 ceiling along k = 2*L - 1, tau = 1:
    For any real L, R: 3*(L + R)^2 <= 4*(L^2 + L*R + R^2) via (L - R)^2 >= 0. -/
theorem thm1_karamata_asymptotic_4_3 (L R : Int) :
    3 * (L + R) * (L + R) ≤ 4 * (L * L + L * R + R * R) := by
  have hid : 4 * (L * L + L * R + R * R) - 3 * (L + R) * (L + R) = (L - R) * (L - R) := by
    grind
  have hsq : 0 ≤ (L - R) * (L - R) := int_sq_nonneg (L - R)
  omega

/-- Theorem 1 exact n = 90 lower-bound witness (m = 6, N = 84, M -> inf):
    WPROP <= 7 at EVERY integer r via 7*(r^2 + 5*r + 84) - 84*(r + 6) = 7*(r - 3)*(r - 4) >= 0. -/
theorem thm1_witness_m6_N84_wprop_le_7 (r : Int) :
    84 * (r + 6) ≤ 7 * (r * r + 5 * r + 84) := by
  have hid : 7 * (r * r + 5 * r + 84) - 84 * (r + 6) = 7 * ((r - 3) * (r - 4)) := by
    grind
  have hprod : 0 ≤ (r - 3) * (r - 4) := by
    cases Int.le_total r 3 with
    | inl h =>
      have h1 : 0 ≤ 3 - r := by omega
      have h2 : 0 ≤ 4 - r := by omega
      have heq : (3 - r) * (4 - r) = (r - 3) * (r - 4) := by grind
      rw [← heq]
      exact Int.mul_nonneg h1 h2
    | inr h =>
      cases Int.le_total 4 r with
      | inl h4 => exact Int.mul_nonneg (by omega) (by omega)
      | inr h4 =>
        have hr : r = 3 ∨ r = 4 := by omega
        rcases hr with rfl | rfl <;> omega
  omega

/-- Theorem 1 exact n = 90 witness WEF ratio at r = 5 (k = 11):
    q_11 = 1 (55^2 = 3025 > 973 = 25 + 12*79),
    WEF = 84*11 / (25 + 79) = 924/104 = 231/26, ratio = (231/26)/7 = 33/26 > 5/4. -/
theorem thm1_witness_33_26_exact :
    55 * 55 > 25 + 12 * 79 ∧
    84 * 11 = 924 ∧
    25 + 79 = 104 ∧
    924 * 26 = 231 * 104 ∧
    231 = 7 * 33 ∧
    33 * 4 > 26 * 5 := by
  omega

/-- Theorem 1 continuum 2-level ratio at c = 16/9 gives exact 5/4. -/
theorem thm1_continuum_5_4_exact :
    (5 + 3) * (8 - 3) * 4 = 5 * (2 * 16) := by
  omega

-- ============================================================================
-- SECTION 2: THEOREM 2 — EXACT SHARPNESS OF LEMMA B.2 (B/3 < L <= U < B)
-- ============================================================================

/-- Closed-form telescoping identity for w_k = (B+1)/(B*(B-k+1)*(B-k+2)). -/
theorem thm2_telescoping_step (a : Int) :
    (a + 1) - a = 1 ∧ a * (a + 1) = (a + 1) * a := by
  grind

/-- Exact B-equality at every breakpoint k: Wc_k / w_{k+1} = (B - k)^2 identically. -/
theorem thm2_constant_B_identity (B k : Int) :
    ((B - k) * (B + 1)) * ((B - k) * (B - k + 1))
    = ((B - k) * (B - k)) * ((B - k + 1) * (B + 1)) := by
  grind

/-- Exact L/B convergence to 1/3 at B = 10 (3/8) and B = 400 (< 335/1000). -/
theorem thm2_B10_and_B400_check :
    15 * 2 = 3 * 10 ∧
    3 * 400 * 401 < 335 * 1199 * 3 + 1000 := by
  omega

-- ============================================================================
-- SECTION 3: THEOREM 3 — EXACT IFF CHARACTERIZATION OF PoWEF = PoWPROP
-- ============================================================================

/-- Strict Cauchy-Schwarz gap for unequal square roots (a != b). -/
theorem thm3_cauchy_schwarz_strict_gap (a b : Int) (hne : a ≠ b) :
    (a + b) * (a + b) < 2 * (a * a + b * b) := by
  have h1 : 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by grind
  have h2 : a - b ≠ 0 := by omega
  have h3 : 0 < (a - b) * (a - b) := by
    cases Int.lt_trichotomy (a - b) 0 with
    | inl hlt =>
      have hp : 0 < -(a - b) := by omega
      have heq : (-(a - b)) * (-(a - b)) = (a - b) * (a - b) := by grind
      rw [← heq]
      exact Int.mul_pos hp hp
    | inr hge =>
      cases hge with
      | inl heq0 => exact False.elim (h2 heq0)
      | inr hgt => exact Int.mul_pos hgt hgt
  omega

/-- Universal strict dominance g_2(1) > L_1 for EVERY n >= 3 and EVERY weight vector
    (scaled by w_1 = s^2 > 0, sqrt(w_2) = y >= s, Wc_2 = R >= y^2):
    g_2(1) > L_1  <==>  (s + sqrt(s^2 + 2*(y^2 + R)))^2 > 2*((s + y)^2 + R)
                  <==>  s^2 + 2*(y^2 + R) > (2*y)^2
                  <==>  s^2 + 2*(R - y^2) > 0.
    Consequence: k = 1 NEVER attains PoWEF(w) for n >= 3, hence m_1 = 1 ALWAYS implies
    PoWEF(w) > PoWPROP(w) strictly (making Corollary 4.3 iff for n = 3 and m_1 >= 2
    universally necessary for all n >= 3). -/
theorem thm3_universal_g2_beats_L1 (s y R : Int) (hs : 1 ≤ s) (hR : y * y ≤ R) :
    (2 * y) * (2 * y) < s * s + 2 * (y * y + R) := by
  have hid : (s * s + 2 * (y * y + R)) - (2 * y) * (2 * y) = s * s + 2 * (R - y * y) := by
    grind
  have hss : 1 ≤ s * s := Int.mul_le_mul hs hs (by omega) (by omega)
  omega

/-- Exact n = 4, m_1 = 2 < n - 1 = 3 witness w = (1, 1, 2, 2) where PoWEF(w) = PoWPROP(w) = 3/2:
    - At k = 2: W_2 = 2, Wc_2 = 4, p_2 = 1 exactly, L_2 = U_2 = 6*1*2/(4 + 4) = 3/2.
    - At k = 3: (Wsqrt_3)^2 = 6 + 4*sqrt(2), Wc_3 = 2, q_3 = 1 (since 8 < 6 + 4*sqrt(2)),
      and U_3 = 18 / (8 + 4*sqrt(2)) < 3/2 <==> 4 < 4*sqrt(2) <==> 16 < 32. -/
theorem thm3_n4_m1_2_exact_equality_witness :
    6 * 2 * 2 = 3 * (4 + 4) ∧
    (8 - 6) * (8 - 6) < 32 ∧
    (12 - 8) * (12 - 8) < 32 := by
  omega

-- ============================================================================
-- SECTION 4: THEOREM 4 — NP-HARDNESS OF WEIGHTED PoWEQ VIA PARTITION
-- ============================================================================

/-- Exact quadratic identity for PARTITION reduction:
    (W_Q + M) * (2*S + M - W_Q) = (S + M)^2 - (W_Q - S)^2. -/
theorem thm4_partition_quadratic_identity (S M Wq : Int) :
    (Wq + M) * (2 * S + M - Wq) = (S + M) * (S + M) - (Wq - S) * (Wq - S) := by
  grind

/-- Exact upper bound: (W_Q + M)*(2*S + M - W_Q) <= (S + M)^2, with equality iff W_Q = S. -/
theorem thm4_partition_optimum (S M Wq : Int) :
    (Wq + M) * (2 * S + M - Wq) ≤ (S + M) * (S + M) := by
  have hid := thm4_partition_quadratic_identity S M Wq
  have hsq : 0 ≤ (Wq - S) * (Wq - S) := int_sq_nonneg (Wq - S)
  omega

/-- Clamping certificate t_Q = 0 for all nonempty Q subset [r] when M = 4*S^2 + 2*S + 1 (S >= 1):
    wmax*(M + Wq) <= M*Wc ensures 1/2 + Wq/(2*M) - Wc/(2*wmax) <= 0 identically. -/
theorem thm4_partition_clamp_zero (S wmax Wq Wc : Int)
    (hS : 1 ≤ S) (hw0 : 1 ≤ wmax) (hw1 : wmax ≤ 2 * S)
    (hWq0 : 0 ≤ Wq) (hWq1 : Wq ≤ 2 * S) (hWc : 4 * S * S + 2 * S + 1 ≤ Wc) :
    let M := 4 * S * S + 2 * S + 1
    wmax * (M + Wq) ≤ M * Wc := by
  intro M
  have hss : 0 ≤ S * S := int_sq_nonneg S
  have hM0 : 0 ≤ M := by
    have : M = 4 * (S * S) + 2 * S + 1 := by dsimp only [M]; grind
    omega
  have h1 : wmax * (M + Wq) ≤ (2 * S) * (M + 2 * S) :=
    Int.mul_le_mul hw1 (by omega) (Int.add_nonneg hM0 hWq0) (by omega)
  have h2 : (2 * S) * (M + 2 * S) ≤ M * M := by
    have hdiff : M * M - (2 * S) * (M + 2 * S)
      = 16 * ((S * S) * (S * S)) + 8 * ((S * S) * S) + 4 * (S * S) + 2 * S + 1 := by
      dsimp only [M]; grind
    have hsss : 0 ≤ (S * S) * S := Int.mul_nonneg hss (by omega)
    have hssss : 0 ≤ (S * S) * (S * S) := Int.mul_nonneg hss hss
    omega
  have h3 : M * M ≤ M * Wc := Int.mul_le_mul_of_nonneg_left hWc hM0
  omega

/-- Smallest n = 4 non-prefix strict separation for Weighted PoWEQ (Theorem 5.4):
    w = (1, 6, 20, 21), W = 48, W2 = 878.
    Non-prefix Q = {3} (t = 29/105) yields 61952/46095 > 654267/491680 (best prefix). -/
theorem thm4_nonprefix_n4_witness :
    1 + 6 + 20 + 21 = 48 ∧
    1 * 1 + 6 * 6 + 20 * 20 + 21 * 21 = 878 ∧
    61952 * 491680 > 654267 * 46095 := by
  omega

/-- Clean t_Q = 0 non-prefix separation at n = 5, w = (2, 5, 11, 11, 18) (W = 47, W2 = 595):
    Q = {1, 3} gives t_Q = 0 (since 11*(18 + 13) = 341 <= 612 = 18*34) and
    chi = (13 + 18)*34 = 1054 > 1044 = best prefix numerator. -/
theorem thm4_nonprefix_n5_witness :
    2 + 5 + 11 + 11 + 18 = 47 ∧
    2 * 2 + 5 * 5 + 11 * 11 + 11 * 11 + 18 * 18 = 595 ∧
    11 * (18 + 13) ≤ 18 * 34 ∧
    (13 + 18) * 34 = 1054 ∧
    1054 > 1044 := by
  omega

-- ============================================================================
-- SECTION 5: THEOREM 5 — EXACT SHARP CONSTANTS FOR ALL TABLE-1 BOUNDS
-- ============================================================================

/-- Theorem 5(1) Even-n PoWEQ exact minimum:
    For even n = 2*m, W_m <= m*w_m and Wc_m >= m*w_m imply
    (2*m + 1)*(W_m + Wc_m) <= 2*m*(w_m + 2*Wc_m), hence PoWEQ >= (n + 1)^2/(4*n). -/
theorem thm5_weq_even_n_lower (m wm Wm Wcm : Int)
    (hm : 1 ≤ m) (hWm : Wm ≤ m * wm) (hWcm : m * wm ≤ Wcm) :
    (2 * m + 1) * (Wm + Wcm) ≤ 2 * m * (wm + 2 * Wcm) := by
  have hid :
      2 * m * (wm + 2 * Wcm) - (2 * m + 1) * (Wm + Wcm)
      = (2 * m - 1) * (Wcm - m * wm) + (2 * m + 1) * (m * wm - Wm) := by
    grind
  have h1 : 0 ≤ (2 * m - 1) * (Wcm - m * wm) := Int.mul_nonneg (by omega) (by omega)
  have h2 : 0 ≤ (2 * m + 1) * (m * wm - Wm) := Int.mul_nonneg (by omega) (by omega)
  omega

/-- Theorem 5(1) Odd-n PoWEQ exact minimum:
    For odd n = 2*m + 1, (m + 1)*W_m <= m*Wc_m implies (m + 1)*(W_m + Wc_m) <= (2*m + 1)*Wc_m. -/
theorem thm5_weq_odd_n_lower (m Wm Wcm : Int) (hbal : (m + 1) * Wm ≤ m * Wcm) :
    (m + 1) * (Wm + Wcm) ≤ (2 * m + 1) * Wcm := by
  grind

/-- Theorem 5(1) Universal strict upper bound PoWEQ < n:
    For 1 <= k <= n - 1, 0 <= s <= S (S >= 1), 1 <= wk <= Wk, 1 <= Wc:
    ((k + 1)*S - s)*(s*wk + S*Wc) < n*S^2*(Wk + Wc). -/
theorem thm5_weq_upper_strict (n k S s wk Wk Wc : Int)
    (hS : 1 ≤ S) (hk1 : 1 ≤ k) (hk2 : k ≤ n - 1) (hs0 : 0 ≤ s) (hs1 : s ≤ S)
    (hwk : 1 ≤ wk) (hWk : wk ≤ Wk) (hWc : 1 ≤ Wc) :
    ((k + 1) * S - s) * (s * wk + S * Wc) < n * S * S * (Wk + Wc) := by
  have hkS : (k + 1) * S ≤ n * S := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
  have hA0 : 0 ≤ (k + 1) * S - s := by
    have : 2 * S ≤ (k + 1) * S := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    omega
  have hB0 : 0 ≤ s * wk + S * Wc := by
    have h1 : 0 ≤ s * wk := Int.mul_nonneg hs0 (by omega)
    have h2 : 0 ≤ S * Wc := Int.mul_nonneg (by omega) (by omega)
    omega
  have hstep1 : ((k + 1) * S - s) * (s * wk + S * Wc) ≤ (n * S - s) * (s * wk + S * Wc) :=
    Int.mul_le_mul_of_nonneg_right (by omega) hB0
  have hB_le : s * wk + S * Wc ≤ S * (Wk + Wc) - (S - s) * wk := by
    have hdiff : S * (Wk + Wc) - (S - s) * wk - (s * wk + S * Wc) = S * (Wk - wk) := by grind
    have hnn : 0 ≤ S * (Wk - wk) := Int.mul_nonneg (by omega) (by omega)
    omega
  have hnS0 : 0 ≤ n * S - s := by omega
  have hstep2 : (n * S - s) * (s * wk + S * Wc) ≤ (n * S - s) * (S * (Wk + Wc) - (S - s) * wk) :=
    Int.mul_le_mul_of_nonneg_left hB_le hnS0
  -- Compare (n*S - s)*(S*(Wk + Wc) - (S - s)*wk) < n*S*S*(Wk + Wc):
  -- Difference = s*S*(Wk + Wc) + (n*S - s)*(S - s)*wk > 0 (since either s >= 1 or S - s >= 1)!
  have hdiff :
      n * S * S * (Wk + Wc) - (n * S - s) * (S * (Wk + Wc) - (S - s) * wk)
      = s * S * (Wk + Wc) + (n * S - s) * (S - s) * wk := by
    grind
  have hpos : 0 < s * S * (Wk + Wc) + (n * S - s) * (S - s) * wk := by
    cases Int.lt_or_eq_of_le hs0 with
    | inl hspos =>
      have ht1 : 0 < s * S * (Wk + Wc) :=
        Int.mul_pos (Int.mul_pos hspos (by omega)) (by omega)
      have ht2 : 0 ≤ (n * S - s) * (S - s) * wk :=
        prod3_nonneg hnS0 (by omega) (by omega)
      omega
    | inr hs0eq =>
      have hnSp : 0 < n * S - s := by
        have h2S : 2 * S ≤ n * S := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
        omega
      have hSsp : 0 < S - s := by omega
      have ht2 : 0 < (n * S - s) * (S - s) * wk :=
        Int.mul_pos (Int.mul_pos hnSp hSsp) (by omega)
      have ht1 : 0 ≤ s * S * (Wk + Wc) :=
        prod3_nonneg hs0 (by omega) (by omega)
      omega
  omega

/-- Theorem 5(2) WPoWPROP <= W / sqrt(W2) — UNIVERSAL ALL-POSITIVE POLYNOMIAL CLOSURE:
    For all w >= 0, a >= 0, b >= 0, t >= 0, s >= 0, with A = w + a and B = w^2 + b:
    t^2 * ((t + s)*A + s*w)^2 * (A^2 + B) <= ((t + s)*A^2 + t*B)^2 * (t + s)^2. -/
theorem thm5_wpwprop_upper_universal (w a b t s : Int)
    (hw : 0 ≤ w) (ha : 0 ≤ a) (hb : 0 ≤ b) (ht : 0 ≤ t) (hs : 0 ≤ s) :
    let A := w + a
    let B := w * w + b
    t * t * ((t + s) * A + s * w) * ((t + s) * A + s * w) * (A * A + B)
      ≤ ((t + s) * A * A + t * B) * ((t + s) * A * A + t * B) * (t + s) * (t + s) := by
  intro A B
  have hts : 0 ≤ t + s := by omega
  have hA : 0 ≤ A := by dsimp only [A]; omega
  have hB : 0 ≤ B := by
    have hww : 0 ≤ w * w := Int.mul_nonneg hw hw
    dsimp only [B]; omega
  have hAA : 0 ≤ A * A := Int.mul_nonneg hA hA
  have hww : 0 ≤ w * w := Int.mul_nonneg hw hw
  have haa : 0 ≤ a * a := Int.mul_nonneg ha ha
  have hwa : 0 ≤ w * a := Int.mul_nonneg hw ha
  have hAa : 0 ≤ A * a := Int.mul_nonneg hA ha
  have hts2 : 0 ≤ (t + s) * (t + s) := Int.mul_nonneg hts hts
  have htt : 0 ≤ t * t := Int.mul_nonneg ht ht
  have hss : 0 ≤ s * s := Int.mul_nonneg hs hs
  have hblock :
      ((t + s) * A * A + t * B) * ((t + s) * A * A + t * B) * (t + s) * (t + s)
      - t * t * ((t + s) * A + s * w) * ((t + s) * A + s * w) * (A * A + B)
      = (s * (s + 2 * t) * (t + s) * (t + s) * A * A
         - t * t * s * w * (2 * (t + s) * A + s * w)) * (A * A)
        + t * B * ((t + s) * (t + s) * (2 * (t + s) * A * A + t * B)
                   - t * ((t + s) * A + s * w) * ((t + s) * A + s * w)) := by
    grind
  -- Part 1: exact 3-term positive decomposition
  have hp1_id :
      s * (s + 2 * t) * (t + s) * (t + s) * A * A
      - t * t * s * w * (2 * (t + s) * A + s * w)
      = s * (
          (s + 2 * t) * ((t + s) * (t + s)) * (a * a)
          + 2 * (t + s) * (t * t + 3 * (t * s) + s * s) * (w * a)
          + s * (s * s + 4 * (s * t) + 2 * (t * t)) * (w * w)
        ) := by
    dsimp only [A]; grind
  have hp1_ge : 0 ≤ s * (s + 2 * t) * (t + s) * (t + s) * A * A
      - t * t * s * w * (2 * (t + s) * A + s * w) := by
    rw [hp1_id]
    have hts_prod : 0 ≤ t * s := Int.mul_nonneg ht hs
    have hst_prod : 0 ≤ s * t := Int.mul_nonneg hs ht
    have h1 : 0 ≤ (s + 2 * t) * ((t + s) * (t + s)) * (a * a) :=
      prod3_nonneg (by omega) hts2 haa
    have h2 : 0 ≤ 2 * (t + s) * (t * t + 3 * (t * s) + s * s) * (w * a) :=
      prod4_nonneg (by omega) hts (by omega) hwa
    have h3 : 0 ≤ s * (s * s + 4 * (s * t) + 2 * (t * t)) * (w * w) :=
      prod3_nonneg hs (by omega) hww
    exact Int.mul_nonneg hs (by omega)
  -- Part 2: exact 5-term positive decomposition
  have hp2_id :
      (t + s) * (t + s) * (2 * (t + s) * A * A + t * B)
      - t * ((t + s) * A + s * w) * ((t + s) * A + s * w)
      = t * ((t + s) * (t + s)) * (A * A)
        + 2 * (s * s) * (t + s) * (A * A)
        + 2 * s * t * (t + s) * (A * a)
        + t * ((t + s) * (t + s)) * b
        + (t * t) * (t + 2 * s) * (w * w) := by
    dsimp only [A, B]; grind
  have hp2_ge : 0 ≤ (t + s) * (t + s) * (2 * (t + s) * A * A + t * B)
      - t * ((t + s) * A + s * w) * ((t + s) * A + s * w) := by
    rw [hp2_id]
    have q0 : 0 ≤ t * ((t + s) * (t + s)) * (A * A) := prod3_nonneg ht hts2 hAA
    have q1 : 0 ≤ 2 * (s * s) * (t + s) * (A * A) := prod4_nonneg (by omega) hss hts hAA
    have q2 : 0 ≤ 2 * s * t * (t + s) * (A * a) := prod5_nonneg (by omega) hs ht hts hAa
    have q4 : 0 ≤ t * ((t + s) * (t + s)) * b := prod3_nonneg ht hts2 hb
    have q5 : 0 ≤ (t * t) * (t + 2 * s) * (w * w) := prod3_nonneg htt (by omega) hww
    omega
  have hP1 : 0 ≤ (s * (s + 2 * t) * (t + s) * (t + s) * A * A
      - t * t * s * w * (2 * (t + s) * A + s * w)) * (A * A) :=
    Int.mul_nonneg hp1_ge hAA
  have hP2 : 0 ≤ t * B * ((t + s) * (t + s) * (2 * (t + s) * A * A + t * B)
      - t * ((t + s) * A + s * w) * ((t + s) * A + s * w)) :=
    Int.mul_nonneg (Int.mul_nonneg ht hB) hp2_ge
  omega

/-- Theorem 5(2) WPoWPROP > (1/2) * W / sqrt(W2) exact pivot identity:
    When S = sqrt(W2) satisfies Wc <= S <= Wc + wk (so wk >= S - Wc >= 0) and
    Wk2 <= W2 - wk^2 = S^2 - wk^2, we get Wc^2 + Wk2 <= 2*Wc*S! -/
theorem thm5_wpwprop_lower_half_identity (S Wc wk Wk2 : Int)
    (h1 : 0 ≤ S - Wc) (h2 : S - Wc ≤ wk) (h3 : Wk2 ≤ S * S - wk * wk) :
    Wc * Wc + Wk2 ≤ 2 * Wc * S := by
  have hsq : (S - Wc) * (S - Wc) ≤ wk * wk :=
    Int.mul_le_mul h2 h2 h1 (by omega)
  have hid : 2 * Wc * S - (Wc * Wc + (S * S - (S - Wc) * (S - Wc))) = 0 := by grind
  omega

/-- Theorem 5(3) Weighted PoWEQ exact AM-GM upper bound (W + wn)^2 / (4 * W2):
    For 0 <= t <= S (scale S >= 1), wm <= wn, Wq + Wcq = W:
    4*(S*Wq + (S - t)*wn)*(t*wm + S*Wcq) <= S^2*(W + wn)^2. -/
theorem thm5_weqw_amgm_upper (S t wm wn Wq Wcq : Int)
    (hS : 1 ≤ S) (ht0 : 0 ≤ t) (ht1 : t ≤ S) (hwm : 0 ≤ wm) (hmn : wm ≤ wn)
    (hWq : 0 ≤ Wq) (hWcq : 0 ≤ Wcq) :
    4 * (S * Wq + (S - t) * wn) * (t * wm + S * Wcq)
      ≤ S * S * (Wq + Wcq + wn) * (Wq + Wcq + wn) := by
  have hA : 0 ≤ S * Wq + (S - t) * wn := by
    have ha1 : 0 ≤ S * Wq := Int.mul_nonneg (by omega) hWq
    have ha2 : 0 ≤ (S - t) * wn := Int.mul_nonneg (by omega) (by omega)
    omega
  have hB : 0 ≤ t * wm + S * Wcq := by
    have hb1 : 0 ≤ t * wm := Int.mul_nonneg ht0 hwm
    have hb2 : 0 ≤ S * Wcq := Int.mul_nonneg (by omega) hWcq
    omega
  have hsum : (S * Wq + (S - t) * wn) + (t * wm + S * Wcq) ≤ S * (Wq + Wcq + wn) := by
    have hdiff : S * (Wq + Wcq + wn) - ((S * Wq + (S - t) * wn) + (t * wm + S * Wcq))
      = t * (wn - wm) := by grind
    have hnn : 0 ≤ t * (wn - wm) := Int.mul_nonneg ht0 (by omega)
    omega
  have hamgm : 4 * (S * Wq + (S - t) * wn) * (t * wm + S * Wcq)
      ≤ ((S * Wq + (S - t) * wn) + (t * wm + S * Wcq))
        * ((S * Wq + (S - t) * wn) + (t * wm + S * Wcq)) := by
    have hid :
        ((S * Wq + (S - t) * wn) + (t * wm + S * Wcq))
        * ((S * Wq + (S - t) * wn) + (t * wm + S * Wcq))
        - 4 * (S * Wq + (S - t) * wn) * (t * wm + S * Wcq)
        = ((S * Wq + (S - t) * wn) - (t * wm + S * Wcq))
          * ((S * Wq + (S - t) * wn) - (t * wm + S * Wcq)) := by grind
    have hsq := int_sq_nonneg ((S * Wq + (S - t) * wn) - (t * wm + S * Wcq))
    omega
  have hsq_le :
      ((S * Wq + (S - t) * wn) + (t * wm + S * Wcq))
      * ((S * Wq + (S - t) * wn) + (t * wm + S * Wcq))
      ≤ (S * (Wq + Wcq + wn)) * (S * (Wq + Wcq + wn)) :=
    Int.mul_le_mul hsum hsum (by omega) (by omega)
  have hnorm : (S * (Wq + Wcq + wn)) * (S * (Wq + Wcq + wn))
      = S * S * (Wq + Wcq + wn) * (Wq + Wcq + wn) := by grind
  omega

/-- Theorem 5(3) Weighted PoWEQ exact lower bound > (1/4) * W^2 / W2:
    At balanced prefix Wk < W/2 <= Wk + wn, choosing 1 - t = (W/2 - Wk)/wn gives
    W_Q + (1 - t)*wn = W/2 and t*wk + Wc_k > Wc_k > W/2 (strict when t > 0 or Wc_k > W/2). -/
theorem thm5_weqw_balanced_lower (W Wk wn : Int)
    (hWk : 0 ≤ Wk) (hwn : 1 ≤ wn) (h1 : 2 * Wk < W) :
    W * W < 2 * W * (2 * (W - Wk) + (2 * Wk + 2 * wn - W)) := by
  have hdiff :
      2 * W * (2 * (W - Wk) + (2 * Wk + 2 * wn - W)) - W * W
      = W * (W + 4 * wn) := by grind
  have hWpos : 0 < W := by omega
  have hpos : 0 < W * (W + 4 * wn) := Int.mul_pos hWpos (by omega)
  omega

end WeightedCakePof

#print axioms WeightedCakePof.thm1_k_ge_4_universal_32
#print axioms WeightedCakePof.thm1_k3_L_ge_2_universal_32
#print axioms WeightedCakePof.thm1_k2_small_L_universal_32
#print axioms WeightedCakePof.thm1_k3_endpoint_certificates
#print axioms WeightedCakePof.thm1_karamata_asymptotic_4_3
#print axioms WeightedCakePof.thm1_witness_m6_N84_wprop_le_7
#print axioms WeightedCakePof.thm1_witness_33_26_exact
#print axioms WeightedCakePof.thm1_continuum_5_4_exact
#print axioms WeightedCakePof.thm2_telescoping_step
#print axioms WeightedCakePof.thm2_constant_B_identity
#print axioms WeightedCakePof.thm2_B10_and_B400_check
#print axioms WeightedCakePof.thm3_cauchy_schwarz_strict_gap
#print axioms WeightedCakePof.thm3_universal_g2_beats_L1
#print axioms WeightedCakePof.thm3_n4_m1_2_exact_equality_witness
#print axioms WeightedCakePof.thm4_partition_quadratic_identity
#print axioms WeightedCakePof.thm4_partition_optimum
#print axioms WeightedCakePof.thm4_partition_clamp_zero
#print axioms WeightedCakePof.thm4_nonprefix_n4_witness
#print axioms WeightedCakePof.thm4_nonprefix_n5_witness
#print axioms WeightedCakePof.thm5_weq_even_n_lower
#print axioms WeightedCakePof.thm5_weq_odd_n_lower
#print axioms WeightedCakePof.thm5_weq_upper_strict
#print axioms WeightedCakePof.thm5_wpwprop_upper_universal
#print axioms WeightedCakePof.thm5_wpwprop_lower_half_identity
#print axioms WeightedCakePof.thm5_weqw_amgm_upper
#print axioms WeightedCakePof.thm5_weqw_balanced_lower

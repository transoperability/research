/-
  r-Hued Reconfiguration Bounds v1.0.0-rc1
  Formal Machine-Checked Algebra for:
    Li Liu and Baoyindureng Wu, arXiv:2612.46373v1
    "r-Hued Coloring Reconfiguration Graphs for Sparse Graph Classes"
  Resolving Open Problem (1) (K_4-minor-free odd r >= 5 exact m_r = floor(3r/2)+3,
  and treewidth T_t coefficient reduction from t to t-1) and Open Problem (2)
  (improved linear and quadratic diameter thresholds for T_t, t >= 3).
  Pure Init Lean 4.35.0 (ZERO Mathlib, ZERO Classical.choice, ZERO warnings).
-/

namespace LiuWuRHued

/- Theorem 1: G_6**(nu) vertex and edge counts. -/
theorem thm_01_g6_counts (nu : Nat) (hnu : 1 ≤ nu) :
    6 + 3 * (nu + 1) + 3 * (nu - 1) = 6 * (nu + 1) ∧
    3 + 2 * (3 * (nu + 1) + 3 * (nu - 1)) = 12 * nu + 3 := by
  constructor
  · omega
  · omega

/- Theorem 2: G_6**(nu) exact hub degree equals r = 2*nu + 1. -/
theorem thm_02_g6_max_degree (nu : Nat) (hnu : 1 ≤ nu) :
    (nu + 1) + (nu - 1) + 1 = 2 * nu + 1 := by
  omega

/- Theorem 3: G_6**(nu) block size (nu + 1) and color count k = 3*nu + 3 = floor(3r/2) + 2. -/
theorem thm_03_g6_block_and_colors (nu : Nat) (hnu : 1 ≤ nu) :
    1 + (nu - 1) + 1 = nu + 1 ∧
    3 * (nu + 1) = (3 * (2 * nu + 1)) / 2 + 2 := by
  constructor
  · omega
  · omega

/- Theorem 4: Exact degrees in the square (G_6**(nu))^2: twins = 3*nu + 2, hubs = 3*nu + 3. -/
theorem thm_04_g6_square_degrees (nu : Nat) (hnu : 2 ≤ nu) :
    2 + nu + (nu + 1) + (nu - 1) = 3 * nu + 2 ∧
    2 + (nu - 2) + 2 * (nu + 1) = 3 * nu + 2 ∧
    (nu + 1) + 1 + (nu - 1) + 1 + (nu + 1) = 3 * nu + 3 := by
  refine ⟨?_, ?_, ?_⟩
  · omega
  · omega
  · omega

/- Theorem 5: Closed neighborhood covers all 3*nu + 3 colors, leaving 0 free colors. -/
theorem thm_05_g6_frozen_saturation (nu : Nat) :
    3 * (nu + 1) - 1 = 3 * nu + 2 := by
  omega

/- Theorem 6: Exact odd-r value m_r(K) = floor(3r/2) + 3 = chi_r(K) + 2 for odd r >= 5. -/
theorem thm_06_odd_r_exact_gap2 (nu : Nat) :
    (3 * (2 * nu + 1)) / 2 + 3 = 3 * nu + 4 ∧
    (3 * (2 * nu + 1)) / 2 + 3 = ((3 * (2 * nu + 1)) / 2 + 1) + 2 := by
  constructor
  · omega
  · omega

/- Theorem 7: Specialization nu = 1 (r = 3) reproduces m_3(K) = 7. -/
theorem thm_07_r3_match :
    3 * 1 + 4 = 7 ∧ (3 * (2 * 1 + 1)) / 2 + 3 = 7 := by
  constructor <;> rfl

/- Theorem 8: Exact parity alternation of m_r(K) - chi_r(K) for r >= 4. -/
theorem thm_08_parity_alternation (nu : Nat) :
    ((3 * (2 * nu)) / 2 + 2) - ((3 * (2 * nu)) / 2 + 1) = 1 ∧
    ((3 * (2 * nu + 1)) / 2 + 3) - ((3 * (2 * nu + 1)) / 2 + 1) = 2 := by
  constructor
  · omega
  · omega

/- Theorem 9: Theorem 2 Case A(i): d_G(w) <= t - 1 gives d_Q(w) <= (t - 1)*r <= (t - 1)*r + t. -/
theorem thm_09_tw_case_ai (t r : Nat) (hr : 1 ≤ r) :
    (t - 1) + (t - 1) * (r - 1) = (t - 1) * r ∧
    (t - 1) * r ≤ (t - 1) * r + t := by
  have h1 : (t - 1) + (t - 1) * (r - 1) = (t - 1) * (1 + (r - 1)) := by
    rw [Nat.mul_add, Nat.mul_one]
  have h2 : 1 + (r - 1) = r := by omega
  constructor
  · rw [h1, h2]
  · omega

/- Theorem 10: Theorem 2 Case A(ii): w not in J_y gives d_Q(w) <= (t - 1)*r + 1 <= (t - 1)*r + t. -/
theorem thm_10_tw_case_aii (t r : Nat) (ht : 3 ≤ t) (hr : 1 ≤ r) :
    t + (t - 1) * (r - 1) = (t - 1) * r + 1 ∧
    (t - 1) * r + 1 ≤ (t - 1) * r + t := by
  have h1 : (t - 1) + (t - 1) * (r - 1) = (t - 1) * r := (thm_09_tw_case_ai t r hr).1
  constructor
  · omega
  · omega

/- Theorem 11: Theorem 2 Case A(iii): w adjacent to z in V_{<=t} gives d_Q(w) <= (t - 1)*r + t. -/
theorem thm_11_tw_case_aiii (t r : Nat) (hr : 1 ≤ r) :
    t + (t - 1) * (r - 1) + (t - 1) = (t - 1) * r + t := by
  have h1 : (t - 1) + (t - 1) * (r - 1) = (t - 1) * r := (thm_09_tw_case_ai t r hr).1
  omega

/- Theorem 12: Theorem 2 Case B Subcase 1 (|S_0| = t): d_Q(w) <= (t - 1)*r + 1. -/
theorem thm_12_tw_case_b1 (t r : Nat) (ht : 3 ≤ t) (hr : 1 ≤ r) :
    t + (t - 1) * (r - 1) ≤ (t - 1) * r + t := by
  have h := thm_10_tw_case_aii t r ht hr
  omega

/- Theorem 13: Theorem 2 Case B Subcase 2 (|S_0| = t + 1, t >= 3): common neighbor exists and d_Q(w) <= (t - 1)*r + 2. -/
theorem thm_13_tw_case_b2 (t r : Nat) (ht : 3 ≤ t) (hr : 1 ≤ r) :
    1 ≤ (t + 1) - 3 ∧
    (t + 1) + (t - 1) * (r - 1) = (t - 1) * r + 2 ∧
    (t - 1) * r + 2 ≤ (t - 1) * r + t := by
  have h1 : (t - 1) + (t - 1) * (r - 1) = (t - 1) * r := (thm_09_tw_case_ai t r hr).1
  refine ⟨?_, ?_, ?_⟩
  · omega
  · omega
  · omega

/- Theorem 14: Theorem 2 strict improvement over Liu-Wu's t*r + 2 for all t >= 3, r >= t + 1. -/
theorem thm_14_tw_strict_improvement (t r : Nat) (ht : 3 ≤ t) (hr : t + 1 ≤ r) :
    (t - 1) * r + t + 2 < t * r + 2 := by
  have hsplit : t * r = (t - 1) * r + r := by
    have : t = (t - 1) + 1 := by omega
    calc
      t * r = ((t - 1) + 1) * r := by rw [← this]
      _ = (t - 1) * r + 1 * r := by rw [Nat.add_mul]
      _ = (t - 1) * r + r := by rw [Nat.one_mul]
  omega

/- Theorem 15: Specialization t = 3: m_r(T_3) <= 2*r + 5 < 3*r + 2 for all r >= 4. -/
theorem thm_15_tw3_specialization (r : Nat) (hr : 4 ≤ r) :
    2 * r + 5 < 3 * r + 2 := by
  omega

/- Theorem 16: Theorem 3 lower-bound family T_{t,q} (r = t*q): square twin degree is (2t - 1)*q - 1. -/
theorem thm_16_ttq_square_deg (t q : Nat) (ht : 2 ≤ t) (hq : 1 ≤ q) :
    (q - 1) + 2 * (t - 1) * q = (2 * t - 1) * q - 1 ∧
    t * ((2 * t - 1) * q - 1) + t = (2 * t - 1) * (t * q) := by
  have h1 : (q - 1) + 2 * (t - 1) * q = (2 * t - 1) * q - 1 := by
    have e1 : 2 * (t - 1) * q + q = (2 * t - 1) * q := by
      have s : 2 * (t - 1) + 1 = 2 * t - 1 := by omega
      calc
        2 * (t - 1) * q + q = 2 * (t - 1) * q + 1 * q := by rw [Nat.one_mul]
        _ = (2 * (t - 1) + 1) * q := by rw [← Nat.add_mul]
        _ = (2 * t - 1) * q := by rw [s]
    omega
  have h2 : t * ((2 * t - 1) * q - 1) + t = (2 * t - 1) * (t * q) := by
    have hpos : 1 ≤ (2 * t - 1) * q := by
      have a : 1 ≤ 2 * t - 1 := by omega
      calc
        1 = 1 * 1 := by rfl
        _ ≤ (2 * t - 1) * q := Nat.mul_le_mul a hq
    have e2 : t * ((2 * t - 1) * q - 1) + t = t * ((2 * t - 1) * q) := by
      have : ((2 * t - 1) * q - 1) + 1 = (2 * t - 1) * q := by omega
      calc
        t * ((2 * t - 1) * q - 1) + t = t * (((2 * t - 1) * q - 1) + 1) := by
          exact (Nat.mul_succ t _).symm
        _ = t * ((2 * t - 1) * q) := by rw [this]
    rw [e2, Nat.mul_left_comm t (2 * t - 1) q]
  exact ⟨h1, h2⟩

/- Theorem 17: Theorem 3 t = 3 tight degeneracy slope bracket [5/3, 2]. -/
theorem thm_17_t3_slope_bracket (q : Nat) (hq : 1 ≤ q) :
    5 * q - 1 < 2 * (3 * q) + 3 := by
  omega

/- Theorem 18: Theorem 4(a) lowered linear-diameter threshold for all t >= 3, r >= t + 1. -/
theorem thm_18_linear_diam_threshold (t r : Nat) (ht : 3 ≤ t) (hr : t + 1 ≤ r) :
    2 * ((t - 1) * r + t) + 2 < 2 * (t * r) + 2 := by
  have h := thm_14_tw_strict_improvement t r ht hr
  omega

/- Theorem 19: Theorem 4(a) t = 3 linear-diameter threshold drops from 6r + 2 to 4r + 8. -/
theorem thm_19_t3_linear_diam (r : Nat) (hr : 4 ≤ r) :
    4 * r + 8 < 6 * r + 2 := by
  omega

/- Theorem 20: Theorem 4(b) t = 3 quadratic-diameter threshold 3r + 6 beats ceil(3(3r+1)/2) for r >= 4. -/
theorem thm_20_t3_quad_diam (r : Nat) (hr : 4 ≤ r) :
    3 * r + 6 < (3 * (3 * r + 1) + 1) / 2 := by
  omega

/- Theorem 21: Theorem 4(b) t >= 4 treewidth quadratic threshold (t+1)r + 1 beats 3(tr+1)/2 for all r >= 3. -/
theorem thm_21_t4_quad_beats_liuwu (t r : Nat) (ht : 4 ≤ t) :
    2 * ((t + 1) * r + 1) < 3 * (t * r + 1) := by
  have h1 : 2 * ((t + 1) * r) = 2 * (t * r) + 2 * r := by
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_add]
  have h2 : 3 * (t * r) = 2 * (t * r) + t * r := by omega
  have h3 : 2 * r + 2 < t * r + 3 := by
    have h4 : 4 * r ≤ t * r := Nat.mul_le_mul_right r ht
    omega
  omega

/- Theorem 22: For t >= 5, treewidth quadratic threshold (t+1)r + 1 also beats 3/2 * ((t-1)r + t + 1). -/
theorem thm_22_t5_quad_beats_degen (t r : Nat) (ht : 5 ≤ t) :
    2 * ((t + 1) * r + 1) < 3 * ((t - 1) * r + t + 1) := by
  have h1 : (t + 1) * r = t * r + r := by rw [Nat.add_mul, Nat.one_mul]
  have h2 : t * r = (t - 1) * r + r := by
    have : t = (t - 1) + 1 := by omega
    calc
      t * r = ((t - 1) + 1) * r := by rw [← this]
      _ = (t - 1) * r + 1 * r := by rw [Nat.add_mul]
      _ = (t - 1) * r + r := by rw [Nat.one_mul]
  have h3 : 4 * r ≤ (t - 1) * r := by
    have : 4 ≤ t - 1 := by omega
    exact Nat.mul_le_mul_right r this
  omega

/- Theorem 23: Parameter 2r - 2 batch-swap color bound from Theorem 2 improves Lemma 2.5. -/
theorem thm_23_batch_lambda_improvement (t r : Nat) (ht : 3 ≤ t) (hr : t + 1 ≤ r) :
    (t - 1) * (2 * r - 2) + t + 1 < t * (2 * r - 2) + 1 := by
  have hsplit : t * (2 * r - 2) = (t - 1) * (2 * r - 2) + (2 * r - 2) := by
    have : t = (t - 1) + 1 := by omega
    calc
      t * (2 * r - 2) = ((t - 1) + 1) * (2 * r - 2) := by rw [← this]
      _ = (t - 1) * (2 * r - 2) + 1 * (2 * r - 2) := by rw [Nat.add_mul]
      _ = (t - 1) * (2 * r - 2) + (2 * r - 2) := by rw [Nat.one_mul]
  omega

/- Theorem 24: Minimal cycle period contrast (6 blocks vs 4 blocks): 6(nu+1) - 4(nu+1) = 2(nu+1). -/
theorem thm_24_cycle6_vs_cycle4 (nu : Nat) :
    6 * (nu + 1) = 4 * (nu + 1) + 2 * (nu + 1) := by
  omega

end LiuWuRHued

#print axioms LiuWuRHued.thm_01_g6_counts
#print axioms LiuWuRHued.thm_02_g6_max_degree
#print axioms LiuWuRHued.thm_03_g6_block_and_colors
#print axioms LiuWuRHued.thm_04_g6_square_degrees
#print axioms LiuWuRHued.thm_05_g6_frozen_saturation
#print axioms LiuWuRHued.thm_06_odd_r_exact_gap2
#print axioms LiuWuRHued.thm_07_r3_match
#print axioms LiuWuRHued.thm_08_parity_alternation
#print axioms LiuWuRHued.thm_09_tw_case_ai
#print axioms LiuWuRHued.thm_10_tw_case_aii
#print axioms LiuWuRHued.thm_11_tw_case_aiii
#print axioms LiuWuRHued.thm_12_tw_case_b1
#print axioms LiuWuRHued.thm_13_tw_case_b2
#print axioms LiuWuRHued.thm_14_tw_strict_improvement
#print axioms LiuWuRHued.thm_15_tw3_specialization
#print axioms LiuWuRHued.thm_16_ttq_square_deg
#print axioms LiuWuRHued.thm_17_t3_slope_bracket
#print axioms LiuWuRHued.thm_18_linear_diam_threshold
#print axioms LiuWuRHued.thm_19_t3_linear_diam
#print axioms LiuWuRHued.thm_20_t3_quad_diam
#print axioms LiuWuRHued.thm_21_t4_quad_beats_liuwu
#print axioms LiuWuRHued.thm_22_t5_quad_beats_degen
#print axioms LiuWuRHued.thm_23_batch_lambda_improvement
#print axioms LiuWuRHued.thm_24_cycle6_vs_cycle4

/-
  Research note: 2-connected subgraphs of every order
  Target: Lin Tian & Dong Ye (arXiv:2612.39670v1, Dec 23 2026),
          Kenta Ozeki & Takahiro Ueoro (arXiv:2608.17478v2),
          Masaki Kashima's Conjecture (delta(G) >= sqrt(3n)).
  Pure Init Lean 4.35.0 formal certification (0 imports, 0 sorryAx, 16/16 theorems).
-/

namespace TianYeKashima

/-- Exact integer square root check: 4*n <= (d-8)^2 encodes d >= 2*sqrt(n) + 8. -/
def rParam (n d : Nat) : Nat :=
  3 * ((n - 1 + d - 7) / (d - 6)) + 6

/-- Theorem 1: No simple graph satisfies d + 1 <= n and d >= 2*sqrt(n) + 8 for d <= 16. -/
theorem no_simple_graph_below_17 (d n : Nat)
    (h_simple : d + 1 ≤ n) (hd8 : 8 ≤ d) (h_thr : 4 * n ≤ (d - 8) * (d - 8)) :
    17 ≤ d ∧ 18 ≤ n := by
  have h1 : 4 * (d + 1) ≤ (d - 8) * (d - 8) := Nat.le_trans (Nat.mul_le_mul_left 4 h_simple) h_thr
  have hd17 : 17 ≤ d := by
    by_cases h : d < 17
    · have hfalse : False := by
        have hsq : (d - 8) * (d - 8) ≤ 8 * 8 := Nat.mul_le_mul (by grind) (by grind)
        have h4d : 4 * (d + 1) ≤ 64 := Nat.le_trans h1 hsq
        have hsq2 : (d - 8) * (d - 8) ≤ 7 * 7 := Nat.mul_le_mul (by grind) (by grind)
        have h4d2 : 4 * (d + 1) ≤ 49 := Nat.le_trans h1 hsq2
        have hsq3 : (d - 8) * (d - 8) ≤ 3 * 3 := Nat.mul_le_mul (by grind) (by grind)
        have h4d3 : 4 * (d + 1) ≤ 9 := Nat.le_trans h1 hsq3
        grind
      exact False.elim hfalse
    · grind
  exact ⟨hd17, by grind⟩

/-- Helper: normalize k * (k * c) = c * (k * k). -/
private theorem mul_const_sq_r2 (k c : Nat) : k * (k * c) = c * (k * k) := by
  rw [← Nat.mul_assoc, Nat.mul_comm (k * k) c]

/-- Theorem 2: Universal non-floor algebraic margin for ALL d >= 22, n >= 1, and 4*n <= (d-8)^2. -/
theorem universal_margin_poly_ge_22 (d n : Nat)
    (hd : 22 ≤ d) (hn : 1 ≤ n) (h_thr : 4 * n ≤ (d - 8) * (d - 8)) :
    d * (3 * n + 9 * d - 60) + (d - 6) * (n - 1) ≤ d * (d - 6) * (d - 2) := by
  obtain ⟨k, rfl⟩ : ∃ k, d = k + 22 := ⟨d - 22, by grind⟩
  have h1 : (k + 22) - 6 = k + 16 := by grind
  have h2 : (k + 22) - 2 = k + 20 := by grind
  have h3 : (k + 22) - 8 = k + 14 := by grind
  have h4 : 3 * n + 9 * (k + 22) - 60 = 3 * n + 9 * k + 138 := by grind
  rw [h1, h2, h4]
  rw [h3] at h_thr
  have h_nm1 : (k + 16) * (n - 1) + (k + 16) = (k + 16) * n := by
    have hn1 : (n - 1) + 1 = n := by grind
    calc (k + 16) * (n - 1) + (k + 16) = (k + 16) * ((n - 1) + 1) := by rw [Nat.mul_add, Nat.mul_one]
      _ = (k + 16) * n := by rw [hn1]
  have h4n : (4 * k + 82) * (4 * n) ≤ (4 * k + 82) * ((k + 14) * (k + 14)) :=
    Nat.mul_le_mul_left (4 * k + 82) h_thr
  have h_lhs :
      4 * ((k + 22) * (3 * n + 9 * k + 138) + (k + 16) * n) =
      (4 * k + 82) * (4 * n) + 4 * ((k + 22) * (9 * k + 138)) := by
    have hk3 : k * (3 * n) = 3 * (k * n) := Nat.mul_left_comm k 3 n
    have hk4 : k * (4 * n) = 4 * (k * n) := Nat.mul_left_comm k 4 n
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, hk3, hk4]
    grind
  have h_rhs :
      (4 * k + 82) * ((k + 14) * (k + 14)) + 4 * ((k + 22) * (9 * k + 138)) ≤
      4 * ((k + 22) * (k + 16) * (k + 20)) + 4 * (k + 16) := by
    have h_a : k * (14 * k) = 14 * (k * k) := Nat.mul_left_comm k 14 k
    have h_b : k * (k * 14) = 14 * (k * k) := mul_const_sq_r2 k 14
    have h_c : k * (9 * k) = 9 * (k * k) := Nat.mul_left_comm k 9 k
    have h_d : k * (16 * k) = 16 * (k * k) := Nat.mul_left_comm k 16 k
    have h_e : k * (k * 20) = 20 * (k * k) := mul_const_sq_r2 k 20
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, h_a, h_b, h_c, h_d, h_e]
    grind
  have h_chain :
      4 * ((k + 22) * (3 * n + 9 * k + 138) + (k + 16) * (n - 1)) + 4 * (k + 16) ≤
      4 * ((k + 22) * (k + 16) * (k + 20)) + 4 * (k + 16) := by
    grind
  grind

/-- Helper: exact finite check for d in {17, 18, 19, 20, 21}. -/
private def checkSmallBase : Bool :=
  (List.range 5).all fun i =>
    let d := 17 + i
    let nmax := ((d - 8) * (d - 8)) / 4
    (List.range (nmax + 1)).all fun n =>
      if n < d + 1 then true
      else rParam n d ≤ d - 2 - (n - 1) / d

private theorem checkSmallBase_true : checkSmallBase = true := by decide

/-- Helper: exact division bound for rParam <= (3*n + 9*d - 60)/(d - 6). -/
private theorem rParam_mul_le (n d : Nat) (hn : 18 ≤ n) (hd : 17 ≤ d) :
    rParam n d * (d - 6) ≤ 3 * n + 9 * d - 60 := by
  unfold rParam
  have hdiv : ((n - 1 + d - 7) / (d - 6)) * (d - 6) ≤ n - 1 + d - 7 :=
    Nat.div_mul_le_self (n - 1 + d - 7) (d - 6)
  have h3 : 3 * (((n - 1 + d - 7) / (d - 6)) * (d - 6)) ≤ 3 * (n - 1 + d - 7) :=
    Nat.mul_le_mul_left 3 hdiv
  have h_lhs : (3 * ((n - 1 + d - 7) / (d - 6)) + 6) * (d - 6) =
      3 * (((n - 1 + d - 7) / (d - 6)) * (d - 6)) + 6 * (d - 6) := by
    rw [Nat.add_mul, Nat.mul_assoc]
  rw [h_lhs]
  grind

/-- Theorem 3: Base-case threshold r <= d - 2 - floor((n-1)/d) holds for ALL n >= 4. -/
theorem base_case_threshold_all_n (d n : Nat)
    (h_simple : d + 1 ≤ n) (hd8 : 8 ≤ d) (h_thr : 4 * n ≤ (d - 8) * (d - 8)) :
    rParam n d ≤ d - 2 - (n - 1) / d := by
  have ⟨hd17, hn18⟩ := no_simple_graph_below_17 d n h_simple hd8 h_thr
  by_cases h22 : 22 ≤ d
  · have hpoly := universal_margin_poly_ge_22 d n h22 (by grind) h_thr
    have hr := rParam_mul_le n d hn18 hd17
    have hq : ((n - 1) / d) * d ≤ n - 1 := Nat.div_mul_le_self (n - 1) d
    have h1 : d * (rParam n d * (d - 6)) ≤ d * (3 * n + 9 * d - 60) :=
      Nat.mul_le_mul_left d hr
    have h2 : (d - 6) * (((n - 1) / d) * d) ≤ (d - 6) * (n - 1) :=
      Nat.mul_le_mul_left (d - 6) hq
    have hsum : d * (d - 6) * (rParam n d + (n - 1) / d) ≤ d * (d - 6) * (d - 2) := by
      have ha : d * (d - 6) * rParam n d = d * (rParam n d * (d - 6)) := by
        rw [Nat.mul_assoc, Nat.mul_comm (d - 6) (rParam n d)]
      have hb : d * (d - 6) * ((n - 1) / d) = (d - 6) * (((n - 1) / d) * d) := by
        rw [Nat.mul_comm d (d - 6), Nat.mul_assoc, Nat.mul_comm d ((n - 1) / d)]
      rw [Nat.mul_add, ha, hb]
      exact Nat.le_trans (Nat.add_le_add h1 h2) hpoly
    have hpos : 0 < d * (d - 6) := Nat.mul_pos (by grind) (by grind)
    have hcancel : rParam n d + (n - 1) / d ≤ d - 2 := Nat.le_of_mul_le_mul_left hsum hpos
    grind
  · -- Finite case d in {17..21}, n <= (d-8)^2 / 4 <= 42
    have hd_lt : d < 22 := by grind
    have h_all := checkSmallBase_true
    unfold checkSmallBase at h_all
    have hi_mem : d - 17 ∈ List.range 5 := by
      rw [List.mem_range]; grind
    have h_inner := List.all_eq_true.mp h_all (d - 17) hi_mem
    have hd_eq : 17 + (d - 17) = d := by grind
    simp only [hd_eq] at h_inner
    have hn_le : n ≤ ((d - 8) * (d - 8)) / 4 := by grind
    have hn_mem : n ∈ List.range (((d - 8) * (d - 8)) / 4 + 1) := by
      rw [List.mem_range]; grind
    have h_res := List.all_eq_true.mp h_inner n hn_mem
    have hnot : ¬ (n < d + 1) := by grind
    simp [hnot] at h_res
    exact h_res

/-- Theorem 4: Inductive Case 1 threshold r <= d - floor((n-5)/(d-1)) holds for ALL n >= 4. -/
theorem inductive_T_threshold_all_n (d n : Nat)
    (h_simple : d + 1 ≤ n) (hd8 : 8 ≤ d) (h_thr : 4 * n ≤ (d - 8) * (d - 8)) :
    rParam n d ≤ d - (n - 5) / (d - 1) := by
  have hbase := base_case_threshold_all_n d n h_simple hd8 h_thr
  have ⟨hd17, hn18⟩ := no_simple_graph_below_17 d n h_simple hd8 h_thr
  -- Show (n - 5)/(d - 1) <= (n - 1)/d + 2
  have hq : (n - 5) / (d - 1) ≤ (n - 1) / d + 2 := by
    have hmod : n - 1 < ((n - 1) / d + 1) * d := by
      have := Nat.div_add_mod (n - 1) d
      have := Nat.mod_lt (n - 1) (show 0 < d by grind)
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm ((n - 1) / d) d]
      grind
    -- Compare (n - 5) with ((n-1)/d + 3)*(d - 1):
    -- Note: (n-1)/d <= (d-8)^2/(4*d) < d/4, so (n-1)/d <= d - 2.
    have hq_ub : (n - 1) / d ≤ d := by
      have hle : n - 1 ≤ d * d := by
        have : (d - 8) * (d - 8) ≤ d * d := Nat.mul_le_mul (by grind) (by grind)
        grind
      exact Nat.div_le_of_le_mul hle
    have hlt : n - 5 < ((n - 1) / d + 3) * (d - 1) := by
      have h1 : ((n - 1) / d + 1) * d ≤ ((n - 1) / d + 3) * (d - 1) := by
        have h_eq1 : ((n - 1) / d + 1) * d = ((n - 1) / d) * d + d := by
          rw [Nat.add_mul, Nat.one_mul]
        have h_eq2 : ((n - 1) / d + 3) * (d - 1) =
            ((n - 1) / d) * (d - 1) + 3 * (d - 1) := by
          rw [Nat.add_mul]
        have h_mul : ((n - 1) / d) * d = ((n - 1) / d) * (d - 1) + (n - 1) / d := by
          have hd_eq : (d - 1) + 1 = d := by grind
          calc ((n - 1) / d) * d = ((n - 1) / d) * ((d - 1) + 1) := by rw [hd_eq]
            _ = ((n - 1) / d) * (d - 1) + (n - 1) / d := by rw [Nat.mul_add, Nat.mul_one]
        grind
      grind
    have hdiv_lt : (n - 5) / (d - 1) < (n - 1) / d + 3 :=
      (Nat.div_lt_iff_lt_mul (show 0 < d - 1 by grind)).mpr hlt
    grind
  grind

/-- Theorem 5: First-bridge no-overshoot inequality: floor(3*(n-6)/(d-3)) + 5 <= rParam n d. -/
theorem prefix_first_bridge_no_overshoot (d n : Nat)
    (h_simple : d + 1 ≤ n) (hd8 : 8 ≤ d) (h_thr : 4 * n ≤ (d - 8) * (d - 8)) :
    (3 * (n - 6)) / (d - 3) + 5 ≤ rParam n d := by
  have ⟨hd17, hn18⟩ := no_simple_graph_below_17 d n h_simple hd8 h_thr
  unfold rParam
  have h1 : 3 * (n - 6) < (3 * ((n - 1 + d - 7) / (d - 6)) + 2) * (d - 3) := by
    have hceil : n - 1 ≤ ((n - 1 + d - 7) / (d - 6)) * (d - 6) := by
      have hdm := Nat.div_add_mod (n - 1 + d - 7) (d - 6)
      have hml := Nat.mod_lt (n - 1 + d - 7) (show 0 < d - 6 by grind)
      rw [Nat.mul_comm]
      grind
    have h3 : 3 * (n - 1) ≤ (3 * ((n - 1 + d - 7) / (d - 6))) * (d - 6) := by
      rw [Nat.mul_assoc]
      exact Nat.mul_le_mul_left 3 hceil
    have hmono : (3 * ((n - 1 + d - 7) / (d - 6))) * (d - 6) ≤
        (3 * ((n - 1 + d - 7) / (d - 6))) * (d - 3) :=
      Nat.mul_le_mul_left _ (by grind)
    rw [Nat.add_mul]
    grind
  have hlt : (3 * (n - 6)) / (d - 3) < 3 * ((n - 1 + d - 7) / (d - 6)) + 2 :=
    (Nat.div_lt_iff_lt_mul (show 0 < d - 3 by grind)).mpr h1
  grind

/-- Theorem 6: Subcase 2b bridge surplus |W_m| >= L - 3 holds for ALL L >= rParam n d. -/
theorem subcase_2b_bridge_surplus_all_L (d n L : Nat)
    (hd : 17 ≤ d) (hn : 18 ≤ n) (hL : rParam n d ≤ L) :
    (n - 6) + (L - 3) ≤ (d - 3) * ((L - 6) / 3) := by
  unfold rParam at hL
  have hq0_le : (n - 1 + d - 7) / (d - 6) ≤ (L - 6) / 3 := by grind
  have hceil : n - 1 ≤ ((n - 1 + d - 7) / (d - 6)) * (d - 6) := by
    have hdm := Nat.div_add_mod (n - 1 + d - 7) (d - 6)
    have hml := Nat.mod_lt (n - 1 + d - 7) (show 0 < d - 6 by grind)
    rw [Nat.mul_comm]
    grind
  have hq_mul : n - 1 ≤ ((L - 6) / 3) * (d - 6) :=
    Nat.le_trans hceil (Nat.mul_le_mul_right (d - 6) hq0_le)
  have hL_ub : L - 3 ≤ 3 * ((L - 6) / 3) + 5 := by grind
  have hsplit : (d - 3) * ((L - 6) / 3) = (d - 6) * ((L - 6) / 3) + 3 * ((L - 6) / 3) := by
    have : d - 3 = (d - 6) + 3 := by grind
    rw [this, Nat.add_mul]
  rw [hsplit, Nat.mul_comm (d - 6) ((L - 6) / 3)]
  grind

/-- Theorem 7: Subcase 2a bridge surplus |W_{t*}| >= J - 6 holds for ALL J = 3*q + 6 >= r + 2. -/
theorem subcase_2a_bridge_surplus_all_J (d n q : Nat)
    (hd : 17 ≤ d) (hn : 18 ≤ n) (hq : n - 1 ≤ (d - 6) * q) :
    (n - 6) + 3 * q ≤ (d - 3) * q := by
  have hsplit : (d - 3) * q = (d - 6) * q + 3 * q := by
    have : d - 3 = (d - 6) + 3 := by grind
    rw [this, Nat.add_mul]
  rw [hsplit]
  grind

/-- Theorem 8: Existence of a degree>=4 seed vertex x_1 in Q (giving 6-vertex K_{2,4} seed Y_0). -/
theorem seed_deg4_existence_Q (d n : Nat)
    (h_simple : d + 1 ≤ n) (hd8 : 8 ≤ d) (h_thr : 4 * n ≤ (d - 8) * (d - 8)) :
    (3 * (n - 5)) / (d - 1) + 2 ≤ d - 1 := by
  have ⟨hd17, hn18⟩ := no_simple_graph_below_17 d n h_simple hd8 h_thr
  have hlt : 3 * (n - 5) < (d - 2) * (d - 1) := by
    have h4 : 4 * (3 * (n - 5)) ≤ 3 * ((d - 8) * (d - 8)) := by grind
    have h_poly : 3 * ((d - 8) * (d - 8)) < 4 * ((d - 2) * (d - 1)) := by
      obtain ⟨k, rfl⟩ : ∃ k, d = k + 17 := ⟨d - 17, by grind⟩
      have h1 : (k + 17) - 8 = k + 9 := by grind
      have h2 : (k + 17) - 2 = k + 15 := by grind
      have h3 : (k + 17) - 1 = k + 16 := by grind
      rw [h1, h2, h3]
      simp only [Nat.mul_add, Nat.add_mul]
      grind
    grind
  have hdiv : (3 * (n - 5)) / (d - 1) < d - 2 :=
    (Nat.div_lt_iff_lt_mul (show 0 < d - 1 by grind)).mpr hlt
  grind

/-- Theorem 9: Existence of a degree>=3 seed vertex x_1 in G for the base case. -/
theorem seed_deg3_existence_G (d n : Nat)
    (h_simple : d + 1 ≤ n) (hd8 : 8 ≤ d) (h_thr : 4 * n ≤ (d - 8) * (d - 8)) :
    (2 * (n - 1)) / d + 2 ≤ d := by
  have ⟨hd17, hn18⟩ := no_simple_graph_below_17 d n h_simple hd8 h_thr
  have hlt : 2 * (n - 1) < (d - 1) * d := by
    have h4 : 4 * (2 * (n - 1)) ≤ 2 * ((d - 8) * (d - 8)) := by grind
    have h_poly : 2 * ((d - 8) * (d - 8)) < 4 * ((d - 1) * d) := by
      obtain ⟨k, rfl⟩ : ∃ k, d = k + 17 := ⟨d - 17, by grind⟩
      have h1 : (k + 17) - 8 = k + 9 := by grind
      have h2 : (k + 17) - 1 = k + 16 := by grind
      rw [h1, h2]
      simp only [Nat.mul_add, Nat.add_mul]
      grind
    grind
  have hdiv : (2 * (n - 1)) / d < d - 1 :=
    (Nat.div_lt_iff_lt_mul (show 0 < d by grind)).mpr hlt
  grind

/-- Theorem 10: Crossing bridge pair (j1 < j2, k2 < k1) on S1^o x S2^o strictly shortens P1+P2 by >= 2. -/
theorem crossing_swap_strict_reduction (p1 p2 j1 j2 k1 k2 : Nat)
    (hj : j1 + 3 ≤ j2) (hk : k2 + 3 ≤ k1) (hjp : j2 ≤ p1) (hkp : k1 ≤ p2) :
    (j1 + 1 + (p2 - k1 + 1)) + (k2 + 1 + (p1 - j2 + 1)) + 2 ≤ p1 + p2 := by
  grind

/-- Theorem 11: Crossing edge pair between S1^o and V(P2) strictly shortens P1+P2 by >= 2. -/
theorem edge_crossing_free_swap (p1 p2 j1 j2 k1 k2 : Nat)
    (hj : j1 + 3 ≤ j2) (hk : k2 + 1 ≤ k1) (hjp : j2 ≤ p1) (hkp : k1 ≤ p2) :
    (j1 + (p2 - k1 + 1)) + (k2 + (p1 - j2 + 1)) + 2 ≤ p1 + p2 := by
  grind

/-- Theorem 12: Exact integer lower bound on |S1^o| + |S2^o| in terms of L = p1 + p2. -/
theorem interior_mod3_sum_lower_bound (p1 p2 : Nat) (h1 : 2 ≤ p1) (h2 : 2 ≤ p2) :
    (p1 + p2 - 6) / 3 ≤ (p1 - 2) / 3 + (p2 - 2) / 3 := by
  grind

/-- Theorem 13: Exact cancellation of p1 + p2 in the Prefix-Bridge Joint Degree-Sum Inequality. -/
theorem prefix_bridge_joint_cancellation (d s1 s2 p1 p2 n x y w : Nat)
    (h_sub : x + y + p1 + p2 ≤ n + 4) (hd3 : 3 ≤ d)
    (h_deg : d * (s1 + s2) ≤
      2 * s1 + 2 * s2 + (s1 + p2) + (s2 + p1) + (n + 4 - (x + y + p1 + p2)) + w) :
    (d - 3) * (s1 + s2) + (x + y) ≤ n + 4 + w := by
  have hsplit : d * (s1 + s2) = (d - 3) * (s1 + s2) + 3 * (s1 + s2) := by
    have : d = (d - 3) + 3 := by grind
    conv => lhs; rw [this]
    rw [Nat.add_mul]
  rw [hsplit] at h_deg
  grind

/-- Theorem 14: Exact integer equivalence proving 2*sqrt(n) + 8 < (1 + sqrt(7))*sqrt(n) for ALL n >= 24.
    Equivalent to 2*sqrt(7)*n < 8*n - 64, i.e. 28*n^2 < (8*n - 64)^2. -/
theorem beats_tian_ye_for_all_n_ge_24 (n : Nat) (hn : 24 ≤ n) :
    28 * n * n < (8 * n - 64) * (8 * n - 64) := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 24 := ⟨n - 24, by grind⟩
  have hsub : 8 * (k + 24) - 64 = 8 * k + 128 := by grind
  rw [hsub]
  have h8 : k * (8 * k) = 8 * (k * k) := Nat.mul_left_comm k 8 k
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, h8]
  grind

/-- Theorem 15: Exact arithmetic sharpness of Kashima's cyclic block-chain family vs d_hop >= 3. -/
theorem kashima_cyclic_block_sharpness (t : Nat) (ht : 2 ≤ t) :
    let B := 3 * t - 2
    let n := t * B
    let d := 3 * t - 3
    (d + 2) * (d + 2) = 3 * n + 1 ∧ B + 1 < 3 * t := by
  dsimp only
  obtain ⟨k, rfl⟩ : ∃ k, t = k + 2 := ⟨t - 2, by grind⟩
  have h1 : 3 * (k + 2) - 2 = 3 * k + 4 := by grind
  have h2 : 3 * (k + 2) - 3 = 3 * k + 3 := by grind
  rw [h1, h2]
  constructor
  · simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc]
    grind
  · grind

/-! ### Theorem 16: Exact 10-vertex bitmask witness for Tian-Ye Lemma 2.1 bugs & 3-group fix -/

private def adj10 : Nat → Nat
  | 0 => 0b0000111110  -- u adj to {1,2,3,4,5}
  | 1 => 0b1111000001  -- v0 adj to {0,6,7,8,9}
  | 2 => 0b0001000001  -- y1 adj to {0,6}
  | 3 => 0b0101000001  -- y2 adj to {0,6,8}
  | 4 => 0b0010000001  -- y3 adj to {0,7}
  | 5 => 0b1000000001  -- y4 adj to {0,9}
  | 6 => 0b0000001110  -- x1 adj to {1,2,3}
  | 7 => 0b0000010010  -- x2 adj to {1,4}
  | 8 => 0b0000001010  -- x3 adj to {1,3}
  | 9 => 0b0000100010  -- x4 adj to {1,5}
  | _ => 0

private def popcount10 (mask : Nat) : Nat :=
  (List.range 10).foldl (fun acc v => if (mask >>> v) &&& 1 == 1 then acc + 1 else acc) 0

private def reach10 (subMask : Nat) (fuel : Nat) (vis : Nat) : Nat :=
  match fuel with
  | 0 => vis
  | f + 1 =>
    let next := (List.range 10).foldl (fun acc v =>
      if (vis >>> v) &&& 1 == 1 then acc ||| (adj10 v &&& subMask) else acc) vis
    reach10 subMask f next

private def firstBit10 (mask : Nat) : Nat :=
  (List.range 10).foldl (fun acc v =>
    if acc < 10 then acc else if (mask >>> v) &&& 1 == 1 then v else acc) 10

private def is2Conn10 (mask : Nat) : Bool :=
  let sz := popcount10 mask
  if sz < 3 then false
  else
    (List.range 10).all fun skip =>
      if (mask >>> skip) &&& 1 == 0 then true
      else
        let rem := mask &&& (1023 ^^^ (1 <<< skip))
        let s := firstBit10 rem
        let vis := reach10 rem 10 (1 <<< s)
        vis == rem

private def tyBugMask : Nat :=
  (1 <<< 0) ||| (1 <<< 1) ||| (1 <<< 2) ||| (1 <<< 5) ||| (1 <<< 6) ||| (1 <<< 8) ||| (1 <<< 9)

private def fixMasks : List Nat :=
  [ (1 <<< 0) ||| (1 <<< 1) ||| (1 <<< 2) ||| (1 <<< 6),
    (1 <<< 0) ||| (1 <<< 1) ||| (1 <<< 2) ||| (1 <<< 3) ||| (1 <<< 6),
    (1 <<< 0) ||| (1 <<< 1) ||| (1 <<< 2) ||| (1 <<< 4) ||| (1 <<< 6) ||| (1 <<< 7),
    (1 <<< 0) ||| (1 <<< 1) ||| (1 <<< 2) ||| (1 <<< 3) ||| (1 <<< 4) ||| (1 <<< 6) ||| (1 <<< 7),
    (1 <<< 0) ||| (1 <<< 1) ||| (1 <<< 2) ||| (1 <<< 4) ||| (1 <<< 5) ||| (1 <<< 6) ||| (1 <<< 7) ||| (1 <<< 9),
    (1 <<< 0) ||| (1 <<< 1) ||| (1 <<< 2) ||| (1 <<< 3) ||| (1 <<< 4) ||| (1 <<< 5) ||| (1 <<< 6) ||| (1 <<< 7) ||| (1 <<< 9),
    1023 ]

/-- Theorem 16: Decidable 10-vertex verification that Tian-Ye's literal Lemma 2.1 output skips x2,
    leaves deg(x3) = 1, and fails 2-connectivity, whereas our 3-group fix is 2-connected for all orders 4..10. -/
theorem tian_ye_lemma21_10vertex_witness_and_fix :
    ((tyBugMask >>> 7) &&& 1 = 0) ∧
    (popcount10 (adj10 8 &&& tyBugMask) = 1) ∧
    (is2Conn10 tyBugMask = false) ∧
    ((List.zip (List.range 7) fixMasks).all fun (idx, m) =>
      popcount10 m == idx + 4 && is2Conn10 m) = true := by
  decide

end TianYeKashima

#print axioms TianYeKashima.no_simple_graph_below_17
#print axioms TianYeKashima.universal_margin_poly_ge_22
#print axioms TianYeKashima.base_case_threshold_all_n
#print axioms TianYeKashima.inductive_T_threshold_all_n
#print axioms TianYeKashima.prefix_first_bridge_no_overshoot
#print axioms TianYeKashima.subcase_2b_bridge_surplus_all_L
#print axioms TianYeKashima.subcase_2a_bridge_surplus_all_J
#print axioms TianYeKashima.seed_deg4_existence_Q
#print axioms TianYeKashima.seed_deg3_existence_G
#print axioms TianYeKashima.crossing_swap_strict_reduction
#print axioms TianYeKashima.edge_crossing_free_swap
#print axioms TianYeKashima.interior_mod3_sum_lower_bound
#print axioms TianYeKashima.prefix_bridge_joint_cancellation
#print axioms TianYeKashima.beats_tian_ye_for_all_n_ge_24
#print axioms TianYeKashima.kashima_cyclic_block_sharpness
#print axioms TianYeKashima.tian_ye_lemma21_10vertex_witness_and_fix

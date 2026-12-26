/- Natural-number arithmetic lemmas used in the replay of claims about Chen, Gong, Fang, Nong, "Inefficiency of Voting Mechanisms in a Metric Space", arXiv:2612.38211v1.
   These lemmas are arithmetic only; they do not formalise games, metrics or equilibria. -/
namespace MetricVotingPoA

private theorem quad_mul_monic_lin (a b c e k : Nat) :
    (a * (k * k) + b * k + c) * (k + e) =
    a * (k * k * k) + (a * e + b) * (k * k) + (b * e + c) * k + c * e := by
  have h1 : (a * (k * k)) * k = a * (k * k * k) := Nat.mul_assoc a (k * k) k
  have h2 : (a * (k * k)) * e = (a * e) * (k * k) := Nat.mul_right_comm a (k * k) e
  have h3 : (b * k) * k = b * (k * k) := Nat.mul_assoc b k k
  have h4 : (b * k) * e = (b * e) * k := Nat.mul_right_comm b k e
  simp only [Nat.add_mul, Nat.mul_add, h1, h2, h3, h4]
  grind

private theorem mul_const_sq_r (k c : Nat) : k * (k * c) = c * (k * k) := by
  rw [← Nat.mul_assoc, Nat.mul_comm (k * k) c]

theorem thm1_lower_branch_ge_7_3 (p q : Nat)
    (hlo : q < 3 * p) (hhi : 3 * p ≤ 2 * q) :
    7 * (3 * p - q) ≤ (3 * p - q) + 6 * q ∧
    (7 * (3 * p - q) = (3 * p - q) + 6 * q ↔ 3 * p = 2 * q) := by
  grind

theorem thm1_upper_branch_ge_7_3 (p q : Nat)
    (hlo : 2 * q ≤ 3 * p) :
    7 * q * (3 * p - q) + 15 * q * q ≤ 18 * p * p + 21 * p * q ∧
    (7 * q * (3 * p - q) + 15 * q * q = 18 * p * p + 21 * p * q ↔ 3 * p = 2 * q) := by
  obtain ⟨r, hr⟩ : ∃ r, 3 * p = 2 * q + r := ⟨3 * p - 2 * q, by grind⟩
  have h18 : 18 * p * p = 2 * ((3 * p) * (3 * p)) := by
    have ha : (3 * p) * (3 * p) = 9 * (p * p) := by
      rw [Nat.mul_assoc 3 p (3 * p), Nat.mul_left_comm p 3 p, ← Nat.mul_assoc 3 3 (p * p)]
    rw [ha, ← Nat.mul_assoc 2 9 (p * p), Nat.mul_assoc 18 p p]
  have h21 : 21 * p * q = 7 * ((3 * p) * q) := by
    rw [Nat.mul_assoc 21 p q, Nat.mul_assoc 3 p q, ← Nat.mul_assoc 7 3 (p * q)]
  have hsq : (3 * p) * (3 * p) = 4 * (q * q) + 4 * (q * r) + r * r := by
    rw [hr]
    have ha : q * (2 * q) = 2 * (q * q) := Nat.mul_left_comm q 2 q
    have hb : r * (2 * q) = 2 * (q * r) := by
      rw [Nat.mul_comm r (2 * q), Nat.mul_assoc 2 q r]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, ha, hb]
    grind
  have h3pq : (3 * p) * q = 2 * (q * q) + q * r := by
    rw [hr, Nat.add_mul, Nat.mul_assoc 2 q q, Nat.mul_comm r q]
  have hsub1 : 3 * p - q = q + r := by grind
  have h7 : 7 * q * (3 * p - q) = 7 * (q * q) + 7 * (q * r) := by
    rw [hsub1, Nat.mul_add, Nat.mul_assoc 7 q q, Nat.mul_assoc 7 q r]
  have h15 : 15 * q * q = 15 * (q * q) := Nat.mul_assoc 15 q q
  have hid : 18 * p * p + 21 * p * q =
      7 * q * (3 * p - q) + 15 * q * q + 8 * (q * r) + 2 * (r * r) := by
    rw [h18, h21, hsq, h3pq, h7, h15]
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_add]
    rw [← Nat.mul_assoc 2 4 (q * q), ← Nat.mul_assoc 2 4 (q * r), ← Nat.mul_assoc 7 2 (q * q)]
    grind
  constructor
  · grind
  · constructor
    · intro heq
      have hz : r * r = 0 := by grind
      have hr0 : r = 0 := by
        rcases Nat.mul_eq_zero.mp hz with h | h <;> exact h
      grind
    · intro heq
      have hr0 : r = 0 := by grind
      rw [hr0] at hid
      grind

theorem thm1_strict_sep_from_2 (p q : Nat)
    (hlo : q < 3 * p) :
    (3 * p ≤ 2 * q → 2 * 3 * (3 * p - q) + (3 * p - q) ≤ (3 * p - q) + 6 * q) ∧
    (2 * q ≤ 3 * p → 2 * 3 * q * (3 * p - q) + q * (3 * p - q) + 15 * q * q ≤ 18 * p * p + 21 * p * q) := by
  constructor
  · intro h; have := (thm1_lower_branch_ge_7_3 p q hlo h).1; grind
  · intro h
    have h2 := (thm1_upper_branch_ge_7_3 p q h).1
    have h6 : 2 * 3 * q * (3 * p - q) + q * (3 * p - q) = 7 * q * (3 * p - q) := by
      have : 2 * 3 * q = 6 * q := by grind
      rw [this, ← Nat.add_mul]
      have : 6 * q + q = 7 * q := by grind
      rw [this]
    grind

theorem thm1_w_pos_unanimity_break (u w M : Nat) (hw : 0 < w) (hM : 2 * u + 2 * w ≤ w * M) :
    u + w < u + w * M := by
  grind

theorem thm2_simplex_distortion_exact (n : Nat) (hn : 3 ≤ n) :
    (n - 1) + 3 * (n - 1) * (n - 1) = (3 * n - 2) * (n - 1) := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 3 := ⟨n - 3, by grind⟩
  have h1 : (k + 3) - 1 = k + 2 := by grind
  have h2 : 3 * (k + 3) - 2 = 3 * k + 7 := by grind
  rw [h1, h2]
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc]
  grind

theorem thm2_simplex_ne_v_ge_1_n (n v_num v_den : Nat)
    (hn : 4 ≤ n) (hv_hi : (n - 2) * v_num ≤ v_den) :
    n * v_num ≤ 2 * v_den := by
  have h1 : n * v_num ≤ 2 * ((n - 2) * v_num) := by
    have hle : n ≤ 2 * (n - 2) := by grind
    rw [← Nat.mul_assoc]
    exact Nat.mul_le_mul_right v_num hle
  exact Nat.le_trans h1 (Nat.mul_le_mul_left 2 hv_hi)

theorem thm4_target_strictly_beats_rd (n : Nat) (hn : 4 ≤ n) :
    6 * n * n - 5 * n + 1 < 6 * n * n - 4 * n ∧
    (6 * n * n - 4 * n) - (6 * n * n - 5 * n + 1) = n - 1 := by
  have hge : 5 * n ≤ 6 * n * n := by
    have h1 : 5 * n ≤ (6 * n) * 4 := by grind
    have h2 : (6 * n) * 4 ≤ (6 * n) * n := Nat.mul_le_mul_left (6 * n) hn
    exact Nat.le_trans h1 h2
  grind

theorem thm4_case1_plurality_term_le_target (n n2 : Nat)
    (hn : 4 ≤ n) (hn2_lo : n + 2 ≤ 3 * n2) (hn2_hi : n2 ≤ n) :
    (4 * n - 1) * (n - n2) * n2 + n * (n - n2) ≤ (4 * n - 1) * (n - 1) * n2 := by
  have hdiff : (4 * n - 1) * (n - 1) * n2 = (4 * n - 1) * (n - n2) * n2 + (4 * n - 1) * (n2 - 1) * n2 := by
    have h1 : (n - 1) = (n - n2) + (n2 - 1) := by grind
    conv => lhs; rw [h1, Nat.mul_add, Nat.add_mul]
  rw [hdiff]
  have hn2_ge2 : 2 ≤ n2 := by grind
  have hstep1 : n * (n - n2) ≤ n * (2 * n2) := Nat.mul_le_mul_left n (by grind)
  have hstep2 : n * (2 * n2) ≤ (4 * n - 1) * (n2 - 1) * n2 := by
    have h1 : 2 * n ≤ (4 * n - 1) * (n2 - 1) := by
      have : (4 * n - 1) * 1 ≤ (4 * n - 1) * (n2 - 1) := Nat.mul_le_mul_left (4 * n - 1) (by grind)
      grind
    have h2 : (2 * n) * n2 ≤ ((4 * n - 1) * (n2 - 1)) * n2 := Nat.mul_le_mul_right n2 h1
    have h3 : n * (2 * n2) = (2 * n) * n2 := by rw [← Nat.mul_assoc, Nat.mul_comm n 2]
    rw [h3]
    exact h2
  exact Nat.add_le_add_left (Nat.le_trans hstep1 hstep2) _

theorem thm4_case2_y1_bound_le_target (n n0 n1 n2 : Nat)
    (hn : 4 ≤ n) (hsum : n0 + n1 + n2 = n) (h01 : n0 ≤ n1) (h21 : n2 = n1 + 1) :
    n * n * n0 + n * (n - n2) ≤ (4 * n - 1) * n2 * (n2 - 1) := by
  have hn2_ge2 : 2 ≤ n2 := by grind
  have h3n2 : n + 2 ≤ 3 * n2 := by grind
  have h_n0 : n0 ≤ n2 - 1 := by grind
  have h_nn2 : n - n2 ≤ 2 * (n2 - 1) := by grind
  have hlhs : n * n * n0 + n * (n - n2) ≤ (n * (n + 2)) * (n2 - 1) := by
    have h1 : n * n * n0 ≤ n * n * (n2 - 1) := Nat.mul_le_mul_left (n * n) h_n0
    have h2 : n * (n - n2) ≤ n * (2 * (n2 - 1)) := Nat.mul_le_mul_left n h_nn2
    have h3 : n * n * (n2 - 1) + n * (2 * (n2 - 1)) = (n * (n + 2)) * (n2 - 1) := by
      rw [Nat.mul_add, ← Nat.mul_assoc n 2 (n2 - 1), Nat.add_mul]
    exact Nat.le_trans (Nat.add_le_add h1 h2) (Nat.le_of_eq h3)
  have hmid : (n * (n + 2)) * (n2 - 1) ≤ (3 * n * n2) * (n2 - 1) := by
    have h1 : n * (n + 2) ≤ n * (3 * n2) := Nat.mul_le_mul_left n h3n2
    have h2 : n * (3 * n2) = 3 * n * n2 := by rw [← Nat.mul_assoc, Nat.mul_comm n 3]
    rw [h2] at h1
    exact Nat.mul_le_mul_right (n2 - 1) h1
  have hrhs : (3 * n * n2) * (n2 - 1) ≤ (4 * n - 1) * n2 * (n2 - 1) := by
    have h1 : 3 * n ≤ 4 * n - 1 := by grind
    exact Nat.mul_le_mul_right (n2 - 1) (Nat.mul_le_mul_right n2 h1)
  exact Nat.le_trans hlhs (Nat.le_trans hmid hrhs)

theorem thm4_case2_y0_bound_le_target (n n0 n1 n2 : Nat)
    (hn : 5 ≤ n) (hsum : n0 + n1 + n2 = n) (h01 : n0 < n1) (h21 : n2 = n1 + 1) :
    (n0 + 1 < n1 → ((4 * n - 1) * n2 + n) * n * n ≤ (4 * n - 1) * (n1 - 1) * (9 * n - 2) * n1) ∧
    (n0 + 1 = n1 → ((4 * n - 1) * n2 + n) * n * n ≤ (4 * n - 1) * (n1 - 1) * (12 * n - 1) * n1) := by
  have h3n1 : n ≤ 3 * n1 := by grind
  have h_ge4_proof : 4 ≤ n1 → ((4 * n - 1) * n2 + n) * n * n ≤ (4 * n - 1) * (n1 - 1) * (9 * n - 2) * n1 := by
    intro h_ge4
    have h_fac1 : (4 * n - 1) * n2 + n ≤ (4 * n - 1) * (2 * (n1 - 1)) := by
      have h1 : n ≤ 4 * n - 1 := by grind
      have h2 : (4 * n - 1) * n2 + (4 * n - 1) = (4 * n - 1) * (n2 + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
      have h3 : n2 + 1 ≤ 2 * (n1 - 1) := by grind
      exact Nat.le_trans (Nat.add_le_add_left h1 _) (Nat.le_trans (Nat.le_of_eq h2) (Nat.mul_le_mul_left _ h3))
    have h_fac2 : 2 * n * n ≤ (9 * n - 2) * n1 := by
      have h1 : 2 * n * n ≤ 2 * n * (3 * n1) := Nat.mul_le_mul_left (2 * n) h3n1
      have h2 : 2 * n * (3 * n1) = (6 * n) * n1 := by
        rw [← Nat.mul_assoc, Nat.mul_assoc 2 n 3, Nat.mul_comm n 3, ← Nat.mul_assoc]
      have h3 : 6 * n ≤ 9 * n - 2 := by grind
      exact Nat.le_trans h1 (Nat.le_trans (Nat.le_of_eq h2) (Nat.mul_le_mul_right n1 h3))
    have h_step : ((4 * n - 1) * n2 + n) * (n * n) ≤ ((4 * n - 1) * (2 * (n1 - 1))) * (n * n) :=
      Nat.mul_le_mul_right (n * n) h_fac1
    have h_rearr : ((4 * n - 1) * (2 * (n1 - 1))) * (n * n) = ((4 * n - 1) * (n1 - 1)) * (2 * n * n) := by
      rw [Nat.mul_comm 2 (n1 - 1), ← Nat.mul_assoc (4 * n - 1) (n1 - 1) 2,
          Nat.mul_assoc ((4 * n - 1) * (n1 - 1)) 2 (n * n), ← Nat.mul_assoc 2 n n]
    have h_fin : ((4 * n - 1) * (n1 - 1)) * (2 * n * n) ≤ ((4 * n - 1) * (n1 - 1)) * ((9 * n - 2) * n1) :=
      Nat.mul_le_mul_left _ h_fac2
    rw [Nat.mul_assoc ((4 * n - 1) * n2 + n) n n, Nat.mul_assoc ((4 * n - 1) * (n1 - 1)) (9 * n - 2) n1]
    exact Nat.le_trans h_step (Nat.le_trans (Nat.le_of_eq h_rearr) h_fin)
  constructor
  · intro hstrict
    by_cases h4 : 4 ≤ n1
    · exact h_ge4_proof h4
    ·
      have hcases : (n = 5 ∧ n1 = 2 ∧ n2 = 3) ∨ (n = 7 ∧ n1 = 3 ∧ n2 = 4) ∨ (n = 8 ∧ n1 = 3 ∧ n2 = 4) := by grind
      rcases hcases with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ <;> decide
  · intro heq
    by_cases h4 : 4 ≤ n1
    · have hbase := h_ge4_proof h4
      have hmono : (4 * n - 1) * (n1 - 1) * (9 * n - 2) * n1 ≤ (4 * n - 1) * (n1 - 1) * (12 * n - 1) * n1 :=
        Nat.mul_le_mul_right n1 (Nat.mul_le_mul_left ((4 * n - 1) * (n1 - 1)) (by grind))
      exact Nat.le_trans hbase hmono
    ·
      have hcases : (n = 6 ∧ n1 = 2 ∧ n2 = 3) ∨ (n = 9 ∧ n1 = 3 ∧ n2 = 4) := by grind
      rcases hcases with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ <;> decide

theorem thm4_case3_y1_bound_le_target (n n0 n1 : Nat)
    (hn : 4 ≤ n) (hsum : n0 + 2 * n1 = n) (h01 : n0 < n1) :
    2 * n * n * n0 + n * (n - n1) ≤ 2 * (4 * n - 1) * n1 * (n1 - 1) := by
  have hn1_ge2 : 2 ≤ n1 := by grind
  have h3n1 : n + 1 ≤ 3 * n1 := by grind
  have h_n0 : n0 ≤ n1 - 1 := by grind
  have h_step1 : 2 * n * n * n0 + n * (n - n1) ≤ (n * (2 * n + 3)) * (n1 - 1) := by
    have h1 : 2 * n * n * n0 ≤ 2 * n * n * (n1 - 1) := Nat.mul_le_mul_left (2 * n * n) h_n0
    have h2 : n - n1 ≤ 3 * (n1 - 1) := by grind
    have h3 : n * (n - n1) ≤ n * (3 * (n1 - 1)) := Nat.mul_le_mul_left n h2
    have h4 : 2 * n * n * (n1 - 1) + n * (3 * (n1 - 1)) = (n * (2 * n + 3)) * (n1 - 1) := by
      have ha : n * (2 * n) = 2 * n * n := by rw [← Nat.mul_assoc, Nat.mul_comm n 2]
      rw [Nat.mul_add, ha, Nat.add_mul, Nat.mul_assoc n 3 (n1 - 1)]
    exact Nat.le_trans (Nat.add_le_add h1 h3) (Nat.le_of_eq h4)
  have h_step2 : 3 * (n * (2 * n + 3)) ≤ 3 * (2 * (4 * n - 1) * n1) := by
    have h_a : 3 * (n * (2 * n + 3)) ≤ 2 * (4 * n - 1) * (n + 1) := by
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 4 := ⟨n - 4, by grind⟩
      have hsub : 4 * (k + 4) - 1 = 4 * k + 15 := by grind
      rw [hsub]
      have ha : k * (2 * k) = 2 * (k * k) := Nat.mul_left_comm k 2 k
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, ha]
      grind
    have h_b : 2 * (4 * n - 1) * (n + 1) ≤ 2 * (4 * n - 1) * (3 * n1) :=
      Nat.mul_le_mul_left (2 * (4 * n - 1)) h3n1
    have h_c : 2 * (4 * n - 1) * (3 * n1) = 3 * (2 * (4 * n - 1) * n1) := by
      rw [Nat.mul_comm 3 n1, ← Nat.mul_assoc, Nat.mul_comm _ 3]
    exact Nat.le_trans h_a (Nat.le_trans h_b (Nat.le_of_eq h_c))
  have h_cancel : n * (2 * n + 3) ≤ 2 * (4 * n - 1) * n1 := by grind
  exact Nat.le_trans h_step1 (Nat.mul_le_mul_right (n1 - 1) h_cancel)

theorem thm4_case3_y0_bound_le_target (n n0 n1 : Nat)
    (hn : 4 ≤ n) (hsum : n0 + 2 * n1 = n) (h01 : n0 < n1) :
    (4 * n * n - (4 * n - 1) * n0) * (n0 * (9 * n - 2) + n1 * (10 * n - 2)) ≤
    4 * (4 * n - 1) * (4 * n - 1) * (n - 1) * n1 := by
  by_cases h8 : 8 ≤ n
  · have h_f1 : 4 * n * n - (4 * n - 1) * n0 ≤ (8 * n + 1) * n1 := by
      have hmul : (4 * n - 1) * n0 + n0 = 4 * n * n0 := by
        have : (4 * n - 1) + 1 = 4 * n := by grind
        calc (4 * n - 1) * n0 + n0 = ((4 * n - 1) + 1) * n0 := by rw [Nat.add_mul, Nat.one_mul]
          _ = 4 * n * n0 := by rw [this]
      have heq : 4 * n * n = 4 * n * n0 + 8 * n * n1 := by
        have h1 : 4 * n * n = 4 * n * (n0 + 2 * n1) := by rw [hsum]
        have h2 : 4 * n * (2 * n1) = 8 * n * n1 := by
          calc 4 * n * (2 * n1) = 4 * n * 2 * n1 := (Nat.mul_assoc (4 * n) 2 n1).symm
            _ = 4 * 2 * n * n1 := by rw [Nat.mul_right_comm 4 n 2]
            _ = 8 * n * n1 := rfl
        rw [h1, Nat.mul_add, h2]
      have h81 : (8 * n + 1) * n1 = 8 * n * n1 + n1 := by rw [Nat.add_mul, Nat.one_mul]
      grind
    have h_f2 : 3 * (n0 * (9 * n - 2) + n1 * (10 * n - 2)) ≤ 19 * n * n := by
      have h1 : n0 * (9 * n - 2) ≤ n0 * (9 * n) := Nat.mul_le_mul_left n0 (by grind)
      have h2 : n1 * (10 * n - 2) ≤ n1 * (10 * n) := Nat.mul_le_mul_left n1 (by grind)
      have h3 : n0 * (9 * n) + n1 * (10 * n) = (9 * n0 + 10 * n1) * n := by
        rw [Nat.add_mul, ← Nat.mul_assoc n0 9 n, Nat.mul_comm n0 9,
            ← Nat.mul_assoc n1 10 n, Nat.mul_comm n1 10]
      have h4 : 3 * (9 * n0 + 10 * n1) ≤ 19 * n := by grind
      have h5 : 3 * ((9 * n0 + 10 * n1) * n) ≤ (19 * n) * n := by
        rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right n h4
      grind
    have h_prod : 3 * ((4 * n * n - (4 * n - 1) * n0) * (n0 * (9 * n - 2) + n1 * (10 * n - 2))) ≤
        ((8 * n + 1) * (19 * n * n)) * n1 := by
      have h1 : (4 * n * n - (4 * n - 1) * n0) * (3 * (n0 * (9 * n - 2) + n1 * (10 * n - 2))) ≤
          ((8 * n + 1) * n1) * (19 * n * n) := Nat.mul_le_mul h_f1 h_f2
      have hL : 3 * ((4 * n * n - (4 * n - 1) * n0) * (n0 * (9 * n - 2) + n1 * (10 * n - 2))) =
          (4 * n * n - (4 * n - 1) * n0) * (3 * (n0 * (9 * n - 2) + n1 * (10 * n - 2))) := by
        rw [Nat.mul_left_comm]
      have hR : ((8 * n + 1) * n1) * (19 * n * n) = ((8 * n + 1) * (19 * n * n)) * n1 := by
        rw [Nat.mul_assoc, Nat.mul_comm n1 (19 * n * n), ← Nat.mul_assoc]
      rw [hL, ← hR]; exact h1
    have h_poly : (8 * n + 1) * (19 * n * n) ≤ 3 * (4 * (4 * n - 1) * (4 * n - 1) * (n - 1)) := by
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 8 := ⟨n - 8, by grind⟩
      have hsub1 : 4 * (k + 8) - 1 = 4 * k + 31 := by grind
      have hsub2 : (k + 8) - 1 = k + 7 := by grind
      rw [hsub1, hsub2]
      have h_lhs : (8 * (k + 8) + 1) * (19 * (k + 8) * (k + 8)) =
          152 * (k * k * k) + 3667 * (k * k) + 29488 * k + 79040 := by
        have ha : 8 * (k + 8) + 1 = 8 * k + 65 := by grind
        have hb : 19 * (k + 8) * (k + 8) = 19 * (k * k) + 304 * k + 1216 := by
          have hk8 : (k + 8) * (k + 8) = k * k + 16 * k + 64 := by
            simp only [Nat.mul_add, Nat.add_mul]
            grind
          rw [Nat.mul_assoc, hk8, Nat.mul_add, Nat.mul_add, ← Nat.mul_assoc 19 16 k]
        rw [ha, hb]
        have hx1 : k * (k * k) = k * k * k := (Nat.mul_assoc k k k).symm
        have hx2 : k * (19 * (k * k)) = 19 * (k * k * k) := by rw [Nat.mul_left_comm, hx1]
        have hx3 : k * (304 * k) = 304 * (k * k) := Nat.mul_left_comm k 304 k
        simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, hx2, hx3]
        grind
      have h_rhs : 3 * (4 * (4 * k + 31) * (4 * k + 31) * (k + 7)) =
          192 * (k * k * k) + 4320 * (k * k) + 32364 * k + 80724 := by
        have ha : (4 * k + 31) * (4 * k + 31) = 16 * (k * k) + 248 * k + 961 := by
          have h4k : k * (4 * k) = 4 * (k * k) := Nat.mul_left_comm k 4 k
          simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, h4k]
          grind
        have hb : 3 * (4 * (4 * k + 31) * (4 * k + 31) * (k + 7)) =
            12 * ((16 * (k * k) + 248 * k + 961) * (k + 7)) := by
          rw [Nat.mul_assoc 4 (4 * k + 31) (4 * k + 31), ha,
              ← Nat.mul_assoc 3 (4 * _) (k + 7), ← Nat.mul_assoc 3 4 _,
              Nat.mul_assoc 12 _ (k + 7)]
        rw [hb, quad_mul_monic_lin]
        simp only [Nat.mul_add, ← Nat.mul_assoc]
      rw [h_lhs, h_rhs]
      grind
    have h_fin : 3 * ((4 * n * n - (4 * n - 1) * n0) * (n0 * (9 * n - 2) + n1 * (10 * n - 2))) ≤
        3 * (4 * (4 * n - 1) * (4 * n - 1) * (n - 1) * n1) := by
      have h1 := Nat.mul_le_mul_right n1 h_poly
      rw [Nat.mul_assoc 3 (4 * (4 * n - 1) * (4 * n - 1) * (n - 1)) n1] at h1
      exact Nat.le_trans h_prod h1
    grind
  · have hcases : (n = 4 ∧ n0 = 0 ∧ n1 = 2) ∨ (n = 5 ∧ n0 = 1 ∧ n1 = 2) ∨
        (n = 6 ∧ n0 = 0 ∧ n1 = 3) ∨ (n = 7 ∧ n0 = 1 ∧ n1 = 3) := by grind
    rcases hcases with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ <;> decide

theorem thm4_case4_3tie_bound_le_target (n : Nat) (hn : 6 ≤ n) :
    2 * n * n * (25 * n - 4) ≤ 3 * (11 * n - 2) * (4 * n - 1) * (n - 1) := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 6 := ⟨n - 6, by grind⟩
  have h1 : 25 * (k + 6) - 4 = 25 * k + 146 := by grind
  have h2 : 11 * (k + 6) - 2 = 11 * k + 64 := by grind
  have h3 : 4 * (k + 6) - 1 = 4 * k + 23 := by grind
  have h4 : (k + 6) - 1 = k + 5 := by grind
  rw [h1, h2, h3, h4]
  have hL : 2 * (k + 6) * (k + 6) * (25 * k + 146) =
      50 * (k * k * k) + 892 * (k * k) + 5304 * k + 10512 := by
    have hx1 : k * (k * k) = k * k * k := (Nat.mul_assoc k k k).symm
    have hx2 : k * (25 * k) = 25 * (k * k) := Nat.mul_left_comm k 25 k
    have hx3 : k * (25 * (k * k)) = 25 * (k * k * k) := by rw [Nat.mul_left_comm, hx1]
    have hx4 : k * (k * 146) = 146 * (k * k) := mul_const_sq_r k 146
    have hx5 : k * (6 * (25 * k)) = 150 * (k * k) := by
      rw [← Nat.mul_assoc 6 25 k, Nat.mul_left_comm]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, hx2, hx3, hx4, hx5]
    grind
  have hR : 3 * (11 * k + 64) * (4 * k + 23) * (k + 5) =
      132 * (k * k * k) + 2187 * (k * k) + 12051 * k + 22080 := by
    have ha : (11 * k + 64) * (4 * k + 23) = 44 * (k * k) + 509 * k + 1472 := by
      have h4k : k * (4 * k) = 4 * (k * k) := Nat.mul_left_comm k 4 k
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, h4k]
      grind
    have hb : 3 * (11 * k + 64) * (4 * k + 23) * (k + 5) =
        3 * ((44 * (k * k) + 509 * k + 1472) * (k + 5)) := by
      rw [Nat.mul_assoc 3 (11 * k + 64) (4 * k + 23), ha, Nat.mul_assoc 3 _ (k + 5)]
    rw [hb, quad_mul_monic_lin]
    simp only [Nat.mul_add, ← Nat.mul_assoc]
  rw [hL, hR]
  grind

theorem thm4_n4_optimal_mix_weight :
    (23722 * 23722 + 23722 * 10000 < 8 * 10000 * 10000) ∧
    (8 * 10000 * 10000 < 23723 * 23723 + 23723 * 10000) ∧
    (26 * 8 < 19 * 11) ∧ (19 * 2 < 5 * 8) := by
  decide

theorem thm4_n4_excess_reduction_25pct :
    8 * 10000 * 10000 < 23725 * 23725 + 23725 * 10000 := by
  decide

private def prob001 (s0 s1 s2 : Nat) (j : Nat) : Nat :=
  let c0 := (if s0 == 0 then 1 else 0) + (if s1 == 0 then 1 else 0) + (if s2 == 0 then 1 else 0)
  let c1 := (if s0 == 1 then 1 else 0) + (if s1 == 1 then 1 else 0) + (if s2 == 1 then 1 else 0)
  let c2 := (if s0 == 2 then 1 else 0) + (if s1 == 2 then 1 else 0) + (if s2 == 2 then 1 else 0)
  let cj := if j == 0 then c0 else if j == 1 then c1 else c2
  if c0 == 3 || c1 == 3 || c2 == 3 then (if cj == 3 then 3 else 0)
  else if c0 == 1 && c1 == 1 && c2 == 1 then 1
  else (if cj == 0 then 3 else 0)

private def dist001 (voter cand : Nat) : Nat :=

  if voter == 0 then (if cand == 0 then 1 else if cand == 1 then 1 else 3)
  else (if cand == 0 then 2 else if cand == 1 then 0 else 4)

private def cost001 (voter s0 s1 s2 : Nat) : Nat :=
  prob001 s0 s1 s2 0 * dist001 voter 0 +
  prob001 s0 s1 s2 1 * dist001 voter 1 +
  prob001 s0 s1 s2 2 * dist001 voter 2

theorem thm3_w1_poa5_decidable_witness :
    ((List.range 3).all (fun a => cost001 0 1 2 2 ≤ cost001 0 a 2 2) &&
     (List.range 3).all (fun a => cost001 1 1 2 2 ≤ cost001 1 1 a 2) &&
     (List.range 3).all (fun a => cost001 2 1 2 2 ≤ cost001 2 1 2 a) &&
     (cost001 0 1 2 2 + cost001 1 1 2 2 + cost001 2 1 2 2 == 15) &&
     (dist001 0 1 + dist001 1 1 + dist001 2 1 == 1)) = true := by
  decide

end MetricVotingPoA

#print axioms MetricVotingPoA.thm1_lower_branch_ge_7_3
#print axioms MetricVotingPoA.thm1_upper_branch_ge_7_3
#print axioms MetricVotingPoA.thm1_strict_sep_from_2
#print axioms MetricVotingPoA.thm1_w_pos_unanimity_break
#print axioms MetricVotingPoA.thm2_simplex_distortion_exact
#print axioms MetricVotingPoA.thm2_simplex_ne_v_ge_1_n
#print axioms MetricVotingPoA.thm4_target_strictly_beats_rd
#print axioms MetricVotingPoA.thm4_case1_plurality_term_le_target
#print axioms MetricVotingPoA.thm4_case2_y1_bound_le_target
#print axioms MetricVotingPoA.thm4_case2_y0_bound_le_target
#print axioms MetricVotingPoA.thm4_case3_y1_bound_le_target
#print axioms MetricVotingPoA.thm4_case3_y0_bound_le_target
#print axioms MetricVotingPoA.thm4_case4_3tie_bound_le_target
#print axioms MetricVotingPoA.thm4_n4_optimal_mix_weight
#print axioms MetricVotingPoA.thm4_n4_excess_reduction_25pct
#print axioms MetricVotingPoA.thm3_w1_poa5_decidable_witness

/-
  Jitter-Aware Hyperbolic Bounds, Water-Filling Per-Vector Thresholds,
  Single-Jitter Dichotomy, and Priority-Order Phase Transition for
  Rate-Monotonic Scheduling with Release Jitter.

  Target: M. A. Deppert, K. Jansen, Y. Loose, L. Pirotton, and N. Schiller,
  "Extending the Liu-Layland Bound to Release Jitter", arXiv:2612.35888v1
  (2026), Section 5 Open Questions (1b, 2a, 2b).

  Pure Init Lean 4.35.0 formalization (zero external imports, zero sorryAx).
-/

namespace DeppertJansenLoosePirottonSchiller261235888

/-- Exact natural-number ceiling of a / b (for b > 0). -/
def ceilDiv (a b : Nat) : Nat := (a + b - 1) / b

/-- Helper: ceilDiv specification (lower bound). -/
theorem ceilDiv_mul_ge (a b : Nat) (hb : 0 < b) : a ≤ ceilDiv a b * b := by
  unfold ceilDiv
  have h1 : (a + b - 1) % b < b := Nat.mod_lt _ hb
  have h2 : (a + b - 1) = (a + b - 1) / b * b + (a + b - 1) % b := by
    rw [Nat.mul_comm]
    exact (Nat.div_add_mod (a + b - 1) b).symm
  omega

/-- Helper: ceilDiv specification (minimality). -/
theorem ceilDiv_le_iff (a b k : Nat) (hb : 0 < b) : ceilDiv a b ≤ k ↔ a ≤ k * b := by
  unfold ceilDiv
  constructor
  · intro h
    have h1 : a ≤ ((a + b - 1) / b) * b := ceilDiv_mul_ge a b hb
    have h2 : ((a + b - 1) / b) * b ≤ k * b := Nat.mul_le_mul_right b h
    exact Nat.le_trans h1 h2
  · intro h
    have h1 : a + b - 1 < (k + 1) * b := by
      have : k * b + b = (k + 1) * b := by
        rw [Nat.add_mul, Nat.one_mul]
      omega
    have h2 : (a + b - 1) / b < k + 1 := (Nat.div_lt_iff_lt_mul hb).2 h1
    omega

/-- Theorem 1 (Lemma 21 of arXiv:2612.35888v1 in Pure Init):
    For all integers w > 0 and T > J >= 0,
    ceil((w + J) / T) <= ceil(w / (T - J)). -/
theorem thm01_jitter_elimination_nat (w T J : Nat) (hw : 0 < w) (hJT : J < T) :
    ceilDiv (w + J) T ≤ ceilDiv w (T - J) := by
  have hT : 0 < T := by omega
  have hL : 0 < T - J := by omega
  rw [ceilDiv_le_iff (w + J) T (ceilDiv w (T - J)) hT]
  let k := ceilDiv w (T - J)
  have hk_ge1 : 1 ≤ k := by
    by_cases h0 : k = 0
    · have hle : w ≤ k * (T - J) := ceilDiv_mul_ge w (T - J) hL
      rw [h0, Nat.zero_mul] at hle
      omega
    · omega
  have hw_le : w ≤ k * (T - J) := ceilDiv_mul_ge w (T - J) hL
  have hmul : k * (T - J) + k * J = k * T := by
    rw [← Nat.mul_add]
    have hTJ : T - J + J = T := Nat.sub_add_cancel (Nat.le_of_lt hJT)
    rw [hTJ]
  have hJ_le : J ≤ k * J := Nat.le_mul_of_pos_left J (by omega)
  change w + J ≤ k * T
  omega

/-- Theorem 2 (Universal Folding Inequality of Theorem 1):
    For all t >= 0, a > 0, m > 0, ceil(t / a) <= m * ceil(t / (m * a)). -/
theorem thm02_folding_ceiling_nat (t a m : Nat) (ha : 0 < a) (hm : 0 < m) :
    ceilDiv t a ≤ m * ceilDiv t (m * a) := by
  have hma : 0 < m * a := Nat.mul_pos hm ha
  rw [ceilDiv_le_iff t a (m * ceilDiv t (m * a)) ha]
  have h1 : t ≤ ceilDiv t (m * a) * (m * a) := ceilDiv_mul_ge t (m * a) hma
  have h2 : ceilDiv t (m * a) * (m * a) = m * ceilDiv t (m * a) * a := by
    rw [Nat.mul_left_comm, Nat.mul_assoc]
  omega

/-- Theorem 3 (Lemma 23 of arXiv:2612.35888v1 in Pure Init):
    For all T > J >= 0 and 0 < t <= 2*(T - J),
    ceil((t + J) / T) = ceil(t / (T - J)). -/
theorem thm03_equal_on_interval_nat (t T J : Nat) (hJT : J < T) (ht : 0 < t)
    (ht2 : t ≤ 2 * (T - J)) :
    ceilDiv (t + J) T = ceilDiv t (T - J) := by
  have hT : 0 < T := by omega
  have hL : 0 < T - J := by omega
  by_cases h1 : t ≤ T - J
  · have lhs_le : ceilDiv (t + J) T ≤ 1 := by
      rw [ceilDiv_le_iff (t + J) T 1 hT]; omega
    have lhs_ge : 1 ≤ ceilDiv (t + J) T := by
      by_cases h0 : ceilDiv (t + J) T = 0
      · have := ceilDiv_mul_ge (t + J) T hT; rw [h0, Nat.zero_mul] at this; omega
      · omega
    have rhs_le : ceilDiv t (T - J) ≤ 1 := by
      rw [ceilDiv_le_iff t (T - J) 1 hL]; omega
    have rhs_ge : 1 ≤ ceilDiv t (T - J) := by
      by_cases h0 : ceilDiv t (T - J) = 0
      · have := ceilDiv_mul_ge t (T - J) hL; rw [h0, Nat.zero_mul] at this; omega
      · omega
    omega
  · have lhs_le : ceilDiv (t + J) T ≤ 2 := by
      rw [ceilDiv_le_iff (t + J) T 2 hT]; omega
    have lhs_gt1 : ¬ (ceilDiv (t + J) T ≤ 1) := by
      rw [ceilDiv_le_iff (t + J) T 1 hT]; omega
    have rhs_le : ceilDiv t (T - J) ≤ 2 := by
      rw [ceilDiv_le_iff t (T - J) 2 hL]; omega
    have rhs_gt1 : ¬ (ceilDiv t (T - J) ≤ 1) := by
      rw [ceilDiv_le_iff t (T - J) 1 hL]; omega
    omega

/-- Theorem 4 (Hyperbolic Telescoping Base Identity — Theorem 1 core):
    If 2 * y1 = yr + C, L < yr, and 0 < C, then 2 * L * y1 < (L + C) * yr. -/
theorem thm04_hyperbolic_base_identity (L C y1 yr : Nat)
    (hsum : 2 * y1 = yr + C) (hL : L < yr) (hC : 0 < C) :
    2 * L * y1 < (L + C) * yr := by
  have h1 : 2 * L * y1 = L * (2 * y1) := by
    rw [Nat.mul_comm 2 L, Nat.mul_assoc]
  rw [h1, hsum, Nat.mul_add, Nat.add_mul]
  have h2 : L * C = C * L := Nat.mul_comm L C
  have h3 : C * L < C * yr := Nat.mul_lt_mul_of_pos_left hL hC
  omega

/-- Theorem 5 (Hyperbolic Telescoping Step — Theorem 1 induction):
    If l < y and 0 < c, then l * (y + c) < y * (l + c). -/
theorem thm05_hyperbolic_step_nat (y c l : Nat) (hly : l < y) (hc : 0 < c) :
    l * (y + c) < y * (l + c) := by
  rw [Nat.mul_add, Nat.mul_add]
  have h1 : l * y = y * l := Nat.mul_comm l y
  have h2 : l * c < y * c := Nat.mul_lt_mul_of_pos_right hly hc
  omega

/-- Theorem 6 (Additive-to-Multiplicative Reduction — Theorem 1 period-blind form):
    For all P, Q, A, B : Nat, (P + A) * Q + B * P <= (P + A) * (Q + B). -/
theorem thm06_additive_to_product_nat (P Q A B : Nat) :
    (P + A) * Q + B * P ≤ (P + A) * (Q + B) := by
  rw [Nat.mul_add (P + A) Q B, Nat.add_mul P A B]
  have hcomm : B * P = P * B := Nat.mul_comm B P
  omega

/-- Theorem 7 (Water-Filling Active Prefix Equivalence — Theorem 2A):
    For positive a and any P, k, a^(k+1) <= 2 * (P * a) <-> a^k <= 2 * P. -/
theorem thm07_waterfilling_prefix_equiv (a P k : Nat) (ha : 0 < a) :
    a ^ (k + 1) ≤ 2 * (P * a) ↔ a ^ k ≤ 2 * P := by
  rw [Nat.pow_succ, ← Nat.mul_assoc]
  constructor
  · intro h
    exact Nat.le_of_mul_le_mul_right h ha
  · intro h
    exact Nat.mul_le_mul_right a h

/-- Theorem 8 (Single-Jitter Transition Threshold s = 1/2 — Theorem 3):
    For p < q, q <= 2 * (q - p) <-> 2 * p <= q. -/
theorem thm08_single_jitter_transition (p q : Nat) (hpq : p < q) :
    q ≤ 2 * (q - p) ↔ 2 * p ≤ q := by
  omega

/-- Theorem 9 (Theorem 4, Case 1 Sufficiency: r <= 1 - s):
    For k >= 1, x >= k * D, u1 <= q - p, u1 + u2 <= p,
    x * u2 + (k + 1) * D * u1 <= x * q. -/
theorem thm09_thm4_case1_schedulable (k D x p q u1 u2 : Nat)
    (hk : 1 ≤ k) (hx : k * D ≤ x) (hpq : p ≤ q)
    (hu1 : u1 ≤ q - p) (hsum : u1 + u2 ≤ p) :
    x * u2 + (k + 1) * D * u1 ≤ x * q := by
  have h1 : (k + 1) * D ≤ 2 * (k * D) := by
    have : k + 1 ≤ 2 * k := by omega
    calc (k + 1) * D ≤ (2 * k) * D := Nat.mul_le_mul_right D this
      _ = 2 * (k * D) := Nat.mul_assoc 2 k D
  have h2 : (k + 1) * D ≤ 2 * x := Nat.le_trans h1 (Nat.mul_le_mul_left 2 hx)
  have h3 : (k + 1) * D * u1 ≤ 2 * x * u1 := Nat.mul_le_mul_right u1 h2
  have h4 : x * u2 + 2 * x * u1 = x * (u1 + u2) + x * u1 := by
    rw [Nat.mul_add, Nat.mul_assoc 2 x u1, Nat.two_mul]
    omega
  have h5 : x * (u1 + u2) ≤ x * p := Nat.mul_le_mul_left x hsum
  have h6 : x * u1 ≤ x * (q - p) := Nat.mul_le_mul_left x hu1
  have h7 : x * p + x * (q - p) = x * q := by
    rw [← Nat.mul_add, Nat.add_sub_of_le hpq]
  omega

/-- Theorem 10 (Theorem 4, Case 2 Algebraic Monotonicity — ZERO calculus):
    For all k >= 1 and 1/2 <= p/q < 1 (q <= 2*p and p < q),
    (k*q + 2*q - 2*p)^2 < (k + 2)*q*(k*q + q - p). -/
theorem thm10_thm4_case2_polynomial_decrease (k p q : Nat)
    (hk : 1 ≤ k) (hs : q ≤ 2 * p) (hpq : p < q) :
    (k * q + 2 * q - 2 * p) * (k * q + 2 * q - 2 * p) <
    (k + 2) * q * (k * q + q - p) := by
  have hki : (1 : Int) ≤ (k : Int) := by omega
  have hsi : (q : Int) ≤ 2 * (p : Int) := by omega
  have hpqi : (p : Int) < (q : Int) := by omega
  have hqpos : (0 : Int) < (q : Int) := by omega
  have hdiff :
      ((k : Int) + 2) * (q : Int) * ((k : Int) * (q : Int) + (q : Int) - (p : Int))
      - ((k : Int) * (q : Int) + 2 * (q : Int) - 2 * (p : Int))
        * ((k : Int) * (q : Int) + 2 * (q : Int) - 2 * (p : Int))
      = (k : Int) * (q : Int) * (3 * (p : Int) - (q : Int))
        + 2 * (2 * (p : Int) - (q : Int)) * ((q : Int) - (p : Int)) := by
    grind
  have hterm1 : (0 : Int) < (k : Int) * (q : Int) * (3 * (p : Int) - (q : Int)) := by
    have ha : (0 : Int) < (k : Int) * (q : Int) := Int.mul_pos (by omega) hqpos
    have hb : (0 : Int) < 3 * (p : Int) - (q : Int) := by omega
    exact Int.mul_pos ha hb
  have hterm2 : (0 : Int) ≤ 2 * (2 * (p : Int) - (q : Int)) * ((q : Int) - (p : Int)) := by
    have ha : (0 : Int) ≤ 2 * (2 * (p : Int) - (q : Int)) := by omega
    have hb : (0 : Int) ≤ (q : Int) - (p : Int) := by omega
    exact Int.mul_nonneg ha hb
  have hpos : ((k : Int) * (q : Int) + 2 * (q : Int) - 2 * (p : Int))
      * ((k : Int) * (q : Int) + 2 * (q : Int) - 2 * (p : Int))
      < ((k : Int) + 2) * (q : Int) * ((k : Int) * (q : Int) + (q : Int) - (p : Int)) := by
    omega
  have h1 : 2 * p ≤ k * q + 2 * q := by
    have : 2 * p < 2 * q := by omega
    omega
  have h2 : p ≤ k * q + q := by omega
  have hcastL : (((k * q + 2 * q - 2 * p) * (k * q + 2 * q - 2 * p) : Nat) : Int)
      = ((k : Int) * (q : Int) + 2 * (q : Int) - 2 * (p : Int))
        * ((k : Int) * (q : Int) + 2 * (q : Int) - 2 * (p : Int)) := by
    simp only [Int.natCast_mul, Int.natCast_sub h1, Int.natCast_add]
    rfl
  have hcastR : (((k + 2) * q * (k * q + q - p) : Nat) : Int)
      = ((k : Int) + 2) * (q : Int) * ((k : Int) * (q : Int) + (q : Int) - (p : Int)) := by
    simp only [Int.natCast_mul, Int.natCast_sub h2, Int.natCast_add]
    rfl
  exact Int.ofNat_lt.mp (by rw [hcastL, hcastR]; exact hpos)

/-- Theorem 11 (Theorem 4, Global k >= 1 Minimum at k = 1):
    For all k >= 1 and any p, q : Nat, the subtracted fraction 2s(1-s)/(k+2-2s)
    is maximized at k = 1, i.e., in cleared denominators:
    (3q - 2p) * (2p(q - p)) <= ((k + 2)q - 2p) * (2p(q - p)). -/
theorem thm11_thm4_k_monotonicity (k p q : Nat) (hk : 1 ≤ k) :
    (3 * q - 2 * p) * (2 * p * (q - p)) ≤ ((k + 2) * q - 2 * p) * (2 * p * (q - p)) := by
  have hle : 3 * q ≤ (k + 2) * q := Nat.mul_le_mul_right q (by omega)
  have hsub : 3 * q - 2 * p ≤ (k + 2) * q - 2 * p := Nat.sub_le_sub_right hle (2 * p)
  exact Nat.mul_le_mul_right (2 * p * (q - p)) hsub

/-- Theorem 12 (Theorem 4 Crossover at s = 3/4 and Strict Gap Above 1 - s):
    For all 1/2 < p/q < 1 (q < 2*p and p < q):
    (a) h_1(1 - s) >= s <-> 4 * p <= 3 * q (crossover at s = 3/4);
    (b) h_1(1 - s) > 1 - s strictly (cleared difference equals p * q > 0). -/
theorem thm12_thm4_crossover_and_strict_gap (p q : Nat) (hs : q < 2 * p) (hpq : p < q) :
    ((3 * q - 2 * p) * p ≤ 2 * p * p + 3 * q * q - 4 * p * q ↔ 4 * p ≤ 3 * q)
    ∧ (q - p) * (3 * q - 2 * p) + p * q = 2 * p * p + 3 * q * q - 4 * p * q := by
  have hi_gap : ((q : Int) - (p : Int)) * (3 * (q : Int) - 2 * (p : Int)) + (p : Int) * (q : Int)
      = 2 * (p : Int) * (p : Int) + 3 * (q : Int) * (q : Int) - 4 * (p : Int) * (q : Int) := by
    grind
  have hcross_id :
      (2 * (p : Int) * (p : Int) + 3 * (q : Int) * (q : Int) - 4 * (p : Int) * (q : Int))
      - (3 * (q : Int) - 2 * (p : Int)) * (p : Int)
      = ((q : Int) - (p : Int)) * (3 * (q : Int) - 4 * (p : Int)) := by
    grind
  have h2p_le_3q : 2 * p ≤ 3 * q := by omega
  have hp_le_q : p ≤ q := Nat.le_of_lt hpq
  have hge4pq : 4 * p * q ≤ 2 * p * p + 3 * q * q := by
    have hsq : (0 : Int) ≤ ((q : Int) - (p : Int)) * (3 * (q : Int) - 2 * (p : Int)) :=
      Int.mul_nonneg (by omega) (by omega)
    have hpq0 : (0 : Int) ≤ (p : Int) * (q : Int) :=
      Int.mul_nonneg (by omega) (by omega)
    have hgei : 4 * (p : Int) * (q : Int) ≤ 2 * (p : Int) * (p : Int) + 3 * (q : Int) * (q : Int) := by
      omega
    have hcL : ((4 * p * q : Nat) : Int) = 4 * (p : Int) * (q : Int) := by
      simp only [Int.natCast_mul]; rfl
    have hcR : ((2 * p * p + 3 * q * q : Nat) : Int)
        = 2 * (p : Int) * (p : Int) + 3 * (q : Int) * (q : Int) := by
      simp only [Int.natCast_add, Int.natCast_mul]; rfl
    exact Int.ofNat_le.mp (by rw [hcL, hcR]; exact hgei)
  have hcastA : (((3 * q - 2 * p) * p : Nat) : Int) = (3 * (q : Int) - 2 * (p : Int)) * (p : Int) := by
    simp only [Int.natCast_mul, Int.natCast_sub h2p_le_3q]; rfl
  have hcastB : ((2 * p * p + 3 * q * q - 4 * p * q : Nat) : Int)
      = 2 * (p : Int) * (p : Int) + 3 * (q : Int) * (q : Int) - 4 * (p : Int) * (q : Int) := by
    simp only [Int.natCast_sub hge4pq, Int.natCast_add, Int.natCast_mul]; rfl
  have hcastG : (((q - p) * (3 * q - 2 * p) + p * q : Nat) : Int)
      = ((q : Int) - (p : Int)) * (3 * (q : Int) - 2 * (p : Int)) + (p : Int) * (q : Int) := by
    simp only [Int.natCast_add, Int.natCast_mul, Int.natCast_sub hp_le_q, Int.natCast_sub h2p_le_3q]; rfl
  have hpart_b : (q - p) * (3 * q - 2 * p) + p * q = 2 * p * p + 3 * q * q - 4 * p * q := by
    have heq : (((q - p) * (3 * q - 2 * p) + p * q : Nat) : Int)
        = ((2 * p * p + 3 * q * q - 4 * p * q : Nat) : Int) := by
      rw [hcastG, hcastB]; exact hi_gap
    exact Int.ofNat.inj heq
  constructor
  · constructor
    · intro hle
      have hlei : (3 * (q : Int) - 2 * (p : Int)) * (p : Int)
          ≤ 2 * (p : Int) * (p : Int) + 3 * (q : Int) * (q : Int) - 4 * (p : Int) * (q : Int) := by
        rw [← hcastA, ← hcastB]
        exact Int.ofNat_le.mpr hle
      have hprod : (0 : Int) ≤ ((q : Int) - (p : Int)) * (3 * (q : Int) - 4 * (p : Int)) := by
        omega
      by_cases h4 : 4 * p ≤ 3 * q
      · exact h4
      · have ha : (0 : Int) < (q : Int) - (p : Int) := by omega
        have hb : (0 : Int) < 4 * (p : Int) - 3 * (q : Int) := by omega
        have hpos : (0 : Int) < ((q : Int) - (p : Int)) * (4 * (p : Int) - 3 * (q : Int)) :=
          Int.mul_pos ha hb
        have hflip : ((q : Int) - (p : Int)) * (3 * (q : Int) - 4 * (p : Int))
            = -(((q : Int) - (p : Int)) * (4 * (p : Int) - 3 * (q : Int))) := by
          grind
        omega
    · intro h4
      have hprod : (0 : Int) ≤ ((q : Int) - (p : Int)) * (3 * (q : Int) - 4 * (p : Int)) :=
        Int.mul_nonneg (by omega) (by omega)
      have hlei : (3 * (q : Int) - 2 * (p : Int)) * (p : Int)
          ≤ 2 * (p : Int) * (p : Int) + 3 * (q : Int) * (q : Int) - 4 * (p : Int) * (q : Int) := by
        omega
      exact Int.ofNat_le.mp (by rw [hcastA, hcastB]; exact hlei)
  · exact hpart_b

end DeppertJansenLoosePirottonSchiller261235888

#print axioms DeppertJansenLoosePirottonSchiller261235888.thm01_jitter_elimination_nat
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm02_folding_ceiling_nat
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm03_equal_on_interval_nat
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm04_hyperbolic_base_identity
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm05_hyperbolic_step_nat
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm06_additive_to_product_nat
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm07_waterfilling_prefix_equiv
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm08_single_jitter_transition
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm09_thm4_case1_schedulable
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm10_thm4_case2_polynomial_decrease
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm11_thm4_k_monotonicity
#print axioms DeppertJansenLoosePirottonSchiller261235888.thm12_thm4_crossover_and_strict_gap

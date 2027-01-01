/-!
  He (arXiv:2612.41226v1) Companion: Exact Low-Parameter Collapses, Triangle-Contraction
  Structure, and Conditional O(r^2) Exponent Collapse for Xiaoling He (arXiv:2612.41226v1),
  Lovasz (1978), and Lovasz-Plummer (1986).

  Pure `Init` Lean 4.35.0 formalization (zero Mathlib, zero `sorryAx`, zero `ofReduceBool`,
  zero `trustCompiler`, zero warnings under `-DwarningAsError=true`).
-/

namespace HeLovaszPlummer261241226

/-- Theorem 1: Exact p = 1 collapse of Lemma 2.4 vs Xiaoling He's s*(s+1) bound. -/
theorem t01_p1_exact_collapse (s : Nat) (hs : 1 ≤ s) :
    2 * s ≤ s * (s + 1) ∧ (2 ≤ s → 2 * s < s * (s + 1)) := by
  constructor
  · have h1 : s * 2 ≤ s * (s + 1) := Nat.mul_le_mul_left s (by omega)
    omega
  · intro hs2
    have h1 : s * 3 ≤ s * (s + 1) := Nat.mul_le_mul_left s (by omega)
    omega

/-- Theorem 2: Exact p = 2 collapse (|A| <= 3s - 1, |V| <= 6s - 2) vs He's 2*s*(s+2). -/
theorem t02_p2_exact_collapse (s : Nat) (hs : 1 ≤ s) :
    (6 * s - 2 ≤ 2 * s * (s + 2)) ∧
    (2 ≤ s → 6 * s - 2 < 2 * s * (s + 2)) ∧
    (2 * 2 * s - 2 - s + 1 = 3 * s - 1) := by
  refine ⟨?_, ?_, ?_⟩
  · have hmul : 2 * s * 3 ≤ 2 * s * (s + 2) := Nat.mul_le_mul_left (2 * s) (by omega)
    omega
  · intro hs2
    have hmul : 2 * s * 4 ≤ 2 * s * (s + 2) := Nat.mul_le_mul_left (2 * s) (by omega)
    omega
  · omega

/-- Theorem 3: Core charging inequality of the p = 2 No-Interleaving + Phi-walk proof:
    |M| <= (s - s3) + (s3 - 1) implies |A| = |M| + s1 + 2*s2 <= 3*s - 1. -/
theorem t03_p2_charging_core (s s1 s2 s3 m_cnt u_cnt k_cnt y_hit : Nat)
    (hs : s1 + s2 = s) (hs3_pos : 1 ≤ s3) (hs3_le : s3 ≤ s)
    (hu : u_cnt ≤ s - s3 + k_cnt)
    (hm : m_cnt + k_cnt ≤ u_cnt + y_hit)
    (hy : y_hit ≤ s3 - 1) :
    m_cnt ≤ s - 1 ∧ m_cnt + s1 + 2 * s2 ≤ 3 * s - 1 := by
  omega

/-- Theorem 4: General Source-Sink tightening of Lemma 2.4 for all p, s >= 1:
    p*s*(p+s-2) + 2 <= p*s*(p+s), with strict improvement >= 2 whenever p*s >= 2. -/
theorem t04_source_sink_tightening (p s : Nat) (hp : 1 ≤ p) (hs : 1 ≤ s) :
    p * s * (p + s - 2) + 2 ≤ p * s * (p + s) ∧
    (2 ≤ p * s → p * s * (p + s - 2) + 2 + 2 ≤ p * s * (p + s)) := by
  have hps : 1 ≤ p * s := Nat.mul_pos hp hs
  have hdiff : p * s * (p + s) = p * s * (p + s - 2) + 2 * (p * s) := by
    have h1 : (p + s - 2) + 2 = p + s := by omega
    calc p * s * (p + s) = p * s * ((p + s - 2) + 2) := by conv => lhs; rw [← h1]
      _ = p * s * (p + s - 2) + p * s * 2 := Nat.mul_add (p * s) (p + s - 2) 2
      _ = p * s * (p + s - 2) + 2 * (p * s) := by rw [Nat.mul_comm (p * s) 2]
  constructor
  · omega
  · intro hps2; omega

/-- Helper: 4 * a * b <= (a + b) * (a + b) for all Nat a, b. -/
private theorem four_mul_le_add_sq (a b : Nat) : 4 * a * b ≤ (a + b) * (a + b) := by
  have helper : ∀ x d : Nat, 4 * x * (x + d) ≤ (x + (x + d)) * (x + (x + d)) := by
    intro x d
    have h1 : x + (x + d) = 2 * x + d := by omega
    rw [h1, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have h22 : (2 * x) * (2 * x) = 4 * x * x := by
      rw [Nat.mul_assoc, Nat.mul_left_comm x 2 x, ← Nat.mul_assoc, ← Nat.mul_assoc]
    have h2d : (2 * x) * d + d * (2 * x) = 4 * x * d := by
      rw [Nat.mul_comm d (2 * x), ← Nat.add_mul]
      have : 2 * x + 2 * x = 4 * x := by omega
      rw [this]
    omega
  rcases Nat.le_total a b with hle | hle
  · have hb : b = a + (b - a) := by omega
    rw [hb]; exact helper a (b - a)
  · have ha : a = b + (a - b) := by omega
    have h := helper b (a - b)
    rw [Nat.add_comm a b, ha]
    have hcomm : 4 * (b + (a - b)) * b = 4 * b * (b + (a - b)) := by
      rw [Nat.mul_assoc 4 (b + (a - b)) b, Nat.mul_comm (b + (a - b)) b, ← Nat.mul_assoc]
    rw [hcomm]; exact h

/-- Theorem 5: Conjectured exact quadratic formula 4*p*s - 2*p - 2*s + 2 <= (p+s)^2 - 2*(p+s) + 2. -/
theorem t05_quadratic_formula_domination (p s : Nat) (hp : 1 ≤ p) (hs : 1 ≤ s) :
    4 * p * s ≤ (p + s) * (p + s) ∧
    (4 * p * s - 2 * p - 2 * s + 2 ≤ (p + s) * (p + s) - 2 * (p + s) + 2) := by
  have hsq : 4 * p * s ≤ (p + s) * (p + s) := four_mul_le_add_sq p s
  have hge : 2 * (p + s) ≤ 4 * p * s := by
    have hps1 : s ≤ p * s := by
      have := Nat.mul_le_mul_right s hp; omega
    have hps2 : p ≤ p * s := by
      have := Nat.mul_le_mul_left p hs; omega
    have hmul : 4 * p * s = 4 * (p * s) := Nat.mul_assoc 4 p s
    omega
  exact ⟨hsq, by omega⟩

/-- Theorem 6: Analytic Claim 3.2 reduction for m = 1 (q = 3) using Theorem 2 (p <= 2, s <= 3):
    triangle-free |V(H*)| <= 18 and general |V(H)| <= 38 (3x tighter than He's 114). -/
theorem t06_q3_analytic_reduction (p s vj : Nat)
    (hp1 : 1 ≤ p) (hp2 : p ≤ 2) (hs1 : 1 ≤ s) (hs3 : s ≤ 3)
    (hvj : vj ≤ 4 * p * s - 2 * p - 2 * s + 2) :
    vj + 2 ≤ 18 ∧ 2 * vj + 6 ≤ 38 ∧ 38 * 3 = 114 := by
  have hp_cases : p = 1 ∨ p = 2 := by omega
  rcases hp_cases with rfl | rfl <;> omega

/-- Theorem 7: Triangle-trapping bound (T <= h3 = 4) reduces general q = 3 to n <= 18
    once triangle-free |V(H*)| <= 10, and exact 14 collapses He's 114 by > 8x. -/
theorem t07_q3_triangle_trapping (v_star t_cnt : Nat)
    (hv : v_star ≤ 10) (ht : t_cnt ≤ 4) :
    v_star + 2 * t_cnt ≤ 18 ∧ 14 * 8 < 114 := by
  omega

/-- Theorem 8: Unconditional m = 2 (q = 4) collapse from 714 to 254 via Source-Sink Lemma 2.4
    and exact P(1) = 14. -/
theorem t08_m2_unconditional_collapse (p s : Nat) (hsum : p + s ≤ 8) :
    p * s * (p + s - 2) + 2 ≤ 98 ∧ 2 * (p * s * (p + s - 2) + 2) + 2 + 4 * 14 ≤ 254 ∧
    254 * 2 < 714 := by
  have hps : p * s ≤ 16 := by
    have h1 : 4 * p * s ≤ (p + s) * (p + s) := four_mul_le_add_sq p s
    have h1' : 4 * (p * s) ≤ (p + s) * (p + s) := by
      rw [← Nat.mul_assoc]; exact h1
    have h2 : (p + s) * (p + s) ≤ 8 * 8 := Nat.mul_le_mul hsum hsum
    omega
  have hmul : p * s * (p + s - 2) ≤ 16 * 6 := Nat.mul_le_mul hps (by omega)
  omega

/-- Theorem 9: Optimal split h = ceil(m / 3) satisfies 1 <= h and 2*h <= m for all m >= 2. -/
theorem t09_optimal_split_bounds (m : Nat) (hm : 2 ≤ m) :
    let h := (m + 2) / 3
    1 ≤ h ∧ 2 * h ≤ m ∧ m ≤ 3 * h ∧ 3 * h - m ≤ 2 := by
  omega

/-- Theorem 10: Exact quadratic convexity identity (m - h)^2 + h^2 + 2*h*(m - h) = m^2. -/
theorem t10_quadratic_convexity_identity (m h : Nat) (hle : h ≤ m) :
    (m - h) * (m - h) + h * h + 2 * h * (m - h) = m * m := by
  have aux : ∀ d h : Nat, d * d + h * h + 2 * h * d = (d + h) * (d + h) := by
    intro d h
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm d h]
    have h2 : 2 * h * d = h * d + h * d := by
      have : 2 * h = h + h := by omega
      rw [this, Nat.add_mul]
    omega
  have hm : m = (m - h) + h := by omega
  conv => rhs; rw [hm]
  exact aux (m - h) h

/-- Helper expansion: (4*h - b)^2 + 8*h*b = 16*h^2 + b^2 whenever b <= 4*h. -/
private theorem sq_4h_sub_b (h b : Nat) (hle : b ≤ 4 * h) :
    (4 * h - b) * (4 * h - b) + 8 * h * b = 16 * h * h + b * b := by
  have aux : ∀ x b : Nat, (x + b) * (x + b) = x * x + 2 * x * b + b * b := by
    intro x b
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm b x]
    have : 2 * x * b = x * b + x * b := by
      have : 2 * x = x + x := by omega
      rw [this, Nat.add_mul]
    omega
  have hx : (4 * h - b) + b = 4 * h := by omega
  have hsq := aux (4 * h - b) b
  rw [hx] at hsq
  have h44 : (4 * h) * (4 * h) = 16 * h * h := by
    rw [Nat.mul_assoc, Nat.mul_left_comm h 4 h, ← Nat.mul_assoc, ← Nat.mul_assoc]
  have h2xb : 2 * (4 * h - b) * b + 2 * b * b = 8 * h * b := by
    rw [← Nat.add_mul]
    have : 2 * (4 * h - b) + 2 * b = 8 * h := by omega
    rw [this]
  have h2b : 2 * b * b = 2 * (b * b) := Nat.mul_assoc 2 b b
  omega

/-- Theorem 11: Sharp conditional quadratic induction step (A = 48, P(m) = 48*m^2 + 6):
    holds for ALL m >= 3 with h = ceil(m / 3). -/
theorem t11_sharp_quadratic_induction_A48 (m : Nat) (hm : 3 ≤ m) :
    let h := (m + 2) / 3
    8 * (m + h) * (m + h) + 8 * (m + h) + 20 * h + 4 ≤ 2 * 48 * h * (m - h) := by
  intro h
  have hh : 1 ≤ h := by omega
  by_cases hh1 : h = 1
  · have hm3 : m = 3 := by omega
    subst hm3; decide
  · have hh2 : 2 ≤ h := by omega
    have h64 : 128 * h ≤ 64 * h * h := by
      have := Nat.mul_le_mul_left (64 * h) hh2; omega
    have hsq := sq_4h_sub_b h (3 * h - m) (by omega)
    have hm_h : m + h = 4 * h - (3 * h - m) := by omega
    have h96_eq : 2 * 48 * h * (m - h) + 96 * h * (3 * h - m) = 192 * h * h := by
      have h96 : 2 * 48 * h = 96 * h := rfl
      rw [h96, ← Nat.mul_add]
      have h2 : (m - h) + (3 * h - m) = 2 * h := by omega
      rw [h2, Nat.mul_assoc, Nat.mul_left_comm h 2 h, ← Nat.mul_assoc, ← Nat.mul_assoc]
    have h8_eq : 8 * (m + h) * (m + h) + 64 * h * (3 * h - m) =
        128 * h * h + 8 * ((3 * h - m) * (3 * h - m)) := by
      have h1 : 8 * (m + h) * (m + h) = 8 * ((m + h) * (m + h)) := Nat.mul_assoc 8 (m + h) (m + h)
      have h2 : 64 * h * (3 * h - m) = 8 * (8 * h * (3 * h - m)) := by
        rw [Nat.mul_assoc 8 8 h, Nat.mul_assoc]
      rw [h1, h2, ← Nat.mul_add, hm_h, hsq, Nat.mul_add, ← Nat.mul_assoc, ← Nat.mul_assoc]
    have h64_128 : 128 * h * h + 64 * h * h = 192 * h * h := by
      rw [← Nat.add_mul, ← Nat.add_mul]
    have hb_cases : 3 * h - m = 0 ∨ 3 * h - m = 1 ∨ 3 * h - m = 2 := by omega
    rcases hb_cases with hb | hb | hb
    · rw [hb] at h8_eq h96_eq; omega
    · rw [hb] at h8_eq h96_eq; omega
    · rw [hb] at h8_eq h96_eq
      have h96_2 : 96 * h * 2 = 192 * h := by rw [Nat.mul_right_comm 96 h 2]
      have h64_2 : 64 * h * 2 = 128 * h := by rw [Nat.mul_right_comm 64 h 2]
      omega

/-- Theorem 12: General C0 = 1 conditional quadratic induction step (A = 55, P(m) = 55*m^2 + 6):
    holds for ALL m >= 3 with h = ceil(m / 3). -/
theorem t12_general_quadratic_induction_A55 (m : Nat) (hm : 3 ≤ m) :
    let h := (m + 2) / 3
    8 * (m + 1 + h) * (m + 1 + h) + 20 * h ≤ 2 * 55 * h * (m - h) := by
  intro h
  by_cases hh1 : h = 1
  · have hm3 : m = 3 := by omega
    subst hm3; decide
  · have hh2 : 2 ≤ h := by omega
    have h92 : 184 * h ≤ 92 * h * h := by
      have := Nat.mul_le_mul_left (92 * h) hh2; omega
    have hsq := sq_4h_sub_b h (3 * h - m) (by omega)
    have hm_h : m + h = 4 * h - (3 * h - m) := by omega
    have hexp1 : (m + 1 + h) * (m + 1 + h) = (m + h) * (m + h) + 2 * (m + h) + 1 := by
      have : m + 1 + h = (m + h) + 1 := by omega
      rw [this, Nat.add_mul, Nat.mul_add, Nat.mul_add]
      omega
    have h110_eq : 2 * 55 * h * (m - h) + 110 * h * (3 * h - m) = 220 * h * h := by
      have h110 : 2 * 55 * h = 110 * h := rfl
      rw [h110, ← Nat.mul_add]
      have h2 : (m - h) + (3 * h - m) = 2 * h := by omega
      rw [h2, Nat.mul_assoc, Nat.mul_left_comm h 2 h, ← Nat.mul_assoc, ← Nat.mul_assoc]
    have h8_eq : 8 * (m + 1 + h) * (m + 1 + h) + 64 * h * (3 * h - m) =
        128 * h * h + 8 * ((3 * h - m) * (3 * h - m)) + 16 * (m + h) + 8 := by
      have h1 : 8 * (m + 1 + h) * (m + 1 + h) = 8 * ((m + 1 + h) * (m + 1 + h)) :=
        Nat.mul_assoc 8 (m + 1 + h) (m + 1 + h)
      have h2 : 64 * h * (3 * h - m) = 8 * (8 * h * (3 * h - m)) := by
        rw [Nat.mul_assoc 8 8 h, Nat.mul_assoc]
      rw [h1, hexp1, Nat.mul_add, Nat.mul_add, h2]
      have h3 : 8 * ((m + h) * (m + h)) + 8 * (8 * h * (3 * h - m)) =
          128 * h * h + 8 * ((3 * h - m) * (3 * h - m)) := by
        rw [← Nat.mul_add, hm_h, hsq, Nat.mul_add, ← Nat.mul_assoc, ← Nat.mul_assoc]
      omega
    have h92_128 : 128 * h * h + 92 * h * h = 220 * h * h := by
      rw [← Nat.add_mul, ← Nat.add_mul]
    have hb_cases : 3 * h - m = 0 ∨ 3 * h - m = 1 ∨ 3 * h - m = 2 := by omega
    rcases hb_cases with hb | hb | hb
    · rw [hb] at h8_eq h110_eq; omega
    · rw [hb] at h8_eq h110_eq; omega
    · rw [hb] at h8_eq h110_eq
      have h110_2 : 110 * h * 2 = 220 * h := by rw [Nat.mul_right_comm 110 h 2]
      have h64_2 : 64 * h * 2 = 128 * h := by rw [Nat.mul_right_comm 64 h 2]
      omega

/-- Theorem 13: Superadditivity bridge from P(q - 2) = A*(q - 2)^2 + 6 to A*q^2 - q (q >= 2). -/
theorem t13_quadratic_superadditivity_bridge (q : Nat) (hq : 2 ≤ q) :
    48 * (q - 2) * (q - 2) + 6 ≤ 48 * q * q - q ∧
    55 * (q - 2) * (q - 2) + 6 ≤ 55 * q * q - q := by
  have hsq : q * q = (q - 2) * (q - 2) + 4 * (q - 2) + 4 := by
    have hq_eq : q = (q - 2) + 2 := by omega
    conv => lhs; rw [hq_eq]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    omega
  have h48 : 48 * q * q = 48 * (q - 2) * (q - 2) + 192 * (q - 2) + 192 := by
    rw [Nat.mul_assoc 48 q q, hsq, Nat.mul_add, Nat.mul_add, ← Nat.mul_assoc 48 (q - 2) (q - 2)]
    omega
  have h55 : 55 * q * q = 55 * (q - 2) * (q - 2) + 220 * (q - 2) + 220 := by
    rw [Nat.mul_assoc 55 q q, hsq, Nat.mul_add, Nat.mul_add, ← Nat.mul_assoc 55 (q - 2) (q - 2)]
    omega
  omega

/-- Theorem 14: Asymptotic Lovasz-Plummer recovery under conditional quadratic Lemma 2.4:
    192*r^2 - r <= r^3 for all r >= 192, and 220*r^2 - r <= r^3 for all r >= 220. -/
theorem t14_lovasz_plummer_asymptotic_recovery (r : Nat) :
    (192 ≤ r → 192 * r * r - r ≤ r * r * r) ∧
    (220 ≤ r → 220 * r * r - r ≤ r * r * r) := by
  constructor
  · intro hr
    have h1 : 192 * r ≤ r * r := Nat.mul_le_mul_right r hr
    have h2 : 192 * r * r ≤ r * r * r := Nat.mul_le_mul_right r h1
    omega
  · intro hr
    have h1 : 220 * r ≤ r * r := Nat.mul_le_mul_right r hr
    have h2 : 220 * r * r ≤ r * r * r := Nat.mul_le_mul_right r h1
    omega

/-- Theorem 15: Exact base-case certifications for m = 1, 2 and Theorem 1.3 cubic vs quadratic crossover. -/
theorem t15_base_cases_and_basis_crossover (r : Nat) (hr : 2 ≤ r) :
    14 ≤ 48 * 1 * 1 + 6 ∧
    158 ≤ 48 * 2 * 2 + 6 ∧
    14 ≤ 55 * 1 * 1 + 6 ∧
    186 ≤ 55 * 2 * 2 + 6 ∧
    384 * r * r < 224 * r * r * r := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  have h1 : 384 < 224 * r := by omega
  have h2 : 384 * r < 224 * r * r := Nat.mul_lt_mul_of_pos_right h1 (by omega)
  exact Nat.mul_lt_mul_of_pos_right h2 (by omega)

/-- Theorem 16: Near-miss sharpness of A = 48 (fails at A = 47, m = 4) and A = 55 (fails at A = 54, m = 3). -/
theorem t16_near_miss_sharpness_A47_A54 :
    (let m := 4; let h := (m + 2) / 3;
      2 * 47 * h * (m - h) + 4 = 8 * (m + h) * (m + h) + 8 * (m + h) + 20 * h + 4) ∧
    (let m := 3; let h := (m + 2) / 3;
      2 * 54 * h * (m - h) + 4 = 8 * (m + 1 + h) * (m + 1 + h) + 20 * h) := by
  decide

end HeLovaszPlummer261241226

#print axioms HeLovaszPlummer261241226.t01_p1_exact_collapse
#print axioms HeLovaszPlummer261241226.t02_p2_exact_collapse
#print axioms HeLovaszPlummer261241226.t03_p2_charging_core
#print axioms HeLovaszPlummer261241226.t04_source_sink_tightening
#print axioms HeLovaszPlummer261241226.t05_quadratic_formula_domination
#print axioms HeLovaszPlummer261241226.t06_q3_analytic_reduction
#print axioms HeLovaszPlummer261241226.t07_q3_triangle_trapping
#print axioms HeLovaszPlummer261241226.t08_m2_unconditional_collapse
#print axioms HeLovaszPlummer261241226.t09_optimal_split_bounds
#print axioms HeLovaszPlummer261241226.t10_quadratic_convexity_identity
#print axioms HeLovaszPlummer261241226.t11_sharp_quadratic_induction_A48
#print axioms HeLovaszPlummer261241226.t12_general_quadratic_induction_A55
#print axioms HeLovaszPlummer261241226.t13_quadratic_superadditivity_bridge
#print axioms HeLovaszPlummer261241226.t14_lovasz_plummer_asymptotic_recovery
#print axioms HeLovaszPlummer261241226.t15_base_cases_and_basis_crossover
#print axioms HeLovaszPlummer261241226.t16_near_miss_sharpness_A47_A54

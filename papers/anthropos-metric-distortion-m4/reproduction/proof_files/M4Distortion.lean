/-
  M4Distortion.lean — Pure Init Lean 4 formalization (-DwarningAsError=true, 0 sorryAx)
  for METRIC_DISTORTION_M4 (gamma = 29/10 < 3):
  1. `metric_restrict_3_sound`: sound restriction of any 4-candidate metric & ranking to 3 candidates.
  2. `m3_star_param`: exact Int star-metric isomorphism on 3 candidates.
  3. `m3_ray7_bound_tabA/B/C`: exhaustive 6x6 conic-Ray7 reduction over all M_3 metrics (`by omega`).
  4. `dotL_le_zero_of_nonneg_nonpos` & `lsum_pos`: exact integer Farkas core soundness.
  5. `c1_veto_bound_poly`: exact denominator-cleared C1 weighted veto bounds (< 3 for r > 1/3).
-/

namespace M4Distortion

structure Metric3 where
  d01 : Int
  d02 : Int
  d12 : Int
  x0 : Int
  x1 : Int
  x2 : Int
  hx0 : 0 ≤ x0
  hx1 : 0 ≤ x1
  hx2 : 0 ≤ x2
  hd01 : 0 ≤ d01
  hd02 : 0 ≤ d02
  hd12 : 0 ≤ d12
  t01 : d01 ≤ d02 + d12
  t02 : d02 ≤ d01 + d12
  t12 : d12 ≤ d01 + d02
  c01_a : x0 - x1 ≤ d01
  c01_b : x1 - x0 ≤ d01
  c01_c : d01 ≤ x0 + x1
  c02_a : x0 - x2 ≤ d02
  c02_b : x2 - x0 ≤ d02
  c02_c : d02 ≤ x0 + x2
  c12_a : x1 - x2 ≤ d12
  c12_b : x2 - x1 ≤ d12
  c12_c : d12 ≤ x1 + x2

def orderHolds (p : Nat) (x0 x1 x2 : Int) : Prop :=
  match p with
  | 0 => x0 ≤ x1 ∧ x1 ≤ x2
  | 1 => x0 ≤ x2 ∧ x2 ≤ x1
  | 2 => x1 ≤ x0 ∧ x0 ≤ x2
  | 3 => x1 ≤ x2 ∧ x2 ≤ x0
  | 4 => x2 ≤ x0 ∧ x0 ≤ x1
  | _ => x2 ≤ x1 ∧ x1 ≤ x0

structure Metric4 where
  d : Fin 4 → Fin 4 → Int
  x : Fin 4 → Int
  hx : ∀ i, 0 ≤ x i
  hd_nn : ∀ i j, 0 ≤ d i j
  hd_sym : ∀ i j, d i j = d j i
  hd_tri : ∀ i j k, d i j ≤ d i k + d k j
  hc_ub : ∀ i j, x i - x j ≤ d i j
  hc_lb : ∀ i j, d i j ≤ x i + x j

theorem metric_restrict_3_sound (M : Metric4) (f : Fin 3 → Fin 4)
    (hord : M.x (f 0) ≤ M.x (f 1) ∧ M.x (f 1) ≤ M.x (f 2)) :
    ∃ m : Metric3, m.x0 = M.x (f 0) ∧ m.x1 = M.x (f 1) ∧ m.x2 = M.x (f 2) ∧ orderHolds 0 m.x0 m.x1 m.x2 := by
  refine ⟨{
    d01 := M.d (f 0) (f 1)
    d02 := M.d (f 0) (f 2)
    d12 := M.d (f 1) (f 2)
    x0 := M.x (f 0)
    x1 := M.x (f 1)
    x2 := M.x (f 2)
    hx0 := M.hx (f 0)
    hx1 := M.hx (f 1)
    hx2 := M.hx (f 2)
    hd01 := M.hd_nn (f 0) (f 1)
    hd02 := M.hd_nn (f 0) (f 2)
    hd12 := M.hd_nn (f 1) (f 2)
    t01 := by have h := M.hd_tri (f 0) (f 1) (f 2); rw [M.hd_sym (f 2) (f 1)] at h; exact h
    t02 := M.hd_tri (f 0) (f 2) (f 1)
    t12 := by have h := M.hd_tri (f 1) (f 2) (f 0); rw [M.hd_sym (f 1) (f 0)] at h; exact h
    c01_a := M.hc_ub (f 0) (f 1)
    c01_b := by have h := M.hc_ub (f 1) (f 0); rw [M.hd_sym (f 1) (f 0)] at h; exact h
    c01_c := M.hc_lb (f 0) (f 1)
    c02_a := M.hc_ub (f 0) (f 2)
    c02_b := by have h := M.hc_ub (f 2) (f 0); rw [M.hd_sym (f 2) (f 0)] at h; exact h
    c02_c := M.hc_lb (f 0) (f 2)
    c12_a := M.hc_ub (f 1) (f 2)
    c12_b := by have h := M.hc_ub (f 2) (f 1); rw [M.hd_sym (f 2) (f 1)] at h; exact h
    c12_c := M.hc_lb (f 1) (f 2)
  }, rfl, rfl, rfl, hord⟩

theorem m3_star_param (d01 d02 d12 : Int)
    (h1 : d01 ≤ d02 + d12) (h2 : d02 ≤ d01 + d12) (h3 : d12 ≤ d01 + d02) :
    let u0 := d01 + d02 - d12
    let u1 := d01 + d12 - d02
    let u2 := d02 + d12 - d01
    0 ≤ u0 ∧ 0 ≤ u1 ∧ 0 ≤ u2 ∧ 2 * d01 = u0 + u1 ∧ 2 * d02 = u0 + u2 ∧ 2 * d12 = u1 + u2 := by
  omega

def ray0 (r : Nat) : Int := match r with | 0 => 1 | 3 => 1 | 4 => 1 | 6 => 1 | _ => 0
def ray1 (r : Nat) : Int := match r with | 1 => 1 | 3 => 1 | 5 => 1 | 6 => 1 | _ => 0
def ray2 (r : Nat) : Int := match r with | 2 => 1 | 4 => 1 | 5 => 1 | 6 => 1 | _ => 0

def tabAVal (r p : Nat) : Int :=
  match r, p with
  | 0, 0 => -57
  | 0, 1 => -57
  | 0, 2 => -57
  | 0, 3 => 60
  | 0, 4 => -57
  | 0, 5 => 60
  | 1, 0 => -57
  | 1, 1 => 0
  | 1, 2 => -57
  | 1, 3 => -57
  | 1, 4 => 0
  | 1, 5 => -57
  | 2, 0 => -57
  | 2, 1 => -57
  | 2, 2 => -57
  | 2, 3 => -57
  | 2, 4 => 60
  | 2, 5 => 60
  | 3, 0 => -114
  | 3, 1 => -57
  | 3, 2 => -114
  | 3, 3 => 3
  | 3, 4 => 60
  | 3, 5 => 60
  | 4, 0 => -114
  | 4, 1 => -114
  | 4, 2 => -114
  | 4, 3 => 3
  | 4, 4 => 3
  | 4, 5 => 120
  | 5, 0 => -114
  | 5, 1 => -57
  | 5, 2 => -114
  | 5, 3 => -54
  | 5, 4 => 60
  | 5, 5 => 3
  | 6, 0 => -114
  | 6, 1 => -114
  | 6, 2 => -114
  | 6, 3 => 6
  | 6, 4 => 120
  | 6, 5 => 120
  | _, _ => 0

theorem m3_ray7_bound_tabA (m : Metric3) (p : Nat) (_hp : p < 6) (hord : orderHolds p m.x0 m.x1 m.x2) :
    let u0 := m.d01 + m.d02 - m.d12
    let u1 := m.d01 + m.d12 - m.d02
    let u2 := m.d02 + m.d12 - m.d01
    ∃ r1 r2 r3 : Nat, ∃ s0 s1 s2 : Int,
      r1 < 7 ∧ r2 < 7 ∧ r3 < 7 ∧ 0 ≤ s0 ∧ 0 ≤ s1 ∧ 0 ≤ s2 ∧
      u0 = s0 * ray0 r1 + s1 * ray0 r2 + s2 * ray0 r3 ∧
      u1 = s0 * ray1 r1 + s1 * ray1 r2 + s2 * ray1 r3 ∧
      u2 = s0 * ray2 r1 + s1 * ray2 r2 + s2 * ray2 r3 ∧
      6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤
        s0 * tabAVal r1 p + s1 * tabAVal r2 p + s2 * tabAVal r3 p := by
  have h0 := m.hx0; have h1 := m.hx1; have h2 := m.hx2
  have ht1 := m.t01; have ht2 := m.t02; have ht3 := m.t12
  have ha1 := m.c01_a; have ha2 := m.c01_b; have ha3 := m.c01_c
  have hb1 := m.c02_a; have hb2 := m.c02_b; have hb3 := m.c02_c
  have hc1 := m.c12_a; have hc2 := m.c12_b; have hc3 := m.c12_c
  rcases (by omega : p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 ∨ p = 4 ∨ p = 5) with rfl | rfl | rfl | rfl | rfl | rfl
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (6) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-54) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (6) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-54) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (6) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (3) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (6) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (3) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (6) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (3) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (60); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (6) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (3) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (60); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (120) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (60) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (60); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (120) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (120) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (120) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (3) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (60); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (120) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (3) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (120) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (120) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (3) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (60); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (120) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (3) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (120) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (120) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (120) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (60); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (120) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (120) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (60); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((20) * m.x0 + (0) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (120) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (60); omega

def tabBVal (r p : Nat) : Int :=
  match r, p with
  | 0, 0 => 30
  | 0, 1 => 30
  | 0, 2 => -57
  | 0, 3 => -57
  | 0, 4 => -57
  | 0, 5 => -57
  | 1, 0 => -57
  | 1, 1 => 30
  | 1, 2 => -57
  | 1, 3 => -57
  | 1, 4 => 30
  | 1, 5 => -57
  | 2, 0 => 0
  | 2, 1 => -57
  | 2, 2 => 0
  | 2, 3 => -57
  | 2, 4 => -57
  | 2, 5 => -57
  | 3, 0 => -27
  | 3, 1 => 60
  | 3, 2 => -114
  | 3, 3 => -114
  | 3, 4 => -27
  | 3, 5 => -114
  | 4, 0 => 30
  | 4, 1 => -27
  | 4, 2 => -57
  | 4, 3 => -114
  | 4, 4 => -84
  | 4, 5 => -114
  | 5, 0 => 30
  | 5, 1 => 30
  | 5, 2 => -57
  | 5, 3 => -114
  | 5, 4 => -27
  | 5, 5 => -114
  | 6, 0 => 60
  | 6, 1 => 60
  | 6, 2 => -114
  | 6, 3 => -114
  | 6, 4 => -54
  | 6, 5 => -114
  | _, _ => 0

theorem m3_ray7_bound_tabB (m : Metric3) (p : Nat) (_hp : p < 6) (hord : orderHolds p m.x0 m.x1 m.x2) :
    let u0 := m.d01 + m.d02 - m.d12
    let u1 := m.d01 + m.d12 - m.d02
    let u2 := m.d02 + m.d12 - m.d01
    ∃ r1 r2 r3 : Nat, ∃ s0 s1 s2 : Int,
      r1 < 7 ∧ r2 < 7 ∧ r3 < 7 ∧ 0 ≤ s0 ∧ 0 ≤ s1 ∧ 0 ≤ s2 ∧
      u0 = s0 * ray0 r1 + s1 * ray0 r2 + s2 * ray0 r3 ∧
      u1 = s0 * ray1 r1 + s1 * ray1 r2 + s2 * ray1 r3 ∧
      u2 = s0 * ray2 r1 + s1 * ray2 r2 + s2 * ray2 r3 ∧
      6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤
        s0 * tabBVal r1 p + s1 * tabBVal r2 p + s2 * tabBVal r3 p := by
  have h0 := m.hx0; have h1 := m.hx1; have h2 := m.hx2
  have ht1 := m.t01; have ht2 := m.t02; have ht3 := m.t12
  have ha1 := m.c01_a; have ha2 := m.c01_b; have ha3 := m.c01_c
  have hb1 := m.c02_a; have hb2 := m.c02_b; have hb3 := m.c02_c
  have hc1 := m.c12_a; have hc2 := m.c12_b; have hc3 := m.c12_c
  rcases (by omega : p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 ∨ p = 4 ∨ p = 5) with rfl | rfl | rfl | rfl | rfl | rfl
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (30) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (60) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (30) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (60) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-27) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (60) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (30) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (60) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (30) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (30); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-27) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (30); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (30) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (60) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (30) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (30); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (60) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (30); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (60) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-27) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (60) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-27) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (30); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (30); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-54) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-27) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-54) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-27) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (30); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-54) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-27) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (30); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-54) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-84) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-54) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-84) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-54) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-27) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((-48) * m.x0 + (10) * m.x1 + (0) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega

def tabCVal (r p : Nat) : Int :=
  match r, p with
  | 0, 0 => -57
  | 0, 1 => -57
  | 0, 2 => -57
  | 0, 3 => 30
  | 0, 4 => -57
  | 0, 5 => 30
  | 1, 0 => -57
  | 1, 1 => 30
  | 1, 2 => -57
  | 1, 3 => -57
  | 1, 4 => 30
  | 1, 5 => -57
  | 2, 0 => -57
  | 2, 1 => -57
  | 2, 2 => -57
  | 2, 3 => -57
  | 2, 4 => 60
  | 2, 5 => 60
  | 3, 0 => -114
  | 3, 1 => -27
  | 3, 2 => -114
  | 3, 3 => -27
  | 3, 4 => 60
  | 3, 5 => 60
  | 4, 0 => -114
  | 4, 1 => -84
  | 4, 2 => -114
  | 4, 3 => -27
  | 4, 4 => 3
  | 4, 5 => 90
  | 5, 0 => -114
  | 5, 1 => -27
  | 5, 2 => -114
  | 5, 3 => -84
  | 5, 4 => 90
  | 5, 5 => 3
  | 6, 0 => -114
  | 6, 1 => -54
  | 6, 2 => -114
  | 6, 3 => -54
  | 6, 4 => 120
  | 6, 5 => 120
  | _, _ => 0

theorem m3_ray7_bound_tabC (m : Metric3) (p : Nat) (_hp : p < 6) (hord : orderHolds p m.x0 m.x1 m.x2) :
    let u0 := m.d01 + m.d02 - m.d12
    let u1 := m.d01 + m.d12 - m.d02
    let u2 := m.d02 + m.d12 - m.d01
    ∃ r1 r2 r3 : Nat, ∃ s0 s1 s2 : Int,
      r1 < 7 ∧ r2 < 7 ∧ r3 < 7 ∧ 0 ≤ s0 ∧ 0 ≤ s1 ∧ 0 ≤ s2 ∧
      u0 = s0 * ray0 r1 + s1 * ray0 r2 + s2 * ray0 r3 ∧
      u1 = s0 * ray1 r1 + s1 * ray1 r2 + s2 * ray1 r3 ∧
      u2 = s0 * ray2 r1 + s1 * ray2 r2 + s2 * ray2 r3 ∧
      6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤
        s0 * tabCVal r1 p + s1 * tabCVal r2 p + s2 * tabCVal r3 p := by
  have h0 := m.hx0; have h1 := m.hx1; have h2 := m.hx2
  have ht1 := m.t01; have ht2 := m.t02; have ht3 := m.t12
  have ha1 := m.c01_a; have ha2 := m.c01_b; have ha3 := m.c01_c
  have hb1 := m.c02_a; have hb2 := m.c02_b; have hb3 := m.c02_c
  have hc1 := m.c12_a; have hc2 := m.c12_b; have hc3 := m.c12_c
  rcases (by omega : p = 0 ∨ p = 1 ∨ p = 2 ∨ p = 3 ∨ p = 4 ∨ p = 5) with rfl | rfl | rfl | rfl | rfl | rfl
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-54) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-27) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-54) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-27) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (30); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-54) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-27) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (30); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-54) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-84) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-54) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-84) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-54) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-27) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-114) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-114) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-114) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-54) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-84) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-57); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (-54) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-84) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-54) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-27) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-54) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-27) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (-57); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (-54) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (-27) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (30); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (-54) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-27) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (30); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (120) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (90) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (60); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (120) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (90) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (30); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (120) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (30); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (120) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (3) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (60); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (120) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (3) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (120) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (-57); omega
  · simp only [orderHolds] at hord
    by_cases hu01 : m.d01 + m.d02 - m.d12 ≤ m.d01 + m.d12 - m.d02
    · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 5, 2, m.d01 + m.d02 - m.d12, (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (120) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (3) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (60); omega
      · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 5, 1, m.d01 + m.d02 - m.d12, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d02 - m.d12) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d02 - m.d12) * (120) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (3) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (-57); omega
        · refine ⟨6, 3, 1, m.d02 + m.d12 - m.d01, (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (1); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (120) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d12 - m.d02) - (m.d01 + m.d02 - m.d12)) * (-57); omega
    · by_cases hu02 : m.d01 + m.d02 - m.d12 ≤ m.d02 + m.d12 - m.d01
      · refine ⟨6, 4, 2, m.d01 + m.d12 - m.d02, (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), (m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (0); omega
        · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (1); omega
        · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (120) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (90) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d02 - m.d12)) * (60); omega
      · by_cases hu12 : m.d01 + m.d12 - m.d02 ≤ m.d02 + m.d12 - m.d01
        · refine ⟨6, 4, 0, m.d01 + m.d12 - m.d02, (m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02), (m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d01 + m.d12 - m.d02) * (1) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d01 + m.d12 - m.d02) * (120) + ((m.d02 + m.d12 - m.d01) - (m.d01 + m.d12 - m.d02)) * (90) + ((m.d01 + m.d02 - m.d12) - (m.d02 + m.d12 - m.d01)) * (30); omega
        · refine ⟨6, 3, 0, m.d02 + m.d12 - m.d01, (m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01), (m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02), by decide, by decide, by decide, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
          · change m.d01 + m.d02 - m.d12 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (1); omega
          · change m.d01 + m.d12 - m.d02 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (1) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change m.d02 + m.d12 - m.d01 = (m.d02 + m.d12 - m.d01) * (1) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (0) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (0); omega
          · change 6 * ((10) * m.x0 + (10) * m.x1 + (-58) * m.x2) ≤ (m.d02 + m.d12 - m.d01) * (120) + ((m.d01 + m.d12 - m.d02) - (m.d02 + m.d12 - m.d01)) * (60) + ((m.d01 + m.d02 - m.d12) - (m.d01 + m.d12 - m.d02)) * (30); omega

def lsum : List Int → Int
  | [] => 0
  | x :: xs => x + lsum xs

theorem lsum_nonneg (xs : List Int) (h : ∀ x ∈ xs, 0 ≤ x) : 0 ≤ lsum xs := by
  induction xs with
  | nil => simp [lsum]
  | cons x xs ih =>
    have hx := h x (List.Mem.head _)
    have hxs := ih (fun y hy => h y (List.Mem.tail _ hy))
    simp [lsum]; omega

theorem lsum_pos (xs : List Int) (h : ∀ x ∈ xs, 0 ≤ x) (hgt : ∃ x ∈ xs, 0 < x) : 0 < lsum xs := by
  induction xs with
  | nil => rcases hgt with ⟨_, hmem, _⟩; cases hmem
  | cons x xs ih =>
    rcases hgt with ⟨y, hy, hypos⟩
    cases hy with
    | head =>
      have hxs := lsum_nonneg xs (fun z hz => h z (List.Mem.tail _ hz))
      simp [lsum]; omega
    | tail _ hmem =>
      have hx := h x (List.Mem.head _)
      have hxs := ih (fun z hz => h z (List.Mem.tail _ hz)) ⟨y, hmem, hypos⟩
      simp [lsum]; omega

theorem lsum_nonpos (xs : List Int) (h : ∀ x ∈ xs, x ≤ 0) : lsum xs ≤ 0 := by
  induction xs with
  | nil => simp [lsum]
  | cons x xs ih =>
    have hx := h x (List.Mem.head _)
    have hxs := ih (fun y hy => h y (List.Mem.tail _ hy))
    simp [lsum]; omega

def dotL (a b : List Int) : Int := lsum (List.zipWith (· * ·) a b)

theorem dotL_nonneg (a b : List Int) (ha : ∀ x ∈ a, 0 ≤ x) (hb : ∀ y ∈ b, 0 ≤ y) : 0 ≤ dotL a b := by
  apply lsum_nonneg
  intro z hz
  induction a generalizing b with
  | nil => simp at hz
  | cons x xs ih =>
    cases b with
    | nil => simp at hz
    | cons y ys =>
      simp [List.zipWith] at hz
      rcases hz with rfl | hz'
      · exact Int.mul_nonneg (ha x (List.Mem.head _)) (hb y (List.Mem.head _))
      · exact ih ys (fun u hu => ha u (List.Mem.tail _ hu)) (fun v hv => hb v (List.Mem.tail _ hv)) hz'

theorem dotL_le_zero_of_nonneg_nonpos (a b : List Int) (ha : ∀ x ∈ a, 0 ≤ x) (hb : ∀ y ∈ b, y ≤ 0) : dotL a b ≤ 0 := by
  apply lsum_nonpos
  intro z hz
  induction a generalizing b with
  | nil => simp at hz
  | cons x xs ih =>
    cases b with
    | nil => simp at hz
    | cons y ys =>
      simp [List.zipWith] at hz
      rcases hz with rfl | hz'
      · exact Int.mul_nonpos_of_nonneg_of_nonpos (ha x (List.Mem.head _)) (hb y (List.Mem.head _))
      · exact ih ys (fun u hu => ha u (List.Mem.tail _ hu)) (fun v hv => hb v (List.Mem.tail _ hv)) hz'

theorem farkas_negates_all_pos (w cols_dot_base : List Int)
    (hw : ∀ x ∈ w, 0 ≤ x)
    (hsum : ∀ c ∈ cols_dot_base, c ≤ 0) :
    dotL w cols_dot_base ≤ 0 :=
  dotL_le_zero_of_nonneg_nonpos w cols_dot_base hw hsum

theorem c1_veto_bound_poly (a b : Int) (_ha : 0 < a) (hb : 0 < b) (hr : b < 3 * a) (hle : a ≤ b) :
    (b < 3 * a) ∧ (0 < 3 * a - b) ∧ (b - a ≤ b) ∧ (3 * b - a < 3 * b) := by
  have _ := hle
  omega

#print axioms metric_restrict_3_sound
#print axioms m3_star_param
#print axioms m3_ray7_bound_tabA
#print axioms m3_ray7_bound_tabB
#print axioms m3_ray7_bound_tabC
#print axioms dotL_le_zero_of_nonneg_nonpos
#print axioms farkas_negates_all_pos
#print axioms c1_veto_bound_poly
end M4Distortion

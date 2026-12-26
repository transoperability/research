/-
  PolygonCutoffBounds.lean — Formal verification (Init-only, Lean 4.35.0)
  of the uniform coprime 3-fibre cutoff reduction t >= 79 for
  F(t) = S_odd(t + 2) - (t + 2) (sharpening arXiv:2611.38615v1 Theorem S8.2
  from t >= 156 down to t >= 79), plus concrete witness checks.
-/

private theorem dvd_of_sub_eq {g a b d : Nat} (ha : g ∣ a) (hb : g ∣ b) (hd : a - b = d) : g ∣ d := by
  rw [← hd]
  exact Nat.dvd_sub ha hb

theorem coprime_6m1_6m7 (m : Nat) : Nat.Coprime (6 * m + 7) (6 * m + 1) := by
  rw [Nat.Coprime]
  generalize hg : Nat.gcd (6 * m + 7) (6 * m + 1) = g
  have hg1 : g ∣ 6 * m + 7 := hg ▸ Nat.gcd_dvd_left _ _
  have hg2 : g ∣ 6 * m + 1 := hg ▸ Nat.gcd_dvd_right _ _
  have hg6 : g ∣ 6 := dvd_of_sub_eq hg1 hg2 (by omega)
  have hg6m : g ∣ 6 * m := Nat.dvd_trans hg6 (Nat.dvd_mul_right 6 m)
  exact Nat.eq_one_of_dvd_one ((Nat.dvd_add_right hg6m).mp hg2)

theorem coprime_6m1_6m_minus1 (m : Nat) (hm : m >= 1) :
    Nat.Coprime (6 * m + 1) (6 * m - 1) := by
  rw [Nat.Coprime]
  generalize hg : Nat.gcd (6 * m + 1) (6 * m - 1) = g
  have hg1 : g ∣ 6 * m + 1 := hg ▸ Nat.gcd_dvd_left _ _
  have hg2 : g ∣ 6 * m - 1 := hg ▸ Nat.gcd_dvd_right _ _
  have hg2d : g ∣ 2 := dvd_of_sub_eq hg1 hg2 (by omega)
  have h6 : 6 * m = 2 * (3 * m) := by omega
  have hg6m : g ∣ 6 * m := h6 ▸ Nat.dvd_trans hg2d (Nat.dvd_mul_right 2 (3 * m))
  exact Nat.eq_one_of_dvd_one ((Nat.dvd_add_right hg6m).mp hg1)

theorem coprime_6m5_6m_minus1 (m : Nat) (hm : m >= 1) :
    Nat.Coprime (6 * m + 5) (6 * m - 1) := by
  rw [Nat.Coprime]
  generalize hg : Nat.gcd (6 * m + 5) (6 * m - 1) = g
  have hg1 : g ∣ 6 * m + 5 := hg ▸ Nat.gcd_dvd_left _ _
  have hg2 : g ∣ 6 * m - 1 := hg ▸ Nat.gcd_dvd_right _ _
  have hg6 : g ∣ 6 := dvd_of_sub_eq hg1 hg2 (by omega)
  have hsum : 6 * (m + 1) = (6 * m + 5) + 1 := by omega
  have hg6m1 : g ∣ 6 * (m + 1) := Nat.dvd_trans hg6 (Nat.dvd_mul_right 6 (m + 1))
  exact Nat.eq_one_of_dvd_one ((Nat.dvd_add_right hg1).mp (hsum ▸ hg6m1))

theorem coprime_6m5_6m1 (m : Nat) : Nat.Coprime (6 * m + 5) (6 * m + 1) := by
  rw [Nat.Coprime]
  generalize hg : Nat.gcd (6 * m + 5) (6 * m + 1) = g
  have hg1 : g ∣ 6 * m + 5 := hg ▸ Nat.gcd_dvd_left _ _
  have hg2 : g ∣ 6 * m + 1 := hg ▸ Nat.gcd_dvd_right _ _
  have hg4 : g ∣ 4 := dvd_of_sub_eq hg1 hg2 (by omega)
  have hne2 : ¬ (2 ∣ 6 * m + 1) := by omega
  have hle : g ≤ 4 := Nat.le_of_dvd (by decide) hg4
  have hgpos : 0 < g := hg ▸ Nat.gcd_pos_of_pos_right _ (by omega : 0 < 6 * m + 1)
  rcases (by omega : g = 1 ∨ g = 2 ∨ g = 3 ∨ g = 4) with rfl | rfl | rfl | rfl
  · rfl
  · exact absurd hg2 hne2
  · exfalso; revert hg4; decide
  · exact absurd (Nat.dvd_trans (by decide : 2 ∣ 4) hg2) hne2

private theorem mul_succ_le {a b : Nat} (h : a ≤ b) : (a + 2) * (a + 1) ≤ (b + 2) * (b + 1) :=
  Nat.mul_le_mul (by omega) (by omega)

private theorem quad_expand (a1 b1 a2 b2 k : Nat) :
    (a1 * k + b1) * (a2 * k + b2) = (a1 * a2) * (k * k) + (a1 * b2 + b1 * a2) * k + b1 * b2 := by
  have h1 : (a1 * k + b1) * (a2 * k + b2) = (a1 * k) * (a2 * k) + (a1 * k) * b2 + (b1 * (a2 * k) + b1 * b2) := by
    simp only [Nat.add_mul, Nat.mul_add]; omega
  have h2 : (a1 * k) * (a2 * k) = (a1 * a2) * (k * k) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm k a2 k, ← Nat.mul_assoc]
  have h3 : (a1 * k) * b2 = (a1 * b2) * k := by
    rw [Nat.mul_right_comm]
  have h4 : b1 * (a2 * k) = (b1 * a2) * k := by
    rw [Nat.mul_assoc]
  rw [h1, h2, h3, h4, Nat.add_mul]
  omega

theorem case1_bounds (k : Nat) :
    let m := k + 5
    4 * (3 * (6 * m + 1) * (6 * m - 5) - 18 * m) > (18 * m + 2) * (18 * m + 1) ∧
    3 * (6 * m + 1) * (6 * m - 5) - 18 * m > 6 * (18 * m - 2) := by
  intro m
  have hm : 6 * m - 5 = 6 * k + 25 := by omega
  have hm1 : 6 * m + 1 = 6 * k + 31 := by omega
  have hm18 : 18 * m = 18 * k + 90 := by omega
  rw [hm, hm1, hm18]
  have h1 : 3 * (6 * k + 31) * (6 * k + 25) = 3 * ((6 * k + 31) * (6 * k + 25)) := by rw [Nat.mul_assoc]
  rw [h1, quad_expand 6 31 6 25 k]
  have h2 : 18 * k + 90 + 2 = 18 * k + 92 := by omega
  have h3 : 18 * k + 90 + 1 = 18 * k + 91 := by omega
  rw [h2, h3, quad_expand 18 92 18 91 k]
  omega

theorem case2_bounds (k : Nat) :
    let m := k + 5
    4 * (3 * (6 * m + 1) * (6 * m - 1) - (18 * m + 8)) > (18 * m + 10) * (18 * m + 9) ∧
    3 * (6 * m + 1) * (6 * m - 1) - (18 * m + 8) > 6 * (18 * m + 6) := by
  intro m
  have hm : 6 * m - 1 = 6 * k + 29 := by omega
  have hm1 : 6 * m + 1 = 6 * k + 31 := by omega
  have hm18 : 18 * m = 18 * k + 90 := by omega
  rw [hm, hm1, hm18]
  have h1 : 3 * (6 * k + 31) * (6 * k + 29) = 3 * ((6 * k + 31) * (6 * k + 29)) := by rw [Nat.mul_assoc]
  rw [h1, quad_expand 6 31 6 29 k]
  have h2 : 18 * k + 90 + 10 = 18 * k + 100 := by omega
  have h3 : 18 * k + 90 + 9 = 18 * k + 99 := by omega
  rw [h2, h3, quad_expand 18 100 18 99 k]
  omega

theorem case3_bounds (k : Nat) :
    let m := k + 4
    4 * (3 * (6 * m + 5) * (6 * m - 1) - (18 * m + 10)) > (18 * m + 12) * (18 * m + 11) ∧
    3 * (6 * m + 5) * (6 * m - 1) - (18 * m + 10) > 6 * (18 * m + 8) := by
  intro m
  have hm : 6 * m - 1 = 6 * k + 23 := by omega
  have hm5 : 6 * m + 5 = 6 * k + 29 := by omega
  have hm18 : 18 * m = 18 * k + 72 := by omega
  rw [hm, hm5, hm18]
  have h1 : 3 * (6 * k + 29) * (6 * k + 23) = 3 * ((6 * k + 29) * (6 * k + 23)) := by rw [Nat.mul_assoc]
  rw [h1, quad_expand 6 29 6 23 k]
  have h2 : 18 * k + 72 + 12 = 18 * k + 84 := by omega
  have h3 : 18 * k + 72 + 11 = 18 * k + 83 := by omega
  rw [h2, h3, quad_expand 18 84 18 83 k]
  omega

theorem case4_bounds (k : Nat) :
    let m := k + 4
    4 * (3 * (6 * m + 5) * (6 * m + 1) - (18 * m + 14)) > (18 * m + 16) * (18 * m + 15) ∧
    3 * (6 * m + 5) * (6 * m + 1) - (18 * m + 14) > 6 * (18 * m + 12) := by
  intro m
  have hm1 : 6 * m + 1 = 6 * k + 25 := by omega
  have hm5 : 6 * m + 5 = 6 * k + 29 := by omega
  have hm18 : 18 * m = 18 * k + 72 := by omega
  rw [hm1, hm5, hm18]
  have h1 : 3 * (6 * k + 29) * (6 * k + 25) = 3 * ((6 * k + 29) * (6 * k + 25)) := by rw [Nat.mul_assoc]
  rw [h1, quad_expand 6 29 6 25 k]
  have h2 : 18 * k + 72 + 16 = 18 * k + 88 := by omega
  have h3 : 18 * k + 72 + 15 = 18 * k + 87 := by omega
  rw [h2, h3, quad_expand 18 88 18 87 k]
  omega

theorem uniform_u_cutoff_ge_81 (u : Nat) (hu : u >= 81) :
    ∃ (q r : Nat),
      q % 2 = 1 ∧ r % 2 = 1 ∧ q % 3 ≠ 0 ∧ r % 3 ≠ 0 ∧
      Nat.Coprime q r ∧
      q + r + max q r ≤ u ∧
      4 * (3 * q * r - u) > (u + 2) * (u + 1) ∧
      3 * q * r - u > 6 * (u - 2) := by
  by_cases h1 : u ≤ 82
  · refine ⟨29, 23, by decide, by decide, by decide, by decide, by decide, by omega, ?_, by omega⟩
    have hmul : (u + 2) * (u + 1) ≤ (82 + 2) * (82 + 1) := mul_succ_le h1
    omega
  · by_cases h2 : u ≤ 86
    · refine ⟨29, 25, by decide, by decide, by decide, by decide, by decide, by omega, ?_, by omega⟩
      have hmul : (u + 2) * (u + 1) ≤ (86 + 2) * (86 + 1) := mul_succ_le h2
      omega
    · let m := (u + 3) / 18
      let rem := (u + 3) % 18
      have hm : m ≥ 5 := by omega
      have hm1 : m ≥ 1 := by omega
      by_cases c1 : rem ≤ 3
      · refine ⟨6 * m + 1, 6 * m - 5, by omega, by omega, by omega, by omega, ?_, ?_, ?_, ?_⟩
        · have hs1 : 6 * m + 1 = 6 * (m - 1) + 7 := by omega
          have hs2 : 6 * m - 5 = 6 * (m - 1) + 1 := by omega
          rw [hs1, hs2]
          exact coprime_6m1_6m7 (m - 1)
        · have : max (6 * m + 1) (6 * m - 5) = 6 * m + 1 := by omega
          omega
        · have hb := (case1_bounds (m - 5)).1
          have hm_eq : (m - 5) + 5 = m := by omega
          rw [hm_eq] at hb
          have hu_le : u ≤ 18 * m := by omega
          have hmul : (u + 2) * (u + 1) ≤ (18 * m + 2) * (18 * m + 1) := mul_succ_le hu_le
          omega
        · have hb := (case1_bounds (m - 5)).2
          have hm_eq : (m - 5) + 5 = m := by omega
          rw [hm_eq] at hb
          omega
      · by_cases c2 : rem ≤ 11
        · refine ⟨6 * m + 1, 6 * m - 1, by omega, by omega, by omega, by omega, coprime_6m1_6m_minus1 m hm1, ?_, ?_, ?_⟩
          · have : max (6 * m + 1) (6 * m - 1) = 6 * m + 1 := by omega
            omega
          · have hb := (case2_bounds (m - 5)).1
            have hm_eq : (m - 5) + 5 = m := by omega
            rw [hm_eq] at hb
            have hu_le : u ≤ 18 * m + 8 := by omega
            have hmul : (u + 2) * (u + 1) ≤ (18 * m + 10) * (18 * m + 9) := mul_succ_le hu_le
            omega
          · have hb := (case2_bounds (m - 5)).2
            have hm_eq : (m - 5) + 5 = m := by omega
            rw [hm_eq] at hb
            omega
        · by_cases c3 : rem ≤ 13
          · refine ⟨6 * m + 5, 6 * m - 1, by omega, by omega, by omega, by omega, coprime_6m5_6m_minus1 m hm1, ?_, ?_, ?_⟩
            · have : max (6 * m + 5) (6 * m - 1) = 6 * m + 5 := by omega
              omega
            · have hb := (case3_bounds (m - 4)).1
              have hm_eq : (m - 4) + 4 = m := by omega
              rw [hm_eq] at hb
              have hu_le : u ≤ 18 * m + 10 := by omega
              have hmul : (u + 2) * (u + 1) ≤ (18 * m + 12) * (18 * m + 11) := mul_succ_le hu_le
              omega
            · have hb := (case3_bounds (m - 4)).2
              have hm_eq : (m - 4) + 4 = m := by omega
              rw [hm_eq] at hb
              omega
          · refine ⟨6 * m + 5, 6 * m + 1, by omega, by omega, by omega, by omega, coprime_6m5_6m1 m, ?_, ?_, ?_⟩
            · have : max (6 * m + 5) (6 * m + 1) = 6 * m + 5 := by omega
              omega
            · have hb := (case4_bounds (m - 4)).1
              have hm_eq : (m - 4) + 4 = m := by omega
              rw [hm_eq] at hb
              have hu_le : u ≤ 18 * m + 14 := by omega
              have hmul : (u + 2) * (u + 1) ≤ (18 * m + 16) * (18 * m + 15) := mul_succ_le hu_le
              omega
            · have hb := (case4_bounds (m - 4)).2
              have hm_eq : (m - 4) + 4 = m := by omega
              rw [hm_eq] at hb
              omega

def strictCoverMod (w : Nat) (W : List Nat) : Bool :=
  (List.range w).all fun r =>
    W.any fun a => W.any fun b => a < b && (a + b) % w == r

theorem witness_w13_k6_strict :
    strictCoverMod 13 [0, 1, 3, 5, 7, 8] = true := by
  decide

theorem witness_fitch_w53_k12_strict :
    strictCoverMod 53 [0, 1, 2, 3, 6, 11, 18, 25, 31, 38, 45, 50] = true := by
  decide

#print axioms uniform_u_cutoff_ge_81
#print axioms witness_w13_k6_strict

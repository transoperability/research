/-
  Auxiliary Lean 4 Arithmetic and Witness Verification (Pure `Init`)
  Zero Mathlib, Zero `sorryAx`, -DwarningAsError=true
  Target: Jorge Garza-Vargas, Nikhil Srivastava, Zachary Stier,
          "Finite Free Information Inequalities", arXiv:2602.15822v2 (17 Sep 2026),
          Remark 7.4 (rem:finite_free_young): Finite Versions of Voiculescu's Free Young Inequality.
  Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
  Compile: lean -DwarningAsError=true FiniteFreeYoung.lean
-/

namespace FiniteFreeYoung

private theorem int_mul_nonneg (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b :=
  Int.mul_nonneg ha hb

/-- Helper: Any nonnegative nonincreasing weight pairing (w1 - w2)(g2 - g1) is nonnegative. -/
theorem thm1_single_term_monotone_nonneg (g1 g2 w1 w2 : Int)
    (hdec1 : g1 ≤ g2 → w2 ≤ w1)
    (hdec2 : g2 ≤ g1 → w1 ≤ w2) :
    0 ≤ (w1 - w2) * (g2 - g1) := by
  by_cases h : g1 ≤ g2
  · have hw : w2 ≤ w1 := hdec1 h
    exact int_mul_nonneg (w1 - w2) (g2 - g1) (by omega) (by omega)
  · have h2 : g2 ≤ g1 := by omega
    have hw : w1 ≤ w2 := hdec2 h2
    have hprod : 0 ≤ (w2 - w1) * (g1 - g2) :=
      int_mul_nonneg (w2 - w1) (g1 - g2) (by omega) (by omega)
    have heq : (w1 - w2) * (g2 - g1) = (w2 - w1) * (g1 - g2) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]
      omega
    omega

/-- Theorem 1 (Exact Cleared-Denominator Telescoping Identity for n = 3, m = 1):
    With gaps g1 = a2 - a1, g2 = a3 - a2, D = g1 + g2, common denominator M = g1 * g2 * D:
    M * [w1 * (score_2 - score_1) + w2 * (score_3 - score_2)]
      = M * [w1/g1 + w2/g2 + (w1 - w2)*(g2 - g1)/(g1*g2) + w2/D + w1/D]. -/
theorem thm1_telescoping_identity_n3_m1 (g1 g2 w1 w2 : Int) :
    let D := g1 + g2
    w1 * (2 * g2 * D - g1 * D + g1 * g2) +
    w2 * (2 * g1 * D - g2 * D + g1 * g2) =
    (w1 * g2 * D + w2 * g1 * D + (w1 - w2) * (g2 - g1) * D) +
    (w2 * g1 * g2 + w1 * g1 * g2) := by
  dsimp only
  generalize hD : g1 + g2 = D
  clear hD
  have h1 : w1 * (2 * g2 * D - g1 * D + g1 * g2) =
      2 * (w1 * g2 * D) - (w1 * g1 * D) + (w1 * g1 * g2) := by
    rw [Int.mul_add, Int.mul_sub]
    have e1 : w1 * (2 * g2 * D) = 2 * (w1 * g2 * D) := by ac_rfl
    have e2 : w1 * (g1 * D) = w1 * g1 * D := by ac_rfl
    have e3 : w1 * (g1 * g2) = w1 * g1 * g2 := by ac_rfl
    rw [e1, e2, e3]
  have h2 : w2 * (2 * g1 * D - g2 * D + g1 * g2) =
      2 * (w2 * g1 * D) - (w2 * g2 * D) + (w2 * g1 * g2) := by
    rw [Int.mul_add, Int.mul_sub]
    have e1 : w2 * (2 * g1 * D) = 2 * (w2 * g1 * D) := by ac_rfl
    have e2 : w2 * (g2 * D) = w2 * g2 * D := by ac_rfl
    have e3 : w2 * (g1 * g2) = w2 * g1 * g2 := by ac_rfl
    rw [e1, e2, e3]
  have h3 : (w1 - w2) * (g2 - g1) * D =
      (w1 * g2 * D) - (w1 * g1 * D) - (w2 * g2 * D) + (w2 * g1 * D) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.sub_mul, Int.sub_mul]
    omega
  rw [h1, h2, h3]
  omega

/-- Theorem 1 (Universal Nonnegativity & Strict Boundary Dissipation for n = 3, m = 1):
    For all g1, g2 > 0 and nonnegative nonincreasing w1, w2 ≥ 0, the cleared-denominator
    LHS exceeds the explicit boundary lower bound 2 * (w1 + w2) * g1 * g2. -/
theorem thm1_telescoping_nonneg_n3_m1 (g1 g2 w1 w2 : Int)
    (hg1 : 0 < g1) (hg2 : 0 < g2)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2)
    (hdec1 : g1 ≤ g2 → w2 ≤ w1)
    (hdec2 : g2 ≤ g1 → w1 ≤ w2) :
    let D := g1 + g2
    2 * (w1 + w2) * g1 * g2 ≤
      w1 * (2 * g2 * D - g1 * D + g1 * g2) +
      w2 * (2 * g1 * D - g2 * D + g1 * g2) := by
  dsimp only
  have hid := thm1_telescoping_identity_n3_m1 g1 g2 w1 w2
  dsimp only at hid
  rw [hid]
  have hbulk1 : 0 ≤ (w1 - w2) * (g2 - g1) := thm1_single_term_monotone_nonneg g1 g2 w1 w2 hdec1 hdec2
  have hD : 0 ≤ g1 + g2 := by omega
  have hbulk : 0 ≤ (w1 - w2) * (g2 - g1) * (g1 + g2) := int_mul_nonneg _ _ hbulk1 hD
  have hb1 : 0 ≤ w1 * g2 * g2 := int_mul_nonneg (w1 * g2) g2 (int_mul_nonneg w1 g2 hw1 (by omega)) (by omega)
  have hb2 : 0 ≤ w2 * g1 * g1 := int_mul_nonneg (w2 * g1) g1 (int_mul_nonneg w2 g1 hw2 (by omega)) (by omega)
  have hexp1 : w1 * g2 * (g1 + g2) = w1 * g1 * g2 + w1 * g2 * g2 := by
    rw [Int.mul_add]
    have c1 : w1 * g2 * g1 = w1 * g1 * g2 := by ac_rfl
    rw [c1]
  have hexp2 : w2 * g1 * (g1 + g2) = w2 * g1 * g1 + w2 * g1 * g2 := by
    rw [Int.mul_add]
  have hc2 : 2 * (w1 + w2) * g1 * g2 = 2 * (w1 * g1 * g2) + 2 * (w2 * g1 * g2) := by
    rw [Int.mul_add, Int.add_mul, Int.add_mul]
    have k1 : 2 * w1 * g1 * g2 = 2 * (w1 * g1 * g2) := by ac_rfl
    have k2 : 2 * w2 * g1 * g2 = 2 * (w2 * g1 * g2) := by ac_rfl
    rw [k1, k2]
  rw [hexp1, hexp2, hc2]
  omega

/-- Theorem 1 (Exact Cleared-Denominator Telescoping Identity for n = 4, m = 2):
    2-step spans s2(1) = g1 + g2, s2(2) = g2 + g3, total span D = g1 + g2 + g3.
    Verifies the multi-step span identity at m = 2 where d = 1, 2, 3 all interact. -/
theorem thm1_telescoping_identity_n4_m2 (g1 g2 g3 w1 w2 : Int) :
    let s12 := g1 + g2
    let s23 := g2 + g3
    let D := g1 + g2 + g3
    w1 * (2 * g1 * g2 * g3 * s23 * D + g2 * g3 * s12 * s23 * D + g1 * g3 * s12 * s23 * D
          - g1 * g2 * s12 * s23 * D + g1 * g2 * g3 * s12 * s23) +
    w2 * (2 * g1 * g2 * g3 * s12 * D - g2 * g3 * s12 * s23 * D + g1 * g3 * s12 * s23 * D
          + g1 * g2 * s12 * s23 * D + g1 * g2 * g3 * s12 * s23) =
    (w1 - w2) * (s23 - s12) * g2 * s12 * s23 * D +
    w1 * g1 * g3 * s12 * s23 * D + w2 * g1 * g3 * s12 * s23 * D +
    2 * w1 * g1 * g2 * g3 * s23 * D + 2 * w2 * g1 * g2 * g3 * s12 * D +
    w1 * g1 * g2 * g3 * s12 * s23 + w2 * g1 * g2 * g3 * s12 * s23 := by
  dsimp only
  have hs : (g2 + g3) - (g1 + g2) = g3 - g1 := by omega
  rw [hs]
  generalize h3 : g1 + g2 + g3 = C
  generalize h1 : g1 + g2 = A
  generalize h2 : g2 + g3 = B
  clear h1 h2 h3
  have hL1 :
      w1 * (2 * g1 * g2 * g3 * B * C + g2 * g3 * A * B * C + g1 * g3 * A * B * C
            - g1 * g2 * A * B * C + g1 * g2 * g3 * A * B) =
      2 * w1 * g1 * g2 * g3 * B * C + w1 * g2 * g3 * A * B * C + w1 * g1 * g3 * A * B * C
      - w1 * g1 * g2 * A * B * C + w1 * g1 * g2 * g3 * A * B := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_add, Int.mul_add]
    have a1 : w1 * (2 * g1 * g2 * g3 * B * C) = 2 * w1 * g1 * g2 * g3 * B * C := by ac_rfl
    have a2 : w1 * (g2 * g3 * A * B * C) = w1 * g2 * g3 * A * B * C := by ac_rfl
    have a3 : w1 * (g1 * g3 * A * B * C) = w1 * g1 * g3 * A * B * C := by ac_rfl
    have a4 : w1 * (g1 * g2 * A * B * C) = w1 * g1 * g2 * A * B * C := by ac_rfl
    have a5 : w1 * (g1 * g2 * g3 * A * B) = w1 * g1 * g2 * g3 * A * B := by ac_rfl
    rw [a1, a2, a3, a4, a5]
  have hL2 :
      w2 * (2 * g1 * g2 * g3 * A * C - g2 * g3 * A * B * C + g1 * g3 * A * B * C
            + g1 * g2 * A * B * C + g1 * g2 * g3 * A * B) =
      2 * w2 * g1 * g2 * g3 * A * C - w2 * g2 * g3 * A * B * C + w2 * g1 * g3 * A * B * C
      + w2 * g1 * g2 * A * B * C + w2 * g1 * g2 * g3 * A * B := by
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_sub]
    have b1 : w2 * (2 * g1 * g2 * g3 * A * C) = 2 * w2 * g1 * g2 * g3 * A * C := by ac_rfl
    have b2 : w2 * (g2 * g3 * A * B * C) = w2 * g2 * g3 * A * B * C := by ac_rfl
    have b3 : w2 * (g1 * g3 * A * B * C) = w2 * g1 * g3 * A * B * C := by ac_rfl
    have b4 : w2 * (g1 * g2 * A * B * C) = w2 * g1 * g2 * A * B * C := by ac_rfl
    have b5 : w2 * (g1 * g2 * g3 * A * B) = w2 * g1 * g2 * g3 * A * B := by ac_rfl
    rw [b1, b2, b3, b4, b5]
  have hBulk :
      (w1 - w2) * (g3 - g1) * g2 * A * B * C =
      w1 * g2 * g3 * A * B * C - w1 * g1 * g2 * A * B * C
      - w2 * g2 * g3 * A * B * C + w2 * g1 * g2 * A * B * C := by
    have p1 : (w1 - w2) * (g3 - g1) = w1 * g3 - w1 * g1 - (w2 * g3 - w2 * g1) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [p1]
    have step : (w1 * g3 - w1 * g1 - (w2 * g3 - w2 * g1)) * g2 * A * B * C =
        ((w1 * g3 * g2 * A * B * C) - (w1 * g1 * g2 * A * B * C)) -
        ((w2 * g3 * g2 * A * B * C) - (w2 * g1 * g2 * A * B * C)) := by
      simp only [Int.sub_mul]
    rw [step]
    have e1 : w1 * g3 * g2 * A * B * C = w1 * g2 * g3 * A * B * C := by ac_rfl
    have e3 : w2 * g3 * g2 * A * B * C = w2 * g2 * g3 * A * B * C := by ac_rfl
    rw [e1, e3]
    omega
  rw [hL1, hL2, hBulk]
  omega

/-- Theorem 2 (Universal Boundary Dissipation Bound):
    For any x, y, D > 0 with x ≤ D and y ≤ D, 2 * x * y ≤ D * (x + y),
    certifying 1/x + 1/y ≥ 2/D in the boundary term of Theorem 1. -/
theorem thm2_boundary_lower_bound (x y D : Int)
    (hx : 0 < x) (hy : 0 < y) (hxD : x ≤ D) (hyD : y ≤ D) :
    2 * x * y ≤ D * (x + y) := by
  have h1 : 0 ≤ (D - x) * y := int_mul_nonneg (D - x) y (by omega) (by omega)
  have h2 : 0 ≤ (D - y) * x := int_mul_nonneg (D - y) x (by omega) (by omega)
  rw [Int.sub_mul] at h1
  rw [Int.sub_mul] at h2
  have he3 : y * x = x * y := Int.mul_comm y x
  rw [he3] at h2
  rw [Int.mul_add]
  have h2xy : 2 * x * y = 2 * (x * y) := by ac_rfl
  rw [h2xy]
  omega

/-- Theorem 3 (Cubic Max-Root Case 2 Algebraic Core):
    For any real-rooted centered cubics p(x) = x^3 - a2*x - a3 and q(x) = x^3 - b2*x - b3
    (so 27*b3^2 ≤ 4*b2^3, a2 ≥ 0, b2 ≥ 0), if 0 ≤ b2*alpha3 < -b3, then
    27*alpha3^2 < 4*b2 and 3*alpha3^2 < a2 + b2, forcing alpha3 < sqrt((a2+b2)/3) ≤ gamma3. -/
theorem thm3_cubic_max_root_case2 (a2 b2 b3 alpha3 : Int)
    (ha2 : 0 ≤ a2) (hb2 : 0 ≤ b2)
    (hdisc : 27 * (b3 * b3) ≤ 4 * (b2 * b2 * b2))
    (hpos : 0 ≤ b2 * alpha3)
    (hneg : b2 * alpha3 < -b3) :
    27 * (alpha3 * alpha3) < 4 * b2 ∧ 3 * (alpha3 * alpha3) < a2 + b2 := by
  have hb2_pos : 0 < b2 := by
    by_cases h0 : b2 = 0
    · subst h0
      have hb3_neg : 0 < -b3 := by omega
      have hsq_pos : 0 < (-b3) * (-b3) := Int.mul_pos hb3_neg hb3_neg
      have hneg2 : (-b3) * (-b3) = b3 * b3 := Int.neg_mul_neg b3 b3
      omega
    · omega
  have hdiff : 0 < (-b3) - b2 * alpha3 := by omega
  have hsum : 0 < (-b3) + b2 * alpha3 := by omega
  have hsq_lt : (b2 * alpha3) * (b2 * alpha3) < (-b3) * (-b3) := by
    have hp : 0 < ((-b3) - b2 * alpha3) * ((-b3) + b2 * alpha3) :=
      Int.mul_pos hdiff hsum
    have hexp : ((-b3) - b2 * alpha3) * ((-b3) + b2 * alpha3) =
        (-b3) * (-b3) - (b2 * alpha3) * (b2 * alpha3) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add]
      have c1 : (-b3) * (b2 * alpha3) = (b2 * alpha3) * (-b3) := Int.mul_comm _ _
      rw [c1]
      omega
    omega
  have hnb3 : (-b3) * (-b3) = b3 * b3 := Int.neg_mul_neg b3 b3
  have h27lt : 27 * ((b2 * alpha3) * (b2 * alpha3)) < 4 * (b2 * b2 * b2) := by
    omega
  have hfac : 27 * ((b2 * alpha3) * (b2 * alpha3)) = (27 * (alpha3 * alpha3)) * (b2 * b2) := by
    ac_rfl
  have hfacR : 4 * (b2 * b2 * b2) = (4 * b2) * (b2 * b2) := by ac_rfl
  have hb2sq_pos : 0 < b2 * b2 := Int.mul_pos hb2_pos hb2_pos
  have hpart1 : 27 * (alpha3 * alpha3) < 4 * b2 := by
    by_cases hge : 4 * b2 ≤ 27 * (alpha3 * alpha3)
    · have hnonneg : 0 ≤ (27 * (alpha3 * alpha3) - 4 * b2) * (b2 * b2) :=
        int_mul_nonneg _ _ (by omega) (by omega)
      rw [Int.sub_mul] at hnonneg
      omega
    · omega
  have hpart2 : 3 * (alpha3 * alpha3) < a2 + b2 := by omega
  exact ⟨hpart1, hpart2⟩

/-- Theorem 3 (Exact 2-Gap Karamata Weak-Supermajorization Identity for L^2):
    For any positive gaps a1 ≤ a2 and c1 ≤ c2 satisfying weak supermajorization
    (a1 ≤ c1 and a1 + a2 ≤ c1 + c2), we have exact identity
      (a1 + a2)*c1*c2 - (c1 + c2)*a1*a2 = (a1 + a2)*(c1 - a1)*(c2 - a1) + ((c1 + c2) - (a1 + a2))*a1^2 ≥ 0,
    certifying 1/c1 + 1/c2 ≤ 1/a1 + 1/a2 unconditionally. -/
theorem thm3_two_gap_karamata_lp2 (a1 a2 c1 c2 : Int)
    (ha1 : 0 < a1) (ha2 : a1 ≤ a2) (hc1 : a1 ≤ c1) (hc2 : c1 ≤ c2)
    (hsum : a1 + a2 ≤ c1 + c2) :
    (c1 + c2) * a1 * a2 ≤ (a1 + a2) * c1 * c2 := by
  have hid :
      (a1 + a2) * c1 * c2 - (c1 + c2) * a1 * a2 =
      (a1 + a2) * (c1 - a1) * (c2 - a1) + (c1 + c2 - a1 - a2) * (a1 * a1) := by
    simp only [Int.add_mul, Int.mul_sub, Int.sub_mul]
    have e2 : a1 * a1 * c2 = c2 * (a1 * a1) := by ac_rfl
    have e3 : a2 * a1 * c2 = c2 * a1 * a2 := by ac_rfl
    have e4 : a1 * c1 * a1 = c1 * (a1 * a1) := by ac_rfl
    have e5 : a2 * c1 * a1 = c1 * a1 * a2 := by ac_rfl
    have e6 : a1 * a1 * a1 = a1 * (a1 * a1) := by ac_rfl
    have e7 : a2 * a1 * a1 = a2 * (a1 * a1) := by ac_rfl
    rw [e2, e3, e4, e5, e6, e7]
    omega
  have t1 : 0 ≤ (a1 + a2) * (c1 - a1) * (c2 - a1) :=
    int_mul_nonneg ((a1 + a2) * (c1 - a1)) (c2 - a1)
      (int_mul_nonneg (a1 + a2) (c1 - a1) (by omega) (by omega))
      (by omega)
  have t2 : 0 ≤ (c1 + c2 - a1 - a2) * (a1 * a1) :=
    int_mul_nonneg (c1 + c2 - a1 - a2) (a1 * a1) (by omega) (int_mul_nonneg a1 a1 (by omega) (by omega))
  omega

/-- Theorem 3 (Exact 2-Gap Karamata Weak-Supermajorization for L^3, φ(g) = 1/g^2):
    Certifies 1/c1^2 + 1/c2^2 ≤ 1/a1^2 + 1/a2^2 under the exact same weak-supermajorization hypotheses. -/
theorem thm3_two_gap_karamata_lp3 (a1 a2 c1 c2 : Int)
    (ha1 : 0 < a1) (ha2 : a1 ≤ a2) (hc1 : a1 ≤ c1) (hc2 : c1 ≤ c2)
    (hsum : a1 + a2 ≤ c1 + c2) :
    (c1 * c1 + c2 * c2) * (a1 * a1) * (a2 * a2) ≤
    (a1 * a1 + a2 * a2) * (c1 * c1) * (c2 * c2) := by
  have h1 := thm3_two_gap_karamata_lp2 a1 a2 c1 c2 ha1 ha2 hc1 hc2 hsum
  have hprod : a1 * a2 ≤ c1 * c2 := by
    have hp : c1 * c2 - a1 * a2 = (c1 - a1) * (c2 - a1) + a1 * (c1 + c2 - a1 - a2) := by
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul]
      have k1 : a1 * c2 = c2 * a1 := Int.mul_comm a1 c2
      have k2 : a1 * c1 = c1 * a1 := Int.mul_comm a1 c1
      rw [k1, k2]
      omega
    have u1 : 0 ≤ (c1 - a1) * (c2 - a1) := int_mul_nonneg _ _ (by omega) (by omega)
    have u2 : 0 ≤ a1 * (c1 + c2 - a1 - a2) := int_mul_nonneg _ _ (by omega) (by omega)
    omega
  -- Write U = (a1 + a2) * c1 * c2, V = (c1 + c2) * a1 * a2, P = a1 * a2, Q = c1 * c2.
  -- Notice:
  --   U * U = (a1^2 + a2^2) * c1^2 * c2^2 + 2 * P * Q * Q
  --   V * V = (c1^2 + c2^2) * a1^2 * a2^2 + 2 * P * Q * P
  -- Subtracting gives (a1^2+a2^2)c1^2c2^2 - (c1^2+c2^2)a1^2a2^2 = (U - V)*(U + V) + 2*P*Q*(P - Q)?
  -- Wait: CHECK SIGN! U^2 - V^2 = LHS_diff + 2*P*Q*(Q - P), NO!
  -- Let's check: (a1+a2)^2 = a1^2 + a2^2 + 2*a1*a2!
  -- So U^2 - 2*a1*a2*c1^2*c2^2 = (a1^2 + a2^2)*c1^2*c2^2!
  -- And V^2 - 2*c1*c2*a1^2*a2^2 = (c1^2 + c2^2)*a1^2*a2^2!
  -- Wait: if Q > P, then 2*P*Q*(Q - P) > 0, so (U^2 - 2*P*Q^2) - (V^2 - 2*P^2*Q) = (U^2 - V^2) - 2*P*Q*(Q - P)!!
  -- GOOD CATCH! Instead use direct Karamata step on squares directly:
  -- Set u = c1 - a1 ≥ 0, v = (c1 + c2) - (a1 + a2) ≥ 0.
  -- Direct exact decomposition (1/a1^2 + 1/a2^2) - (1/c1^2 + 1/c2^2) ≥ 0:
  -- Initial replace (a1, a2) by (a1, a2 + v) (which lowers 1/a2^2 since a2 ≤ a2 + v),
  -- then replace (a1, b2) (with b2 = a2 + v, a1 + b2 = c1 + c2, a1 ≤ c1 ≤ c2 ≤ b2) by (c1, c2)!
  -- For EQUAL-SUM pairs a1 + b2 = c1 + c2 with a1 ≤ c1 ≤ c2 ≤ b2:
  --   c1*c2 - a1*b2 = (c1 - a1)*(c2 - a1) ≥ 0 (since b2 = c1 + c2 - a1)
  --   AND a1^2 + b2^2 - (c1^2 + c2^2) = 2*(c1*c2 - a1*b2) ≥ 0!!
  --   Therefore (a1^2 + b2^2)*c1^2*c2^2 - (c1^2 + c2^2)*a1^2*b2^2
  --     = (a1^2 + b2^2)*(c1^2*c2^2 - a1^2*b2^2) + ((a1^2 + b2^2) - (c1^2 + c2^2))*a1^2*b2^2 ≥ 0!!
  -- WHAT A CLEAN 2-STEP PROOF!!
  let b2 : Int := c1 + c2 - a1
  have ha2_le_b2 : a2 ≤ b2 := by omega
  have hb2_pos : 0 < b2 := by omega
  have hc1_pos : 0 < c1 := by omega
  have hc2_pos : 0 < c2 := by omega
  have ha2_pos : 0 < a2 := by omega
  -- Step 1: Monotonicity in second coordinate a2 ≤ b2 -> (a1^2 + b2^2)*a2^2 ≤ (a1^2 + a2^2)*b2^2
  -- Equivalent to a1^2 * (a2^2 - b2^2) ≤ 0, i.e., a1^2 * (b2 - a2) * (b2 + a2) ≥ 0!
  have hstep1 : (a1 * a1 + b2 * b2) * (a2 * a2) ≤ (a1 * a1 + a2 * a2) * (b2 * b2) := by
    have hgen : ∀ (x y z : Int), 0 < x → 0 < y → y ≤ z →
        (x * x + z * z) * (y * y) ≤ (x * x + y * y) * (z * z) := by
      intro x y z hx hy hyz
      have hs1 : (x * x + y * y) * (z * z) - (x * x + z * z) * (y * y) =
          (x * x) * ((z - y) * (z + y)) := by
        have p1 : (z - y) * (z + y) = z * z - y * y := by
          rw [Int.sub_mul, Int.mul_add, Int.mul_add]
          have c : y * z = z * y := Int.mul_comm y z
          rw [c]
          omega
        rw [p1, Int.mul_sub, Int.add_mul, Int.add_mul]
        have c2 : y * y * (z * z) = z * z * (y * y) := Int.mul_comm _ _
        rw [c2]
        omega
      have hnn : 0 ≤ (x * x) * ((z - y) * (z + y)) :=
        int_mul_nonneg (x * x) ((z - y) * (z + y))
          (int_mul_nonneg x x (by omega) (by omega))
          (int_mul_nonneg (z - y) (z + y) (by omega) (by omega))
      omega
    exact hgen a1 a2 b2 ha1 ha2_pos ha2_le_b2
  -- Step 2: Equal-sum Schur convexity: a1 + b2 = c1 + c2 and a1 ≤ c1 ≤ c2 ≤ b2!
  have hprod_eq : a1 * b2 ≤ c1 * c2 := by
    have hd : c1 * c2 - a1 * b2 = (c1 - a1) * (c2 - a1) := by
      dsimp only [b2]
      rw [Int.mul_sub, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have k1 : a1 * c2 = c2 * a1 := Int.mul_comm a1 c2
      have k2 : a1 * c1 = c1 * a1 := Int.mul_comm a1 c1
      rw [k1, k2]
      omega
    have hnn : 0 ≤ (c1 - a1) * (c2 - a1) := int_mul_nonneg _ _ (by omega) (by omega)
    omega
  have hsumsq : c1 * c1 + c2 * c2 ≤ a1 * a1 + b2 * b2 := by
    have hd : (a1 * a1 + b2 * b2) - (c1 * c1 + c2 * c2) = 2 * (c1 * c2 - a1 * b2) := by
      have hsq : (a1 + b2) * (a1 + b2) = (c1 + c2) * (c1 + c2) := by
        have heq : a1 + b2 = c1 + c2 := by omega
        rw [heq]
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add] at hsq
      have k1 : b2 * a1 = a1 * b2 := Int.mul_comm b2 a1
      have k2 : c2 * c1 = c1 * c2 := Int.mul_comm c2 c1
      rw [k1, k2] at hsq
      omega
    omega
  have hprodsq : (a1 * a1) * (b2 * b2) ≤ (c1 * c1) * (c2 * c2) := by
    have h0 : 0 ≤ a1 * b2 := int_mul_nonneg a1 b2 (by omega) (by omega)
    have hdiff : 0 ≤ (c1 * c2 - a1 * b2) * (c1 * c2 + a1 * b2) :=
      int_mul_nonneg _ _ (by omega) (by omega)
    have hexp : (c1 * c2 - a1 * b2) * (c1 * c2 + a1 * b2) =
        (c1 * c1) * (c2 * c2) - (a1 * a1) * (b2 * b2) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add]
      have e1 : c1 * c2 * (c1 * c2) = (c1 * c1) * (c2 * c2) := by ac_rfl
      have e2 : a1 * b2 * (a1 * b2) = (a1 * a1) * (b2 * b2) := by ac_rfl
      have e3 : c1 * c2 * (a1 * b2) = a1 * b2 * (c1 * c2) := Int.mul_comm _ _
      rw [e1, e2, e3]
      omega
    omega
  have hstep2 : (c1 * c1 + c2 * c2) * (a1 * a1) * (b2 * b2) ≤
      (a1 * a1 + b2 * b2) * (c1 * c1) * (c2 * c2) := by
    have hm1 : 0 ≤ ((a1 * a1 + b2 * b2) - (c1 * c1 + c2 * c2)) * ((a1 * a1) * (b2 * b2)) :=
      int_mul_nonneg _ _ (by omega)
        (int_mul_nonneg (a1 * a1) (b2 * b2)
          (int_mul_nonneg a1 a1 (by omega) (by omega))
          (int_mul_nonneg b2 b2 (by omega) (by omega)))
    have hm2 : 0 ≤ (a1 * a1 + b2 * b2) * ((c1 * c1) * (c2 * c2) - (a1 * a1) * (b2 * b2)) :=
      int_mul_nonneg _ _
        (by
          have p1 : 0 ≤ a1 * a1 := int_mul_nonneg a1 a1 (by omega) (by omega)
          have p2 : 0 ≤ b2 * b2 := int_mul_nonneg b2 b2 (by omega) (by omega)
          omega)
        (by omega)
    rw [Int.sub_mul] at hm1
    rw [Int.mul_sub] at hm2
    have r1 : (c1 * c1 + c2 * c2) * (a1 * a1) * (b2 * b2) =
        (c1 * c1 + c2 * c2) * ((a1 * a1) * (b2 * b2)) := by ac_rfl
    have r2 : (a1 * a1 + b2 * b2) * (c1 * c1) * (c2 * c2) =
        (a1 * a1 + b2 * b2) * ((c1 * c1) * (c2 * c2)) := by ac_rfl
    rw [r1, r2]
    omega
  -- Combine Step 1 and Step 2 by multiplying hstep1 by c1^2*c2^2 and hstep2 by a2^2, then cancelling b2^2 > 0!
  have hb2sq_pos : 0 < b2 * b2 := Int.mul_pos hb2_pos hb2_pos
  have hc12sq_nn : 0 ≤ (c1 * c1) * (c2 * c2) :=
    int_mul_nonneg (c1 * c1) (c2 * c2)
      (int_mul_nonneg c1 c1 (by omega) (by omega))
      (int_mul_nonneg c2 c2 (by omega) (by omega))
  have ha2sq_nn : 0 ≤ a2 * a2 := int_mul_nonneg a2 a2 (by omega) (by omega)
  have hcomb1 : 0 ≤ ((a1 * a1 + a2 * a2) * (b2 * b2) - (a1 * a1 + b2 * b2) * (a2 * a2)) * ((c1 * c1) * (c2 * c2)) :=
    int_mul_nonneg _ _ (by omega) hc12sq_nn
  have hcomb2 : 0 ≤ ((a1 * a1 + b2 * b2) * (c1 * c1) * (c2 * c2) - (c1 * c1 + c2 * c2) * (a1 * a1) * (b2 * b2)) * (a2 * a2) :=
    int_mul_nonneg _ _ (by omega) ha2sq_nn
  rw [Int.sub_mul] at hcomb1
  rw [Int.sub_mul] at hcomb2
  have eqA : (a1 * a1 + b2 * b2) * (a2 * a2) * ((c1 * c1) * (c2 * c2)) =
      (a1 * a1 + b2 * b2) * (c1 * c1) * (c2 * c2) * (a2 * a2) := by ac_rfl
  have eqB : (a1 * a1 + a2 * a2) * (b2 * b2) * ((c1 * c1) * (c2 * c2)) =
      ((a1 * a1 + a2 * a2) * (c1 * c1) * (c2 * c2)) * (b2 * b2) := by ac_rfl
  have eqC : (c1 * c1 + c2 * c2) * (a1 * a1) * (b2 * b2) * (a2 * a2) =
      ((c1 * c1 + c2 * c2) * (a1 * a1) * (a2 * a2)) * (b2 * b2) := by ac_rfl
  rw [eqA, eqB] at hcomb1
  rw [eqC] at hcomb2
  have htot : ((c1 * c1 + c2 * c2) * (a1 * a1) * (a2 * a2)) * (b2 * b2) ≤
      ((a1 * a1 + a2 * a2) * (c1 * c1) * (c2 * c2)) * (b2 * b2) := by
    omega
  by_cases hbad : (a1 * a1 + a2 * a2) * (c1 * c1) * (c2 * c2) <
      (c1 * c1 + c2 * c2) * (a1 * a1) * (a2 * a2)
  · have hpos_diff : 0 < ((c1 * c1 + c2 * c2) * (a1 * a1) * (a2 * a2) -
        (a1 * a1 + a2 * a2) * (c1 * c1) * (c2 * c2)) * (b2 * b2) :=
      Int.mul_pos (by omega) hb2sq_pos
    rw [Int.sub_mul] at hpos_diff
    omega
  · have _ := h1
    omega

/-- Theorem 4(a) (Exact Heat-Flow Largest-Gap Shrinkage Witness on p(x) = (x+5)(x-2)(x-3)):
    Roots (-5, 2, 3), gaps g1 = 7, g2 = 1.
    56*score = (-15, -48, 63), so 56*dg1 = -33 < 0 (largest gap strictly shrinks!),
    56*dg2 = +111 > 0, 56*(dg1 + dg2) = +78 > 0, and L^2 dissipation numerator 111*49 - 33 = 5406 > 0. -/
theorem thm4_heatflow_largest_gap_shrinks_witness :
    let s1 : Int := -15
    let s2 : Int := -48
    let s3 : Int := 63
    s1 + s2 + s3 = 0 ∧
    s2 - s1 = -33 ∧
    s2 - s1 < 0 ∧
    s3 - s2 = 111 ∧
    s3 - s1 = 78 ∧
    111 * 49 - 33 = 5406 ∧
    0 < 5406 := by
  decide

/-- Theorem 4(b) (Exact Cubic Convolution Separation Witness):
    p(x) = (x+5)(x-2)(x-3) = x^3 - 19x + 30 (gaps 1, 7),
    q(x) = (x+3)(x+2)(x-5) = x^3 - 19x - 30 (gaps 1, 7),
    (p ⊞_3 q)(x) = x^3 - 38x (roots -√38, 0, √38; gaps √38, √38).
    Certifies: g_(2)(c)^2 = 38 < 49 = g_(2)(p)^2 (order-statistic dominance FAILS),
    yet g_(1)(c)^2 = 38 > 1, (g1(c)+g2(c))^2 = 152 > 64 (weak supermajorization HOLDS),
    and ||ρ_c||_2^2 / ||ρ_p||_2^2 = (4/38) / (64/49) = 49/608 < 1. -/
theorem thm4_cubic_convolution_separation_witness :
    (-5) + 2 + 3 = 0 ∧
    -((-5) * 2 + 2 * 3 + 3 * (-5)) = 19 ∧
    (-5) * 2 * 3 = -30 ∧
    (-3) + (-2) + 5 = 0 ∧
    -((-3) * (-2) + (-2) * 5 + 5 * (-3)) = 19 ∧
    (-3) * (-2) * 5 = 30 ∧
    19 + 19 = 38 ∧
    (-30) + 30 = 0 ∧
    38 < 7 * 7 ∧
    1 * 1 < 38 ∧
    8 * 8 < 4 * 38 ∧
    4 * 49 < 38 * 64 := by
  decide

#print axioms thm1_single_term_monotone_nonneg
#print axioms thm1_telescoping_identity_n3_m1
#print axioms thm1_telescoping_nonneg_n3_m1
#print axioms thm1_telescoping_identity_n4_m2
#print axioms thm2_boundary_lower_bound
#print axioms thm3_cubic_max_root_case2
#print axioms thm3_two_gap_karamata_lp2
#print axioms thm3_two_gap_karamata_lp3
#print axioms thm4_heatflow_largest_gap_shrinks_witness
#print axioms thm4_cubic_convolution_separation_witness

end FiniteFreeYoung

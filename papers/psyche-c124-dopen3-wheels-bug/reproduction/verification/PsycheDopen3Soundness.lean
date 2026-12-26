/-
Pure Lean 4 (Init-only, 0 sorryAx) formalization for PSYCHE this check:
1. Exact Three-Cone Planar Crossing Theorems (three_cone_crossing_left, three_cone_crossing_right):
   Every 2D configuration with x3 < x6 < x5 at y = eps > 0 and contact points
   qL, qR in {y <= 0} obeying strict slope separation forces a strict crossing point w
   strictly between qL and (x6, eps) (when yL <= yR) or qR and (x6, eps) (when yR < yL).
2. Wire Wheel distinct-spokes lemma (Ruys de Perez-Matusevich-Shiu Lemma 4.3)
   via finite Nat bitmasks + C24+{124} -> C4_sub restriction verification.
3. Exact integer Farkas dot-product contradiction soundness.
-/

theorem crossing_alg_left (x3 x6 xL xR d e : Int) :
    let p := (xR - x6) * d - (xL - x6) * e
    let q := (x6 - x3) * d
    ((q * xR + p * x3) - x6 * (p + q)) * d =
    (xL - x6) * (q * e) := by
  intro p q
  dsimp only [p, q]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
  -- Now every term is a product of atoms; orient products canonically via Int.mul_comm / Int.mul_assoc
  have m1 : x6 * x3 * d * d = x3 * (x6 * d * d) := by ac_rfl
  have m2 : x6 * d * xR * d = xR * d * (x6 * d) := by ac_rfl
  have m3 : x3 * d * xR * d = xR * d * x3 * d := by ac_rfl
  have m4 : x6 * (xR * d) * d = xR * d * (x6 * d) := by ac_rfl
  have m5 : x6 * (xL * e) * d = xL * e * (x6 * d) := by ac_rfl
  have m6 : x6 * (x6 * e) * d = x6 * (x6 * d * e) := by ac_rfl
  have m7 : x6 * (x6 * d) * d = x6 * (x6 * d * d) := by ac_rfl
  have m8 : x6 * (x3 * d) * d = x3 * (x6 * d * d) := by ac_rfl
  have m9 : x6 * d * x3 * d = x3 * (x6 * d * d) := by ac_rfl
  have m10 : xL * (x6 * d * e) = xL * e * (x6 * d) := by ac_rfl
  have m11 : xL * (x3 * d * e) = xL * e * x3 * d := by ac_rfl
  have m12 : x6 * (x3 * d * e) = x3 * (x6 * d * e) := by ac_rfl
  have m13 : xL * e * (x6 * d) = xL * (x6 * d * e) := by ac_rfl
  have m14 : x3 * (x6 * d * e) = x6 * e * x3 * d := by ac_rfl
  omega

/-- Case 1 of Three-Cone Planar Crossing (yL <= yR). -/
theorem three_cone_crossing_left
    (eps x3 x6 x5 xL yL xR yR : Int)
    (heps : eps > 0)
    (h36 : x3 < x6)
    (h65 : x6 < x5)
    (hyL : yL <= 0)
    (hyR : yR <= 0)
    (hLR : yL <= yR)
    (hslope : (xL - x6) * (eps - yR) < (xR - x6) * (eps - yL)) :
    let p := (xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)
    let q := (x6 - x3) * (eps - yL)
    let den := p + q
    let wx := q * xR + p * x3
    let wy := q * yR + p * eps
    p > 0 ∧ q > 0 ∧ den > 0 ∧
    (wx - x6 * den) * (eps - yL) = (xL - x6) * (eps * den - wy) ∧
    wy > yR * den ∧ wy > yL * den ∧ wy < eps * den := by
  have _u1 : x6 < x5 := h65
  have _u2 : eps > 0 := heps
  have hepsL : eps - yL > 0 := by omega
  have hepsR : eps - yR > 0 := by omega
  have h63 : x6 - x3 > 0 := by omega
  have hp : (xR - x6) * (eps - yL) - (xL - x6) * (eps - yR) > 0 := by omega
  have hq : (x6 - x3) * (eps - yL) > 0 := Int.mul_pos h63 hepsL
  have hden : ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x6 - x3) * (eps - yL) > 0 := by omega
  refine ⟨hp, hq, hden, ?_, ?_, ?_, ?_⟩
  · have hcol := crossing_alg_left x3 x6 xL xR (eps - yL) (eps - yR)
    dsimp only at hcol ⊢
    have heq_y : eps * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x6 - x3) * (eps - yL)) -
                 ((x6 - x3) * (eps - yL) * yR + ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * eps) =
                 (x6 - x3) * (eps - yL) * (eps - yR) := by
      have hm1 : eps * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x6 - x3) * (eps - yL)) =
                 eps * ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + eps * ((x6 - x3) * (eps - yL)) := Int.mul_add ..
      have hm2 : ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * eps =
                 eps * ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) := Int.mul_comm ..
      have hm3 : eps * ((x6 - x3) * (eps - yL)) - (x6 - x3) * (eps - yL) * yR =
                 (x6 - x3) * (eps - yL) * (eps - yR) := by
        rw [Int.mul_comm eps _, ← Int.mul_sub]
      omega
    rw [heq_y]
    exact hcol
  · have hpos : ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * (eps - yR) > 0 := Int.mul_pos hp hepsR
    have heq : (x6 - x3) * (eps - yL) * yR + ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * eps -
               yR * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x6 - x3) * (eps - yL)) =
               ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * (eps - yR) := by
      have hm1 : yR * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x6 - x3) * (eps - yL)) =
                 yR * ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + yR * ((x6 - x3) * (eps - yL)) := Int.mul_add ..
      have hm2 : yR * ((x6 - x3) * (eps - yL)) = (x6 - x3) * (eps - yL) * yR := Int.mul_comm ..
      have hm3 : ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * eps -
                 yR * ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) =
                 ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * (eps - yR) := by
        rw [Int.mul_comm yR _, ← Int.mul_sub]
      omega
    omega
  · have hRL : yR - yL >= 0 := by omega
    have ha : ((x6 - x3) * (eps - yL)) * (yR - yL) >= 0 := Int.mul_nonneg (Int.le_of_lt hq) hRL
    have hb : ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * (eps - yL) > 0 := Int.mul_pos hp hepsL
    have heq : (x6 - x3) * (eps - yL) * yR + ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * eps -
               yL * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x6 - x3) * (eps - yL)) =
               ((x6 - x3) * (eps - yL)) * (yR - yL) +
               ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * (eps - yL) := by
      have hm1 : yL * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x6 - x3) * (eps - yL)) =
                 yL * ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + yL * ((x6 - x3) * (eps - yL)) := Int.mul_add ..
      have hm2 : (x6 - x3) * (eps - yL) * yR - yL * ((x6 - x3) * (eps - yL)) =
                 (x6 - x3) * (eps - yL) * (yR - yL) := by
        rw [Int.mul_comm yL _, ← Int.mul_sub]
      have hm3 : ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * eps -
                 yL * ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) =
                 ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * (eps - yL) := by
        rw [Int.mul_comm yL _, ← Int.mul_sub]
      omega
    omega
  · have hpos : ((x6 - x3) * (eps - yL)) * (eps - yR) > 0 := Int.mul_pos hq hepsR
    have heq : eps * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x6 - x3) * (eps - yL)) -
               ((x6 - x3) * (eps - yL) * yR + ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * eps) =
               ((x6 - x3) * (eps - yL)) * (eps - yR) := by
      have hm1 : eps * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x6 - x3) * (eps - yL)) =
                 eps * ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + eps * ((x6 - x3) * (eps - yL)) := Int.mul_add ..
      have hm2 : ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * eps =
                 eps * ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) := Int.mul_comm ..
      have hm3 : eps * ((x6 - x3) * (eps - yL)) - (x6 - x3) * (eps - yL) * yR =
                 (x6 - x3) * (eps - yL) * (eps - yR) := by
        rw [Int.mul_comm eps _, ← Int.mul_sub]
      omega
    omega

/-- Case 2 of Three-Cone Planar Crossing (yR <= yL): symmetric by reflection x -> -x. -/
theorem three_cone_crossing_right
    (eps x3 x6 x5 xL yL xR yR : Int)
    (heps : eps > 0)
    (h36 : x3 < x6)
    (h65 : x6 < x5)
    (hyL : yL <= 0)
    (hyR : yR <= 0)
    (hRL : yR <= yL)
    (hslope : (xL - x6) * (eps - yR) < (xR - x6) * (eps - yL)) :
    let p := (xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)
    let q := (x5 - x6) * (eps - yR)
    let den := p + q
    let wx := q * xL + p * x5
    let wy := q * yL + p * eps
    p > 0 ∧ q > 0 ∧ den > 0 ∧
    (wx - x6 * den) * (eps - yR) = (xR - x6) * (eps * den - wy) ∧
    wy > yL * den ∧ wy > yR * den ∧ wy < eps * den := by
  have hsubR : -xR - -x6 = -(xR - x6) := by omega
  have hsubL : -xL - -x6 = -(xL - x6) := by omega
  have hneg : (-xR - -x6) * (eps - yL) < (-xL - -x6) * (eps - yR) := by
    rw [hsubR, hsubL, Int.neg_mul, Int.neg_mul]; omega
  have hr := three_cone_crossing_left eps (-x5) (-x6) (-x3) (-xR) yR (-xL) yL
    heps (by omega) (by omega) hyR hyL hRL hneg
  dsimp only at hr ⊢
  have hp_eq : ((-xL - -x6) * (eps - yR) - (-xR - -x6) * (eps - yL)) =
               ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) := by
    rw [hsubL, hsubR, Int.neg_mul, Int.neg_mul]; omega
  have hq_eq : (-x6 - -x5) * (eps - yR) = (x5 - x6) * (eps - yR) := by
    rw [show (-x6 - -x5) = (x5 - x6) by omega]
  rcases hr with ⟨hp, hq, hden, hcol, hgt1, hgt2, hlt⟩
  simp only [hp_eq, hq_eq] at hp hq hden hcol hgt1 hgt2 hlt
  refine ⟨hp, hq, hden, ?_, hgt1, hgt2, hlt⟩
  have hwx : (x5 - x6) * (eps - yR) * (-xL) +
             ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * (-x5) -
             (-x6) * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x5 - x6) * (eps - yR)) =
             -(((x5 - x6) * (eps - yR) * xL +
               ((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) * x5) -
               x6 * (((xR - x6) * (eps - yL) - (xL - x6) * (eps - yR)) + (x5 - x6) * (eps - yR))) := by
    rw [Int.mul_neg, Int.mul_neg, Int.neg_mul]; omega
  rw [hwx, Int.neg_mul, hsubR, Int.neg_mul] at hcol
  omega

/-- Exact integer Farkas dot-product contradiction over (weight, lhs, rhs) triples. -/
def sumWL : List (Int × Int × Int) → Int
  | [] => 0
  | (w, l, _) :: ts => w * l + sumWL ts

def sumWR : List (Int × Int × Int) → Int
  | [] => 0
  | (w, _, r) :: ts => w * r + sumWR ts

theorem sumWL_le_sumWR : ∀ ts : List (Int × Int × Int),
    (∀ t ∈ ts, t.1 >= 0 ∧ t.2.1 <= t.2.2) → sumWL ts <= sumWR ts
  | [], _ => by simp [sumWL, sumWR]
  | (w, l, r) :: ts, h => by
    have h0 := h (w, l, r) (by simp)
    have ht : w * l <= w * r := Int.mul_le_mul_of_nonneg_left h0.2 h0.1
    have hr := sumWL_le_sumWR ts (fun t ht' => h t (by simp [ht']))
    simp only [sumWL, sumWR]
    omega

theorem sumWL_lt_sumWR : ∀ ts : List (Int × Int × Int),
    (∀ t ∈ ts, t.1 >= 0 ∧ t.2.1 <= t.2.2) →
    (∃ t ∈ ts, t.1 > 0 ∧ t.2.1 < t.2.2) →
    sumWL ts < sumWR ts
  | [], _, ⟨_, hm, _⟩ => by simp at hm
  | (w, l, r) :: ts, h, ⟨t, hm, hwt, hlt⟩ => by
    simp only [sumWL, sumWR]
    simp only [List.mem_cons] at hm
    rcases hm with rfl | hmem
    · have ht : w * l < w * r := Int.mul_lt_mul_of_pos_left hlt hwt
      have hr := sumWL_le_sumWR ts (fun u hu => h u (by simp [hu]))
      omega
    · have h0 := h (w, l, r) (by simp)
      have ht : w * l <= w * r := Int.mul_le_mul_of_nonneg_left h0.2 h0.1
      have hr := sumWL_lt_sumWR ts (fun u hu => h u (by simp [hu])) ⟨t, hmem, hwt, hlt⟩
      omega

theorem farkas_dot_contradiction
    (ts : List (Int × Int × Int))
    (h_all : ∀ t ∈ ts, t.1 >= 0 ∧ t.2.1 <= t.2.2)
    (h_strict : ∃ t ∈ ts, t.1 > 0 ∧ t.2.1 < t.2.2)
    (h_sum_zero : sumWL ts = 0)
    (h_rhs_le : sumWR ts <= 0) : False := by
  have hlt := sumWL_lt_sumWR ts h_all h_strict
  omega

/-- Finite bitmask verification that C24+{124} restricts on {1,3,5,6} (bits 0,2,4,5) to C4_sub. -/
def c124Masks : List Nat := [0, 7, 43, 25, 52, 3, 9, 11, 4, 16, 32]
def restrict1356 (m : Nat) : Nat :=
  (if (m &&& 1) != 0 then 1 else 0) +
  (if (m &&& 4) != 0 then 2 else 0) +
  (if (m &&& 16) != 0 then 4 else 0) +
  (if (m &&& 32) != 0 then 8 else 0)
def c4SubExpected : List Nat := [0, 1, 2, 3, 4, 5, 8, 9, 14]
def checkC124Restricts : Bool :=
  (c124Masks.all fun m => c4SubExpected.contains (restrict1356 m)) &&
  (c4SubExpected.all fun e => c124Masks.any fun m => restrict1356 m == e)

theorem c124_restricts_to_c4_sub : checkC124Restricts = true := by decide

/-- General Wire Wheel Lemma 4.3 (distinctness of spoke tips s_j \ tau). -/
theorem wire_wheel_distinct_spokes
    (C : List (List Nat))
    (s1 s2 s3 tau : List Nat)
    (h1 : ∃ c ∈ C, ∀ x, (x ∈ s1 ∨ x ∈ tau) → x ∈ c)
    (h12 : ∀ c ∈ C, (∀ x, (x ∈ s1 ∨ x ∈ s2) → x ∈ c) → (∀ x, (x ∈ s1 ∨ x ∈ s2 ∨ x ∈ s3) → x ∈ c))
    (hnone : ∀ c ∈ C, ¬ (∀ x, (x ∈ s1 ∨ x ∈ s2 ∨ x ∈ s3 ∨ x ∈ tau) → x ∈ c))
    (heq : ∀ x, (x ∈ s1 ∧ ¬ x ∈ tau) ↔ (x ∈ s2 ∧ ¬ x ∈ tau)) : False := by
  rcases h1 with ⟨c, hc, hcov1⟩
  have hcov12 : ∀ x, (x ∈ s1 ∨ x ∈ s2) → x ∈ c := by
    intro x hx
    rcases hx with hx1 | hx2
    · exact hcov1 x (Or.inl hx1)
    · by_cases ht : x ∈ tau
      · exact hcov1 x (Or.inr ht)
      · exact hcov1 x (Or.inl ((heq x).mpr ⟨hx2, ht⟩).1)
  have hcov123 := h12 c hc hcov12
  apply hnone c hc
  intro x hx
  rcases hx with hxs1 | hxs2 | hxs3 | hxtau
  · exact hcov123 x (Or.inl hxs1)
  · exact hcov123 x (Or.inr (Or.inl hxs2))
  · exact hcov123 x (Or.inr (Or.inr hxs3))
  · exact hcov1 x (Or.inr hxtau)

#print axioms three_cone_crossing_left
#print axioms three_cone_crossing_right
#print axioms farkas_dot_contradiction
#print axioms c124_restricts_to_c4_sub
#print axioms wire_wheel_distinct_spokes

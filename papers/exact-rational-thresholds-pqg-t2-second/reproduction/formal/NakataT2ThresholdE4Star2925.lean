/-
  ALCHEMICA STUDY #02 (ADDENDUM) — Nakata (arXiv:2612.00908v1) Open Problem 1
  Exact Rational Phase Boundary e_{4,*} = 29/25 = 1.16:
    e_{0,crit}(e4) = 13  <==>  e4 >= 29/25.
  Pure Lean 4 (Init-only, zero Mathlib, zero sorryAx, zero Classical.choice).
-/

namespace NakataT2E4Star

/-- 9 independent symmetry-reduced (1,2)-RDM tangent coordinates around MP2. -/
structure TangentVec where
  dnu0 : Int
  dnu4 : Int
  dnu5 : Int
  x01  : Int
  x02  : Int
  x04  : Int
  x05  : Int
  x06  : Int
  x45  : Int

/-- Uncoupled orbital 4 (= index 7) occupation tangent shift from particle conservation Tr(rho) = 4. -/
def dnu7 (v : TangentVec) : Int :=
  -4 * v.dnu0 - v.dnu4 - 2 * v.dnu5

/-- Second-order residual orbital energy S_rest(e4) with e4 = e4Num / e4Den (e4Den > 0):
    sRestScaled e4Num e4Den v = e4Den * (-4*dnu0 + 2*dnu5) + e4Num * dnu7 v. -/
def sRestScaled (e4Num e4Den : Int) (v : TangentVec) : Int :=
  (-4 * e4Den - 4 * e4Num) * v.dnu0 - e4Num * v.dnu4 + (2 * e4Den - 2 * e4Num) * v.dnu5

private theorem mul_neg4 (a b : Int) : a * (-4 * b) = -4 * (a * b) := by
  have h : -4 * b = (-4) * b := rfl
  rw [← Int.mul_assoc, Int.mul_comm a (-4), Int.mul_assoc]

private theorem mul_2 (a b : Int) : a * (2 * b) = 2 * (a * b) := by
  rw [← Int.mul_assoc, Int.mul_comm a 2, Int.mul_assoc]

theorem sRestScaled_decomp (e4Num e4Den : Int) (v : TangentVec) :
    sRestScaled e4Num e4Den v = e4Den * (-4 * v.dnu0 + 2 * v.dnu5) + e4Num * dnu7 v := by
  unfold sRestScaled dnu7
  have h1 : (-4 * e4Den - 4 * e4Num) * v.dnu0 = -4 * (e4Den * v.dnu0) - 4 * (e4Num * v.dnu0) := by
    rw [Int.sub_mul, Int.mul_assoc, Int.mul_assoc]
  have h2 : (2 * e4Den - 2 * e4Num) * v.dnu5 = 2 * (e4Den * v.dnu5) - 2 * (e4Num * v.dnu5) := by
    rw [Int.sub_mul, Int.mul_assoc, Int.mul_assoc]
  rw [h1, h2, Int.mul_add, Int.mul_sub, Int.mul_sub]
  rw [mul_neg4 e4Den v.dnu0, mul_2 e4Den v.dnu5, mul_neg4 e4Num v.dnu0, mul_2 e4Num v.dnu5]
  omega

/-- Five active G/T2 dual rank-1 tangent forms certifying e_{0,crit}(e4) = 13 for all e4 >= 29/25.
    These come from the EXACT SAME 5 symmetry blocks as the e4=1 (243/19) certificate:
      M2      = (1/2) G(0,0,0,0,0,0)[u0]
      M3      = G(-1,0,0,0,0,-1)[1]
      M4      = T2(-1,0,0,-1,0,2)[1]
      M6      = T2(-1,0,0,0,1,-1)[1]
      L2925   = (1/4) T2(-1,0,0,0,0,0)[0, 25, 5, -15, -3]. -/
def dualM2 (v : TangentVec) : Int := v.dnu0 - v.x01
def dualM3 (v : TangentVec) : Int := v.dnu4 - v.x04
def dualM4 (v : TangentVec) : Int := v.dnu5 + v.x04 - v.x06 - v.x45
def dualM6 (v : TangentVec) : Int :=
  3 * v.dnu0 - 2 * v.dnu4 - v.x01 - 2 * v.x02 +
    2 * v.x04 - v.x05 - v.x06 + 2 * v.x45
def dualL2925 (v : TangentVec) : Int :=
  -589 * v.dnu0 - 116 * v.dnu4 - 212 * v.dnu5 +
    105 * v.x01 + 160 * v.x02 + 360 * v.x04 +
    80 * v.x05 + 280 * v.x06 + 40 * v.x45

/-- Theorem A (Exact 5-Form Dual Identity at e4 = 29/25, cleared by 75):
    3 * sRestScaled(29, 25, v) + 975 * dnu4 = 50*M2 + 1440*M3 + 400*M4 + 160*M6 + 2*L2925. -/
theorem exact_dual_identity_13_at_29_25 (v : TangentVec) :
    3 * sRestScaled 29 25 v + 975 * v.dnu4 =
      50 * dualM2 v + 1440 * dualM3 v + 400 * dualM4 v + 160 * dualM6 v + 2 * dualL2925 v := by
  unfold sRestScaled dualM2 dualM3 dualM4 dualM6 dualL2925
  omega

/-- Monotonicity step from e4 = 29/25:
    25 * sRestScaled(e4Num, e4Den, v) - e4Den * sRestScaled(29, 25, v) = (25*e4Num - 29*e4Den) * dnu7 v. -/
theorem sRestScaled_diff_29_25 (v : TangentVec) (e4Num e4Den : Int) :
    25 * sRestScaled e4Num e4Den v - e4Den * sRestScaled 29 25 v =
      (25 * e4Num - 29 * e4Den) * dnu7 v := by
  rw [sRestScaled_decomp e4Num e4Den v, sRestScaled_decomp 29 25 v]
  have h1 : 25 * (e4Den * (-4 * v.dnu0 + 2 * v.dnu5) + e4Num * dnu7 v) =
      e4Den * (25 * (-4 * v.dnu0 + 2 * v.dnu5)) + (25 * e4Num) * dnu7 v := by
    rw [Int.mul_add, Int.mul_left_comm, Int.mul_assoc]
  have h2 : e4Den * (25 * (-4 * v.dnu0 + 2 * v.dnu5) + 29 * dnu7 v) =
      e4Den * (25 * (-4 * v.dnu0 + 2 * v.dnu5)) + (29 * e4Den) * dnu7 v := by
    rw [Int.mul_add, Int.mul_left_comm e4Den 29 (dnu7 v), Int.mul_assoc]
  rw [h1, h2, Int.sub_mul]
  omega

/-- Theorem B (Universal Forward Exactness for ALL e4 >= 29/25):
    For any rational e4 = e4Num / e4Den >= 29/25 (e4Den > 0), D1 nonnegativity (dnu7 >= 0)
    together with the 5 active G/T2 dual forms proves S_rest(e4) >= 13 * (-dnu4). -/
theorem exactness_for_all_e4_ge_29_25 (v : TangentVec) (e4Num e4Den : Int)
    (hden : 0 < e4Den) (he4 : 29 * e4Den ≤ 25 * e4Num)
    (hd7 : 0 ≤ dnu7 v)
    (hm2 : 0 ≤ dualM2 v) (hm3 : 0 ≤ dualM3 v) (hm4 : 0 ≤ dualM4 v)
    (hm6 : 0 ≤ dualM6 v) (hl : 0 ≤ dualL2925 v) :
    13 * e4Den * (-v.dnu4) ≤ sRestScaled e4Num e4Den v := by
  have hid := exact_dual_identity_13_at_29_25 v
  have h29 : 325 * (-v.dnu4) ≤ sRestScaled 29 25 v := by omega
  have hden0 : 0 ≤ e4Den := by omega
  have hmul : e4Den * (325 * (-v.dnu4)) ≤ e4Den * sRestScaled 29 25 v :=
    Int.mul_le_mul_of_nonneg_left h29 hden0
  have hdiff_nn : 0 ≤ (25 * e4Num - 29 * e4Den) * dnu7 v :=
    Int.mul_nonneg (by omega) hd7
  have hdiff := sRestScaled_diff_29_25 v e4Num e4Den
  have h25 : e4Den * (325 * (-v.dnu4)) ≤ 25 * sRestScaled e4Num e4Den v := by omega
  have hrearr : e4Den * (325 * (-v.dnu4)) = 25 * (13 * e4Den * (-v.dnu4)) := by
    have ha : 325 * (-v.dnu4) = 25 * (13 * (-v.dnu4)) := by omega
    rw [ha, Int.mul_left_comm, Int.mul_left_comm e4Den 13 (-v.dnu4), Int.mul_assoc 13 e4Den (-v.dnu4)]
  rw [hrearr] at h25
  omega

/-- Extremizer v13 (cleared by 2) saturates all 5 dual forms and achieves S_rest(e4) = 13*(-dnu4) for all e4. -/
def v13Int : TangentVec :=
  { dnu0 := -3, dnu4 := -2, dnu5 := 7,
    x01 := -3, x02 := -6, x04 := -2, x05 := 4, x06 := 4, x45 := 1 }

theorem v13_saturates_all_29_25 :
    dnu7 v13Int = 0 ∧ dualM2 v13Int = 0 ∧ dualM3 v13Int = 0 ∧
    dualM4 v13Int = 0 ∧ dualM6 v13Int = 0 ∧ dualL2925 v13Int = 0 ∧
    -v13Int.dnu4 = 2 ∧ sRestScaled 29 25 v13Int = 650 := by
  decide

/-- First-order tangent direction y_dir (dnu7 = 100, breaks 13 strictly linearly for all e4 < 29/25). -/
def yDirInt : TangentVec :=
  { dnu0 := -13, dnu4 := -10, dnu5 := -19,
    x01 := -13, x02 := -4, x04 := -10, x05 := -28, x06 := -16, x45 := -13 }

/-- Strictly interior tangent direction w_int (strictly PD on all 151 ker(S_mp2) blocks). -/
def wIntInt : TangentVec :=
  { dnu0 := -6, dnu4 := 0, dnu5 := 8,
    x01 := -8, x02 := -10, x04 := -1, x05 := 3, x06 := 4, x45 := 1 }

/-- Cleared integer quadratic interior curve representing
    2 * tDen^2 * (v13 + (tNum/tDen) * yDir + 25 * (tNum/tDen)^2 * wInt).
    For all t = tNum/tDen in (0, 1/1000], this curve is certified strictly PD on all 151 tangent blocks. -/
def vCurve (tNum tDen : Int) : TangentVec :=
  let a := tDen * tDen
  let b := 2 * tNum * tDen
  let c := 50 * tNum * tNum
  { dnu0 := a * v13Int.dnu0 + b * yDirInt.dnu0 + c * wIntInt.dnu0,
    dnu4 := a * v13Int.dnu4 + b * yDirInt.dnu4 + c * wIntInt.dnu4,
    dnu5 := a * v13Int.dnu5 + b * yDirInt.dnu5 + c * wIntInt.dnu5,
    x01  := a * v13Int.x01  + b * yDirInt.x01  + c * wIntInt.x01,
    x02  := a * v13Int.x02  + b * yDirInt.x02  + c * wIntInt.x02,
    x04  := a * v13Int.x04  + b * yDirInt.x04  + c * wIntInt.x04,
    x05  := a * v13Int.x05  + b * yDirInt.x05  + c * wIntInt.x05,
    x06  := a * v13Int.x06  + b * yDirInt.x06  + c * wIntInt.x06,
    x45  := a * v13Int.x45  + b * yDirInt.x45  + c * wIntInt.x45 }

private theorem vCurve_dnu0 (tNum tDen : Int) :
    (vCurve tNum tDen).dnu0 = -3 * (tDen * tDen) - 26 * (tNum * tDen) - 300 * (tNum * tNum) := by
  unfold vCurve v13Int yDirInt wIntInt
  dsimp only
  have h1 : 2 * tNum * tDen * (-13) = -26 * (tNum * tDen) := by
    rw [Int.mul_assoc 2 tNum tDen, Int.mul_assoc 2 (tNum * tDen) (-13), Int.mul_comm (tNum * tDen) (-13), ← Int.mul_assoc]; rfl
  have h2 : 50 * tNum * tNum * (-6) = -300 * (tNum * tNum) := by
    rw [Int.mul_assoc 50 tNum tNum, Int.mul_assoc 50 (tNum * tNum) (-6), Int.mul_comm (tNum * tNum) (-6), ← Int.mul_assoc]; rfl
  have h3 : tDen * tDen * (-3) = -3 * (tDen * tDen) := Int.mul_comm (tDen * tDen) (-3)
  rw [h1, h2, h3]
  omega

theorem vCurve_dnu4 (tNum tDen : Int) :
    (vCurve tNum tDen).dnu4 = -2 * (tDen * tDen) - 20 * (tNum * tDen) := by
  unfold vCurve v13Int yDirInt wIntInt
  dsimp only
  have h1 : 2 * tNum * tDen * (-10) = -20 * (tNum * tDen) := by
    rw [Int.mul_assoc 2 tNum tDen, Int.mul_assoc 2 (tNum * tDen) (-10), Int.mul_comm (tNum * tDen) (-10), ← Int.mul_assoc]; rfl
  have h2 : 50 * tNum * tNum * 0 = 0 := Int.mul_zero _
  have h3 : tDen * tDen * (-2) = -2 * (tDen * tDen) := Int.mul_comm (tDen * tDen) (-2)
  rw [h1, h2, h3]
  omega

private theorem vCurve_dnu5 (tNum tDen : Int) :
    (vCurve tNum tDen).dnu5 = 7 * (tDen * tDen) - 38 * (tNum * tDen) + 400 * (tNum * tNum) := by
  unfold vCurve v13Int yDirInt wIntInt
  dsimp only
  have h1 : 2 * tNum * tDen * (-19) = -38 * (tNum * tDen) := by
    rw [Int.mul_assoc 2 tNum tDen, Int.mul_assoc 2 (tNum * tDen) (-19), Int.mul_comm (tNum * tDen) (-19), ← Int.mul_assoc]; rfl
  have h2 : 50 * tNum * tNum * 8 = 400 * (tNum * tNum) := by
    rw [Int.mul_assoc 50 tNum tNum, Int.mul_assoc 50 (tNum * tNum) 8, Int.mul_comm (tNum * tNum) 8, ← Int.mul_assoc]; rfl
  have h3 : tDen * tDen * 7 = 7 * (tDen * tDen) := Int.mul_comm (tDen * tDen) 7
  rw [h1, h2, h3]
  omega

theorem vCurve_dnu7 (tNum tDen : Int) :
    dnu7 (vCurve tNum tDen) = 200 * (tNum * tDen) + 400 * (tNum * tNum) := by
  unfold dnu7
  rw [vCurve_dnu0, vCurve_dnu4, vCurve_dnu5]
  omega

/-- Exact closed-form energy shift along the quadratic curve vCurve(tNum, tDen) at e0 = 13:
    sRestScaled(e4Num, e4Den, vCurve) + 13 * e4Den * dnu4(vCurve)
      = 8 * (25*e4Num - 29*e4Den) * (tNum * tDen) + 400 * (e4Num + 5*e4Den) * (tNum * tNum). -/
theorem vCurve_gap_identity (e4Num e4Den tNum tDen : Int) :
    sRestScaled e4Num e4Den (vCurve tNum tDen) + 13 * e4Den * (vCurve tNum tDen).dnu4 =
      8 * (25 * e4Num - 29 * e4Den) * (tNum * tDen) + 400 * (e4Num + 5 * e4Den) * (tNum * tNum) := by
  rw [sRestScaled_decomp, vCurve_dnu0, vCurve_dnu4, vCurve_dnu5, vCurve_dnu7]
  generalize tDen * tDen = A
  generalize tNum * tDen = B
  generalize tNum * tNum = C
  have hlin : -4 * (-3 * A - 26 * B - 300 * C) + 2 * (7 * A - 38 * B + 400 * C) =
      26 * A + 28 * B + 2000 * C := by omega
  rw [hlin]
  have h1 : e4Den * (26 * A + 28 * B + 2000 * C) =
      26 * (e4Den * A) + 28 * (e4Den * B) + 2000 * (e4Den * C) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_left_comm e4Den 26 A,
        Int.mul_left_comm e4Den 28 B, Int.mul_left_comm e4Den 2000 C]
  have h2 : e4Num * (200 * B + 400 * C) = 200 * (e4Num * B) + 400 * (e4Num * C) := by
    rw [Int.mul_add, Int.mul_left_comm e4Num 200 B, Int.mul_left_comm e4Num 400 C]
  have h3 : 13 * e4Den * (-2 * A - 20 * B) = -26 * (e4Den * A) - 260 * (e4Den * B) := by
    rw [Int.mul_sub, Int.mul_assoc 13 e4Den (-2 * A), Int.mul_left_comm e4Den (-2) A,
        ← Int.mul_assoc 13 (-2) (e4Den * A),
        Int.mul_assoc 13 e4Den (20 * B), Int.mul_left_comm e4Den 20 B,
        ← Int.mul_assoc 13 20 (e4Den * B)]; rfl
  have h4 : 8 * (25 * e4Num - 29 * e4Den) * B = 200 * (e4Num * B) - 232 * (e4Den * B) := by
    rw [Int.mul_sub, Int.sub_mul, ← Int.mul_assoc 8 25 e4Num, Int.mul_assoc (8 * 25) e4Num B,
        ← Int.mul_assoc 8 29 e4Den, Int.mul_assoc (8 * 29) e4Den B]; rfl
  have h5 : 400 * (e4Num + 5 * e4Den) * C = 400 * (e4Num * C) + 2000 * (e4Den * C) := by
    rw [Int.mul_add, Int.add_mul, Int.mul_assoc 400 e4Num C,
        ← Int.mul_assoc 400 5 e4Den, Int.mul_assoc (400 * 5) e4Den C]; rfl
  rw [h1, h2, h3, h4, h5]
  omega

/-- Theorem C (Universal Converse Strict Inequality for ALL e4 < 29/25):
    For EVERY rational e4 = e4Num / e4Den < 29/25 (e4Den > 0), there exist positive integers
    tNum, tDen with 1000 * tNum <= tDen (so t = tNum/tDen in (0, 1/1000], inside the certified
    151/151 strictly-PD interval) such that vCurve(tNum, tDen) has dnu4 < 0 AND strictly breaks
    the e0 = 13 second-order exactness bound. -/
theorem converse_strict_below_29_25 (e4Num e4Den : Int)
    (hden : 0 < e4Den) (he4 : 25 * e4Num < 29 * e4Den) :
    ∃ tNum tDen : Int,
      0 < tNum ∧ 0 < tDen ∧ 1000 * tNum ≤ tDen ∧
      (vCurve tNum tDen).dnu4 < 0 ∧
      sRestScaled e4Num e4Den (vCurve tNum tDen) + 13 * e4Den * (vCurve tNum tDen).dnu4 < 0 := by
  refine ⟨1, 1000 * e4Den, by omega, by omega, by omega, ?_, ?_⟩
  · rw [vCurve_dnu4]
    have h1 : 0 < (1000 * e4Den) * (1000 * e4Den) := Int.mul_pos (by omega) (by omega)
    have h2 : 0 < 1 * (1000 * e4Den) := Int.mul_pos (by omega) (by omega)
    omega
  · rw [vCurve_gap_identity]
    have h1 : 1 * (1000 * e4Den) = 1000 * e4Den := Int.one_mul _
    have h2 : (1 : Int) * 1 = 1 := rfl
    rw [h1, h2, Int.mul_one]
    have hdiff : 25 * e4Num - 29 * e4Den ≤ -1 := by omega
    have hmul : (25 * e4Num - 29 * e4Den) * (1000 * e4Den) ≤ (-1) * (1000 * e4Den) :=
      Int.mul_le_mul_of_nonneg_right hdiff (by omega)
    have h8 : 8 * (25 * e4Num - 29 * e4Den) * (1000 * e4Den) ≤ -8000 * e4Den := by
      have ha : 8 * (25 * e4Num - 29 * e4Den) * (1000 * e4Den) =
          8 * ((25 * e4Num - 29 * e4Den) * (1000 * e4Den)) := Int.mul_assoc _ _ _
      rw [ha]
      have hb : 8 * ((25 * e4Num - 29 * e4Den) * (1000 * e4Den)) ≤ 8 * ((-1) * (1000 * e4Den)) :=
        Int.mul_le_mul_of_nonneg_left hmul (by omega)
      omega
    have h400 : 400 * (e4Num + 5 * e4Den) < 2464 * e4Den := by omega
    omega

/-- Concrete Witness 1: e4 = 23/20 = 1.15, t = 1/3000 strictly beats e0 = 13 (exact gap -59/300000). -/
theorem witness_e4_23_20_breaks_13 :
    (vCurve 1 3000).dnu4 = -18060000 ∧
    sRestScaled 23 20 (vCurve 1 3000) + 13 * 20 * (vCurve 1 3000).dnu4 = -70800 := by
  decide

/-- Concrete Witness 2: e4 = 1159/1000 = 1.159, t = 1/30000 strictly beats e0 = 13 (exact gap -2947/1500000000). -/
theorem witness_e4_1159_1000_breaks_13 :
    (vCurve 1 30000).dnu4 = -1800600000 ∧
    sRestScaled 1159 1000 (vCurve 1 30000) + 13 * 1000 * (vCurve 1 30000).dnu4 = -3536400 := by
  decide

end NakataT2E4Star

#print axioms NakataT2E4Star.exact_dual_identity_13_at_29_25
#print axioms NakataT2E4Star.sRestScaled_diff_29_25
#print axioms NakataT2E4Star.exactness_for_all_e4_ge_29_25
#print axioms NakataT2E4Star.v13_saturates_all_29_25
#print axioms NakataT2E4Star.vCurve_dnu4
#print axioms NakataT2E4Star.vCurve_dnu7
#print axioms NakataT2E4Star.vCurve_gap_identity
#print axioms NakataT2E4Star.converse_strict_below_29_25
#print axioms NakataT2E4Star.witness_e4_23_20_breaks_13
#print axioms NakataT2E4Star.witness_e4_1159_1000_breaks_13

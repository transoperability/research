/-
  ALCHEMICA STUDY #02 — Nakata (arXiv:2612.00908v1) Open Problem 1
  Exact Analytical Critical Thresholds for PQG + T2 Second-Order MP2 Exactness
  Pure Lean 4 (Init-only, zero Mathlib, zero sorryAx).
-/

namespace NakataT2Threshold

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
  rw [h1, h2]
  rw [Int.mul_add, Int.mul_sub, Int.mul_sub]
  rw [mul_neg4 e4Den v.dnu0, mul_2 e4Den v.dnu5, mul_neg4 e4Num v.dnu0, mul_2 e4Num v.dnu5]
  omega

/-- At e4 = 1 (Nakata Table SII), S_rest = -8*dnu0 - dnu4. -/
def sRestE4One (v : TangentVec) : Int :=
  -8 * v.dnu0 - v.dnu4

theorem sRestScaled_e4One (v : TangentVec) :
    sRestScaled 1 1 v = sRestE4One v := by
  unfold sRestScaled sRestE4One
  omega

/-- Five active dual rank-1 tangent forms certifying e_{0,crit}(e4 = 1) = 243/19:
    L1 = G(-1,0,0,0,0,-1), L2 = G(0,0,0,0,0,0)[u0], L3 = T2(-1,0,0,-1,0,2),
    L4 = T2(-1,0,0,0,0,0)[0,-21,-5,11,3], L5 = T2(-1,0,0,0,1,-1). -/
def dualL1 (v : TangentVec) : Int := v.dnu4 - v.x04
def dualL2 (v : TangentVec) : Int := 2 * v.dnu0 - 2 * v.x01
def dualL3 (v : TangentVec) : Int := v.dnu5 + v.x04 - v.x06 - v.x45
def dualL4 (v : TangentVec) : Int :=
  -1588 * v.dnu0 - 384 * v.dnu4 - 640 * v.dnu5 +
    292 * v.x01 + 384 * v.x02 + 1088 * v.x04 +
    192 * v.x05 + 832 * v.x06 + 256 * v.x45
def dualL5 (v : TangentVec) : Int :=
  3 * v.dnu0 - 2 * v.dnu4 - v.x01 - 2 * v.x02 +
    2 * v.x04 - v.x05 - v.x06 + 2 * v.x45

/-- Exact algebraic sum rule (cleared by 114 = 6 * 19):
    114 * (-8*dnu0) + 1344 * dnu4 = 2112*L1 + 50*L2 + 640*L3 + L4 + 192*L5. -/
theorem exact_dual_identity_243_19 (v : TangentVec) :
    114 * (-8 * v.dnu0) + 1344 * v.dnu4 =
      2112 * dualL1 v + 50 * dualL2 v + 640 * dualL3 v + dualL4 v + 192 * dualL5 v := by
  unfold dualL1 dualL2 dualL3 dualL4 dualL5
  omega

/-- Theorem 1: If all five G/T2 dual forms are nonnegative,
    then 19 * S_rest(e4=1) >= 243 * (-dnu4). -/
theorem exactness_below_243_19 (v : TangentVec)
    (h1 : 0 ≤ dualL1 v) (h2 : 0 ≤ dualL2 v) (h3 : 0 ≤ dualL3 v)
    (h4 : 0 ≤ dualL4 v) (h5 : 0 ≤ dualL5 v) :
    243 * (-v.dnu4) ≤ 19 * sRestE4One v := by
  have hid := exact_dual_identity_243_19 v
  unfold sRestE4One
  omega

/-- Corollary 1b: For rational e0 = e0Num / e0Den with 19 * e0Num <= 243 * e0Den,
    the second-order orbital energy shift e0 * dnu4 + S_rest(e4=1) is nonnegative. -/
theorem mp2_second_order_exact_e4_one (v : TangentVec) (e0Num e0Den : Int)
    (hden : 0 < e0Den) (hnd : 0 ≤ -v.dnu4) (he0 : 19 * e0Num ≤ 243 * e0Den)
    (h1 : 0 ≤ dualL1 v) (h2 : 0 ≤ dualL2 v) (h3 : 0 ≤ dualL3 v)
    (h4 : 0 ≤ dualL4 v) (h5 : 0 ≤ dualL5 v) :
    0 ≤ e0Num * v.dnu4 + e0Den * sRestE4One v := by
  have hmain := exactness_below_243_19 v h1 h2 h3 h4 h5
  have hden0 : 0 ≤ e0Den := by omega
  have ha : (19 * e0Num) * (-v.dnu4) ≤ (243 * e0Den) * (-v.dnu4) :=
    Int.mul_le_mul_of_nonneg_right he0 hnd
  have hb : e0Den * (243 * (-v.dnu4)) ≤ e0Den * (19 * sRestE4One v) :=
    Int.mul_le_mul_of_nonneg_left hmain hden0
  have hc1 : (19 * e0Num) * (-v.dnu4) = 19 * (e0Num * (-v.dnu4)) := by
    rw [Int.mul_assoc]
  have hc2 : (243 * e0Den) * (-v.dnu4) = e0Den * (243 * (-v.dnu4)) := by
    rw [Int.mul_assoc, Int.mul_left_comm]
  have hc3 : e0Den * (19 * sRestE4One v) = 19 * (e0Den * sRestE4One v) := by
    rw [Int.mul_left_comm]
  rw [hc1, hc2] at ha
  rw [hc3] at hb
  have hd : 19 * (e0Num * (-v.dnu4)) ≤ 19 * (e0Den * sRestE4One v) := Int.le_trans ha hb
  have he : e0Num * (-v.dnu4) = -(e0Num * v.dnu4) := Int.mul_neg e0Num v.dnu4
  omega

/-- Six dual forms for the 7-mode / decoupled orbital-4 regime (phi'_+(0) = 13, valid for e4 >= 17/10). -/
def dualM1 (v : TangentVec) : Int :=
  -12 * v.dnu0 - 3 * v.dnu4 - 3 * v.dnu5 +
    2 * v.x01 + 4 * v.x02 + 4 * v.x04 + 2 * v.x05 + 2 * v.x06 + v.x45
def dualM2 (v : TangentVec) : Int := v.dnu0 - v.x01
def dualM3 (v : TangentVec) : Int := v.dnu4 - v.x04
def dualM4 (v : TangentVec) : Int := v.dnu5 + v.x04 - v.x06 - v.x45
def dualM5 (v : TangentVec) : Int :=
  -64 * v.dnu0 + 7 * v.dnu4 - 26 * v.dnu5 +
    12 * v.x01 + 16 * v.x02 + 24 * v.x04 + 8 * v.x05 + 40 * v.x06 - 8 * v.x45
def dualM6 (v : TangentVec) : Int :=
  3 * v.dnu0 - 2 * v.dnu4 - v.x01 - 2 * v.x02 +
    2 * v.x04 - v.x05 - v.x06 + 2 * v.x45

/-- Exact algebraic identity at decoupling threshold e4 = 17/10 (cleared by 30):
    3 * sRestScaled(17, 10, v) + 390 * dnu4 = 24*M1 + 20*M2 + 552*M3 + 160*M4 + 5*M5 + 88*M6. -/
theorem exact_dual_identity_13_at_17_10 (v : TangentVec) :
    3 * sRestScaled 17 10 v + 390 * v.dnu4 =
      24 * dualM1 v + 20 * dualM2 v + 552 * dualM3 v + 160 * dualM4 v + 5 * dualM5 v + 88 * dualM6 v := by
  unfold sRestScaled dualM1 dualM2 dualM3 dualM4 dualM5 dualM6
  omega

/-- Monotonicity step: 10 * sRestScaled(e4Num, e4Den, v) - e4Den * sRestScaled(17, 10, v) =
    (10 * e4Num - 17 * e4Den) * dnu7 v. -/
theorem sRestScaled_diff_17_10 (v : TangentVec) (e4Num e4Den : Int) :
    10 * sRestScaled e4Num e4Den v - e4Den * sRestScaled 17 10 v =
      (10 * e4Num - 17 * e4Den) * dnu7 v := by
  rw [sRestScaled_decomp e4Num e4Den v, sRestScaled_decomp 17 10 v]
  have h1 : 10 * (e4Den * (-4 * v.dnu0 + 2 * v.dnu5) + e4Num * dnu7 v) =
      e4Den * (10 * (-4 * v.dnu0 + 2 * v.dnu5)) + (10 * e4Num) * dnu7 v := by
    rw [Int.mul_add, Int.mul_left_comm, Int.mul_assoc]
  have h2 : e4Den * (10 * (-4 * v.dnu0 + 2 * v.dnu5) + 17 * dnu7 v) =
      e4Den * (10 * (-4 * v.dnu0 + 2 * v.dnu5)) + (17 * e4Den) * dnu7 v := by
    rw [Int.mul_add, Int.mul_left_comm e4Den 17 (dnu7 v), Int.mul_assoc]
  rw [h1, h2, Int.sub_mul]
  omega

/-- Theorem 2: For any e4 = e4Num/e4Den >= 17/10 (e4Den > 0), adding D1 nonnegativity (dnu7 >= 0)
    proves S_rest(e4) >= 13 * (-dnu4), including the 7-mode limit dnu7 = 0. -/
theorem exactness_7mode_and_e4_ge_17_10 (v : TangentVec) (e4Num e4Den : Int)
    (hden : 0 < e4Den) (he4 : 17 * e4Den ≤ 10 * e4Num)
    (hd7 : 0 ≤ dnu7 v)
    (h1 : 0 ≤ dualM1 v) (h2 : 0 ≤ dualM2 v) (h3 : 0 ≤ dualM3 v)
    (h4 : 0 ≤ dualM4 v) (h5 : 0 ≤ dualM5 v) (h6 : 0 ≤ dualM6 v) :
    13 * e4Den * (-v.dnu4) ≤ sRestScaled e4Num e4Den v := by
  have hid := exact_dual_identity_13_at_17_10 v
  have h17 : 130 * (-v.dnu4) ≤ sRestScaled 17 10 v := by omega
  have hden0 : 0 ≤ e4Den := by omega
  have hmul : e4Den * (130 * (-v.dnu4)) ≤ e4Den * sRestScaled 17 10 v :=
    Int.mul_le_mul_of_nonneg_left h17 hden0
  have hdiff_nn : 0 ≤ (10 * e4Num - 17 * e4Den) * dnu7 v :=
    Int.mul_nonneg (by omega) hd7
  have hdiff := sRestScaled_diff_17_10 v e4Num e4Den
  have h10 : e4Den * (130 * (-v.dnu4)) ≤ 10 * sRestScaled e4Num e4Den v := by omega
  have hrearr : e4Den * (130 * (-v.dnu4)) = 10 * (13 * e4Den * (-v.dnu4)) := by
    have ha : 130 * (-v.dnu4) = 10 * (13 * (-v.dnu4)) := by omega
    rw [ha, Int.mul_left_comm, Int.mul_left_comm e4Den 13 (-v.dnu4), Int.mul_assoc 13 e4Den (-v.dnu4)]
  rw [hrearr] at h10
  omega

/-- Theorem 3a: Exact extremizer v19 (cleared by 19) saturates all 5 dual constraints
    and achieves S_rest(e4=1) = (243/19)*(-dnu4). -/
def v19Int : TangentVec :=
  { dnu0 := -28, dnu4 := -19, dnu5 := 46,
    x01 := -28, x02 := -46, x04 := -19, x05 := 18, x06 := 24, x45 := 3 }

theorem v19_saturates_all :
    dualL1 v19Int = 0 ∧ dualL2 v19Int = 0 ∧ dualL3 v19Int = 0 ∧
    dualL4 v19Int = 0 ∧ dualL5 v19Int = 0 ∧
    sRestE4One v19Int = 243 ∧ -v19Int.dnu4 = 19 := by
  decide

/-- Theorem 3b: Exact 7-mode extremizer v13 (cleared by 2) achieves S_rest = 13*(-dnu4) with dnu7 = 0. -/
def v13Int : TangentVec :=
  { dnu0 := -3, dnu4 := -2, dnu5 := 7,
    x01 := -3, x02 := -6, x04 := -2, x05 := 4, x06 := 4, x45 := 1 }

theorem v13_saturates_7mode :
    dnu7 v13Int = 0 ∧ dualM1 v13Int = 0 ∧ dualM2 v13Int = 0 ∧
    dualM3 v13Int = 0 ∧ dualM4 v13Int = 0 ∧ dualM5 v13Int = 0 ∧
    dualM6 v13Int = 0 ∧ -v13Int.dnu4 = 2 ∧ sRestScaled 1 1 v13Int = 26 := by
  decide

/-- Theorem 3c: Strict counterexample tangent vector at e0 = 13 (cleared by 247 = 13*19):
    achieves S_rest(e4=1) = 3207 < 3211 = 13 * 247 (gap = 4/247, i.e. 1234/95 < 13). -/
def vCex13Int : TangentVec :=
  { dnu0 := -370, dnu4 := -247, dnu5 := 606,
    x01 := -372, x02 := -608, x04 := -248, x05 := 237, x06 := 316, x45 := 40 }

theorem vCex13_strictly_beats_mp2_at_e0_13 :
    13 * (-vCex13Int.dnu4) = 3211 ∧
    sRestE4One vCex13Int = 3207 ∧
    13 * vCex13Int.dnu4 + sRestE4One vCex13Int = -4 := by
  decide

/-- Theorem 3d: Strict counterexample tangent vector at e0 = 64/5 = 12.80 (t = 1/5000, cleared by 95000):
    achieves S_rest(e4=1) = 1215912 < 1216000 = (64/5) * 95000 (gap = 88/95000 = 11/11875). -/
def vCex12p8Int : TangentVec :=
  { dnu0 := -140114, dnu4 := -95000, dnu5 := 230152,
    x01 := -140152, x02 := -230190, x04 := -95019,
    x05 := 90057, x06 := 120076, x45 := 15019 }

theorem vCex12p8_strictly_beats_mp2_at_12p8 :
    64 * (-vCex12p8Int.dnu4) = 6080000 ∧
    5 * sRestE4One vCex12p8Int = 6079560 ∧
    64 * vCex12p8Int.dnu4 + 5 * sRestE4One vCex12p8Int = -440 := by
  decide

/-- Theorem 4: PQG-only (and 1-RDM Pauli D1/Q1 alone) yields phi'_{PQG}(0) = min(e4, 1):
    exact identities for both e4 >= 1 and e4 < 1 from D1 constraints (-dnu0 >= 0, dnu5 >= 0, dnu7 >= 0). -/
theorem pqg_pauli_identity_ge_1 (v : TangentVec) (e4Num e4Den : Int) :
    sRestScaled e4Num e4Den v =
      e4Den * (-v.dnu4) + 8 * (e4Den * (-v.dnu0)) + (e4Num - e4Den) * dnu7 v := by
  rw [sRestScaled_decomp e4Num e4Den v]
  unfold dnu7
  have ha : e4Den * (-4 * v.dnu0 + 2 * v.dnu5) = -4 * (e4Den * v.dnu0) + 2 * (e4Den * v.dnu5) := by
    rw [Int.mul_add, mul_neg4, mul_2]
  have hb : e4Num * (-4 * v.dnu0 - v.dnu4 - 2 * v.dnu5) =
      -4 * (e4Num * v.dnu0) - e4Num * v.dnu4 - 2 * (e4Num * v.dnu5) := by
    rw [Int.mul_sub, Int.mul_sub, mul_neg4, mul_2]
  have hc : (e4Num - e4Den) * (-4 * v.dnu0 - v.dnu4 - 2 * v.dnu5) =
      (-4 * (e4Num * v.dnu0) - e4Num * v.dnu4 - 2 * (e4Num * v.dnu5)) -
      (-4 * (e4Den * v.dnu0) - e4Den * v.dnu4 - 2 * (e4Den * v.dnu5)) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub, mul_neg4, mul_2, mul_neg4, mul_2]
  have hd : 8 * (e4Den * (-v.dnu0)) = -8 * (e4Den * v.dnu0) := by
    rw [Int.mul_neg]
    omega
  have he : e4Den * (-v.dnu4) = -(e4Den * v.dnu4) := Int.mul_neg e4Den v.dnu4
  rw [ha, hb, hc, hd, he]
  omega

theorem pqg_pauli_identity_le_1 (v : TangentVec) (e4Num e4Den : Int) :
    sRestScaled e4Num e4Den v =
      e4Num * (-v.dnu4) + (4 * e4Den + 4 * e4Num) * (-v.dnu0) + (2 * e4Den - 2 * e4Num) * v.dnu5 := by
  unfold sRestScaled
  have ha : e4Num * (-v.dnu4) = -(e4Num * v.dnu4) := Int.mul_neg e4Num v.dnu4
  have hb : (4 * e4Den + 4 * e4Num) * (-v.dnu0) = -((4 * e4Den + 4 * e4Num) * v.dnu0) :=
    Int.mul_neg _ _
  have hc : (-4 * e4Den - 4 * e4Num) * v.dnu0 = -((4 * e4Den + 4 * e4Num) * v.dnu0) := by
    have hs : -4 * e4Den - 4 * e4Num = -(4 * e4Den + 4 * e4Num) := by omega
    rw [hs, Int.neg_mul]
  rw [ha, hb, hc]
  omega

end NakataT2Threshold

#print axioms NakataT2Threshold.exactness_below_243_19
#print axioms NakataT2Threshold.mp2_second_order_exact_e4_one
#print axioms NakataT2Threshold.exactness_7mode_and_e4_ge_17_10
#print axioms NakataT2Threshold.v19_saturates_all
#print axioms NakataT2Threshold.v13_saturates_7mode
#print axioms NakataT2Threshold.vCex13_strictly_beats_mp2_at_e0_13
#print axioms NakataT2Threshold.vCex12p8_strictly_beats_mp2_at_12p8
#print axioms NakataT2Threshold.pqg_pauli_identity_ge_1
#print axioms NakataT2Threshold.pqg_pauli_identity_le_1

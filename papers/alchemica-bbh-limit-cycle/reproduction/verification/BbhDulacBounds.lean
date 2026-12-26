/-
  BbhDulacBounds.lean — Init-only Lean 4.35.0 formalization of:
  1. Unscaled Banaji-Boros-Hofbauer (arXiv:2304.02303v1 §6) 3-reaction Dulac numerator identity
     and universal strict negativity for ALL positive rate constants k1, k2, k3 > 0 and x, y > 0.
  2. One-parameter scaled Dulac identity (mu = m_num / m_den > 0) and equilibrium vanishing.
  3. Generalized planar polynomial/reaction Dulac family: F1_x = a*x - c*y, F2 = x*(a*x - c*y),
     independent of arbitrary pure-y feedback g(y).
-/

namespace BbhDulacBounds

private theorem mul_self_nonneg_int (z : Int) : 0 ≤ z * z := by
  rcases Int.le_total 0 z with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -z := by omega
    have hmul : 0 ≤ (-z) * (-z) := Int.mul_nonneg hn hn
    have heq : (-z) * (-z) = z * z := Int.neg_mul_neg z z
    rw [← heq]
    exact hmul

private theorem sq_plus_pos_gt_zero (s p : Int) (hs : 0 ≤ s) (hp : 0 < p) : 0 < s + p := by
  omega

/-- Generalized structural Dulac numerator for ANY F1 = (a/2)*x^2 - c*x*y + g(y) and F2 = x*(a*x - c*y),
    with multiplier B(x,y) = y^(-a/c). Independent of g(y)! -/
def genDivNum (a c x y : Int) : Int :=
  c * (a * x - c * y) * y - a * x * (a * x - c * y) - c * c * x * y

theorem generalized_crnt_dulac_identity (a c x y : Int) :
    genDivNum a c x y = -((a * x - c * y) * (a * x - c * y) + c * c * x * y) := by
  unfold genDivNum
  have h1 : c * (a * x - c * y) * y - a * x * (a * x - c * y)
      = (c * y - a * x) * (a * x - c * y) := by
    have hc : c * (a * x - c * y) * y = (c * y) * (a * x - c * y) := by
      rw [Int.mul_assoc, Int.mul_comm (a * x - c * y) y, ← Int.mul_assoc]
    rw [hc, ← Int.sub_mul]
  have h2 : c * y - a * x = -(a * x - c * y) := by omega
  rw [h1, h2, Int.neg_mul]
  omega

theorem generalized_crnt_dulac_strict_neg (a c x y : Int)
    (hc : 0 < c) (hx : 0 < x) (hy : 0 < y) :
    genDivNum a c x y < 0 := by
  rw [generalized_crnt_dulac_identity]
  have hsq : 0 ≤ (a * x - c * y) * (a * x - c * y) := mul_self_nonneg_int (a * x - c * y)
  have hcsq : 0 < c * c := Int.mul_pos hc hc
  have hcx : 0 < c * c * x := Int.mul_pos hcsq hx
  have hcxy : 0 < c * c * x * y := Int.mul_pos hcx hy
  have hsum : 0 < (a * x - c * y) * (a * x - c * y) + c * c * x * y :=
    sq_plus_pos_gt_zero _ _ hsq hcxy
  omega

/-- Cleared-denominator numerator of `k2 * y^(2*k1/k2 + 1) * div(y^(-2*k1/k2) * F)`
    for BBH system F1 = k1*x^2 - k2*x*y + k3*y, F2 = 2*k1*x^2 - k2*x*y. -/
def unscaledDivNum (k1 k2 x y : Int) : Int :=
  k2 * (2 * k1 * x - k2 * y) * y - 2 * k1 * (2 * k1 * x * x - k2 * x * y) - k2 * k2 * x * y

theorem unscaled_eq_gen (k1 k2 x y : Int) :
    unscaledDivNum k1 k2 x y = genDivNum (2 * k1) k2 x y := by
  unfold unscaledDivNum genDivNum
  have hx : 2 * k1 * x * x - k2 * x * y = x * (2 * k1 * x - k2 * y) := by
    have ha : 2 * k1 * x * x = x * (2 * k1 * x) := by
      rw [Int.mul_comm (2 * k1 * x) x]
    have hb : k2 * x * y = x * (k2 * y) := by
      rw [Int.mul_assoc k2 x y, Int.mul_comm x y, Int.mul_comm k2 (y * x), Int.mul_assoc y x k2, Int.mul_comm y (x * k2)]
      rw [Int.mul_assoc x k2 y]
    rw [ha, hb, ← Int.mul_sub]
  rw [hx, Int.mul_assoc (2 * k1) x (2 * k1 * x - k2 * y)]

theorem bbh_unscaled_dulac_identity (k1 k2 x y : Int) :
    unscaledDivNum k1 k2 x y =
      -((2 * k1 * x - k2 * y) * (2 * k1 * x - k2 * y) + k2 * k2 * x * y) := by
  rw [unscaled_eq_gen]
  exact generalized_crnt_dulac_identity (2 * k1) k2 x y

theorem bbh_unscaled_dulac_strict_neg (k1 k2 x y : Int)
    (hk2 : 0 < k2) (hx : 0 < x) (hy : 0 < y) :
    unscaledDivNum k1 k2 x y < 0 := by
  rw [unscaled_eq_gen]
  exact generalized_crnt_dulac_strict_neg (2 * k1) k2 x y hk2 hx hy

/-- Cleared-denominator scaled Dulac numerator for mu = mNum / mDen > 0:
    mDen * v^(2/mu + 1) * div(v^(-2/mu) * f). -/
def scaledDivNum (mNum mDen u v : Int) : Int :=
  mDen * (v * (2 * u - v) - 2 * u * (2 * u - v)) - mNum * u * v

theorem bbh_scaled_dulac_identity (mNum mDen u v : Int) :
    scaledDivNum mNum mDen u v =
      -(mDen * (v - 2 * u) * (v - 2 * u) + mNum * u * v) := by
  unfold scaledDivNum
  have h1 : v * (2 * u - v) - 2 * u * (2 * u - v) = -((v - 2 * u) * (v - 2 * u)) := by
    have ha : (v - 2 * u) * (2 * u - v) = -((v - 2 * u) * (v - 2 * u)) := by
      have : 2 * u - v = -(v - 2 * u) := by omega
      rw [this, Int.mul_neg]
    have hb : v * (2 * u - v) - 2 * u * (2 * u - v) = (v - 2 * u) * (2 * u - v) := by
      rw [← Int.sub_mul]
    rw [hb, ha]
  rw [h1, Int.mul_neg, Int.mul_assoc mDen (v - 2 * u) (v - 2 * u)]
  omega

theorem bbh_scaled_dulac_strict_neg (mNum mDen u v : Int)
    (hNum : 0 < mNum) (hDen : 0 < mDen) (hu : 0 < u) (hv : 0 < v) :
    scaledDivNum mNum mDen u v < 0 := by
  rw [bbh_scaled_dulac_identity]
  have hsq : 0 ≤ (v - 2 * u) * (v - 2 * u) := mul_self_nonneg_int (v - 2 * u)
  have hden_sq : 0 ≤ mDen * ((v - 2 * u) * (v - 2 * u)) := Int.mul_nonneg (Int.le_of_lt hDen) hsq
  have hden_sq2 : 0 ≤ mDen * (v - 2 * u) * (v - 2 * u) := by
    rw [Int.mul_assoc]
    exact hden_sq
  have hmu : 0 < mNum * u := Int.mul_pos hNum hu
  have hmuv : 0 < mNum * u * v := Int.mul_pos hmu hv
  have hsum : 0 < mDen * (v - 2 * u) * (v - 2 * u) + mNum * u * v :=
    sq_plus_pos_gt_zero _ _ hden_sq2 hmuv
  omega

/-- Secondary Dulac numerator for mu >= 1 using B1(u,v) = 1/u:
    mDen * u^2 * div(f / u) = -(mNum - mDen) * u^2 - mDen * v. -/
def secondaryUInvDivNum (mNum mDen u v : Int) : Int :=
  (mDen - mNum) * (u * u) - mDen * v

theorem bbh_secondary_uinv_strict_neg (mNum mDen u v : Int)
    (hge : mDen ≤ mNum) (hDen : 0 < mDen) (hv : 0 < v) :
    secondaryUInvDivNum mNum mDen u v < 0 := by
  unfold secondaryUInvDivNum
  have hdiff : mDen - mNum ≤ 0 := by omega
  have husq : 0 ≤ u * u := mul_self_nonneg_int u
  have h1 : (mDen - mNum) * (u * u) ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg hdiff husq
  have h2 : 0 < mDen * v := Int.mul_pos hDen hv
  omega

/-- Cleared-denominator equilibrium equations at (u*, v*) = (2, 4) and scaled k1*(2*k3)^2 = 4*k1*k3^2. -/
theorem bbh_equilibrium_vanishes (k1 k3 : Int) :
    let x := 2 * k3
    let y := 4 * k1 * k3
    (k1 * x * x - x * y + k3 * y = 0) ∧ (2 * k1 * x * x - x * y = 0) := by
  dsimp
  have hky : k3 * (4 * k1 * k3) = k1 * (2 * k3) * (2 * k3) := by
    calc
      _ = 4 * k1 * k3 * k3 := by ac_rfl
      _ = (2 * 2) * k1 * k3 * k3 := rfl
      _ = _ := by ac_rfl
  have hxy : (2 * k3) * (4 * k1 * k3) = 2 * (k1 * (2 * k3) * (2 * k3)) := by
    calc
      _ = 2 * (4 * k1 * k3 * k3) := by ac_rfl
      _ = 2 * ((2 * 2) * k1 * k3 * k3) := rfl
      _ = _ := by ac_rfl
  constructor
  · rw [hxy, hky]
    omega
  · have h : 2 * k1 * (2 * k3) * (2 * k3) =
        2 * (k1 * (2 * k3) * (2 * k3)) := by ac_rfl
    rw [h, hxy, Int.sub_self]

#print axioms generalized_crnt_dulac_identity
#print axioms generalized_crnt_dulac_strict_neg
#print axioms bbh_unscaled_dulac_identity
#print axioms bbh_unscaled_dulac_strict_neg
#print axioms bbh_scaled_dulac_identity
#print axioms bbh_scaled_dulac_strict_neg
#print axioms bbh_secondary_uinv_strict_neg
#print axioms bbh_equilibrium_vanishes

end BbhDulacBounds

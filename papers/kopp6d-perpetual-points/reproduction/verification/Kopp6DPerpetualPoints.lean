/-
  Pure `Init` Lean 4 Formalization for:
  "Perpetual Points of Kopp's 6D Hyperchaotic System: Global Completeness
   for a >= 1/4 and Off-Axis Bifurcation Below a Threshold"
  (M. I. Kopp, arXiv:2612.10619v1, Dec 2026).

  Zero external dependencies, zero `sorryAx`, zero `native_decide`, zero custom axioms.
  Compiles cleanly under `lean -DwarningAsError=true`.

  Proves unconditionally over all non-negative rationals v = vn/vd >= 0, d = dn/dd >= 0:
    1. Theorem 1a & 1b: Exact integer sum-of-squares identity and strict floor
       416 * P_1(v, 1/4 + d) >= 17 > 0 for all v >= 0, d >= 0.
    2. Theorem 2: Exact vertex monotonicity 1 + v + v^2 - 3*v = (1 - v)^2 >= 0.
    3. Theorem 3: Exact derivative factorization 1 - v - 2*v^2 = (1 + v)*(1 - 2*v) >= 0
       for 0 <= v <= 1/2.
    4. Theorem 4: Exact S-equivariance of Kopp's 6D system under S = diag(-1,-1,1,-1,-1,1).
-/

namespace Kopp6DPerpetualPoints

/-- Helper: integer square non-negativity in pure `Init`. -/
theorem int_sq_nonneg (x : Int) : x * x >= 0 := by
  by_cases hx : x >= 0
  · exact Int.mul_nonneg hx hx
  · have hneg : -x >= 0 := by omega
    have hmul : (-x) * (-x) >= 0 := Int.mul_nonneg hneg hneg
    have heq : (-x) * (-x) = x * x := by grind
    omega

/-- Helper: non-negative integer powers. -/
theorem int_pow_nonneg (x : Int) (hx : x >= 0) (k : Nat) : x ^ k >= 0 := by
  induction k with
  | zero => simp
  | succ j ih =>
    rw [Int.pow_succ]
    exact Int.mul_nonneg ih hx

theorem int_pow_pos (x : Int) (hx : x > 0) (k : Nat) : x ^ k > 0 := by
  induction k with
  | zero => simp
  | succ j ih =>
    rw [Int.pow_succ]
    exact Int.mul_pos ih hx

/--
  Cleared integer numerator of 16 * P_1(v, 1/4 + d) with v = vn/vd, d = dn/dd:
    P_1(v, a) = (v + 1) * (v + a)^2 * (1 + v + v^2) - 2 * v^2 * (v + 1) * (v + a) - v.
-/
def P1_num16 (vn vd dn dd : Int) : Int :=
  let vpa4 := 4 * vn * dd + vd * (dd + 4 * dn)
  (vn + vd) * vpa4 ^ 2 * (vd ^ 2 + vn * vd + vn ^ 2)
  - 8 * vn ^ 2 * vd * dd * (vn + vd) * vpa4
  - 16 * vn * vd ^ 4 * dd ^ 2

/-- Theorem 1a: Exact integer sum-of-squares identity for 416 * P_1(v, 1/4 + d). -/
theorem thm1a_p1_sos_identity (vn vd dn dd : Int) :
    26 * P1_num16 vn vd dn dd =
    416 * dd ^ 2 * vn ^ 5 +
    208 * dd ^ 2 * vn ^ 4 * vd +
    234 * dd ^ 2 * vn ^ 3 * vd ^ 2 +
    dd ^ 2 * vd ^ 3 * (26 * vn - 3 * vd) ^ 2 +
    17 * dd ^ 2 * vd ^ 5 +
    dn * dd * (832 * vn ^ 4 * vd + 1040 * vn ^ 3 * vd ^ 2 +
               1248 * vn ^ 2 * vd ^ 3 + 1248 * vn * vd ^ 4 + 208 * vd ^ 5) +
    dn ^ 2 * (416 * vn ^ 3 * vd ^ 2 + 832 * vn ^ 2 * vd ^ 3 +
              832 * vn * vd ^ 4 + 416 * vd ^ 5) := by
  unfold P1_num16
  grind

/-- Theorem 1b: Unconditional positivity floor P_1(v, 1/4 + d) >= 17/416 > 0. -/
theorem thm1b_p1_strictly_positive_all_rationals
    (vn vd dn dd : Int)
    (hvn : vn >= 0) (hvd : vd > 0) (hdn : dn >= 0) (hdd : dd > 0) :
    26 * P1_num16 vn vd dn dd >= 17 * dd ^ 2 * vd ^ 5 ∧
    17 * dd ^ 2 * vd ^ 5 > 0 := by
  have hid := thm1a_p1_sos_identity vn vd dn dd
  have hvd_nn : vd >= 0 := by omega
  have hdd_nn : dd >= 0 := by omega
  have hdd2 : dd ^ 2 > 0 := int_pow_pos dd hdd 2
  have hvd5 : vd ^ 5 > 0 := int_pow_pos vd hvd 5
  have hvd3 : vd ^ 3 >= 0 := int_pow_nonneg vd hvd_nn 3
  have hvd2 : vd ^ 2 >= 0 := int_pow_nonneg vd hvd_nn 2
  have hvd4 : vd ^ 4 >= 0 := int_pow_nonneg vd hvd_nn 4
  have hvn2 : vn ^ 2 >= 0 := int_pow_nonneg vn hvn 2
  have hvn3 : vn ^ 3 >= 0 := int_pow_nonneg vn hvn 3
  have hvn4 : vn ^ 4 >= 0 := int_pow_nonneg vn hvn 4
  have hvn5 : vn ^ 5 >= 0 := int_pow_nonneg vn hvn 5
  have hdn2 : dn ^ 2 >= 0 := int_pow_nonneg dn hdn 2
  have hsq : (26 * vn - 3 * vd) ^ 2 >= 0 := by
    have h1 := int_sq_nonneg (26 * vn - 3 * vd)
    have h2 : (26 * vn - 3 * vd) ^ 2 = (26 * vn - 3 * vd) * (26 * vn - 3 * vd) := by grind
    omega
  have t1 : 416 * dd ^ 2 * vn ^ 5 >= 0 :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) hvn5
  have t2 : 208 * dd ^ 2 * vn ^ 4 * vd >= 0 :=
    Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) hvn4) hvd_nn
  have t3 : 234 * dd ^ 2 * vn ^ 3 * vd ^ 2 >= 0 :=
    Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) hvn3) hvd2
  have t4 : dd ^ 2 * vd ^ 3 * (26 * vn - 3 * vd) ^ 2 >= 0 :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) hvd3) hsq
  have t5 : dn * dd * (832 * vn ^ 4 * vd + 1040 * vn ^ 3 * vd ^ 2 +
                       1248 * vn ^ 2 * vd ^ 3 + 1248 * vn * vd ^ 4 + 208 * vd ^ 5) >= 0 := by
    have ha : 832 * vn ^ 4 * vd >= 0 := Int.mul_nonneg (Int.mul_nonneg (by omega) hvn4) hvd_nn
    have hb : 1040 * vn ^ 3 * vd ^ 2 >= 0 := Int.mul_nonneg (Int.mul_nonneg (by omega) hvn3) hvd2
    have hc : 1248 * vn ^ 2 * vd ^ 3 >= 0 := Int.mul_nonneg (Int.mul_nonneg (by omega) hvn2) hvd3
    have hd : 1248 * vn * vd ^ 4 >= 0 := Int.mul_nonneg (Int.mul_nonneg (by omega) hvn) hvd4
    have he : 208 * vd ^ 5 >= 0 := Int.mul_nonneg (by omega) (by omega)
    exact Int.mul_nonneg (Int.mul_nonneg hdn hdd_nn) (by omega)
  have t6 : dn ^ 2 * (416 * vn ^ 3 * vd ^ 2 + 832 * vn ^ 2 * vd ^ 3 +
                      832 * vn * vd ^ 4 + 416 * vd ^ 5) >= 0 := by
    have ha : 416 * vn ^ 3 * vd ^ 2 >= 0 := Int.mul_nonneg (Int.mul_nonneg (by omega) hvn3) hvd2
    have hb : 832 * vn ^ 2 * vd ^ 3 >= 0 := Int.mul_nonneg (Int.mul_nonneg (by omega) hvn2) hvd3
    have hc : 832 * vn * vd ^ 4 >= 0 := Int.mul_nonneg (Int.mul_nonneg (by omega) hvn) hvd4
    have hd : 416 * vd ^ 5 >= 0 := Int.mul_nonneg (by omega) (by omega)
    exact Int.mul_nonneg hdn2 (by omega)
  have hfloor : 17 * dd ^ 2 * vd ^ 5 > 0 :=
    Int.mul_pos (Int.mul_pos (by omega) hdd2) hvd5
  exact ⟨by omega, hfloor⟩

/-- Theorem 2: Exact vertex monotonicity 1 + v + v^2 >= 3*v. -/
theorem thm2_vertex_monotonicity (vn vd : Int) :
    (vd ^ 2 + vn * vd + vn ^ 2) - 3 * vn * vd = (vd - vn) ^ 2 ∧
    vd ^ 2 + vn * vd + vn ^ 2 >= 3 * vn * vd := by
  have hid : (vd ^ 2 + vn * vd + vn ^ 2) - 3 * vn * vd = (vd - vn) ^ 2 := by grind
  have hsq : (vd - vn) * (vd - vn) >= 0 := int_sq_nonneg (vd - vn)
  have hpow : (vd - vn) ^ 2 = (vd - vn) * (vd - vn) := by grind
  exact ⟨hid, by omega⟩

/-- Theorem 3: Exact derivative factorization 1 - v - 2*v^2 = (1 + v)*(1 - 2*v) >= 0 on [0, 1/2]. -/
theorem thm3_hv_monotonicity_on_half (vn vd : Int) (hvn : vn >= 0) (hle : 2 * vn <= vd) :
    vd ^ 2 - vn * vd - 2 * vn ^ 2 = (vd + vn) * (vd - 2 * vn) ∧
    vd ^ 2 - vn * vd - 2 * vn ^ 2 >= 0 := by
  have hid : vd ^ 2 - vn * vd - 2 * vn ^ 2 = (vd + vn) * (vd - 2 * vn) := by grind
  have hnn : (vd + vn) * (vd - 2 * vn) >= 0 := Int.mul_nonneg (by omega) (by omega)
  exact ⟨hid, by omega⟩

/-- Theorem 4: Exact S-equivariance under S = diag(-1,-1,1,-1,-1,1). -/
theorem thm4_s_equivariance_exact (x1 x2 x3 x4 x5 x6 a th ex : Int) :
    let F1 := x2 + x5
    let F2 := -x1 - x2 * th - a * x4
    let F3 := x2 ^ 2 - ex - x6
    let F4 := x2
    let F5 := -x5 - x1 * x2 * x4
    let F6 := -x6 + x1 * x2 * x3
    ((-x2) + (-x5) = -F1) ∧
    (-(-x1) - (-x2) * th - a * (-x4) = -F2) ∧
    ((-x2) ^ 2 - ex - x6 = F3) ∧
    ((-x2) = -F4) ∧
    (-(-x5) - (-x1) * (-x2) * (-x4) = -F5) ∧
    (-x6 + (-x1) * (-x2) * x3 = F6) := by
  grind

#print axioms thm1a_p1_sos_identity
#print axioms thm1b_p1_strictly_positive_all_rationals
#print axioms thm2_vertex_monotonicity
#print axioms thm3_hv_monotonicity_on_half
#print axioms thm4_s_equivariance_exact

end Kopp6DPerpetualPoints

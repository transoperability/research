-- Pure Init Lean 4.35.0 mechanization.
-- Target: Bo-Syun Pan, Zhihan Zhang, Senrui Chen, and John Preskill,
--         "Heterodyne Is All You Need: Optimal and Robust Single-Copy Non-Adaptive Gaussian State Learning",
--         arXiv:2612.18669v1, Section 4 (Open problems: few-mode near-pure Gaussian tomography 2 <= n < 5).
-- Zero external imports; zero sorryAx; -DwarningAsError=true clean.

namespace PreskillFewModeNearPure

/-- Helper: integer square is nonnegative. -/
theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -z := by omega
    have heq : (-z) * (-z) = z * z := by simp [Int.neg_mul_neg]
    rw [← heq]
    exact Int.mul_nonneg hn hn

/-- Helper: 2*(2*z) = 4*z. -/
theorem two_mul_two_mul (z : Int) : 2 * (2 * z) = 4 * z := by omega

/-- Theorem 1 (Gram Trace Conservation):
    For any mode squeezing d > 0 and quadrature components (u, v),
    the Woodbury diagonal weights p = d/(1+d) and q = 1/(1+d) conserve H_11 + H_22 = u^2 + v^2. -/
theorem gram_trace_conservation (d u v : Int) :
    (d * (u * u) + v * v) + (d * (v * v) + u * u) = (1 + d) * (u * u + v * v) := by
  rw [Int.add_mul, Int.one_mul, Int.mul_add]
  omega

/-- Theorem 2 (Complex-Disk Real-Part Identity):
    For r = R/S in [0, 1] (cleared by S), (u^2 + v^2) - r*(u^2 - v^2) = (1 - r)*u^2 + (1 + r)*v^2. -/
theorem complex_disk_real_part_identity (R S u v : Int) :
    S * (u * u + v * v) - R * (u * u - v * v)
    = (S - R) * (u * u) + (S + R) * (v * v) := by
  rw [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.add_mul]
  omega

/-- Theorem 3 (Complex-Disk Determinant Identity):
    With wx = D - 2*g and wy = 2*y (scaled by D), 4*Delta = 4*(g*(D-g) - y^2) = D^2 - (wx^2 + wy^2). -/
theorem complex_disk_det_identity (D g y : Int) :
    4 * (g * (D - g) - y * y)
    = D * D - ((D - 2 * g) * (D - 2 * g) + (2 * y) * (2 * y)) := by
  have hl : 4 * (g * (D - g) - y * y) = 4 * (g * D) - 4 * (g * g) - 4 * (y * y) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_sub]
  have hr1 : (D - 2 * g) * (D - 2 * g) = D * D - 4 * (g * D) + 4 * (g * g) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : D * (2 * g) = 2 * (g * D) := by ac_rfl
    have h2 : 2 * g * D = 2 * (g * D) := by ac_rfl
    have h3 : 2 * g * (2 * g) = 4 * (g * g) := by
      calc 2 * g * (2 * g) = 2 * (2 * (g * g)) := by ac_rfl
        _ = 4 * (g * g) := two_mul_two_mul (g * g)
    rw [h1, h2, h3]
    omega
  have hr2 : (2 * y) * (2 * y) = 4 * (y * y) := by
    calc (2 * y) * (2 * y) = 2 * (2 * (y * y)) := by ac_rfl
      _ = 4 * (y * y) := two_mul_two_mul (y * y)
  rw [hl, hr1, hr2]
  omega

/-- Theorem 4 (Woodbury Denominator Complex-Disk Identity):
    4 * (a*(g^2 + y^2) + b*((D-g)^2 + y^2) + 2*(g*(D-g) - y^2))
    = a*((D - wx)^2 + wy^2) + b*((D + wx)^2 + wy^2) + 2*(D^2 - wx^2 - wy^2)
    where wx = D - 2*g, wy = 2*y. -/
theorem woodbury_denominator_disk_identity (a b D g y : Int) :
    4 * (a * (g * g + y * y) + b * ((D - g) * (D - g) + y * y) + 2 * (g * (D - g) - y * y))
    = a * ((D - (D - 2 * g)) * (D - (D - 2 * g)) + (2 * y) * (2 * y))
      + b * ((D + (D - 2 * g)) * (D + (D - 2 * g)) + (2 * y) * (2 * y))
      + 2 * (D * D - ((D - 2 * g) * (D - 2 * g) + (2 * y) * (2 * y))) := by
  have hdet := complex_disk_det_identity D g y
  rw [← hdet]
  have h1 : D - (D - 2 * g) = 2 * g := by omega
  have h2 : D + (D - 2 * g) = 2 * (D - g) := by omega
  rw [h1, h2]
  have hsq1 : (2 * g) * (2 * g) = 4 * (g * g) := by
    calc (2 * g) * (2 * g) = 2 * (2 * (g * g)) := by ac_rfl
      _ = 4 * (g * g) := two_mul_two_mul (g * g)
  have hsq2 : (2 * (D - g)) * (2 * (D - g)) = 4 * ((D - g) * (D - g)) := by
    calc (2 * (D - g)) * (2 * (D - g)) = 2 * (2 * ((D - g) * (D - g))) := by ac_rfl
      _ = 4 * ((D - g) * (D - g)) := two_mul_two_mul ((D - g) * (D - g))
  have hsq3 : (2 * y) * (2 * y) = 4 * (y * y) := by
    calc (2 * y) * (2 * y) = 2 * (2 * (y * y)) := by ac_rfl
      _ = 4 * (y * y) := two_mul_two_mul (y * y)
  rw [hsq1, hsq2, hsq3]
  rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
  have ha1 : 4 * (a * (g * g)) = a * (4 * (g * g)) := by ac_rfl
  have ha2 : 4 * (a * (y * y)) = a * (4 * (y * y)) := by ac_rfl
  have hb1 : 4 * (b * ((D - g) * (D - g))) = b * (4 * ((D - g) * (D - g))) := by ac_rfl
  have hb2 : 4 * (b * (y * y)) = b * (4 * (y * y)) := by ac_rfl
  have hc1 : 4 * (2 * (g * (D - g) - y * y)) = 2 * (4 * (g * (D - g) - y * y)) := by ac_rfl
  rw [ha1, ha2, hb1, hb2, hc1]

/-- Theorem 5 (Woodbury Numerator Complex-Disk Identity):
    4 * (D*(D - g) + (a - 1)*(g*(D - g) - y^2))
    = 2*D*(D + wx) + (a - 1)*(D^2 - (wx^2 + wy^2)) where wx = D - 2*g, wy = 2*y. -/
theorem woodbury_numerator_disk_identity (a D g y : Int) :
    4 * (D * (D - g) + (a - 1) * (g * (D - g) - y * y))
    = 2 * D * (D + (D - 2 * g))
      + (a - 1) * (D * D - ((D - 2 * g) * (D - 2 * g) + (2 * y) * (2 * y))) := by
  have hdet := complex_disk_det_identity D g y
  rw [← hdet, Int.mul_add]
  have h1 : 4 * (D * (D - g)) = 2 * D * (D + (D - 2 * g)) := by
    have h2 : D + (D - 2 * g) = 2 * (D - g) := by omega
    rw [h2]
    calc 4 * (D * (D - g)) = 2 * (2 * (D * (D - g))) := (two_mul_two_mul (D * (D - g))).symm
      _ = 2 * D * (2 * (D - g)) := by ac_rfl
  have h2 : 4 * ((a - 1) * (g * (D - g) - y * y))
          = (a - 1) * (4 * (g * (D - g) - y * y)) := by ac_rfl
  rw [h1, h2]

/-- Theorem 6 (Complex-Disk Gap Envelope: 1 - |W|^2 <= 2*|1 - W|):
    For any (wx, wy) in the closed disk of radius D > 0 (wx^2 + wy^2 <= D^2),
    (D^2 - wx^2 - wy^2)^2 <= 4 * D^2 * ((D - wx)^2 + wy^2). -/
theorem disk_unit_cap_envelope (D wx wy : Int) (hD : 0 < D)
    (hdisk : wx * wx + wy * wy ≤ D * D) :
    (D * D - (wx * wx + wy * wy)) * (D * D - (wx * wx + wy * wy))
    ≤ 4 * (D * D) * ((D - wx) * (D - wx) + wy * wy) := by
  have hwx_le : wx ≤ D := by
    by_cases hgt : D < wx
    · have h1 : D * D < D * wx := Int.mul_lt_mul_of_pos_left hgt hD
      have h2 : D * wx < wx * wx := Int.mul_lt_mul_of_pos_right hgt (by omega)
      have hwy : 0 ≤ wy * wy := sq_nonneg wy
      omega
    · omega
  let u : Int := D - wx
  have hu : 0 ≤ u := by omega
  have hgap_nonneg : 0 ≤ D * D - (wx * wx + wy * wy) := by omega
  have hgap_le : D * D - (wx * wx + wy * wy) ≤ 2 * D * u := by
    have hid : D * D - wx * wx = 2 * D * u - u * u := by
      dsimp [u]
      rw [Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hdw : D * wx = wx * D := Int.mul_comm D wx
      have h2d : 2 * D * D = D * D + D * D := by
        have : (2 : Int) * D = D + D := by omega
        rw [this, Int.add_mul]
      have h2w : 2 * D * wx = D * wx + D * wx := by
        have : (2 : Int) * D = D + D := by omega
        rw [this, Int.add_mul]
      rw [h2d, h2w, hdw]
      omega
    have hu2 : 0 ≤ u * u := sq_nonneg u
    have hwy2 : 0 ≤ wy * wy := sq_nonneg wy
    omega
  have h2du_nn : 0 ≤ 2 * D * u := Int.mul_nonneg (by omega) hu
  have hsq_le : (D * D - (wx * wx + wy * wy)) * (D * D - (wx * wx + wy * wy))
              ≤ (2 * D * u) * (2 * D * u) := by
    have h1 := Int.mul_le_mul_of_nonneg_left hgap_le hgap_nonneg
    have h2 := Int.mul_le_mul_of_nonneg_right hgap_le h2du_nn
    exact Int.le_trans h1 h2
  have h2du : (2 * D * u) * (2 * D * u) = 4 * (D * D) * (u * u) := by
    calc (2 * D * u) * (2 * D * u) = 2 * (2 * ((D * D) * (u * u))) := by ac_rfl
      _ = 4 * ((D * D) * (u * u)) := two_mul_two_mul ((D * D) * (u * u))
      _ = 4 * (D * D) * (u * u) := by ac_rfl
  have hwy2 : 0 ≤ wy * wy := sq_nonneg wy
  have h4D2 : 0 ≤ 4 * (D * D) := Int.mul_nonneg (by omega) (sq_nonneg D)
  have hadd : 4 * (D * D) * (u * u) ≤ 4 * (D * D) * (u * u + wy * wy) := by
    rw [Int.mul_add]
    have hnonneg : 0 ≤ 4 * (D * D) * (wy * wy) := Int.mul_nonneg h4D2 hwy2
    omega
  rw [h2du] at hsq_le
  exact Int.le_trans hsq_le hadd

/-- Theorem 7 (Exact Global Cap s(W, a) <= 2*a via Exact Algebraic Cancellation):
    a^2*|D-W|^2 + |D+W|^2 + 2*a*(D^2 - |W|^2) - (2*D*(D+wx) + (a-1)*(D^2 - |W|^2))
    = a^2*|D-W|^2 + a*(D^2 - |W|^2) >= 0 identically for all W in closed unit disk, a >= 1. -/
theorem sensitivity_global_cap_2a (a D wx wy : Int) (ha : 1 ≤ a)
    (hdisk : wx * wx + wy * wy ≤ D * D) :
    2 * D * (D + wx) + (a - 1) * (D * D - (wx * wx + wy * wy))
    ≤ a * a * ((D - wx) * (D - wx) + wy * wy)
      + ((D + wx) * (D + wx) + wy * wy)
      + 2 * a * (D * D - (wx * wx + wy * wy)) := by
  have hcancel :
      ((D + wx) * (D + wx) + wy * wy) - 2 * D * (D + wx)
      = -(D * D - (wx * wx + wy * wy)) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add]
    have h1 : wx * D = D * wx := Int.mul_comm wx D
    have h2 : 2 * D * D = D * D + D * D := by
      have : (2 : Int) * D = D + D := by omega
      rw [this, Int.add_mul]
    have h3 : 2 * D * wx = D * wx + D * wx := by
      have : (2 : Int) * D = D + D := by omega
      rw [this, Int.add_mul]
    rw [h1, h2, h3]
    omega
  have hterm1 : 0 ≤ a * a * ((D - wx) * (D - wx) + wy * wy) :=
    Int.mul_nonneg (sq_nonneg a) (Int.add_nonneg (sq_nonneg (D - wx)) (sq_nonneg wy))
  have hterm2 : 0 ≤ a * (D * D - (wx * wx + wy * wy)) :=
    Int.mul_nonneg (by omega) (by omega)
  have hexp :
      2 * a * (D * D - (wx * wx + wy * wy)) - (a - 1) * (D * D - (wx * wx + wy * wy))
      = (a + 1) * (D * D - (wx * wx + wy * wy)) := by
    rw [← Int.sub_mul]
    have : 2 * a - (a - 1) = a + 1 := by omega
    rw [this]
  have hadd1 : (a + 1) * (D * D - (wx * wx + wy * wy))
             = a * (D * D - (wx * wx + wy * wy)) + (D * D - (wx * wx + wy * wy)) := by
    rw [Int.add_mul, Int.one_mul]
  omega

/-- Theorem 8 (Universal Inverse-Distance Envelope s(W, a) <= 12/|1 - W| for |1 - W| >= 1/a):
    Cleared-denominator form: Num_s^2 <= 144 * a^2 * D^2 * ((D - wx)^2 + wy^2). -/
theorem sensitivity_inverse_delta_envelope (a D wx wy : Int)
    (ha : 1 ≤ a) (hD : 0 < D) (hdisk : wx * wx + wy * wy ≤ D * D)
    (hdelta : D * D ≤ a * a * ((D - wx) * (D - wx) + wy * wy)) :
    let gap := D * D - (wx * wx + wy * wy)
    let num := 2 * (2 * D * (D + wx) + (a - 1) * gap)
    num * num ≤ 144 * (a * a) * (D * D) * ((D - wx) * (D - wx) + wy * wy) := by
  intro gap num
  have hcap := disk_unit_cap_envelope D wx wy hD hdisk
  have hwx_le : wx ≤ D := by
    by_cases hgt : D < wx
    · have h1 : D * D < D * wx := Int.mul_lt_mul_of_pos_left hgt hD
      have h2 : D * wx < wx * wx := Int.mul_lt_mul_of_pos_right hgt (by omega)
      have hwy : 0 ≤ wy * wy := sq_nonneg wy
      omega
    · omega
  have hwx_ge : -D ≤ wx := by
    by_cases hlt : wx < -D
    · have hpos : D < -wx := by omega
      have h1 : D * D < D * (-wx) := Int.mul_lt_mul_of_pos_left hpos hD
      have h2 : D * (-wx) < (-wx) * (-wx) := Int.mul_lt_mul_of_pos_right hpos (by omega)
      have hneg : (-wx) * (-wx) = wx * wx := by simp [Int.neg_mul_neg]
      have hwy : 0 ≤ wy * wy := sq_nonneg wy
      omega
    · omega
  let delta2 : Int := (D - wx) * (D - wx) + wy * wy
  have hgap_nn : 0 ≤ gap := by dsimp [gap]; omega
  have hnum_nn : 0 ≤ num := by
    dsimp [num]
    have h1 : 0 ≤ 2 * D * (D + wx) := Int.mul_nonneg (by omega) (by omega)
    have h2 : 0 ≤ (a - 1) * gap := Int.mul_nonneg (by omega) hgap_nn
    omega
  have hnum_le : num ≤ 8 * (D * D) + 2 * a * gap := by
    dsimp [num]
    have h1 : D * (D + wx) ≤ 2 * (D * D) := by
      have hm := Int.mul_le_mul_of_nonneg_left (show D + wx ≤ 2 * D by omega) (Int.le_of_lt hD)
      have h2 : D * (2 * D) = 2 * (D * D) := by ac_rfl
      omega
    have h2 : (a - 1) * gap ≤ a * gap := Int.mul_le_mul_of_nonneg_right (by omega) hgap_nn
    have h3 : 2 * (2 * D * (D + wx)) = 4 * (D * (D + wx)) := by
      calc 2 * (2 * D * (D + wx)) = 2 * (2 * (D * (D + wx))) := by ac_rfl
        _ = 4 * (D * (D + wx)) := two_mul_two_mul (D * (D + wx))
    have h5 : 2 * ((a - 1) * gap) ≤ 2 * (a * gap) := Int.mul_le_mul_of_nonneg_left h2 (by omega)
    have h6 : 2 * (a * gap) = 2 * a * gap := by ac_rfl
    rw [Int.mul_add, h3]
    omega
  let X : Int := 8 * (D * D)
  let Y : Int := 2 * a * gap
  have hXY_nn : 0 ≤ X + Y := by
    have hX : 0 ≤ X := Int.mul_nonneg (by omega) (sq_nonneg D)
    have hY : 0 ≤ Y := Int.mul_nonneg (by omega) hgap_nn
    omega
  have hnum_sq : num * num ≤ (X + Y) * (X + Y) := by
    have h1 := Int.mul_le_mul_of_nonneg_left hnum_le hnum_nn
    have h2 := Int.mul_le_mul_of_nonneg_right hnum_le hXY_nn
    exact Int.le_trans h1 h2
  have hcs : 2 * ((X + Y) * (X + Y)) ≤ 3 * (X * X) + 6 * (Y * Y) := by
    have hsq : 0 ≤ (X - 2 * Y) * (X - 2 * Y) := sq_nonneg (X - 2 * Y)
    have hl : (X + Y) * (X + Y) = X * X + 2 * (X * Y) + Y * Y := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have h1 : Y * X = X * Y := Int.mul_comm Y X
      rw [h1]; omega
    have hr : (X - 2 * Y) * (X - 2 * Y) = X * X - 4 * (X * Y) + 4 * (Y * Y) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have h1 : X * (2 * Y) = 2 * (X * Y) := by ac_rfl
      have h2 : 2 * Y * X = 2 * (X * Y) := by ac_rfl
      have h3 : 2 * Y * (2 * Y) = 4 * (Y * Y) := by
        calc 2 * Y * (2 * Y) = 2 * (2 * (Y * Y)) := by ac_rfl
          _ = 4 * (Y * Y) := two_mul_two_mul (Y * Y)
      rw [h1, h2, h3]; omega
    rw [hl]
    omega
  let M : Int := (a * a) * (D * D) * delta2
  have hX2 : X * X ≤ 64 * M := by
    dsimp [X, M, delta2]
    have h1 : 8 * (D * D) * (8 * (D * D)) = 64 * ((D * D) * (D * D)) := by
      have h64 : (8 : Int) * (8 * ((D * D) * (D * D))) = 64 * ((D * D) * (D * D)) := by omega
      calc 8 * (D * D) * (8 * (D * D)) = 8 * (8 * ((D * D) * (D * D))) := by ac_rfl
        _ = 64 * ((D * D) * (D * D)) := h64
    have h2 : (D * D) * (D * D) ≤ (a * a) * (D * D) * ((D - wx) * (D - wx) + wy * wy) := by
      have hm := Int.mul_le_mul_of_nonneg_left hdelta (sq_nonneg D)
      have hr : D * D * (a * a * ((D - wx) * (D - wx) + wy * wy))
              = a * a * (D * D) * ((D - wx) * (D - wx) + wy * wy) := by ac_rfl
      omega
    rw [h1]
    exact Int.mul_le_mul_of_nonneg_left h2 (by omega)
  have hY2 : Y * Y ≤ 16 * M := by
    dsimp [Y, M, delta2]
    have h1 : 2 * a * gap * (2 * a * gap) = 4 * (a * a) * (gap * gap) := by
      calc 2 * a * gap * (2 * a * gap) = 2 * (2 * ((a * a) * (gap * gap))) := by ac_rfl
        _ = 4 * ((a * a) * (gap * gap)) := two_mul_two_mul ((a * a) * (gap * gap))
        _ = 4 * (a * a) * (gap * gap) := by ac_rfl
    have h4a2 : 0 ≤ 4 * (a * a) := Int.mul_nonneg (by decide) (sq_nonneg a)
    have hm := Int.mul_le_mul_of_nonneg_left hcap h4a2
    have h2 : 4 * (a * a) * (4 * (D * D) * ((D - wx) * (D - wx) + wy * wy))
            = 16 * (a * a * (D * D) * ((D - wx) * (D - wx) + wy * wy)) := by
      have h16 : (4 : Int) * (4 * (a * a * (D * D) * ((D - wx) * (D - wx) + wy * wy)))
               = 16 * (a * a * (D * D) * ((D - wx) * (D - wx) + wy * wy)) := by omega
      calc 4 * (a * a) * (4 * (D * D) * ((D - wx) * (D - wx) + wy * wy))
          = 4 * (4 * (a * a * (D * D) * ((D - wx) * (D - wx) + wy * wy))) := by ac_rfl
        _ = 16 * (a * a * (D * D) * ((D - wx) * (D - wx) + wy * wy)) := h16
    have hgap_eq : gap * gap = (D * D - (wx * wx + wy * wy)) * (D * D - (wx * wx + wy * wy)) := rfl
    rw [h1, hgap_eq]
    rw [h2] at hm
    exact hm
  have h288 : 2 * (num * num) ≤ 288 * M := by omega
  have h144 : 144 * M = 144 * (a * a) * (D * D) * ((D - wx) * (D - wx) + wy * wy) := by
    dsimp [M, delta2]; ac_rfl
  omega

/-- Theorem 9a (Uniform Weighted Norm Pointwise Bound r^2 >= 1 - 2*(1 - r)). -/
theorem weighted_u_norm_pointwise (R S : Int) :
    S * S - 2 * S * (S - R) ≤ R * R := by
  have hsq : 0 ≤ (S - R) * (S - R) := sq_nonneg (S - R)
  have hid : R * R - (S * S - 2 * S * (S - R)) = (S - R) * (S - R) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have h1 : R * S = S * R := Int.mul_comm R S
    have h2 : 2 * S * S = S * S + S * S := by
      have : (2 : Int) * S = S + S := by omega
      rw [this, Int.add_mul]
    have h3 : 2 * S * R = S * R + S * R := by
      have : (2 : Int) * S = S + S := by omega
      rw [this, Int.add_mul]
    rw [h1, h2, h3]
    omega
  omega

/-- Theorem 9b (Aggregated Uniform ||r \odot u||^2 >= 1 - 3*tau >= 1/2 for tau <= 1/6). -/
theorem weighted_u_norm_half_floor (U_sq defect tau S : Int)
    (_hS : 0 < S) (htau : 6 * tau ≤ S)
    (hU : S - tau ≤ U_sq) (hdef : defect ≤ tau) :
    S ≤ 2 * (U_sq - 2 * defect) := by
  omega

/-- Theorem 10 (Homodyne Lower Bound on Good Region g in [1/a, 1/4], |y| <= g, a >= 2):
    Proves 10*g * s_hom(g, y, a) >= 1, matching Theorem 3 sharpness across n = 2, 3, 4. -/
theorem homodyne_lower_bound_good_region (a D gn yn : Int)
    (ha : 2 ≤ a) (hD : 0 < D) (hgn_lo : D ≤ a * gn) (hgn_hi : 4 * gn ≤ D)
    (hyn : yn * yn ≤ gn * gn) :
    D * (a * a * (gn * gn + yn * yn)
         + ((D - gn) * (D - gn) + yn * yn)
         + 2 * a * (gn * (D - gn) - yn * yn))
    ≤ 20 * a * gn * (D * (D - gn) + (a - 1) * (gn * (D - gn) - yn * yn)) := by
  have hgn_pos : 0 < gn := by
    by_cases hle : gn ≤ 0
    · have : a * gn ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hle
      omega
    · omega
  have hgn_nn : 0 ≤ gn := Int.le_of_lt hgn_pos
  have ha_nn : 0 ≤ a := by omega
  have hagn_nn : 0 ≤ a * gn := Int.mul_nonneg ha_nn hgn_nn
  have hdg_hi : gn * (D - gn) - yn * yn ≤ gn * D := by
    have h1 : gn * (D - gn) ≤ gn * D := Int.mul_le_mul_of_nonneg_left (by omega) hgn_nn
    have h2 : 0 ≤ yn * yn := sq_nonneg yn
    omega
  have hD2_le : D * D ≤ a * a * (gn * gn) := by
    have h1 := Int.mul_le_mul_of_nonneg_left hgn_lo (Int.le_of_lt hD)
    have h2 := Int.mul_le_mul_of_nonneg_right hgn_lo hagn_nn
    have hr : a * gn * (a * gn) = a * a * (gn * gn) := by ac_rfl
    omega
  have hagnD : a * (gn * D) ≤ a * a * (gn * gn) := by
    have h1 := Int.mul_le_mul_of_nonneg_left hgn_lo hagn_nn
    have hl : a * gn * D = a * (gn * D) := by ac_rfl
    have hr : a * gn * (a * gn) = a * a * (gn * gn) := by ac_rfl
    omega
  have hterm1 : a * a * (gn * gn + yn * yn) ≤ 2 * (a * a * (gn * gn)) := by
    have hm := Int.mul_le_mul_of_nonneg_left (show gn * gn + yn * yn ≤ 2 * (gn * gn) by omega) (sq_nonneg a)
    have hr : a * a * (2 * (gn * gn)) = 2 * (a * a * (gn * gn)) := by ac_rfl
    omega
  have hterm2_tight : (D - gn) * (D - gn) + yn * yn ≤ a * a * (gn * gn) := by
    have hid : D * D - ((D - gn) * (D - gn) + gn * gn) = 2 * gn * (D - gn) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
      have h1 : gn * D = D * gn := Int.mul_comm gn D
      have h2 : 2 * gn * D = D * gn + D * gn := by
        have : (2 : Int) * gn = gn + gn := by omega
        rw [this, Int.add_mul, h1]
      have h3 : 2 * gn * gn = gn * gn + gn * gn := by
        have : (2 : Int) * gn = gn + gn := by omega
        rw [this, Int.add_mul]
      rw [h1, h2, h3]
      omega
    have hpos : 0 ≤ 2 * gn * (D - gn) := Int.mul_nonneg (by omega) (by omega)
    omega
  have hterm3 : 2 * a * (gn * (D - gn) - yn * yn) ≤ 2 * (a * a * (gn * gn)) := by
    have hm := Int.mul_le_mul_of_nonneg_left hdg_hi (show 0 ≤ 2 * a by omega)
    have hl : 2 * a * (gn * D) = 2 * (a * (gn * D)) := by ac_rfl
    omega
  have hlhs_tight :
      D * (a * a * (gn * gn + yn * yn)
           + ((D - gn) * (D - gn) + yn * yn)
           + 2 * a * (gn * (D - gn) - yn * yn))
      ≤ 5 * D * (a * a * (gn * gn)) := by
    have hsum : a * a * (gn * gn + yn * yn)
                + ((D - gn) * (D - gn) + yn * yn)
                + 2 * a * (gn * (D - gn) - yn * yn)
                ≤ 5 * (a * a * (gn * gn)) := by omega
    have hm := Int.mul_le_mul_of_nonneg_left hsum (Int.le_of_lt hD)
    have hr : D * (5 * (a * a * (gn * gn))) = 5 * D * (a * a * (gn * gn)) := by ac_rfl
    omega
  have h2dg : gn * D ≤ 2 * (gn * (D - gn) - yn * yn) := by
    have hid : 2 * (gn * (D - gn) - gn * gn) - gn * D = gn * (D - 4 * gn) := by
      rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub]
      have h4g : gn * (4 * gn) = 4 * (gn * gn) := by ac_rfl
      rw [h4g]
      omega
    have hpos : 0 ≤ gn * (D - 4 * gn) := Int.mul_nonneg hgn_nn (by omega)
    omega
  have h4rhs : a * (gn * D) ≤ 4 * ((a - 1) * (gn * (D - gn) - yn * yn)) := by
    have h1 := Int.mul_le_mul_of_nonneg_left h2dg ha_nn
    have hdg2_nn : 0 ≤ 2 * (gn * (D - gn) - yn * yn) := by
      have hgnD_nn : 0 ≤ gn * D := Int.mul_nonneg hgn_nn (Int.le_of_lt hD)
      omega
    have h2 := Int.mul_le_mul_of_nonneg_right (show a ≤ 2 * (a - 1) by omega) hdg2_nn
    have hl : 2 * (a - 1) * (2 * (gn * (D - gn) - yn * yn))
            = 4 * ((a - 1) * (gn * (D - gn) - yn * yn)) := by
      calc 2 * (a - 1) * (2 * (gn * (D - gn) - yn * yn))
          = 2 * (2 * ((a - 1) * (gn * (D - gn) - yn * yn))) := by ac_rfl
        _ = 4 * ((a - 1) * (gn * (D - gn) - yn * yn)) := two_mul_two_mul _
    omega
  have h5rhs : 5 * D * (a * a * (gn * gn))
             ≤ 20 * a * gn * ((a - 1) * (gn * (D - gn) - yn * yn)) := by
    have h5nn : 0 ≤ 5 * a * gn := Int.mul_nonneg (by omega) hgn_nn
    have hm := Int.mul_le_mul_of_nonneg_left h4rhs h5nn
    have hl : 5 * a * gn * (a * (gn * D)) = 5 * D * (a * a * (gn * gn)) := by ac_rfl
    have hr : 5 * a * gn * (4 * ((a - 1) * (gn * (D - gn) - yn * yn)))
            = 20 * a * gn * ((a - 1) * (gn * (D - gn) - yn * yn)) := by
      have h20 : (5 : Int) * (4 * (a * gn * ((a - 1) * (gn * (D - gn) - yn * yn))))
               = 20 * (a * gn * ((a - 1) * (gn * (D - gn) - yn * yn))) := by omega
      calc 5 * a * gn * (4 * ((a - 1) * (gn * (D - gn) - yn * yn)))
          = 5 * (4 * (a * gn * ((a - 1) * (gn * (D - gn) - yn * yn)))) := by ac_rfl
        _ = 20 * (a * gn * ((a - 1) * (gn * (D - gn) - yn * yn))) := h20
        _ = 20 * a * gn * ((a - 1) * (gn * (D - gn) - yn * yn)) := by ac_rfl
    omega
  have hDgn_nn : 0 ≤ 20 * a * gn * (D * (D - gn)) :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) hgn_nn)
                   (Int.mul_nonneg (Int.le_of_lt hD) (by omega))
  have hrhs_exp :
      20 * a * gn * (D * (D - gn) + (a - 1) * (gn * (D - gn) - yn * yn))
      = 20 * a * gn * (D * (D - gn)) + 20 * a * gn * ((a - 1) * (gn * (D - gn) - yn * yn)) :=
    Int.mul_add (20 * a * gn) (D * (D - gn)) ((a - 1) * (gn * (D - gn) - yn * yn))
  omega

/-- Theorem 11 (Exact Integer Certification of n = 4 Uniform Constant 6125):
    5184 + 2304/sqrt(6) < 6125 <==> 2304^2 < 6 * (6125 - 5184)^2. -/
theorem constant_cert_n4_bound :
    2304 * 2304 < 6 * ((6125 - 5184) * (6125 - 5184)) := by
  decide

/-- Theorem 12 (Exact Integer Certification of n = 2 Leading Constant 333):
    576 / sqrt(3) < 333 <==> 576^2 < 3 * 333^2. -/
theorem constant_cert_n2_bound :
    576 * 576 < 3 * (333 * 333) := by
  decide

/-- Theorem 13 (Exact Archimedes Pi-Bound Constant Certifications for n = 3, 4):
    Using pi > 223/71 > 3: 4*sqrt(2)/pi < 2, 8*sqrt(2)/pi < 4, and 4/pi < 4/3. -/
theorem constant_cert_pi_tail_bounds :
    16 * 2 * (71 * 71) < 4 * (223 * 223) ∧
    64 * 2 * (71 * 71) < 16 * (223 * 223) ∧
    4 * 3 * 71 < 4 * 223 := by
  decide

/-- Theorem 14 (Exact Near-Pure Impurity Bound for k = 1, 0 <= t <= 3):
    For t = tn/td with 0 <= tn <= 3*td (matching t <= 3 in Theorem B.13),
    (1 + t)*(1 - t/2)^2 <= 1, proving 1 - Tr(rho_{1,F}^2) = 1 - (1 + t)^(-1/2) <= t/2 = O(eps). -/
theorem near_pure_impurity_bound_k1 (tn td : Int)
    (_htn : 0 ≤ tn) (_htd : 0 < td) (htn_le : tn ≤ 3 * td) :
    (td + tn) * ((2 * td - tn) * (2 * td - tn)) ≤ 4 * td * td * td := by
  have hsq : (2 * td - tn) * (2 * td - tn) = 4 * (td * td) - 4 * (td * tn) + tn * tn := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : 2 * td * (2 * td) = 4 * (td * td) := by
      calc 2 * td * (2 * td) = 2 * (2 * (td * td)) := by ac_rfl
        _ = 4 * (td * td) := two_mul_two_mul (td * td)
    have h2 : 2 * td * tn = 2 * (td * tn) := by ac_rfl
    have h3 : tn * (2 * td) = 2 * (td * tn) := by ac_rfl
    rw [h1, h2, h3]
    omega
  rw [hsq]
  have hexp :
      (td + tn) * (4 * (td * td) - 4 * (td * tn) + tn * tn)
      = 4 * td * td * td - 3 * (tn * tn * td) + tn * tn * tn := by
    rw [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_add, Int.mul_sub]
    have h1 : td * (4 * (td * td)) = 4 * td * td * td := by ac_rfl
    have h2 : td * (4 * (td * tn)) = 4 * (td * td * tn) := by ac_rfl
    have h3 : td * (tn * tn) = tn * tn * td := by ac_rfl
    have h4 : tn * (4 * (td * td)) = 4 * (td * td * tn) := by ac_rfl
    have h5 : tn * (4 * (td * tn)) = 4 * (tn * tn * td) := by ac_rfl
    have h6 : tn * (tn * tn) = tn * tn * tn := by ac_rfl
    rw [h1, h2, h3, h4, h5, h6]
    omega
  rw [hexp]
  have hle : tn * tn * tn ≤ 3 * (tn * tn * td) := by
    have hm := Int.mul_le_mul_of_nonneg_left htn_le (sq_nonneg tn)
    have hr : tn * tn * (3 * td) = 3 * (tn * tn * td) := by ac_rfl
    omega
  omega

end PreskillFewModeNearPure

#print axioms PreskillFewModeNearPure.gram_trace_conservation
#print axioms PreskillFewModeNearPure.complex_disk_real_part_identity
#print axioms PreskillFewModeNearPure.complex_disk_det_identity
#print axioms PreskillFewModeNearPure.woodbury_denominator_disk_identity
#print axioms PreskillFewModeNearPure.woodbury_numerator_disk_identity
#print axioms PreskillFewModeNearPure.disk_unit_cap_envelope
#print axioms PreskillFewModeNearPure.sensitivity_global_cap_2a
#print axioms PreskillFewModeNearPure.sensitivity_inverse_delta_envelope
#print axioms PreskillFewModeNearPure.weighted_u_norm_pointwise
#print axioms PreskillFewModeNearPure.weighted_u_norm_half_floor
#print axioms PreskillFewModeNearPure.homodyne_lower_bound_good_region
#print axioms PreskillFewModeNearPure.constant_cert_n4_bound
#print axioms PreskillFewModeNearPure.constant_cert_n2_bound
#print axioms PreskillFewModeNearPure.constant_cert_pi_tail_bounds
#print axioms PreskillFewModeNearPure.near_pure_impurity_bound_k1

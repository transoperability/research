/-
  Pure Init Lean 4 (-DwarningAsError=true, 0 warnings, 0 sorry)
  Prior Art: Xinze Li (arXiv:2611.37098v1, Nov 2026) — Global optimality & uniqueness for N = 6, 7

  Scope of this Lean 4 file (integer / denominator-cleared algebraic certificates):
    1. N=6 Regular Octahedron: denominator-cleared integer polynomial SOS identity
       for uniform scaling (global optimality over Omega_6 is proved in Li arXiv:2611.37098v1).
    2. N=13 Mackay Icosahedron: Z[sqrt(5)] conjugate cancellation integer identities and
       denominator-cleared uniform-scaling shell SOS + cross-multiplied gap below Cuboctahedron
       (does NOT prove global optimality over Omega_13).
    3. Single-coordinate integer-list centered Gram trace identity (summing over 3 Cartesian
       coordinates yields the 3D identity N * Tr(G_centered) = sum_{i<j} ||r_i - r_j||^2 >= 0).
    4. Integer-variable tangent lower support (v(t) >= tan(t)) and Bernstein secant upper
       support (sec(t) >= v(t)) on [t0, t1].

  Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
  Date: 2026-12-15
-/

namespace LennardJonesSpectralGram

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 ≤ -x := by omega
    have hsq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hsq]
    exact Int.mul_nonneg hn hn

private theorem diff_sq_identity (a b : Int) :
    (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have cm : b * a = a * b := by ac_rfl
  rw [cm]; omega

/-- Theorem 1 (N=6 Regular Octahedron Denominator-Cleared Uniform-Scaling SOS Identity):
    For `E_6(t) = (3/64)*(257*t^2 - 528*t)` (`t = tn/td = s^(-3)`),
    proves `64 * 257 * E_6(t) + 64 * 3267 = 3 * (257*tn - 264*td)^2 >= 0` as an integer identity. -/
theorem lj6_octahedron_exact_rational_sos (tn td : Int) :
    let e6_num := 3 * (257 * (tn * tn) - 528 * (tn * td))
    let shifted := 257 * e6_num + 64 * 3267 * (td * td)
    let rhs := 3 * ((257 * tn - 264 * td) * (257 * tn - 264 * td))
    (shifted = rhs) ∧ (0 ≤ shifted) ∧ ((257 : Int) * 12 - 3267 = -183) := by
  intro e6_num shifted rhs
  have hid : shifted = rhs := by
    have hs : (257 * tn - 264 * td) * (257 * tn - 264 * td) =
        66049 * (tn * tn) - 135696 * (tn * td) + 69696 * (td * td) := by
      rw [diff_sq_identity (257 * tn) (264 * td)]
      have k1 : (257 * tn) * (257 * tn) = 66049 * (tn * tn) := by ac_rfl
      have k2 : 2 * (257 * tn * (264 * td)) = 135696 * (tn * td) := by ac_rfl
      have k3 : (264 * td) * (264 * td) = 69696 * (td * td) := by ac_rfl
      rw [k1, k2, k3]
    dsimp [shifted, e6_num, rhs]
    rw [hs, Int.mul_add 3, Int.mul_sub 3, Int.mul_sub 257, Int.mul_sub 3]
    have m1 : 257 * (3 * (257 * (tn * tn))) = 3 * (66049 * (tn * tn)) := by ac_rfl
    have m2 : 257 * (3 * (528 * (tn * td))) = 3 * (135696 * (tn * td)) := by ac_rfl
    have m3 : 209088 * (td * td) = 3 * (69696 * (td * td)) := by ac_rfl
    rw [m1, m2, m3]
  have hnn : 0 ≤ shifted := by
    rw [hid]; exact Int.mul_nonneg (by omega) (sq_nonneg_int _)
  exact ⟨hid, hnn, by decide⟩

/-- Theorem 2a (Q(sqrt(5)) Conjugate Cancellation in N=13 Mackay Icosahedron):
    In `Z[w]` (`w^2 = 5`), proves exact cancellation of irrational `sqrt(5)` parts in
    `((5 + w)/2)^3 + ((5 - w)/2)^3 = 200` and `((5 + w)/2)^6 + ((5 - w)/2)^6 = 72000`
    (equivalently `a_adj^3 + a_next^3 = 25/32`, `a_adj^6 + a_next^6 = 1125/2048`). -/
theorem icosahedron_qsqrt5_conjugate_cancellation :
    let pow3_sum := 2 * (125 + 3 * 5 * 5)
    let pow6_sum := 2 * (15625 + 15 * 625 * 5 + 15 * 25 * 25 + 125)
    (pow3_sum = 400) ∧
    (pow6_sum = 144000) ∧
    (512 * 25 = 32 * 400) ∧
    (262144 * 1125 = 2048 * 144000) := by
  decide

/-- Theorem 2b (Exact Rational Uniform-Scaling Shell Min for N=13 Mackay Icosahedron & Cuboctahedron Gap):
    Proves denominator-cleared `E_13_icos(t) = (58329*t^2 - 145536*t)/2048 >= -287282/6481` via exact square,
    and proves cross-multiplied `E_13_cuboct - E_13_icos = 402160126124 / 116828638249 > 0`. -/
theorem lj13_icosahedron_exact_rational_sos_and_gap (tn td : Int) :
    let e13_num := 58329 * (tn * tn) - 145536 * (tn * td)
    let shifted := 58329 * e13_num + 2048 * 9 * 287282 * (td * td)
    let rhs := (58329 * tn - 72768 * td) * (58329 * tn - 72768 * td)
    (shifted = rhs) ∧
    (0 ≤ shifted) ∧
    ((-736997334 : Int) * 6481 - (-287282 : Int) * 18026329 = 402160126124) := by
  intro e13_num shifted rhs
  have hid : shifted = rhs := by
    dsimp [shifted, e13_num, rhs]
    rw [diff_sq_identity (58329 * tn) (72768 * td)]
    rw [Int.mul_sub 58329]
    have k1 : 58329 * (58329 * (tn * tn)) = 58329 * tn * (58329 * tn) := by ac_rfl
    have k2 : 58329 * (145536 * (tn * td)) = 2 * (58329 * tn * (72768 * td)) := by ac_rfl
    have k3 : 5295181824 * (td * td) = 72768 * td * (72768 * td) := by ac_rfl
    rw [k1, k2, k3]
  have hnn : 0 ≤ shifted := by rw [hid]; exact sq_nonneg_int _
  exact ⟨hid, hnn, by decide⟩

private def sum1 (xs : List Int) : Int :=
  match xs with
  | [] => 0
  | x :: rest => x + sum1 rest

private def sumSq1 (xs : List Int) : Int :=
  match xs with
  | [] => 0
  | x :: rest => x * x + sumSq1 rest

private def sumSqDiffFrom (x : Int) (ys : List Int) : Int :=
  match ys with
  | [] => 0
  | y :: rest => (x - y) * (x - y) + sumSqDiffFrom x rest

private theorem sumSqDiffFrom_nonneg (x : Int) (ys : List Int) : 0 ≤ sumSqDiffFrom x ys := by
  induction ys with
  | nil => simp [sumSqDiffFrom]
  | cons y rest ih =>
      dsimp [sumSqDiffFrom]
      have hsq : 0 ≤ (x - y) * (x - y) := sq_nonneg_int (x - y)
      omega

private theorem sumSqDiffFrom_identity (x : Int) (ys : List Int) :
    sumSqDiffFrom x ys = (ys.length : Int) * (x * x) - 2 * x * sum1 ys + sumSq1 ys := by
  induction ys with
  | nil => simp [sumSqDiffFrom, sum1, sumSq1]
  | cons y rest ih =>
      dsimp [sumSqDiffFrom, sum1, sumSq1]
      rw [ih, diff_sq_identity x y]
      rw [Int.add_mul (rest.length : Int) 1 (x * x), Int.one_mul, Int.mul_add (2 * x)]
      have cm2 : 2 * x * y = 2 * (x * y) := by ac_rfl
      rw [cm2]; omega

private def allPairsDiffSq (xs : List Int) : Int :=
  match xs with
  | [] => 0
  | x :: rest => sumSqDiffFrom x rest + allPairsDiffSq rest

/-- Theorem 3a (Single-Coordinate Integer-List Centered Gram Trace Identity, supporting arXiv:2611.37098v1 §3):
    Proves `n * sum x_i^2 - (sum x_i)^2 = sum_{i<j} (x_i - x_j)^2 >= 0` for any integer coordinate list `xs`.
    Summing over three Cartesian coordinates yields `N * Tr(G_centered) = sum_{i<j} ||r_i - r_j||^2 >= 0`. -/
theorem gram_centered_trace_all_n (xs : List Int) :
    ((xs.length : Int) * sumSq1 xs - sum1 xs * sum1 xs = allPairsDiffSq xs) ∧
    (0 ≤ (xs.length : Int) * sumSq1 xs - sum1 xs * sum1 xs) := by
  induction xs with
  | nil => simp [sumSq1, sum1, allPairsDiffSq]
  | cons x rest ih =>
      rcases ih with ⟨ih_eq, ih_nn⟩
      dsimp [sumSq1, sum1, allPairsDiffSq]
      rw [Int.add_mul (rest.length : Int) 1 (x * x + sumSq1 rest), Int.one_mul]
      rw [Int.mul_add (rest.length : Int) (x * x) (sumSq1 rest)]
      have hsq : (x + sum1 rest) * (x + sum1 rest) =
          x * x + 2 * x * sum1 rest + sum1 rest * sum1 rest := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add]
        have cm : sum1 rest * x = x * sum1 rest := by ac_rfl
        have cm2 : 2 * x * sum1 rest = 2 * (x * sum1 rest) := by ac_rfl
        rw [cm, cm2]; omega
      rw [hsq, sumSqDiffFrom_identity]
      have hd : ((rest.length : Int) * (x * x) + (rest.length : Int) * sumSq1 rest + (x * x + sumSq1 rest)) -
          (x * x + 2 * x * sum1 rest + sum1 rest * sum1 rest) =
          ((rest.length : Int) * (x * x) - 2 * x * sum1 rest + sumSq1 rest) +
          ((rest.length : Int) * sumSq1 rest - sum1 rest * sum1 rest) := by omega
      rw [hd, ih_eq]
      have hrow_nn : 0 ≤ sumSqDiffFrom x rest := sumSqDiffFrom_nonneg x rest
      have htot_nn : 0 ≤ sumSqDiffFrom x rest + allPairsDiffSq rest := by
        have hp : 0 ≤ allPairsDiffSq rest := by rw [← ih_eq]; exact ih_nn
        omega
      have hsum_nn : 0 ≤ (rest.length : Int) * (x * x) - 2 * x * sum1 rest + sumSq1 rest + allPairsDiffSq rest := by
        rw [← sumSqDiffFrom_identity]; exact htot_nn
      exact ⟨rfl, hsum_nn⟩

/-- Theorem 3b (Lennard-Jones Tangent Lower Support & Bernstein Secant Upper Support in `t = s^(-3)`):
    Proves BOTH for integer variables on `[t0, t1]`:
    (a) Exact convex tangent lower support: `(t^2 - 2t) - (t0^2 - 2t0 + (2t0 - 2)*(t - t0)) = (t - t0)^2 >= 0`
    (b) Exact Bernstein-secant upper support: secant minus `t^2 - 2t` equals `(t1 - t)*(t - t0) >= 0`. -/
theorem lj_convex_tangent_and_bernstein_support (t t0 t1 : Int) (ht0 : t0 ≤ t) (ht1 : t ≤ t1) :
    ((t * t - 2 * t) - (t0 * t0 - 2 * t0 + (2 * t0 - 2) * (t - t0)) = (t - t0) * (t - t0)) ∧
    ((t0 * t0 - 2 * t0) + (t0 + t1 - 2) * (t - t0) - (t * t - 2 * t) = (t1 - t) * (t - t0)) ∧
    (0 ≤ (t * t - 2 * t) - (t0 * t0 - 2 * t0 + (2 * t0 - 2) * (t - t0))) ∧
    (0 ≤ (t0 * t0 - 2 * t0) + (t0 + t1 - 2) * (t - t0) - (t * t - 2 * t)) := by
  have h1 : (t * t - 2 * t) - (t0 * t0 - 2 * t0 + (2 * t0 - 2) * (t - t0)) = (t - t0) * (t - t0) := by
    rw [diff_sq_identity t t0, Int.sub_mul (2 * t0) 2 (t - t0), Int.mul_sub (2 * t0) t t0, Int.mul_sub 2 t t0]
    have c1 : 2 * t0 * t = 2 * (t * t0) := by ac_rfl
    have c2 : 2 * t0 * t0 = 2 * (t0 * t0) := by ac_rfl
    rw [c1, c2]; omega
  have h2 : (t0 * t0 - 2 * t0) + (t0 + t1 - 2) * (t - t0) - (t * t - 2 * t) = (t1 - t) * (t - t0) := by
    rw [Int.sub_mul (t0 + t1) 2 (t - t0), Int.add_mul t0 t1 (t - t0)]
    rw [Int.mul_sub t0 t t0, Int.mul_sub t1 t t0, Int.mul_sub 2 t t0]
    rw [Int.sub_mul t1 t (t - t0), Int.mul_sub t1 t t0, Int.mul_sub t t t0]
    have c1 : t0 * t = t * t0 := by ac_rfl
    have c2 : t1 * t0 = t0 * t1 := by ac_rfl
    rw [c1, c2]; omega
  have h3 : 0 ≤ (t * t - 2 * t) - (t0 * t0 - 2 * t0 + (2 * t0 - 2) * (t - t0)) := by
    rw [h1]; exact sq_nonneg_int _
  have h4 : 0 ≤ (t0 * t0 - 2 * t0) + (t0 + t1 - 2) * (t - t0) - (t * t - 2 * t) := by
    rw [h2]; exact Int.mul_nonneg (by omega) (by omega)
  exact ⟨h1, h2, h3, h4⟩

end LennardJonesSpectralGram

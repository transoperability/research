/-
  RhythmRatioNull.lean — Pure Init-only Lean 4 formalization for Round 25
  Target: arXiv:2502.04464v1 (Jadoul et al. 2025) §6–§7 Eq. (18)–(24)
  Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
  Zero external dependencies, zero unfinished goals or axioms.
-/

namespace RhythmRatioNull

/-- Universal quadratic expansion reducing `(a * x - b * y)^2` into atoms `x*x, x*y, y*y`. -/
private theorem sq_lin (a b x y : Int) :
    (a * x - b * y) * (a * x - b * y) =
      a * a * (x * x) - 2 * ((a * b) * (x * y)) + b * b * (y * y) := by
  have h1 : a * x * (a * x) = a * a * (x * x) := by
    rw [Int.mul_assoc, Int.mul_left_comm x a x, ← Int.mul_assoc]
  have h2 : a * x * (b * y) = a * b * (x * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm x b y, ← Int.mul_assoc]
  have h3 : b * y * (a * x) = a * b * (x * y) := by
    rw [Int.mul_comm (b * y) (a * x), Int.mul_assoc, Int.mul_left_comm x b y, ← Int.mul_assoc]
  have h4 : b * y * (b * y) = b * b * (y * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm y b y, ← Int.mul_assoc]
  calc (a * x - b * y) * (a * x - b * y)
      = a * x * (a * x - b * y) - b * y * (a * x - b * y) := Int.sub_mul _ _ _
    _ = (a * x * (a * x) - a * x * (b * y)) - (b * y * (a * x) - b * y * (b * y)) := by
        rw [Int.mul_sub, Int.mul_sub]
    _ = (a * a * (x * x) - a * b * (x * y)) - (a * b * (x * y) - b * b * (y * y)) := by
        rw [h1, h2, h3, h4]
    _ = a * a * (x * x) - 2 * ((a * b) * (x * y)) + b * b * (y * y) := by omega

/-- Exact linear-term cancellation in the on-1:1 numerator of Jadoul Eq. (23):
    `20 * (n - d)^2 - (4*n - 5*d)^2 = 4*n^2 - 5*d^2`. -/
theorem phi_num_cancel (n d : Int) :
    20 * ((1 * n - 1 * d) * (1 * n - 1 * d)) - (4 * n - 5 * d) * (4 * n - 5 * d) =
      4 * (n * n) - 5 * (d * d) := by
  rw [sq_lin 1 1 n d, sq_lin 4 5 n d]
  omega

/-- Exact linear-term cancellation in the off-1:1 denominator difference of Jadoul Eq. (24):
    `3 * (4*n - 5*d)^2 - 10 * (2*n - 3*d)^2 = 8*n^2 - 15*d^2`. -/
theorem phi_den_cancel (n d : Int) :
    3 * ((4 * n - 5 * d) * (4 * n - 5 * d)) - 10 * ((2 * n - 3 * d) * (2 * n - 3 * d)) =
      8 * (n * n) - 15 * (d * d) := by
  rw [sq_lin 4 5 n d, sq_lin 2 3 n d]
  omega

/-- Positivity of square order: if `0 <= u <= v` then `u * u <= v * v`. -/
private theorem sq_mono_nonneg (u v : Int) (hu : 0 ≤ u) (huv : u ≤ v) :
    u * u ≤ v * v := by
  have hdiff : 0 ≤ v - u := by omega
  have hsum : 0 ≤ v + u := by omega
  have hprod : 0 ≤ (v - u) * (v + u) := Int.mul_nonneg hdiff hsum
  have hid : (v - u) * (v + u) = v * v - u * u := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hc : u * v = v * u := Int.mul_comm u v
    omega
  omega

/-- Universal `> 6/5` on-1:1 / off-1:1 false-positive inflation for all uniform bands `c = n/d >= 3/2`:
    Both denominator `5 * (8*n^2 - 15*d^2) > 0` and `12*(4*n^2 - 5*d^2) > 6*(8*n^2 - 15*d^2)`. -/
theorem phi_uniform_gt_six_fifths (n d : Int) (hd : 0 < d) (hc : 3 * d ≤ 2 * n) :
    0 < 5 * (8 * (n * n) - 15 * (d * d)) ∧
      6 * (8 * (n * n) - 15 * (d * d)) < 12 * (4 * (n * n) - 5 * (d * d)) := by
  have h3d_nn : 0 ≤ 3 * d := by omega
  have hsq : (3 * d) * (3 * d) ≤ (2 * n) * (2 * n) := sq_mono_nonneg (3 * d) (2 * n) h3d_nn hc
  have h9 : 9 * (d * d) ≤ 4 * (n * n) := by
    have ha : (3 * d) * (3 * d) = 9 * (d * d) := by
      simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    have hb : (2 * n) * (2 * n) = 4 * (n * n) := by
      simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  constructor <;> omega

/-- Strict monotonicity identity of `Phi_{1:1}` in `c^2 = x`:
    `(4*x1 - 5)*(8*x2 - 15) - (4*x2 - 5)*(8*x1 - 15) = 20 * (x2 - x1)`. -/
theorem phi_monotonicity_cross (x1 x2 : Int) :
    (4 * x1 - 5) * (8 * x2 - 15) - (4 * x2 - 5) * (8 * x1 - 15) = 20 * (x2 - x1) := by
  have hc : 4 * x1 * (8 * x2) = 4 * x2 * (8 * x1) := by
    rw [Int.mul_assoc 4 x1 (8 * x2), Int.mul_left_comm x1 8 x2, Int.mul_comm x1 x2,
        Int.mul_left_comm 8 x2 x1, ← Int.mul_assoc 4 x2 (8 * x1)]
  have h1 : 4 * x1 * 15 = 60 * x1 := by rw [Int.mul_comm (4 * x1) 15, ← Int.mul_assoc]; omega
  have h2 : 5 * (8 * x2) = 40 * x2 := by rw [← Int.mul_assoc]; omega
  have h3 : 4 * x2 * 15 = 60 * x2 := by rw [Int.mul_comm (4 * x2) 15, ← Int.mul_assoc]; omega
  have h4 : 5 * (8 * x1) = 40 * x1 := by rw [← Int.mul_assoc]; omega
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub,
      hc, h1, h2, h3, h4]
  omega

/-- Eq. (23) domain counterexample without clamping (`c = 11/10 < 5/4`):
    `40 * (b - a)^2 < 2 * (4*b - 5*a)^2` yields strictly negative mass in naive Eq. (23). -/
theorem eq23_unclamped_negative_witness :
    let a : Int := 10
    let b : Int := 11
    40 * ((b - a) * (b - a)) < 2 * ((4 * b - 5 * a) * (4 * b - 5 * a)) := by
  decide

/-- Exact `2:1` ratio density crossover threshold (`9*(n^2 - 4*d^2) > 8*(n - d)^2 iff n^2 + 16*n*d > 44*d^2`). -/
theorem ratio_2_to_1_crossover_iff (n d : Int) :
    (8 * ((1 * n - 1 * d) * (1 * n - 1 * d)) < 9 * (n * n - 4 * (d * d))) ↔
      44 * (d * d) < n * n + 16 * (n * d) := by
  rw [sq_lin 1 1 n d]
  omega

/-- Exact `3:2` ratio density crossover threshold (`25*(4*n^2 - 9*d^2) > 72*(n - d)^2 iff 28*n^2 + 144*n*d > 297*d^2`). -/
theorem ratio_3_to_2_crossover_iff (n d : Int) :
    (72 * ((1 * n - 1 * d) * (1 * n - 1 * d)) < 25 * (4 * (n * n) - 9 * (d * d))) ↔
      297 * (d * d) < 28 * (n * n) + 144 * (n * d) := by
  rw [sq_lin 1 1 n d]
  omega

/-- Higher-order `n`-interval isochronous simplex peak factor grows strictly with `n >= 1`:
    `(n+1)^n / n! > n^(n-1) / (n-1)!` reduces identically to `n^n < (n+1)^n`. -/
theorem simplex_asymptotic_factor_strictly_increasing (n : Nat) (hn : 1 ≤ n) :
    n ^ n < (n + 1) ^ n := by
  exact Nat.pow_lt_pow_left (Nat.lt_succ_self n) (by omega)

end RhythmRatioNull

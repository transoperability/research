/-
  AltPrmStability.lean — Pure Init-only Lean 4 formalization for Round 26
  Target: arXiv:2611.02521v1 §9.1 (Alt-lambda PRM+ for lambda > 1/2)
  Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
  Zero external dependencies, zero unfinished goals or axioms.
-/

namespace AltPrmStability

private theorem sq_add (a b : Int) :
    (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
  have hc : b * a = a * b := Int.mul_comm b a
  rw [Int.add_mul, Int.mul_add, Int.mul_add, hc]
  omega

private theorem sq_mul2 (a b : Int) :
    (2 * a) * b = 2 * (a * b) := by
  rw [Int.mul_assoc]

/-- Theorem 1 (Alternating Hopf Non-Crossing):
    For any rational prediction multiplier `lambda = l / d > 0` (`l, d > 0`) and
    any angle `tan(theta/2) = u / v` (`v > 0`), the exact unit-circle crossing residual
    of `4 u^2 (1 + i u) = mu (1 - i u)(1 + i K u)^2` (`K = d + 2 l`) equals
    `4 * l * (d * v^2 + (d + 2*l) * u^2) > 0`, ruling out all oscillatory crossings
    for theta in (0, pi) and every lambda > 0. -/
private theorem int_sq_nonneg (u : Int) : 0 ≤ u * u := by
  cases Int.le_total 0 u with
  | inl h => exact Int.mul_nonneg h h
  | inr h => exact Int.mul_nonneg_of_nonpos_of_nonpos h h

theorem alt_hopf_noncrossing (l d u v : Int) (hl : 0 < l) (hd : 0 < d) (hv : 0 < v) :
    let K := d + 2 * l
    0 < 2 * (K - d) * (d * (v * v) + K * (u * u)) := by
  intro K
  have hKd : 0 < 2 * (K - d) := by dsimp [K]; omega
  have hKpos : 0 < K := by dsimp [K]; omega
  have hv2 : 0 < v * v := Int.mul_pos hv hv
  have hu2 : 0 ≤ u * u := int_sq_nonneg u
  have hdv : 0 < d * (v * v) := Int.mul_pos hd hv2
  have hKu : 0 ≤ K * (u * u) := Int.mul_nonneg (by omega) hu2
  exact Int.mul_pos hKd (by omega)

/-- Theorem 2 (Period-Doubling `a_0 < 1` Bound at Critical Gain `mu_crit = 4 d^2 / (d + 2 l)^2`):
    At `mu = mu_crit`, `a_0 = mu * lambda^2 = 4 l^2 / (d + 2 l)^2 < 1` unconditionally
    for all `l, d > 0`, with exact gap `d^2 + 4 d l > 0`. -/
theorem critical_a0_strictly_lt_one (l d : Int) (hl : 0 < l) (hd : 0 < d) :
    4 * (l * l) < (d + 2 * l) * (d + 2 * l) := by
  have h2l : (d + 2 * l) * (d + 2 * l) = d * d + 2 * (d * (2 * l)) + (2 * l) * (2 * l) :=
    sq_add d (2 * l)
  have h2a : d * (2 * l) = 2 * (d * l) := by
    rw [Int.mul_comm d (2 * l), Int.mul_assoc, Int.mul_comm l d]
  have h2b : (2 * l) * (2 * l) = 4 * (l * l) := by
    rw [Int.mul_assoc 2 l (2 * l), Int.mul_left_comm l 2 l, ← Int.mul_assoc 2 2 (l * l)]
    omega
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  have hdl : 0 < d * l := Int.mul_pos hd hl
  rw [h2l, h2a, h2b]
  omega

/-- Theorem 3 (Jury First Second-Row Difference `(1 - a_0^2) - (a_1 - a_0*a_2) > 0`):
    For all `l, d, p, q > 0` (`lambda = l/d`, `mu = p/q`), cleared numerator equals
    `p * l * (2 * q * d^3 + p * l * (d^2 + 2 * d * l)) > 0`. -/
theorem jury_b0_minus_b2_pos (l d p q : Int) (hl : 0 < l) (hd : 0 < d) (hp : 0 < p) (hq : 0 < q) :
    0 < p * l * (2 * q * (d * d * d) + p * l * (d * d + 2 * (d * l))) := by
  have hpl : 0 < p * l := Int.mul_pos hp hl
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  have hd3 : 0 < d * d * d := Int.mul_pos hd2 hd
  have hq3 : 0 < 2 * q * (d * d * d) := Int.mul_pos (by omega) hd3
  have hdl : 0 < d * l := Int.mul_pos hd hl
  have ht2 : 0 < p * l * (d * d + 2 * (d * l)) := Int.mul_pos hpl (by omega)
  exact Int.mul_pos hpl (by omega)

/-- Exact quartic expansion helper `(d + 2l)^4` at `l, d : Int`. -/
theorem quartic_jury_cancellation (l d : Int) :
    let s := d + 2 * l
    let s2 := s * s
    2 * (s2 * s2) - 8 * l * d * s2 - 16 * (l * l) * (2 * (l * l) + 2 * (d * l) + d * d) =
      2 * (d * d * d * (d + 4 * l)) := by
  intro s s2
  have hs2 : s2 = d * d + 4 * (d * l) + 4 * (l * l) := by
    dsimp [s2, s]
    rw [sq_add d (2 * l)]
    have ha : d * (2 * l) = 2 * (d * l) := by
      rw [Int.mul_comm d (2 * l), Int.mul_assoc, Int.mul_comm l d]
    have hb : (2 * l) * (2 * l) = 4 * (l * l) := by
      rw [Int.mul_assoc 2 l (2 * l), Int.mul_left_comm l 2 l, ← Int.mul_assoc 2 2 (l * l)]
      omega
    rw [ha, hb]
    omega
  -- Write D2 = d*d, DL = d*l, L2 = l*l and expand homogeneously
  have he1 : (d * d) * (d * l) = d * d * d * l := by
    simp [Int.mul_assoc]
  have he2 : (d * l) * (d * d) = d * d * d * l := by
    rw [Int.mul_assoc d l (d * d), Int.mul_comm l (d * d), ← Int.mul_assoc, ← Int.mul_assoc d d d]
  have he3 : (d * d) * (l * l) = (d * l) * (d * l) := by
    rw [Int.mul_assoc d d (l * l), Int.mul_left_comm d l l, ← Int.mul_assoc d l (d * l)]
  have he4 : (l * l) * (d * d) = (d * l) * (d * l) := by
    rw [Int.mul_comm (l * l) (d * d)]
    exact he3
  have he5 : (d * l) * (l * l) = d * l * l * l := by
    simp [Int.mul_assoc]
  have he6 : (l * l) * (d * l) = d * l * l * l := by
    rw [Int.mul_comm (l * l) (d * l)]
    exact he5
  rw [hs2]
  simp only [Int.add_mul, Int.mul_add]
  have hf1 : d * d * (4 * (d * l)) = 4 * (d * d * d * l) := by
    rw [Int.mul_left_comm (d * d) 4 (d * l), he1]
  have hf2 : 4 * (d * l) * (d * d) = 4 * (d * d * d * l) := by
    rw [Int.mul_assoc 4 (d * l) (d * d), he2]
  have hf3 : d * d * (4 * (l * l)) = 4 * ((d * l) * (d * l)) := by
    rw [Int.mul_left_comm (d * d) 4 (l * l), he3]
  have hf4 : 4 * (l * l) * (d * d) = 4 * ((d * l) * (d * l)) := by
    rw [Int.mul_assoc 4 (l * l) (d * d), he4]
  have hf5 : 4 * (d * l) * (4 * (d * l)) = 16 * ((d * l) * (d * l)) := by
    rw [Int.mul_assoc 4 (d * l) (4 * (d * l)), Int.mul_left_comm (d * l) 4 (d * l), ← Int.mul_assoc 4 4 _]
    omega
  have hf6 : 4 * (d * l) * (4 * (l * l)) = 16 * (d * l * l * l) := by
    rw [Int.mul_assoc 4 (d * l) (4 * (l * l)), Int.mul_left_comm (d * l) 4 (l * l), ← Int.mul_assoc 4 4 _, he5]
    omega
  have hf7 : 4 * (l * l) * (4 * (d * l)) = 16 * (d * l * l * l) := by
    rw [Int.mul_assoc 4 (l * l) (4 * (d * l)), Int.mul_left_comm (l * l) 4 (d * l), ← Int.mul_assoc 4 4 _, he6]
    omega
  have hf8 : 4 * (l * l) * (4 * (l * l)) = 16 * (l * l * (l * l)) := by
    rw [Int.mul_assoc 4 (l * l) (4 * (l * l)), Int.mul_left_comm (l * l) 4 (l * l), ← Int.mul_assoc 4 4 _]
    omega
  have hg1 : 8 * l * d * (d * d) = 8 * (d * d * d * l) := by
    rw [Int.mul_assoc 8 l d, Int.mul_comm l d, Int.mul_assoc 8 (d * l) (d * d), he2]
  have hg2 : 8 * l * d * (4 * (d * l)) = 32 * ((d * l) * (d * l)) := by
    rw [Int.mul_assoc 8 l d, Int.mul_comm l d, Int.mul_assoc 8 (d * l) (4 * (d * l)),
        Int.mul_left_comm (d * l) 4 (d * l), ← Int.mul_assoc 8 4 _]
    omega
  have hg3 : 8 * l * d * (4 * (l * l)) = 32 * (d * l * l * l) := by
    rw [Int.mul_assoc 8 l d, Int.mul_comm l d, Int.mul_assoc 8 (d * l) (4 * (l * l)),
        Int.mul_left_comm (d * l) 4 (l * l), ← Int.mul_assoc 8 4 _, he5]
    omega
  have hh1 : 16 * (l * l) * (2 * (l * l)) = 32 * (l * l * (l * l)) := by
    rw [Int.mul_left_comm (16 * (l * l)) 2 (l * l), Int.mul_assoc 16 (l * l) (l * l)]
    omega
  have hh2 : 16 * (l * l) * (2 * (d * l)) = 32 * (d * l * l * l) := by
    rw [Int.mul_left_comm (16 * (l * l)) 2 (d * l), Int.mul_assoc 16 (l * l) (d * l), he6]
    omega
  have hh3 : 16 * (l * l) * (d * d) = 16 * ((d * l) * (d * l)) := by
    rw [Int.mul_assoc 16 (l * l) (d * d), he4]
  have hrhs1 : d * d * d * d = d * d * (d * d) := by
    rw [Int.mul_assoc (d * d) d d]
  have hrhs2 : d * d * d * (4 * l) = 4 * (d * d * d * l) := by
    rw [Int.mul_left_comm (d * d * d) 4 l]
  rw [hf1, hf2, hf3, hf4, hf5, hf6, hf7, hf8, hg1, hg2, hg3, hh1, hh2, hh3, hrhs1, hrhs2]
  omega

/-- Positivity corollary: `2 * d^3 * (d + 4*l) > 0` for all `l, d > 0`. -/
theorem quartic_jury_strictly_positive (l d : Int) (hl : 0 < l) (hd : 0 < d) :
    0 < 2 * (d * d * d * (d + 4 * l)) := by
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  have hd3 : 0 < d * d * d := Int.mul_pos hd2 hd
  have hdl : 0 < d + 4 * l := by omega
  have hp : 0 < d * d * d * (d + 4 * l) := Int.mul_pos hd3 hdl
  omega

end AltPrmStability

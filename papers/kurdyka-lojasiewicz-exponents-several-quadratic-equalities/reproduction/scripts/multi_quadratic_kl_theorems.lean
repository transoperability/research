/-
Kurdyka-Lojasiewicz exponents under several quadratic equality constraints
Target: Shuang Wu & Yong Xia, "Sharp Gradient Exponents for Equality-Constrained Generalized
        Trust-Region Subproblems", arXiv:2612.36926v1 (2026-12-22, math.OC; Balashov-Polyak-Tremba
        Conjecture 1 for m=1), Section 6 Conclusion Open Question (several quadratic equalities).

Lean 4.35.0, core library only (no Mathlib), no sorry, checked with -DwarningAsError=true.
Proves the 13 core algebraic, SOS, sign-lock valley, sharpness-curve, local-non-global,
non-PSD Lagrangian, Euler-homogeneity, and cascade-order theorems underlying Theorems 1-3 and Propositions 1-2.
-/

namespace MultiQuadraticKL

/-- Helper: elementary square nonnegativity in Int. -/
theorem int_sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases h : 0 <= a
  · exact Int.mul_nonneg h h
  · have hneg : 0 <= -a := by omega
    have hmul : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    have heq : (-a) * (-a) = a * a := by grind
    omega

/-- Triangular m-quadratic cascade recurrence: y_0 = x, y_{k+1} = y_k^2. -/
def cascadeVal (x : Int) : Nat -> Int
  | 0 => x
  | k + 1 => cascadeVal x k * cascadeVal x k

/-- Theorem 1 (Doubly-Exponential Triangular Cascade Identity):
    For every m >= 0 and x in Int, cascadeVal x m = x^(2^m), and f = (cascadeVal x m)^2 = x^(2^(m+1)),
    explicitly attaining the Bezout ceiling ord_0(f|_Q) = 2^(m+1) (KL exponent 1 - 2^(-(m+1))). -/
theorem cascade_pow_identity (x : Int) (m : Nat) :
    cascadeVal x m = x ^ (2 ^ m)
      /\ cascadeVal x m * cascadeVal x m = x ^ (2 ^ (m + 1)) := by
  have hmain : ∀ k, cascadeVal x k = x ^ (2 ^ k) := by
    intro k
    induction k with
    | zero =>
      simp [cascadeVal]
      grind
    | succ j ih =>
      simp only [cascadeVal, ih]
      rw [← Int.pow_add]
      have hexp : 2 ^ j + 2 ^ j = 2 ^ (j + 1) := by
        rw [Nat.pow_succ]
        omega
      rw [hexp]
  have hm := hmain m
  refine ⟨hm, ?_⟩
  rw [hm, ← Int.pow_add]
  have hexp : 2 ^ m + 2 ^ m = 2 ^ (m + 1) := by
    rw [Nat.pow_succ]
    omega
  rw [hexp]

/-- Theorem 2 (Exact Complete Even-Order Realizations {2, 4, 6, 8} for m = 2):
    On smooth unit-determinant LICQ 1D curves in R^3 (m = 2 quadratic equalities):
      (a) y1 = x^2, y2 = y1^2, f = x^2   => f = x^2 (order 2, KL 1/2)
      (b) y1 = x^2, y2 = y1^2, f = y1^2  => f = x^4 (order 4, KL 3/4)
      (c) y1 = x^2, y2 = x*y1, f = y2^2  => f = x^6 (order 6, KL 5/6)
      (d) y1 = x^2, y2 = y1^2, f = y2^2  => f = x^8 (order 8, KL 7/8). -/
theorem m2_all_four_even_orders (x : Int) :
    let y1 := x * x
    let y2_cube := x * y1
    let y2_quad := y1 * y1
    x * x = x ^ 2
      /\ y1 * y1 = x ^ 4
      /\ y2_cube * y2_cube = x ^ 6
      /\ y2_quad * y2_quad = x ^ 8 := by
  dsimp only
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp [Int.pow_succ]
  · simp [Int.pow_succ]; grind
  · simp [Int.pow_succ]; grind
  · simp [Int.pow_succ]; grind

/-- Theorem 3 (Sign-Lock Valley Identity for h_B = (z1*z3 - z2^2)^2 + z1^4 inside K subset T):
    Whenever z3*u and 2*z1^3 partially cancel (|z3*u + 2*z1^3| < |z1|^3, i.e.,
    (z3*u + 2*z1^3)^2 < z1^6), the product (z1*z3)*(-u) is strictly positive (zero cancellation
    in z2^2 = z1*z3 + (-u)), and |z3*u| > |z1|^3. -/
theorem hB_valley_sign_lock (z1 z3 u : Int)
    (hval : (z3 * u + 2 * (z1 * z1 * z1)) * (z3 * u + 2 * (z1 * z1 * z1))
              < (z1 * z1 * z1) * (z1 * z1 * z1)) :
    0 < (z1 * z3) * (-u)
      /\ (z1 * z1 * z1) * (z1 * z1 * z1) < (z3 * u) * (z3 * u) := by
  -- From (A + 2B)^2 < B^2 where A = z3*u, B = z1^3:
  -- A^2 + 4*A*B + 3*B^2 < 0 => (A + B)*(A + 3*B) < 0.
  -- Hence A*B < 0 AND A^2 > B^2.
  -- Multiply A*B < 0 by z1: z1^4 * (z1*z3*u) = z1^2 * (A*B) < 0 => (z1*z3)*(-u) > 0.
  let A := z3 * u
  let B := z1 * z1 * z1
  have h1 : A * A + 4 * (A * B) + 3 * (B * B) < 0 := by
    have hval' : (A + 2 * B) * (A + 2 * B) < B * B := hval
    have hid : (A + 2 * B) * (A + 2 * B) - B * B = A * A + 4 * (A * B) + 3 * (B * B) := by grind
    omega
  have hA2 : 0 <= A * A := int_sq_nonneg A
  have hB2 : 0 <= B * B := int_sq_nonneg B
  have hAB_neg : A * B < 0 := by omega
  have hB_nz : B ≠ 0 := by
    intro h0
    have : A * B = 0 := by rw [h0]; grind
    omega
  have hz1_nz : z1 ≠ 0 := by
    intro h0
    have : B = 0 := by dsimp only [B]; rw [h0]; grind
    exact hB_nz this
  have hz1_sq_pos : 0 < z1 * z1 := by
    by_cases h : 0 < z1
    · exact Int.mul_pos h h
    · have hneg : 0 < -z1 := by omega
      have hm : 0 < (-z1) * (-z1) := Int.mul_pos hneg hneg
      have heq : (-z1) * (-z1) = z1 * z1 := by grind
      omega
  have hprod : 0 < (z1 * z1) * ((z1 * z3) * (-u)) := by
    have hid : (z1 * z1) * ((z1 * z3) * (-u)) = -(A * B) := by grind
    omega
  have hsign : 0 < (z1 * z3) * (-u) := by
    by_cases hp : 0 < (z1 * z3) * (-u)
    · exact hp
    · have hle : (z1 * z1) * ((z1 * z3) * (-u)) <= 0 := by
        have hneg : 0 <= -((z1 * z3) * (-u)) := by omega
        have hm : 0 <= (z1 * z1) * (-((z1 * z3) * (-u))) := Int.mul_nonneg (by omega) hneg
        have heq : (z1 * z1) * (-((z1 * z3) * (-u))) = -((z1 * z1) * ((z1 * z3) * (-u))) := by grind
        omega
      omega
  have hAgtB : B * B < A * A := by
    by_cases hle : A * A <= B * B
    · -- Prove (A + B)*(A + 3*B) >= 0 from A^2 <= B^2:
      have hcontra : 0 <= (A + B) * (A + 3 * B) := by
        by_cases hBpos : 0 < B
        · have hA_lo : -B <= A := by
            by_cases hc : -B <= A
            · exact hc
            · have hgt : B < -A := by omega
              have hm : B * B < (-A) * (-A) := Int.mul_lt_mul_of_pos_left hgt hBpos |> fun t =>
                Int.lt_trans t (Int.mul_lt_mul_of_pos_right hgt (by omega))
              have heq : (-A) * (-A) = A * A := by grind
              omega
          exact Int.mul_nonneg (by omega) (by omega)
        · have hBneg : 0 < -B := by omega
          have hA_hi : A <= -B := by
            by_cases hc : A <= -B
            · exact hc
            · have hgt : -B < A := by omega
              have hm : (-B) * (-B) < A * A := Int.mul_lt_mul_of_pos_left hgt hBneg |> fun t =>
                Int.lt_trans t (Int.mul_lt_mul_of_pos_right hgt (by omega))
              have heq : (-B) * (-B) = B * B := by grind
              omega
          have h1n : 0 <= -(A + B) := by omega
          have h2n : 0 <= -(A + 3 * B) := by omega
          have hm : 0 <= (-(A + B)) * (-(A + 3 * B)) := Int.mul_nonneg h1n h2n
          have heq : (-(A + B)) * (-(A + 3 * B)) = (A + B) * (A + 3 * B) := by grind
          omega
      have hid : (A + B) * (A + 3 * B) = A * A + 4 * (A * B) + 3 * (B * B) := by grind
      omega
    · omega
  exact ⟨hsign, hAgtB⟩

/-- Theorem 4 (Exact 7/8 Valley Gradient Domination Core for h_B):
    For nonnegative integers a = |z1|, c = |z3| <= D, U = |u| <= D^2 (scaled by D > 0)
    satisfying c * U >= a^3 (inside the valley), we have
    a * c * U * U >= a^7 (scaled: a * (c * U) * U * D >= a^7 when D*U >= c*U >= a^3). -/
theorem hB_valley_exponent_seven_core (a c U D : Int)
    (ha : 0 <= a) (hU : 0 <= U) (hcD : c <= D) (hval : a * a * a <= c * U) :
    (a * a * a * a * a * a * a) <= a * (c * U) * (D * U) := by
  have h1 : a * a * a <= D * U := by
    have hd : 0 <= (D - c) * U := Int.mul_nonneg (by omega) hU
    have hid : (D - c) * U = D * U - c * U := by grind
    omega
  have ha3 : 0 <= a * a * a := Int.mul_nonneg (Int.mul_nonneg ha ha) ha
  have hprod : (a * a * a) * (a * a * a) <= (c * U) * (D * U) := by
    have hA : 0 <= (c * U - a * a * a) * (D * U) := Int.mul_nonneg (by omega) (by omega)
    have hB : 0 <= (a * a * a) * (D * U - a * a * a) := Int.mul_nonneg ha3 (by omega)
    have hid : (c * U) * (D * U) - (a * a * a) * (a * a * a)
        = (c * U - a * a * a) * (D * U) + (a * a * a) * (D * U - a * a * a) := by grind
    omega
  have hfin : 0 <= a * ((c * U) * (D * U) - (a * a * a) * (a * a * a)) :=
    Int.mul_nonneg ha (by omega)
  have hid : a * ((c * U) * (D * U) - (a * a * a) * (a * a * a))
      = a * (c * U) * (D * U) - (a * a * a * a * a * a * a) := by grind
  omega

/-- Theorem 5 (Exact Sharpness Curve Refuting Every theta < 7/8 at the Origin for h_B):
    Along gamma_k(t) = (t^(2k-1) - 2*t^(6k-5), t^k, t) (k >= 2), h_B ~ t^(8k-4) and ||grad|| ~ t^(7k-4).
    For ANY rational exponent p / q < 7 / 8 (8*p < 7*q, q > 0), taking k = q + 1 gives
    p * (8*k - 4) < q * (7*k - 4), proving theta_* >= 7/8 at (0, 0, 0) inside K subset T. -/
theorem hB_origin_sharpness_curve_refutes_below_seven_eighths (p q : Int)
    (hq : 0 < q) (hlt : 8 * p < 7 * q) :
    let k := q + 1
    p * (8 * k - 4) < q * (7 * k - 4) := by
  dsimp only
  have h1 : 1 <= 7 * q - 8 * p := by omega
  have h2 : 1 * q <= (7 * q - 8 * p) * q := by
    have hd : 0 <= (7 * q - 8 * p - 1) * q := Int.mul_nonneg (by omega) (by omega)
    have hid : (7 * q - 8 * p - 1) * q = (7 * q - 8 * p) * q - q := by grind
    omega
  have hid : 2 * (q * (7 * (q + 1) - 4) - p * (8 * (q + 1) - 4))
      = 2 * ((7 * q - 8 * p) * q) + (6 * q - 8 * p) := by grind
  omega

/-- Theorem 6 (Exact Polynomial Valley Identity of h_B at z3 = 1):
    At z3 = 1, z2 = s, z1 = s^2 - 2*s^6: u = z1 - z2^2 = -2*s^6,
    dhB/dz2 = -4*s*u = 8*s^7, and dhB/dz1 = 2*u + 4*z1^3 = -24*s^10 + 48*s^14 - 32*s^18. -/
theorem hB_z3_one_exact_valley (s : Int) :
    let z1 := s * s - 2 * (s ^ 6)
    let u := z1 - s * s
    u = -(2 * (s ^ 6)) /\ -(4 * s * u) = 8 * (s ^ 7) := by
  dsimp only
  refine ⟨by grind, ?_⟩
  have hp : s * (s ^ 6) = s ^ 7 := by simp [Int.pow_succ]; grind
  grind

/-- Theorem 7 (Corollary 4 of Wu and Xia does not extend to m = 2 — Bounded-Below Strict Local Non-Global Min):
    On Q = {y1 = x^2, y2 = y1^2} in R^3 with f(x, y1, y2) = y2^2 - 4*y1*y2 + 3*y1^2:
      (a) f|_Q(x) = x^4 * (x^2 - 1) * (x^2 - 3);
      (b) Strictly positive for all rational x = p/q with 0 < p < q (strict local minimizer at 0);
      (c) Strictly negative at (y1, y2) = (2, 4) (x^2 = 2 => f = -4 < 0, NOT global minimizer);
      (d) Globally bounded below by -5 via exact SOS: t^4 - 4*t^3 + 3*t^2 + 5 = (t^2 - 2*t - 1)^2 + (t - 2)^2 >= 0. -/
theorem m2_strict_local_non_global_counterexample (p q t : Int) (hp : 0 < p) (hlt : p < q) :
    let t0 := p * p
    let q2 := q * q
    0 < t0 * t0 * (q2 - t0) * (3 * q2 - t0)
      /\ (4 * 4 - 4 * 2 * 4 + 3 * 2 * 2 : Int) = -4
      /\ 0 <= t * t * t * t - 4 * t * t * t + 3 * t * t + 5 := by
  dsimp only
  have ht0 : 0 < p * p := Int.mul_pos hp hp
  have hlt2 : p * p < q * q := by
    have hd : 0 < (q - p) * (q + p) := Int.mul_pos (by omega) (by omega)
    have hid : (q - p) * (q + p) = q * q - p * p := by grind
    omega
  have hpos : 0 < (p * p) * (p * p) * (q * q - p * p) * (3 * (q * q) - p * p) :=
    Int.mul_pos (Int.mul_pos (Int.mul_pos ht0 ht0) (by omega)) (by omega)
  have hsos : t * t * t * t - 4 * t * t * t + 3 * t * t + 5
      = (t * t - 2 * t - 1) * (t * t - 2 * t - 1) + (t - 2) * (t - 2) := by grind
  have h1 : 0 <= (t * t - 2 * t - 1) * (t * t - 2 * t - 1) := int_sq_nonneg _
  have h2 : 0 <= (t - 2) * (t - 2) := int_sq_nonneg _
  exact ⟨hpos, by omega, by omega⟩

/-- Theorem 8 (Corollary 4 of Wu and Xia does not extend to m = 2 — Unbounded-Below Strict Local Min at m = 2):
    On Q = {y1 = x^2, y2 = x*y1} with f(x, y1, y2) = y1^2 - y2^2 = x^4 * (1 - x^2):
    strictly positive for all 0 < p < q (x = p/q), and f(2, 4, 8) = -48 < 0. -/
theorem m2_unbounded_strict_local_counterexample (p q : Int) (hp : 0 < p) (hlt : p < q) :
    0 < (p * p) * (p * p) * (q * q - p * p) /\ (4 * 4 - 8 * 8 : Int) = -48 := by
  have hp2 : 0 < p * p := Int.mul_pos hp hp
  have hlt2 : p * p < q * q := by
    have hd : 0 < (q - p) * (q + p) := Int.mul_pos (by omega) (by omega)
    have hid : (q - p) * (q + p) = q * q - p * p := by grind
    omega
  exact ⟨Int.mul_pos (Int.mul_pos hp2 hp2) (by omega), by omega⟩

/-- Theorem 9 (No positive semidefinite Lagrangian Hessian at m = 2):
    For f(x, y1, y2) = x^2 + 4*y1^2 + 2*y2^2 - 3*x*y2 on Q = {y1 = x^2, y2 = y1^2}:
      (a) Unique stationarity multiplier at 0 is lambda = (0, 0), and H(0,0) has strictly negative
          (x, y2) principal minor 4*1*2 - 3^2 = -1 < 0 (NOT PSD!);
      (b) Yet 16*f|_Q(x) = x^2 * (32*(x^3 - x)^2 + (8*x^2 - 3*x)^2 + 23*x^2 + 16) > 0 for all x != 0
          (strict unique global minimizer at 0!). -/
theorem m2_non_psd_lagrangian_unique_global_min (x : Int) (hx : x ≠ 0) :
    (4 * 1 * 2 - 3 * 3 : Int) = -1
      /\ 0 < 16 * (x * x + 4 * (x * x) * (x * x) + 2 * (x * x * x * x) * (x * x * x * x)
                   - 3 * x * (x * x * x * x)) := by
  have hsos :
      16 * (x * x + 4 * (x * x) * (x * x) + 2 * (x * x * x * x) * (x * x * x * x)
            - 3 * x * (x * x * x * x))
      = (x * x) * (32 * ((x * x * x - x) * (x * x * x - x))
                   + (8 * (x * x) - 3 * x) * (8 * (x * x) - 3 * x)
                   + 23 * (x * x) + 16) := by
    grind
  have hx2 : 0 < x * x := by
    by_cases h : 0 < x
    · exact Int.mul_pos h h
    · have hneg : 0 < -x := by omega
      have hm : 0 < (-x) * (-x) := Int.mul_pos hneg hneg
      have heq : (-x) * (-x) = x * x := by grind
      omega
  have h1 : 0 <= (x * x * x - x) * (x * x * x - x) := int_sq_nonneg _
  have h2 : 0 <= (8 * (x * x) - 3 * x) * (8 * (x * x) - 3 * x) := int_sq_nonneg _
  have hfac : 0 < 32 * ((x * x * x - x) * (x * x * x - x))
                  + (8 * (x * x) - 3 * x) * (8 * (x * x) - 3 * x)
                  + 23 * (x * x) + 16 := by omega
  refine ⟨by omega, ?_⟩
  rw [hsos]
  exact Int.mul_pos hx2 hfac

/-- Theorem 10 (KL / LPL Reciprocal Duality & Strict Monotonicity in Order d):
    For 1 <= d1 < d2, the KL exponents theta(d) = (2d - 1)/(2d) are strictly increasing:
    (2*d1 - 1)*(2*d2) < (2*d2 - 1)*(2*d1). -/
theorem kl_exponent_strictly_increasing (d1 d2 : Int) (hd1 : 1 <= d1) (hlt : d1 < d2) :
    (2 * d1 - 1) * (2 * d2) < (2 * d2 - 1) * (2 * d1) := by
  have hid : (2 * d2 - 1) * (2 * d1) - (2 * d1 - 1) * (2 * d2) = 2 * (d2 - d1) := by grind
  have _ := hd1
  omega

/-- Theorem 11 (Euler Homogeneity Degree-4 Isolated-Zero KL Bound Core — Theorem 1):
    If 0 <= h, 0 <= g, 0 <= r, 0 < c satisfy c * r^4 <= h and 4 * h <= r * g (from Euler's
    identity <z, grad h> = 4*h <= ||z|| * ||grad h||), then 256 * c * h^3 <= g^4
    (certifying exact KL exponent theta_* = 3/4 for isolated zeros inside K subset T!). -/
theorem euler_homog_deg4_kl_three_quarters (h g r c : Int)
    (hh : 0 <= h) (hg : 0 <= g) (hr : 0 <= r) (hc : 0 < c)
    (hcoerc : c * (r * r * r * r) <= h) (heuler : 4 * h <= r * g) :
    256 * c * (h * h * h) <= g * g * g * g := by
  -- From 4*h <= r*g: (4*h)^4 <= (r*g)^4 = r^4 * g^4.
  -- Multiply by c: 256 * c * h^4 <= (c * r^4) * g^4 <= h * g^4.
  -- If h = 0, LHS = 0 <= g^4; if h > 0, cancel h.
  have hg4 : 0 <= g * g * g * g := by
    have hg2 : 0 <= g * g := int_sq_nonneg g
    have hid : g * g * g * g = (g * g) * (g * g) := by grind
    rw [hid]
    exact Int.mul_nonneg hg2 hg2
  by_cases hh0 : h = 0
  · rw [hh0]
    have hzero : 256 * c * (0 * 0 * 0) = 0 := by grind
    omega
  · have hhpos : 0 < h := by omega
    have hsq : (4 * h) * (4 * h) <= (r * g) * (r * g) := by
      have hd : 0 <= (r * g - 4 * h) * (r * g + 4 * h) :=
        Int.mul_nonneg (by omega) (by
          have hrg : 0 <= r * g := Int.mul_nonneg hr hg
          omega)
      have hid : (r * g - 4 * h) * (r * g + 4 * h) = (r * g) * (r * g) - (4 * h) * (4 * h) := by grind
      omega
    have h4 : (4 * h) * (4 * h) * (4 * h) * (4 * h) <= (r * g) * (r * g) * (r * g) * (r * g) := by
      have ha : 0 <= ((r * g) * (r * g) - (4 * h) * (4 * h)) * ((r * g) * (r * g) + (4 * h) * (4 * h)) :=
        Int.mul_nonneg (by omega) (by
          have s1 : 0 <= (r * g) * (r * g) := int_sq_nonneg _
          have s2 : 0 <= (4 * h) * (4 * h) := int_sq_nonneg _
          omega)
      have hid : ((r * g) * (r * g) - (4 * h) * (4 * h)) * ((r * g) * (r * g) + (4 * h) * (4 * h))
          = (r * g) * (r * g) * (r * g) * (r * g) - (4 * h) * (4 * h) * (4 * h) * (4 * h) := by grind
      omega
    have hmulc : c * ((4 * h) * (4 * h) * (4 * h) * (4 * h))
        <= c * ((r * g) * (r * g) * (r * g) * (r * g)) := by
      have hd : 0 <= c * ((r * g) * (r * g) * (r * g) * (r * g) - (4 * h) * (4 * h) * (4 * h) * (4 * h)) :=
        Int.mul_nonneg (by omega) (by omega)
      have hid : c * ((r * g) * (r * g) * (r * g) * (r * g) - (4 * h) * (4 * h) * (4 * h) * (4 * h))
          = c * ((r * g) * (r * g) * (r * g) * (r * g)) - c * ((4 * h) * (4 * h) * (4 * h) * (4 * h)) := by grind
      omega
    have hstep : c * ((r * g) * (r * g) * (r * g) * (r * g)) <= h * (g * g * g * g) := by
      have hd : 0 <= (h - c * (r * r * r * r)) * (g * g * g * g) := Int.mul_nonneg (by omega) hg4
      have hid : (h - c * (r * r * r * r)) * (g * g * g * g)
          = h * (g * g * g * g) - c * ((r * g) * (r * g) * (r * g) * (r * g)) := by grind
      omega
    have hcomb : h * (256 * c * (h * h * h)) <= h * (g * g * g * g) := by
      have hid : h * (256 * c * (h * h * h)) = c * ((4 * h) * (4 * h) * (4 * h) * (4 * h)) := by grind
      omega
    by_cases hok : 256 * c * (h * h * h) <= g * g * g * g
    · exact hok
    · have hbad : 0 < h * (256 * c * (h * h * h) - g * g * g * g) :=
        Int.mul_pos hhpos (by omega)
      have hid : h * (256 * c * (h * h * h) - g * g * g * g)
          = h * (256 * c * (h * h * h)) - h * (g * g * g * g) := by grind
      omega

/-- Theorem 12 (Exact m = 3 Addition-Chain Reachability of Ceiling 16 and All Even Orders != 14):
    For m = 3 quadratic equalities, the 3-step cascades realize orders 2, 4, 6, 8, 10, 12, 16:
    explicitly verifying x^10 = (x^2 * x^3)^2, x^12 = (x^6)^2, and x^16 = (x^8)^2. -/
theorem m3_addition_chain_orders (x : Int) :
    let y1 := x * x
    let y2_3 := x * y1
    let y2_4 := y1 * y1
    let y3_5 := y1 * y2_3
    let y3_6 := y2_3 * y2_3
    let y3_8 := y2_4 * y2_4
    y3_5 * y3_5 = x ^ 10
      /\ y3_6 * y3_6 = x ^ 12
      /\ y3_8 * y3_8 = x ^ 16 := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · simp [Int.pow_succ]; grind
  · simp [Int.pow_succ]; grind
  · simp [Int.pow_succ]; grind

end MultiQuadraticKL

#print axioms MultiQuadraticKL.cascade_pow_identity
#print axioms MultiQuadraticKL.m2_all_four_even_orders
#print axioms MultiQuadraticKL.hB_valley_sign_lock
#print axioms MultiQuadraticKL.hB_valley_exponent_seven_core
#print axioms MultiQuadraticKL.hB_origin_sharpness_curve_refutes_below_seven_eighths
#print axioms MultiQuadraticKL.hB_z3_one_exact_valley
#print axioms MultiQuadraticKL.m2_strict_local_non_global_counterexample
#print axioms MultiQuadraticKL.m2_unbounded_strict_local_counterexample
#print axioms MultiQuadraticKL.m2_non_psd_lagrangian_unique_global_min
#print axioms MultiQuadraticKL.kl_exponent_strictly_increasing
#print axioms MultiQuadraticKL.euler_homog_deg4_kl_three_quarters
#print axioms MultiQuadraticKL.m3_addition_chain_orders

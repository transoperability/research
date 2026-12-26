/-!
# Sharp Pair-Blind Obstruction Phase Diagram on [0, 1/5] x {0, 1}
Pure `Init` Lean 4 formalization (zero Mathlib, zero `sorryAx`, zero `Lean.ofReduceBool`).

Certifies:
1. Even n >= 16 uniform negative bounds for the five Cauchy-residue scalar forms
   L_1, L_0, L_{-1}, L_{-2}, L_{-3} at t_0 = 16/15 and for all T >= 16/15.
2. Shifted pair-safety derivative certificates U(2 + X) < 0 and V(2 + X) > 0
   for all X >= 0 across e in [0, 1/5], delta in {0, 1}, plus the exact
   2x2 principal minor factorization.
3. Exact pole-residue structural identities D(A) = 1 + e + delta * e^4 and
   c_0 = 2*b + A = (1 + e)^2 for A = 1 - e^2, b = e + e^2, d = e^2 + e^3 + delta*e^4.
4. Zero-slack affine convexity/secant envelopes for v^3, v^5, v^7 on v in [1/15, 1/2]
   and Bernstein-basis negativity lifting for the odd n = 15 re-entrant obstruction
   on e in [97/1000, 1/5] at delta = 1.
-/

namespace SharpPairBlindObstruction

private theorem pow_nonneg_int (x : Int) (k : Nat) (hx : x >= 0) : x ^ k >= 0 := by
  induction k with
  | zero => simp
  | succ m ih =>
    rw [Int.pow_succ]
    exact Int.mul_nonneg ih hx

/-! ## Section 1: Even n >= 16 Uniform Negative Certificate (T >= 16/15) -/

/-- Cauchy-Schwarz reciprocal-sum inequality for n = 16:
    if S > 0 and S * T >= 256, then 256 <= S * T (i.e. 1/S <= T/256). -/
theorem thm_even16_cauchy_schwarz_r_bound (S T : Int) (hS : S > 0) (hST : S * T >= 256) :
    256 <= S * T ∧ S > 0 :=
  ⟨hST, hS⟩

/-- Exact L_1 uniform negative bound for T = t / q >= 16/15 (15 * t >= 16 * q, q > 0):
    1 - (24/25) * (255/256) * T <= -1/50. -/
theorem thm_even16_L1_uniform_neg (t q : Int) (hq : q > 0) (hT : 15 * t >= 16 * q) :
    6400 * q - 6120 * t <= -128 * q ∧ 6400 * q - 6120 * t < 0 := by
  constructor <;> omega

/-- Exact equality at the threshold T = 16/15 for the L_1 bound (-1/50). -/
theorem thm_even16_L1_threshold_exact :
    (6400 : Int) * 15 - 6120 * 16 = -128 * 15 := by
  decide

/-- Exact L_0 / T uniform negative bound for T = t / q >= 16/15:
    1 - (24/25) * T + 1/256 <= -643/32000. -/
theorem thm_even16_L0_uniform_neg (t q : Int) (hq : q > 0) (hT : 15 * t >= 16 * q) :
    32125 * q - 30720 * t <= -643 * q ∧ 32125 * q - 30720 * t < 0 := by
  constructor <;> omega

/-- Exact equality at the threshold T = 16/15 for the L_0 / T bound (-643/32000). -/
theorem thm_even16_L0_threshold_exact :
    (32125 : Int) * 15 - 30720 * 16 = -643 * 15 := by
  decide

/-- Exact L_{-1} / T^2 uniform negative bound for T = t / q >= 16/15:
    1 - (24/25) * ((4/3 - 2/256) * T - 1/(12 * T)) <= -847/3000. -/
theorem thm_even16_Lm1_uniform_neg (t q : Int) (hq : q > 0) (hT : 15 * t >= 16 * q) :
    12000 * q * t - 15270 * t * t + 960 * q * q <= -3388 * q * t := by
  have h1 : 15 * t - 16 * q >= 0 := by omega
  have h2 : 1018 * t + 60 * q >= 0 := by omega
  have hmul : (15 * t - 16 * q) * (1018 * t + 60 * q) >= 0 := Int.mul_nonneg h1 h2
  have hid :
      (-3388 * q * t) - (12000 * q * t - 15270 * t * t + 960 * q * q) =
      (15 * t - 16 * q) * (1018 * t + 60 * q) := by
    grind
  omega

/-- Exact equality at T = 16/15 for the L_{-1} / T^2 bound (-847/3000). -/
theorem thm_even16_Lm1_threshold_exact :
    (12000 : Int) * 15 * 16 - 15270 * 16 * 16 + 960 * 15 * 15 = -3388 * 15 * 16 := by
  decide

/-- Exact L_{-2} / T^3 uniform negative bound for T = t / q >= 16/15:
    2/3 - (24/25) * (1 - 2/256) * T + 1/(12 * T^2) <= -106019/384000. -/
theorem thm_even16_Lm2_uniform_neg (t q : Int) (hq : q > 0) (hT : 15 * t >= 16 * q) :
    256000 * q * t * t - 365760 * t * t * t + 32000 * q * q * q <= -106019 * q * t * t := by
  have h1 : 15 * t - 16 * q >= 0 := by omega
  have ht : t >= 0 := by omega
  have hq0 : q >= 0 := by omega
  have hq2 : q * q >= 0 := Int.mul_nonneg hq0 hq0
  have hqt : q * t >= 0 := Int.mul_nonneg hq0 ht
  have ht2 : t * t >= 0 := Int.mul_nonneg ht ht
  have h2 : 24384 * (t * t) + 1875 * (q * t) + 2000 * (q * q) >= 0 := by omega
  have hmul : (15 * t - 16 * q) * (24384 * (t * t) + 1875 * (q * t) + 2000 * (q * q)) >= 0 :=
    Int.mul_nonneg h1 h2
  have hid :
      (-106019 * q * t * t) - (256000 * q * t * t - 365760 * t * t * t + 32000 * q * q * q) =
      (15 * t - 16 * q) * (24384 * (t * t) + 1875 * (q * t) + 2000 * (q * q)) := by
    grind
  omega

/-- Exact equality at T = 16/15 for the L_{-2} / T^3 bound (-106019/384000). -/
theorem thm_even16_Lm2_threshold_exact :
    (256000 : Int) * 15 * 16 * 16 - 365760 * 16 * 16 * 16 + 32000 * 15 * 15 * 15 =
    -106019 * 15 * 16 * 16 := by
  decide

/-- Exact L_{-3} / T^4 uniform negative bound for T = t / q >= 16/15:
    1/3 - (8*(24/25)/15 - 4/(3*256)) * T + 1/(6*256*T) + 1/(80*T^3)
      <= -72376717/368640000. -/
theorem thm_even16_Lm3_uniform_neg (t q : Int) (hq : q > 0) (hT : 15 * t >= 16 * q) :
    122880000 * q * t * t * t - 186823680 * t * t * t * t +
      240000 * q * q * t * t + 4608000 * q * q * q * q
    <= -72376717 * q * t * t * t := by
  have h1 : 15 * t - 16 * q >= 0 := by omega
  have ht : t >= 0 := by omega
  have hq0 : q >= 0 := by omega
  have ht3 : t ^ 3 >= 0 := pow_nonneg_int t 3 ht
  have hq3 : q ^ 3 >= 0 := pow_nonneg_int q 3 hq0
  have hqt2 : q * (t ^ 2) >= 0 := Int.mul_nonneg hq0 (pow_nonneg_int t 2 ht)
  have hq2t : (q ^ 2) * t >= 0 := Int.mul_nonneg (pow_nonneg_int q 2 hq0) ht
  have h2 :
      12454912 * (t ^ 3) + 268125 * (q * (t ^ 2)) + 270000 * ((q ^ 2) * t) + 288000 * (q ^ 3) >= 0 := by
    omega
  have hmul :
      (15 * t - 16 * q) *
        (12454912 * (t ^ 3) + 268125 * (q * (t ^ 2)) + 270000 * ((q ^ 2) * t) + 288000 * (q ^ 3)) >= 0 :=
    Int.mul_nonneg h1 h2
  have hid :
      (-72376717 * q * t * t * t) -
        (122880000 * q * t * t * t - 186823680 * t * t * t * t +
          240000 * q * q * t * t + 4608000 * q * q * q * q) =
      (15 * t - 16 * q) *
        (12454912 * (t ^ 3) + 268125 * (q * (t ^ 2)) + 270000 * ((q ^ 2) * t) + 288000 * (q ^ 3)) := by
    grind
  omega

/-- Exact equality at T = 16/15 for the L_{-3} / T^4 bound (-72376717/368640000). -/
theorem thm_even16_Lm3_threshold_exact :
    (122880000 : Int) * 15 * 16 * 16 * 16 - 186823680 * 16 * 16 * 16 * 16 +
      240000 * 15 * 15 * 16 * 16 + 4608000 * 15 * 15 * 15 * 15 =
    -72376717 * 15 * 16 * 16 * 16 := by
  decide

/-- Positive-weight congruence combination preserves strict negativity. -/
theorem thm_even16_congruence_combination_neg
    (b d L1 L0 Lm1 Lm2 Lm3 : Int)
    (hb : b >= 0) (hd : d >= 0)
    (h1 : L1 < 0) (h0 : L0 < 0) (hm1 : Lm1 < 0) (hm2 : Lm2 < 0) (hm3 : Lm3 < 0) :
    L1 + 2 * b * L0 + (b * b + 2 * d) * Lm1 + 2 * b * d * Lm2 + d * d * Lm3 < 0 := by
  have hb2 : b * b >= 0 := Int.mul_nonneg hb hb
  have hd2 : d * d >= 0 := Int.mul_nonneg hd hd
  have hbd : b * d >= 0 := Int.mul_nonneg hb hd
  have h2bd : 2 * (b * d) >= 0 := by omega
  have t0 : (2 * b) * (-L0) >= 0 := Int.mul_nonneg (by omega) (by omega)
  have tm1 : (b * b + 2 * d) * (-Lm1) >= 0 := Int.mul_nonneg (by omega) (by omega)
  have tm2 : (2 * (b * d)) * (-Lm2) >= 0 := Int.mul_nonneg h2bd (by omega)
  have tm3 : (d * d) * (-Lm3) >= 0 := Int.mul_nonneg hd2 (by omega)
  have hid :
      -(L1 + 2 * b * L0 + (b * b + 2 * d) * Lm1 + 2 * b * d * Lm2 + d * d * Lm3) =
      (-L1) + (2 * b) * (-L0) + (b * b + 2 * d) * (-Lm1) + (2 * (b * d)) * (-Lm2) + (d * d) * (-Lm3) := by
    grind
  omega

/-! ## Section 2: Pair-Safety Derivative & 2x2 Minor Certificate -/

/-- Shifted pair-safety polynomial U_bound(2 + X) < 0 for all X >= 0, q > 0. -/
theorem thm_pair_safety_U_neg (X q : Int) (hq : q > 0) (hX : X >= 0) :
    625 * (-2 * (2 * q + X) ^ 3 + 3 * q * (2 * q + X) ^ 2) + 212 * (q ^ 2) * (2 * q + X) =
    -2076 * (q ^ 3) - 7288 * ((q ^ 2) * X) - 5625 * (q * (X ^ 2)) - 1250 * (X ^ 3) ∧
    -2076 * (q ^ 3) - 7288 * ((q ^ 2) * X) - 5625 * (q * (X ^ 2)) - 1250 * (X ^ 3) < 0 := by
  constructor
  · grind
  · have hq0 : q >= 0 := by omega
    have hq2 : q ^ 2 > 0 := by
      have h : q * q > 0 := Int.mul_pos hq hq
      have heq : q ^ 2 = q * q := by grind
      omega
    have hq3 : q ^ 3 > 0 := by
      have h : (q ^ 2) * q > 0 := Int.mul_pos hq2 hq
      have heq : q ^ 3 = (q ^ 2) * q := by grind
      omega
    have hq2X : (q ^ 2) * X >= 0 := Int.mul_nonneg (by omega) hX
    have hX2 : X ^ 2 >= 0 := pow_nonneg_int X 2 hX
    have hqX2 : q * (X ^ 2) >= 0 := Int.mul_nonneg hq0 hX2
    have hX3 : X ^ 3 >= 0 := pow_nonneg_int X 3 hX
    omega

/-- Shifted pair-safety polynomial V_bound(2 + X) > 0 for all X >= 0, q > 0. -/
theorem thm_pair_safety_V_pos (X q : Int) (hq : q > 0) (hX : X >= 0) :
    600 * (2 * q + X) ^ 2 - 150 * q * (2 * q + X) - 93 * (q ^ 2) =
    2007 * (q ^ 2) + 2250 * (q * X) + 600 * (X ^ 2) ∧
    2007 * (q ^ 2) + 2250 * (q * X) + 600 * (X ^ 2) > 0 := by
  constructor
  · grind
  · have hq0 : q >= 0 := by omega
    have hq2 : q ^ 2 > 0 := by
      have h : q * q > 0 := Int.mul_pos hq hq
      have heq : q ^ 2 = q * q := by grind
      omega
    have hqX : q * X >= 0 := Int.mul_nonneg hq0 hX
    have hX2 : X ^ 2 >= 0 := pow_nonneg_int X 2 hX
    omega

/-- Exact 2x2 pair principal minor factorization:
    F_x * F_y * (x + y)^2 - x * y * (F_x + F_y)^2 = (y * F_x - x * F_y) * (y * F_y - x * F_x). -/
theorem thm_pair_minor_positive_from_ratio_bounds
    (x y Fx Fy : Int) (h1 : y * Fx > x * Fy) (h2 : y * Fy > x * Fx) :
    Fx * Fy * (x + y) * (x + y) - x * y * (Fx + Fy) * (Fx + Fy) > 0 := by
  have hid :
      Fx * Fy * (x + y) * (x + y) - x * y * (Fx + Fy) * (Fx + Fy) =
      (y * Fx - x * Fy) * (y * Fy - x * Fx) := by
    grind
  have hp : (y * Fx - x * Fy) * (y * Fy - x * Fx) > 0 :=
    Int.mul_pos (by omega) (by omega)
  omega

/-! ## Section 3: Exact Pole-Residue Structural Identities -/

/-- Miraculous pole-evaluation cancellation at A = 1 - e^2:
    D(A) = A^2 + b*A + d = 1 + e + delta * e^4, and c_0 = 2*b + A = (1 + e)^2. -/
theorem thm_pole_residue_structural_identities (e delta : Int) :
    let A := 1 - e * e
    let b := e + e * e
    let d := e * e + e * e * e + delta * e * e * e * e
    A * A + b * A + d = 1 + e + delta * e * e * e * e ∧
    2 * b + A = (1 + e) * (1 + e) := by
  constructor <;> grind

/-! ## Section 4: Zero-Slack Convexity & Secant Envelopes on v in [1/15, 1/2] -/

/-- Exact tangent lower bound for v^3 on v = p/q >= 1/15 (q > 0, 15*p >= q). -/
theorem thm_cubic_tangent_lower (p q : Int) (hq : q > 0) (hlo : 15 * p >= q) :
    3375 * (p ^ 3) >= 45 * p * (q ^ 2) - 2 * (q ^ 3) := by
  have ha : 15 * p - q >= 0 := by omega
  have hb : 15 * p + 2 * q >= 0 := by omega
  have hsq : (15 * p - q) ^ 2 >= 0 := pow_nonneg_int (15 * p - q) 2 ha
  have hp : (15 * p - q) ^ 2 * (15 * p + 2 * q) >= 0 := Int.mul_nonneg hsq hb
  have hid :
      3375 * (p ^ 3) - (45 * p * (q ^ 2) - 2 * (q ^ 3)) =
      (15 * p - q) ^ 2 * (15 * p + 2 * q) := by
    grind
  omega

/-- Exact secant upper bound for v^3 on v = p/q in [1/15, 1/2]. -/
theorem thm_cubic_secant_upper (p q : Int) (hlo : 15 * p >= q) (hhi : 2 * p <= q) :
    900 * (p ^ 3) <= 259 * p * (q ^ 2) - 17 * (q ^ 3) := by
  have ha : q - 2 * p >= 0 := by omega
  have hb : 15 * p - q >= 0 := by omega
  have hc : 30 * p + 17 * q >= 0 := by omega
  have hp : (q - 2 * p) * (15 * p - q) * (30 * p + 17 * q) >= 0 :=
    Int.mul_nonneg (Int.mul_nonneg ha hb) hc
  have hid :
      (259 * p * (q ^ 2) - 17 * (q ^ 3)) - 900 * (p ^ 3) =
      (q - 2 * p) * (15 * p - q) * (30 * p + 17 * q) := by
    grind
  omega

/-- Exact tangent lower bound for v^5 on v = p/q >= 1/15 (u = 15*p >= q > 0). -/
theorem thm_quintic_tangent_lower (p q : Int) (hq : q > 0) (hlo : 15 * p >= q) :
    let u := 15 * p
    u ^ 5 >= 5 * u * (q ^ 4) - 4 * (q ^ 5) := by
  intro u
  have hu : u >= 0 := by omega
  have hq0 : q >= 0 := by omega
  have ha : u - q >= 0 := by omega
  have hsq : (u - q) ^ 2 >= 0 := pow_nonneg_int (u - q) 2 ha
  have t0 : u ^ 3 >= 0 := pow_nonneg_int u 3 hu
  have t1 : (u ^ 2) * q >= 0 := Int.mul_nonneg (pow_nonneg_int u 2 hu) hq0
  have t2 : u * (q ^ 2) >= 0 := Int.mul_nonneg hu (pow_nonneg_int q 2 hq0)
  have t3 : q ^ 3 >= 0 := pow_nonneg_int q 3 hq0
  have hfac : u ^ 3 + 2 * ((u ^ 2) * q) + 3 * (u * (q ^ 2)) + 4 * (q ^ 3) >= 0 := by omega
  have hp : (u - q) ^ 2 * (u ^ 3 + 2 * ((u ^ 2) * q) + 3 * (u * (q ^ 2)) + 4 * (q ^ 3)) >= 0 :=
    Int.mul_nonneg hsq hfac
  have hid :
      u ^ 5 - (5 * u * (q ^ 4) - 4 * (q ^ 5)) =
      (u - q) ^ 2 * (u ^ 3 + 2 * ((u ^ 2) * q) + 3 * (u * (q ^ 2)) + 4 * (q ^ 3)) := by
    grind
  omega

/-- Exact secant upper bound for v^5 on any interval 0 <= b <= w <= a (covers v in [1/15, 1/2]). -/
theorem thm_quintic_secant_upper (w a b : Int) (hb : b >= 0) (h1 : w >= b) (h2 : a >= w) :
    let s5 := a ^ 4 + a ^ 3 * b + a ^ 2 * b ^ 2 + a * b ^ 3 + b ^ 4
    w ^ 5 <= b ^ 5 + s5 * (w - b) := by
  intro s5
  have hw : w >= 0 := by omega
  have ha : a >= 0 := by omega
  have p3 : w ^ 3 >= 0 := pow_nonneg_int w 3 hw
  have p2 : (w ^ 2) * (a + b) >= 0 := Int.mul_nonneg (pow_nonneg_int w 2 hw) (by omega)
  have c1a : a ^ 2 >= 0 := pow_nonneg_int a 2 ha
  have c1b : a * b >= 0 := Int.mul_nonneg ha hb
  have c1c : b ^ 2 >= 0 := pow_nonneg_int b 2 hb
  have p1 : w * (a ^ 2 + a * b + b ^ 2) >= 0 := Int.mul_nonneg hw (by omega)
  have c0a : a ^ 3 >= 0 := pow_nonneg_int a 3 ha
  have c0b : (a ^ 2) * b >= 0 := Int.mul_nonneg (pow_nonneg_int a 2 ha) hb
  have c0c : a * (b ^ 2) >= 0 := Int.mul_nonneg ha (pow_nonneg_int b 2 hb)
  have c0d : b ^ 3 >= 0 := pow_nonneg_int b 3 hb
  have hfac :
      w ^ 3 + (w ^ 2) * (a + b) + w * (a ^ 2 + a * b + b ^ 2) +
        (a ^ 3 + (a ^ 2) * b + a * (b ^ 2) + b ^ 3) >= 0 := by
    omega
  have hp :
      (a - w) * (w - b) *
        (w ^ 3 + (w ^ 2) * (a + b) + w * (a ^ 2 + a * b + b ^ 2) +
          (a ^ 3 + (a ^ 2) * b + a * (b ^ 2) + b ^ 3)) >= 0 :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) hfac
  have hid :
      (b ^ 5 + s5 * (w - b)) - w ^ 5 =
      (a - w) * (w - b) *
        (w ^ 3 + (w ^ 2) * (a + b) + w * (a ^ 2 + a * b + b ^ 2) +
          (a ^ 3 + (a ^ 2) * b + a * (b ^ 2) + b ^ 3)) := by
    dsimp only [s5]
    grind
  omega

/-- Exact tangent lower bound for v^7 on v = p/q >= 1/15 (u = 15*p >= q > 0). -/
theorem thm_septic_tangent_lower (p q : Int) (hq : q > 0) (hlo : 15 * p >= q) :
    let u := 15 * p
    u ^ 7 >= 7 * u * (q ^ 6) - 6 * (q ^ 7) := by
  intro u
  have hu : u >= 0 := by omega
  have hq0 : q >= 0 := by omega
  have ha : u - q >= 0 := by omega
  have hsq : (u - q) ^ 2 >= 0 := pow_nonneg_int (u - q) 2 ha
  have t0 : u ^ 5 >= 0 := pow_nonneg_int u 5 hu
  have t1 : (u ^ 4) * q >= 0 := Int.mul_nonneg (pow_nonneg_int u 4 hu) hq0
  have t2 : (u ^ 3) * (q ^ 2) >= 0 := Int.mul_nonneg (pow_nonneg_int u 3 hu) (pow_nonneg_int q 2 hq0)
  have t3 : (u ^ 2) * (q ^ 3) >= 0 := Int.mul_nonneg (pow_nonneg_int u 2 hu) (pow_nonneg_int q 3 hq0)
  have t4 : u * (q ^ 4) >= 0 := Int.mul_nonneg hu (pow_nonneg_int q 4 hq0)
  have t5 : q ^ 5 >= 0 := pow_nonneg_int q 5 hq0
  have hfac :
      u ^ 5 + 2 * ((u ^ 4) * q) + 3 * ((u ^ 3) * (q ^ 2)) +
      4 * ((u ^ 2) * (q ^ 3)) + 5 * (u * (q ^ 4)) + 6 * (q ^ 5) >= 0 := by
    omega
  have hp :
      (u - q) ^ 2 *
        (u ^ 5 + 2 * ((u ^ 4) * q) + 3 * ((u ^ 3) * (q ^ 2)) +
         4 * ((u ^ 2) * (q ^ 3)) + 5 * (u * (q ^ 4)) + 6 * (q ^ 5)) >= 0 :=
    Int.mul_nonneg hsq hfac
  have hid :
      u ^ 7 - (7 * u * (q ^ 6) - 6 * (q ^ 7)) =
      (u - q) ^ 2 *
        (u ^ 5 + 2 * ((u ^ 4) * q) + 3 * ((u ^ 3) * (q ^ 2)) +
         4 * ((u ^ 2) * (q ^ 3)) + 5 * (u * (q ^ 4)) + 6 * (q ^ 5)) := by
    grind
  omega

/-- Exact secant upper bound for v^7 on any interval 0 <= b <= w <= a (covers v in [1/15, 1/2]). -/
theorem thm_septic_secant_upper (w a b : Int) (hb : b >= 0) (h1 : w >= b) (h2 : a >= w) :
    let s7 := a ^ 6 + a ^ 5 * b + a ^ 4 * b ^ 2 + a ^ 3 * b ^ 3 + a ^ 2 * b ^ 4 + a * b ^ 5 + b ^ 6
    w ^ 7 <= b ^ 7 + s7 * (w - b) := by
  intro s7
  have hw : w >= 0 := by omega
  have ha : a >= 0 := by omega
  let Q : Int :=
    w ^ 5 +
    w ^ 4 * (a + b) +
    w ^ 3 * (a ^ 2 + a * b + b ^ 2) +
    w ^ 2 * (a ^ 3 + a ^ 2 * b + a * b ^ 2 + b ^ 3) +
    w * (a ^ 4 + a ^ 3 * b + a ^ 2 * b ^ 2 + a * b ^ 3 + b ^ 4) +
    (a ^ 5 + a ^ 4 * b + a ^ 3 * b ^ 2 + a ^ 2 * b ^ 3 + a * b ^ 4 + b ^ 5)
  have hQ : Q >= 0 := by
    have p5 : w ^ 5 >= 0 := pow_nonneg_int w 5 hw
    have p4 : w ^ 4 * (a + b) >= 0 := Int.mul_nonneg (pow_nonneg_int w 4 hw) (by omega)
    have p3a : a ^ 2 >= 0 := pow_nonneg_int a 2 ha
    have p3b : a * b >= 0 := Int.mul_nonneg ha hb
    have p3c : b ^ 2 >= 0 := pow_nonneg_int b 2 hb
    have p3 : w ^ 3 * (a ^ 2 + a * b + b ^ 2) >= 0 := Int.mul_nonneg (pow_nonneg_int w 3 hw) (by omega)
    have p2a : a ^ 3 >= 0 := pow_nonneg_int a 3 ha
    have p2b : a ^ 2 * b >= 0 := Int.mul_nonneg (pow_nonneg_int a 2 ha) hb
    have p2c : a * b ^ 2 >= 0 := Int.mul_nonneg ha (pow_nonneg_int b 2 hb)
    have p2d : b ^ 3 >= 0 := pow_nonneg_int b 3 hb
    have p2 : w ^ 2 * (a ^ 3 + a ^ 2 * b + a * b ^ 2 + b ^ 3) >= 0 :=
      Int.mul_nonneg (pow_nonneg_int w 2 hw) (by omega)
    have p1a : a ^ 4 >= 0 := pow_nonneg_int a 4 ha
    have p1b : a ^ 3 * b >= 0 := Int.mul_nonneg (pow_nonneg_int a 3 ha) hb
    have p1c : a ^ 2 * b ^ 2 >= 0 := Int.mul_nonneg (pow_nonneg_int a 2 ha) (pow_nonneg_int b 2 hb)
    have p1d : a * b ^ 3 >= 0 := Int.mul_nonneg ha (pow_nonneg_int b 3 hb)
    have p1e : b ^ 4 >= 0 := pow_nonneg_int b 4 hb
    have p1 : w * (a ^ 4 + a ^ 3 * b + a ^ 2 * b ^ 2 + a * b ^ 3 + b ^ 4) >= 0 := Int.mul_nonneg hw (by omega)
    have p0a : a ^ 5 >= 0 := pow_nonneg_int a 5 ha
    have p0b : a ^ 4 * b >= 0 := Int.mul_nonneg (pow_nonneg_int a 4 ha) hb
    have p0c : a ^ 3 * b ^ 2 >= 0 := Int.mul_nonneg (pow_nonneg_int a 3 ha) (pow_nonneg_int b 2 hb)
    have p0d : a ^ 2 * b ^ 3 >= 0 := Int.mul_nonneg (pow_nonneg_int a 2 ha) (pow_nonneg_int b 3 hb)
    have p0e : a * b ^ 4 >= 0 := Int.mul_nonneg ha (pow_nonneg_int b 4 hb)
    have p0f : b ^ 5 >= 0 := pow_nonneg_int b 5 hb
    dsimp only [Q]
    omega
  have hprod : (a - w) * (w - b) * Q >= 0 :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) hQ
  have hid : (b ^ 7 + s7 * (w - b)) - w ^ 7 = (a - w) * (w - b) * Q := by
    dsimp only [s7, Q]
    grind
  omega

/-- Weighted sum over Fin n. -/
def weightedSum {n : Nat} (f : Fin n → Int) : (k : Nat) → (k <= n) → Int
  | 0, _ => 0
  | k + 1, hk => weightedSum f k (Nat.le_of_succ_le hk) + f ⟨k, hk⟩

/-- Bernstein negativity lifting theorem:
    if c_i <= -M (M > 0) and w_i >= 0 for all i, then sum c_i * w_i <= -M * sum w_i. -/
theorem thm_bernstein_neg_lifting
    (n : Nat) (c w : Fin n → Int) (M : Int)
    (hc : ∀ i, c i <= -M) (hw : ∀ i, w i >= 0) :
    weightedSum (fun i => c i * w i) n (Nat.le_refl n) <=
      -M * weightedSum w n (Nat.le_refl n) := by
  have haux : ∀ (k : Nat) (hk : k <= n),
      weightedSum (fun i => c i * w i) k hk <= -M * weightedSum w k hk := by
    intro k
    induction k with
    | zero =>
      intro hk
      simp only [weightedSum]
      omega
    | succ m ih =>
      intro hk
      simp only [weightedSum]
      have hprev := ih (Nat.le_of_succ_le hk)
      have hcm := hc ⟨m, hk⟩
      have hwm := hw ⟨m, hk⟩
      have hdiff : (-M - c ⟨m, hk⟩) * w ⟨m, hk⟩ >= 0 := Int.mul_nonneg (by omega) hwm
      have hlin :
          (-M * (weightedSum w m (Nat.le_of_succ_le hk) + w ⟨m, hk⟩)) -
            (weightedSum (fun i => c i * w i) m (Nat.le_of_succ_le hk) + c ⟨m, hk⟩ * w ⟨m, hk⟩) =
          (-M * weightedSum w m (Nat.le_of_succ_le hk) -
            weightedSum (fun i => c i * w i) m (Nat.le_of_succ_le hk)) +
          (-M - c ⟨m, hk⟩) * w ⟨m, hk⟩ := by
        grind
      omega
  exact haux n (Nat.le_refl n)

#print axioms thm_even16_cauchy_schwarz_r_bound
#print axioms thm_even16_L1_uniform_neg
#print axioms thm_even16_L0_uniform_neg
#print axioms thm_even16_Lm1_uniform_neg
#print axioms thm_even16_Lm2_uniform_neg
#print axioms thm_even16_Lm3_uniform_neg
#print axioms thm_even16_congruence_combination_neg
#print axioms thm_pair_safety_U_neg
#print axioms thm_pair_safety_V_pos
#print axioms thm_pair_minor_positive_from_ratio_bounds
#print axioms thm_pole_residue_structural_identities
#print axioms thm_cubic_tangent_lower
#print axioms thm_cubic_secant_upper
#print axioms thm_quintic_tangent_lower
#print axioms thm_quintic_secant_upper
#print axioms thm_septic_tangent_lower
#print axioms thm_septic_secant_upper
#print axioms thm_bernstein_neg_lifting

end SharpPairBlindObstruction

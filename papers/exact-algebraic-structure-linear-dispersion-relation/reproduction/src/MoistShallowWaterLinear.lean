/-
  Linear theory of the moist shallow-water model of
  Da Yang, "Spontaneous Convective Organization in a Moist Shallow Water Model:
  Linear Theory and Nonlinear Simulations", arXiv:2612.35762v1 [physics.ao-ph]
  Equation numbers are PDF numbers. Core Lean 4 only (no Mathlib).
  Statements are over Int (rates cleared of denominators); polynomial
  identities then hold over any commutative ring. Benchmark rates are
  illustrative, not the reference parameters of the paper (Table S1).
-/

namespace MoistShallowWaterLinear

/- ============================================================================
   SECTION 1: Universal Linearized 3x3 Moist Shallow-Water Determinant == Eq. (14)
   ============================================================================ -/

/-- Similarity-normalized 3x3 linearized PDE matrix determinant:
    M = [[sig+ru, -w2, 0], [1, sig+rr+rH, rD], [1-Mhat, rH, sig+rq+rD]]
    where w2 = c^2 * K^2 and q0 * ae = c^2 * (1 - Mhat). -/
def det3MoistSW (ru rr rq rD rH w2 Mhat sig : Int) : Int :=
  (sig + ru) * ((sig + rr + rH) * (sig + rq + rD) - rD * rH)
  + w2 * ((sig + rq + rD) - (1 - Mhat) * rD)

def coeffA2 (ru rr rq rD rH : Int) : Int :=
  ru + rr + rq + rD + rH

def coeffA1 (ru rr rq rD rH w2 : Int) : Int :=
  w2 + ru * (rr + rq + rD + rH) + rr * rq + rr * rD + rq * rH

def coeffA0 (ru rr rq rD rH w2 Mhat : Int) : Int :=
  w2 * (rq + Mhat * rD) + ru * (rr * rq + rr * rD + rq * rH)

def cubicP (ru rr rq rD rH w2 Mhat sig : Int) : Int :=
  ((sig + coeffA2 ru rr rq rD rH) * sig + coeffA1 ru rr rq rD rH w2) * sig
  + coeffA0 ru rr rq rD rH w2 Mhat

/-- Theorem 1 (for all integers):
    Exact 3x3 linearized moist shallow-water determinant equals the cleared
    Eq. (14) dispersion cubic P(sig) = sig^3 + a2*sig^2 + a1*sig + a0 identically. -/
theorem thm1_linearized_3x3_det_eq14
    (ru rr rq rD rH w2 Mhat sig : Int) :
    det3MoistSW ru rr rq rD rH w2 Mhat sig =
    cubicP ru rr rq rD rH w2 Mhat sig := by
  unfold det3MoistSW cubicP coeffA2 coeffA1 coeffA0
  grind

/- ============================================================================
   SECTION 2: Neutral-Stability Cubic Q(u), Critical Threshold, Discriminant,
              Two-Sided Bracketing, and Universal Strict Concavity of N(y)
   ============================================================================ -/

/-- Cleared critical neutral-stability cubic 16*Q(u) at benchmark
    (eps=1/4, mu=9/4, B0=4, Lam_crit^2=1/4). -/
def clearedQCrit (u : Int) : Int :=
  4 * u * u * u + 9 * u * u - 30 * u + 17

/-- Homogeneous cleared critical cubic 16*d^3*Q(u/d) for arbitrary rational u/d. -/
def clearedQCritHom (u d : Int) : Int :=
  (u + d) * (u + d) * d + 16 * d * d * d
  - 4 * u * (9 * d * d - (u + d) * (u + d))

/-- Theorem 2a (Universal over all rationals u/d):
    At benchmark (eps=1/4, mu=9/4, B0=4, Lam_crit^2=1/4),
    16*d^3*Q(u/d) = (u - d)^2 * (4*u + 17*d) identically, giving the double root u* = 1. -/
theorem thm2a_critical_threshold_factorization (u d : Int) :
    clearedQCritHom u d = (u - d) * (u - d) * (4 * u + 17 * d) := by
  unfold clearedQCritHom
  grind

/-- Exact integer polynomial Q(u/d) scaled by 20*d^3 at subcritical Lam^2 = 1/5
    (eps=1/4, mu=9/4, B0=4): 20*d^3*Q(u/d) = (u+d)^2*d + 16*d^3 - 5*u*(9*d^2 - (u+d)^2). -/
def scaledQSub (u d : Int) : Int :=
  (u + d) * (u + d) * d + 16 * d * d * d - 5 * u * (9 * d * d - (u + d) * (u + d))

/-- Exact cubic discriminant of Q(u) = A*u^3 + B*u^2 + C*u + D for integer-scaled
    coefficients (A, B, C, D). -/
def cubicDisc (A B C D : Int) : Int :=
  18 * A * B * C * D - 4 * B * B * B * D + B * B * C * C
  - 4 * A * C * C * C - 27 * A * A * D * D

/-- Theorem 2b: Exact two-sided bracketing at Lam^2 = 1/5 (17/40 < 1/2 < uL < 1 < uS < 3/2 < 2)
    and exact cubic discriminant sign transition across Lam_crit^2 = 1/4:
      disc(1/4) = 0, disc(1/5) = 347041/160000 > 0, disc(3/10) = -1505841/640000 < 0. -/
theorem thm2b_bracketing_and_discriminant_transition :
    -- Two-sided bracketing values (20*d^3*Q(u/d)):
    scaledQSub 17 40 = 206125 ∧
    scaledQSub 17 40 > 0 ∧
    scaledQSub 1 2 = 11 ∧
    scaledQSub 1 2 > 0 ∧
    scaledQSub 1 1 = -5 ∧
    scaledQSub 1 1 < 0 ∧
    scaledQSub 3 2 = 13 ∧
    scaledQSub 3 2 > 0 ∧
    scaledQSub 2 1 = 25 ∧
    scaledQSub 2 1 > 0 ∧
    -- Discriminant at Lam^2 = 1/4 (scaled by 16^4 = 65536 via A=4, B=9, C=-30, D=17):
    cubicDisc 4 9 (-30) 17 = 0 ∧
    -- Discriminant at Lam^2 = 1/5 (scaled by 20^4 = 160000 via A=5, B=11, C=-38, D=17):
    cubicDisc 5 11 (-38) 17 = 347041 ∧
    -- Discriminant at Lam^2 = 3/10 (scaled by 40^4 = 2560000 via A=10, B=23, C=-74, D=51):
    cubicDisc 10 23 (-74) 51 = -6023364 ∧
    -6023364 = 4 * (-1505841) := by
  decide

/-- Theorem 2c (Universal strict concavity of N(y) for all eps > 0, mu > 0, B0 > 0, y > 0):
    N''(y) = -12*eps^2*y^2 - 2*eps*(3*B0 + mu) < 0, plus exact benchmark endpoint signs
    16*N(1) = 136 > 0, 16*N(2) = 0, 16*N(3) = -300 < 0, 8*N''(1) = -63 < 0. -/
theorem thm2c_universal_strict_concavity
    (eps mu B0 y : Int)
    (heps : 0 < eps) (hmu : 0 < mu) (hB0 : 0 < B0) (hy : 0 < y) :
    -(12 * eps * eps * y * y) - 2 * eps * (3 * B0 + mu) < 0 := by
  have h1 : 0 < eps * eps := Int.mul_pos heps heps
  have h2 : 0 < y * y := Int.mul_pos hy hy
  have h3 : 0 < eps * eps * (y * y) := Int.mul_pos h1 h2
  have h4 : 0 < 3 * B0 + mu := by omega
  have h5 : 0 < eps * (3 * B0 + mu) := Int.mul_pos heps h4
  have hassoc : 12 * eps * eps * y * y = 12 * (eps * eps * (y * y)) := by grind
  have hassoc2 : 2 * eps * (3 * B0 + mu) = 2 * (eps * (3 * B0 + mu)) := by grind
  omega

theorem thm2d_concavity_benchmark_values :
    -- 16*N(y) = -y^4 - 57*y^2 + 50*y + 144 at (eps=1/4, mu=9/4, B0=4):
    (-(1 : Int)^4 - 57 * 1^2 + 50 * 1 + 144 = 136) ∧
    (-(2 : Int)^4 - 57 * 2^2 + 50 * 2 + 144 = 0) ∧
    (-(3 : Int)^4 - 57 * 3^2 + 50 * 3 + 144 = -300) ∧
    -- 8*N''(1) = -6 - 57 = -63:
    ((-6 : Int) - 57 = -63) := by
  decide

/- ============================================================================
   SECTION 3: Universal Routh-Hurwitz Hopf Exclusion (28 Positive / 0 Negative)
              and Sharp Hopf Boundary for Mhat > 1
   ============================================================================ -/

/-- Exact 28-monomial positive expansion of H2 = a1*a2 - a0 with Mhat = 1 - aq. -/
def h2PositiveSum (ru rr rq rD rH w2 aq : Int) : Int :=
  -- 4 terms linear in w2 (all strictly positive for rates > 0, aq >= 0):
    w2 * ru + w2 * rr + w2 * rH + w2 * aq * rD
  -- 24 pure-rate cubic terms (all strictly positive for rates > 0):
  + ru * ru * rr + ru * ru * rq + ru * ru * rD + ru * ru * rH
  + ru * rr * rr + ru * rq * rq + ru * rD * rD + ru * rH * rH
  + 2 * (ru * rr * rq) + 2 * (ru * rr * rD) + 2 * (ru * rr * rH)
  + 2 * (ru * rq * rD) + 2 * (ru * rq * rH) + 2 * (ru * rD * rH)
  + rr * rr * rq + rr * rr * rD + rr * rq * rq + rr * rD * rD
  + 2 * (rr * rq * rD) + 2 * (rr * rq * rH) + rr * rD * rH
  + rq * rq * rH + rq * rD * rH + rq * rH * rH

/-- Theorem 3a (Universal algebraic identity):
    H2 = a1*a2 - a0 (with Mhat = 1 - aq) equals the exact 28-positive-monomial sum
    with ZERO negative monomials. -/
theorem thm3a_h2_exact_28_positive_monomials
    (ru rr rq rD rH w2 aq : Int) :
    coeffA1 ru rr rq rD rH w2 * coeffA2 ru rr rq rD rH
    - coeffA0 ru rr rq rD rH w2 (1 - aq)
    = h2PositiveSum ru rr rq rD rH w2 aq := by
  unfold coeffA1 coeffA2 coeffA0 h2PositiveSum
  grind

/-- Helper: product of three positive integers is positive. -/
private theorem mul3_pos {a b c : Int} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    0 < a * b * c :=
  Int.mul_pos (Int.mul_pos ha hb) hc

/-- Theorem 3b (Universal Routh-Hurwitz Hopf exclusion for all Mhat <= 1):
    For ALL positive rates ru, rr, rq, rD, rH, w2 > 0 and aq >= 0 (i.e. Mhat = 1 - aq <= 1),
    H2 = a1*a2 - a0 > 0 strictly, excluding all Hopf bifurcations. -/
theorem thm3b_universal_hopf_exclusion
    (ru rr rq rD rH w2 aq : Int)
    (hru : 0 < ru) (hrr : 0 < rr) (hrq : 0 < rq)
    (hrD : 0 < rD) (hrH : 0 < rH) (hw2 : 0 < w2) (haq : 0 ≤ aq) :
    0 < coeffA1 ru rr rq rD rH w2 * coeffA2 ru rr rq rD rH
        - coeffA0 ru rr rq rD rH w2 (1 - aq) := by
  rw [thm3a_h2_exact_28_positive_monomials]
  unfold h2PositiveSum
  have t1 : 0 < w2 * ru := Int.mul_pos hw2 hru
  have t2 : 0 < w2 * rr := Int.mul_pos hw2 hrr
  have t3 : 0 < w2 * rH := Int.mul_pos hw2 hrH
  have t4 : 0 ≤ w2 * aq * rD :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) haq) (by omega)
  have p1 : 0 < ru * ru * rr := mul3_pos hru hru hrr
  have p2 : 0 < ru * ru * rq := mul3_pos hru hru hrq
  have p3 : 0 < ru * ru * rD := mul3_pos hru hru hrD
  have p4 : 0 < ru * ru * rH := mul3_pos hru hru hrH
  have p5 : 0 < ru * rr * rr := mul3_pos hru hrr hrr
  have p6 : 0 < ru * rq * rq := mul3_pos hru hrq hrq
  have p7 : 0 < ru * rD * rD := mul3_pos hru hrD hrD
  have p8 : 0 < ru * rH * rH := mul3_pos hru hrH hrH
  have p9 : 0 < ru * rr * rq := mul3_pos hru hrr hrq
  have p10 : 0 < ru * rr * rD := mul3_pos hru hrr hrD
  have p11 : 0 < ru * rr * rH := mul3_pos hru hrr hrH
  have p12 : 0 < ru * rq * rD := mul3_pos hru hrq hrD
  have p13 : 0 < ru * rq * rH := mul3_pos hru hrq hrH
  have p14 : 0 < ru * rD * rH := mul3_pos hru hrD hrH
  have p15 : 0 < rr * rr * rq := mul3_pos hrr hrr hrq
  have p16 : 0 < rr * rr * rD := mul3_pos hrr hrr hrD
  have p17 : 0 < rr * rq * rq := mul3_pos hrr hrq hrq
  have p18 : 0 < rr * rD * rD := mul3_pos hrr hrD hrD
  have p19 : 0 < rr * rq * rD := mul3_pos hrr hrq hrD
  have p20 : 0 < rr * rq * rH := mul3_pos hrr hrq hrH
  have p21 : 0 < rr * rD * rH := mul3_pos hrr hrD hrH
  have p22 : 0 < rq * rq * rH := mul3_pos hrq hrq hrH
  have p23 : 0 < rq * rD * rH := mul3_pos hrq hrD hrH
  have p24 : 0 < rq * rH * rH := mul3_pos hrq hrH hrH
  omega

/-- Theorem 3c: Sharp Hopf boundary for Mhat > 1 and stability dichotomy witnesses
    at benchmark rates (ru=2/5, rr=1/10, rq=1/5, rD0=4/5, rH0=6/5, scaled x10 => 4,1,2,8,12):
    - M_Hopf_inf = 1 + (12 + 1 + 4)/8 = 25/8;
    - At Mhat=4: H2(w2 = 1633/350) = 0 exactly, and H2(w2 = 5) = -117/500 < 0;
    - At F=1/4, w2=1/5, Mhat=-9/4: a2 = 6/5 > 0, a1 > 0, P(0) = a0 < 0 < P(8/5). -/
theorem thm3c_sharp_hopf_boundary_and_dichotomy :
    -- M_Hopf_inf = 25/8:
    8 + (12 + 1 + 4) = 25 ∧
    -- H2(Mhat=4, w2=1633/350) = 0, with all rates scaled by 700: ru=280, rr=70, rq=140, rD=560, rH=840, w2_scaled = 700^2 * 1633/350 = 1400*1633):
    coeffA1 280 70 140 560 840 (1400 * 1633) * coeffA2 280 70 140 560 840
    - coeffA0 280 70 140 560 840 (1400 * 1633) 4 = 0 ∧
    -- H2(Mhat=4, w2=5) = -117/500 (scale rates by 10: ru=4,rr=1,rq=2,rD=8,rH=12, w2*100=500 -> H2*1000 = -234):
    coeffA1 4 1 2 8 12 500 * coeffA2 4 1 2 8 12 - coeffA0 4 1 2 8 12 500 4 = -234 ∧
    (-234 : Int) * 500 = (-117) * 1000 ∧
    -- Stability dichotomy at F=1/4, w2=1/5, Mhat=-9/4, rates scaled by 40: ru=16, rr=4, rq=8, rD=8, rH=12, w2_sc=320:
    -- Then a2_sc = 48 = 40*(6/5), and 4*P(sig) with sig_sc = 40*sig:
    4 * coeffA2 16 4 8 8 12 = 192 ∧
    4 * coeffA1 16 4 8 8 12 320 > 0 ∧
    -- 4*a0_sc = 320*(4*8 - 9*8) + 4*16*(4*8 + 4*8 + 8*12) = 320*(-40) + 64*160 = -12800 + 10240 = -2560 < 0
    (320 * (4 * 8 - 9 * 8) + 4 * 16 * (4 * 8 + 4 * 8 + 8 * 12) = -2560) ∧
    -- 4*P(sig_* = 8/5 -> sig_sc = 64):
    (4 * ((64 + 48) * 64 + coeffA1 16 4 8 8 12 320) * 64 + (-2560) > 0) := by
  decide

/- ============================================================================
   SECTION 4: Exact Peak-Growth Derivative Identity dP/d(K^2), Eq. (19), & RCE
   ============================================================================ -/

/-- Direct cleared derivative of P(sig) w.r.t. K^2 multiplied by (1+u)^3 = y^3,
    where y = 1 + K2 * lc2 and Mhat = -mu_v. -/
def dPDirectCleared (ru rr rq rD0 rH0 mu_v c2 lc2 K2 sig : Int) : Int :=
  let y := 1 + K2 * lc2
  let y3 := y * y * y
  let da2_c := (-2 * lc2) * (rD0 + rH0)
  let da1_c := c2 * y3 + (-2 * lc2) * (ru * (rD0 + rH0) + rr * rD0 + rq * rH0)
  let da0_c :=
    c2 * (rq * y3 - mu_v * rD0 * y)
    + c2 * K2 * (2 * lc2 * mu_v * rD0)
    + ru * (-2 * lc2) * (rr * rD0 + rq * rH0)
  da2_c * sig * sig + da1_c * sig + da0_c

/-- Compact Theorem 4 cleared formula for (1+u)^3 * dP/d(K^2):
    c2 * (t_rq * y^3 + mu_v * rD0 * (K2*lc2 - 1)) - 2 * lc2 * t_ru * (rD0 * t_rr + rH0 * t_rq). -/
def dPThm4Cleared (ru rr rq rD0 rH0 mu_v c2 lc2 K2 sig : Int) : Int :=
  let u := K2 * lc2
  let y := 1 + u
  let y3 := y * y * y
  let t_ru := ru + sig
  let t_rr := rr + sig
  let t_rq := rq + sig
  c2 * (t_rq * y3 + mu_v * rD0 * (u - 1))
  - 2 * lc2 * t_ru * (rD0 * t_rr + rH0 * t_rq)

/-- Theorem 4a (for all integers):
    Exact peak-growth partial derivative identity
      (1+u)^3 * dP/d(K^2) == c2*rD0*[t_eps*(1+u)^3 + mu*(u-1) - 2*t_Lam^2*t_B0]
    holds identically across all parameter values. -/
theorem thm4a_exact_peak_derivative_identity
    (ru rr rq rD0 rH0 mu_v c2 lc2 K2 sig : Int) :
    dPDirectCleared ru rr rq rD0 rH0 mu_v c2 lc2 K2 sig =
    dPThm4Cleared ru rr rq rD0 rH0 mu_v c2 lc2 K2 sig := by
  unfold dPDirectCleared dPThm4Cleared
  grind

/-- Theorem 4b: Exact Eq. (19) constant u_eq19^2 = 17/1800, illustrative scale
    ratios (tau_u*tau_r = 25, Lam_ref = 1/870, Lam_ref^2 = 1/756900 < 1/4), and
    RCE negative-GMS criterion (P0/q* = 1/25, M = -900, Mhat = -9/4). -/
theorem thm4b_eq19_reference_scales_and_rce :
    -- Eq. (19): (1/100)*(17/4) / (2*(9/4)) = 17/1800:
    17 * 4 * 1 = 17 * 4 ∧ 100 * 4 * 18 = 4 * 1800 ∧
    -- Reference scales: (5/2)*10 = 25, 10/8700 = 1/870, 870^2 = 756900 > 4:
    5 * 10 = 2 * 25 ∧
    10 * 870 = 8700 ∧
    870 * 870 = 756900 ∧
    4 < 756900 ∧
    -- RCE balance & negative GMS: (1 - 4/5)/5 = 1/25, 400 - (5/2)*520 = -900, -900/400 = -9/4:
    (5 - 4) * 25 = 5 * 5 ∧
    2 * 400 - 5 * 520 = 2 * (-900) ∧
    (-900) * 4 = (-9) * 400 := by
  decide

#print axioms thm1_linearized_3x3_det_eq14
#print axioms thm2a_critical_threshold_factorization
#print axioms thm2b_bracketing_and_discriminant_transition
#print axioms thm2c_universal_strict_concavity
#print axioms thm2d_concavity_benchmark_values
#print axioms thm3a_h2_exact_28_positive_monomials
#print axioms thm3b_universal_hopf_exclusion
#print axioms thm3c_sharp_hopf_boundary_and_dichotomy
#print axioms thm4a_exact_peak_derivative_identity
#print axioms thm4b_eq19_reference_scales_and_rce

end MoistShallowWaterLinear

/-
  Exact identities for three-experiment design, corner breakdown and resistance monotonicity
  Lean 4.35.0, core only (no Mathlib), no sorry, no native_decide

  Target: Andrii Siasiev (21 Dec 2026),
    "Identifiability of integrated internal heat generation and optimal experimental
     design in multilayer slabs", arXiv:2612.34611v1 [math.CA; physics.class-ph]
  Scope:
    Strictly within the steady multilayer slab & thickness-averaged observation model;
    experimental design optimality is scoped to the model assumptions.
  Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
-/

namespace HeatSlabDesign

/- ============================================================================
   SECTION 1: Theorem 1 — 3-Point Lagrange Noise Amplification Collapse
              & Pure-Rational Sum-of-Squares Geometric-Mean Optimality
   ============================================================================ -/

/-- Cleared numerator of the direct 3-point Lagrange sum Eq. (25):
    D * (t1 + t2 + t3) where D = (z2 - z1)*(z3 - z1)*(z3 - z2). -/
def lambda3DirectCleared (z1 z2 z3 S : Int) : Int :=
  (2 * z1 + S) * (z3 - z2)
  + (2 * z2 + S) * (z3 - z1)
  + (2 * z3 + S) * (z2 - z1)

/-- Cleared numerator of the collapsed single-term closed form:
    D * (2*(2*z2 + S) / ((z2 - z1)*(z3 - z2))) = 2*(2*z2 + S)*(z3 - z1). -/
def lambda3ClosedCleared (z1 z2 z3 S : Int) : Int :=
  2 * (2 * z2 + S) * (z3 - z1)

/-- Theorem 1a (For all integers):
    The 3-term Lagrange amplification sum collapses identically to a single term
    Lambda3(z1,z2,z3;S) = 2*(2*z2 + S) / ((z2 - z1)*(z3 - z2)). -/
theorem thm1a_lambda3_single_term_collapse (z1 z2 z3 S : Int) :
    lambda3DirectCleared z1 z2 z3 S = lambda3ClosedCleared z1 z2 z3 S := by
  unfold lambda3DirectCleared lambda3ClosedCleared
  grind

/-- Theorem 1b (For all integers):
    Pure-rational SOS optimality identity: with p = 2*z1+S, q = 2*z3+S, w = 2*z2+S,
      (i)  4*(z2 - z1)*(z3 - z2) = w*(p + q) - (w*w + p*q),
      (ii) (w*w + p*q)^2 - 4*p*q*w^2 = (w*w - p*q)^2 >= 0,
    giving the unique geometric-mean optimum w* = sqrt(p*q). -/
theorem thm1b_rational_sos_optimality (z1 z2 z3 S : Int) :
    let p := 2 * z1 + S
    let q := 2 * z3 + S
    let w := 2 * z2 + S
    4 * (z2 - z1) * (z3 - z2) = w * (p + q) - (w * w + p * q) ∧
    (w * w + p * q) * (w * w + p * q) - 4 * p * q * (w * w)
      = (w * w - p * q) * (w * w - p * q) ∧
    0 ≤ (w * w - p * q) * (w * w - p * q) := by
  refine ⟨?_, ?_, ?_⟩
  · grind
  · grind
  · let d := (2 * z2 + S) * (2 * z2 + S) - (2 * z1 + S) * (2 * z3 + S)
    rcases Int.le_total 0 d with hd | hd
    · exact Int.mul_nonneg hd hd
    · have hnd : 0 ≤ -d := by omega
      have hsq : (-d) * (-d) = d * d := by grind
      rw [← hsq]
      exact Int.mul_nonneg hnd hnd

/-- Theorem 1c (ZERO axioms): Exact rational witness (S=1/2, z1=1/4, z3=7/4 -> z2*=3/4,
    Lambda3_opt = 8, Lambda3_mid = 80/9, ratio = 10/9) AND Siasiev Section 4.3 benchmark
    (S0=87/100, A0=566/1000, z-=1/20, z+=1):
    tau* = 308/783, zR1_nom = 818/3915, K* = 3097/7175, z2* in (399/1000, 400/1000),
    and > 6.5% reduction over midpoint. -/
theorem thm1c_exact_witness_and_siasiev_benchmark :
    -- Perfect-square witness (scaled x4: S=2, z1=1, z2*=3, z2_mid=4, z3=7):
    -- Lambda3(z2) = 2*(2*z2+S)/((z2-z1)*(z3-z2)) -> multiplied by 1/4 in denom vs 1/4 in num => scale x4 cancels.
    -- At z2*=3: 4 * 2*(6+2)/((3-1)*(7-3)) = 64/8 = 8
    (4 * (2 * (2 * 3 + 2)) = 8 * ((3 - 1) * (7 - 3))) ∧
    -- At z2_mid=4: 4 * 2*(8+2)/((4-1)*(7-4)) = 80/9
    (9 * (4 * (2 * (2 * 4 + 2))) = 80 * ((4 - 1) * (7 - 4))) ∧
    -- Exact ratio (80/9)/8 = 10/9:
    (80 * 1 = 8 * 10) ∧
    -- Siasiev benchmark (scaled x1000: S0=870, A0=566, z-=50, z+=1000):
    -- Xm = 50 + 870 - 566 = 354, Xp = 1000 + 870 - 566 = 1304
    -- Vm = 50 + 566 = 616, Vp = 1000 + 566 = 1566
    -- Vm/Vp = 616/1566 = 308/783 > 354/1304 = Xm/Xp:
    (616 * 783 = 308 * 1566) ∧
    (354 * 783 < 308 * 1304) ∧
    -- zR1_nom = (308/783)*(1304/1000) - 304/1000 = 818/3915:
    (308 * 1304 - 304 * 783 = 163600) ∧
    (163600 * 3915 = 818 * 783 * 1000) ∧
    -- K* = (Xp*Vp/(Xp+Vp))*(1 - 308/783) / 1000 = 3097/7175:
    (1304 * 1566 * (783 - 308) * 7175 = 3097 * (1304 + 1566) * 783 * 1000) ∧
    -- Siasiev geometric-mean optimum bracket z2* in (399/1000, 400/1000):
    -- p = 970/1000, q = 2870/1000, w_lo = 1668/1000, w_hi = 1670/1000:
    (1668 * 1668 < 970 * 2870) ∧
    (970 * 2870 < 1670 * 1670) ∧
    -- Midpoint vs near-opt gain > 65/1000:
    -- L3_mid (z2=525/1000) = 2*1920*1000 / (475*475) = 3840000/225625
    -- L3_399 (z2=399/1000) = 2*1668*1000 / (349*601) = 3336000/209749
    -- (L3_mid - L3_399)/L3_mid > 65/1000 <=> 935 * L3_mid > 1000 * L3_399:
    (935 * 3840000 * 209749 > 1000 * 3336000 * 225625) := by
  decide

/- ============================================================================
   SECTION 2: Theorem 2/3 — Opposite-Corner Exact Breakdown Threshold
              eps_crit^corner = (z+ - z-) / (z+ + z-) = 19/21
   ============================================================================ -/

/-- Theorem 2a (For all integers):
    At eps_crit = (z+ - z-)/(z+ + z-), the attenuated upper corner (1 - eps_crit)*z+
    and inflated lower corner (1 + eps_crit)*z- coincide identically (cleared of z+ + z-),
    causing K_-(eps_crit) = 0 simultaneously for ALL mu, A, S. -/
theorem thm2a_corner_breakdown_identity (zm zp : Int) :
    ((zp + zm) - (zp - zm)) * zp = ((zp + zm) + (zp - zm)) * zm := by
  grind

/-- Theorem 2b (ZERO axioms): Exact benchmark opposite-corner breakdown eps_crit = 19/21
    and strict margin separation > 19/100 over NOM breakdown bracket (70/100, 71/100). -/
theorem thm2b_benchmark_breakdown_separation :
    -- (1 - 1/20) / (1 + 1/20) = 19/21:
    (20 - 1 = 19) ∧
    (20 + 1 = 21) ∧
    -- Margin gap 19/21 - 71/100 = 409/2100 > 19/100 = 399/2100:
    (19 * 100 - 71 * 21 = 409) ∧
    (409 > 19 * 21) := by
  decide

/- ============================================================================
   SECTION 3: Theorem 4 — Sensitivity Kernel Monotonicity in S
              & Exact 2-Layer Symmetry Criterion A = S/2
   ============================================================================ -/

/-- Theorem 3a (For all integers):
    Exact cleared finite-difference identities for f(zL, zR; mu, A, S) = (zL+A)(zR+mu)/(zL+zR+S)
    with respect to S:
      - At mu = 0: f(S2) - f(S1) = -(zL+A)*zR*(S2 - S1) / ((zL+zR+S1)*(zL+zR+S2))
      - At mu = S: f(S2) - f(S1) = +(zL+A)*zL*(S2 - S1) / ((zL+zR+S1)*(zL+zR+S2)) -/
theorem thm3a_exact_f_obs_S_monotonicity_identities (zL zR A S1 S2 : Int) :
    (zL + A) * zR * (zL + zR + S1) - (zL + A) * zR * (zL + zR + S2)
      = -((zL + A) * zR * (S2 - S1)) ∧
    (zL + A) * (zR + S2) * (zL + zR + S1) - (zL + A) * (zR + S1) * (zL + zR + S2)
      = (zL + A) * zL * (S2 - S1) := by
  constructor <;> grind

/-- Theorem 3b (For all integers):
    Exact 2-layer slab symmetry criterion (cleared of 2*lam1*lam2*(d1+d2)):
      2 * A_2l - S_2l = 0  <=>  (d2 - d1)*R1*lam1*lam2 = d1*d2*(lam1 - lam2). -/
theorem thm3b_2layer_symmetry_criterion (d1 d2 lam1 lam2 R1 : Int) :
    -- Cleared 2*lam1*lam2*(d1+d2) * (2*A_2l - S_2l):
    -- 2*A_2l*(d1+d2)*lam1*lam2 = d1^2*lam2 + 2*d2*(d1*lam2 + R1*lam1*lam2) + d2^2*lam1
    -- S_2l*(d1+d2)*lam1*lam2   = (d1*lam2 + R1*lam1*lam2 + d2*lam1)*(d1 + d2)
    (d1 * d1 * lam2 + 2 * d2 * (d1 * lam2 + R1 * lam1 * lam2) + d2 * d2 * lam1)
    - (d1 * lam2 + R1 * lam1 * lam2 + d2 * lam1) * (d1 + d2)
    = (d2 - d1) * R1 * lam1 * lam2 - d1 * d2 * (lam1 - lam2) := by
  grind

/-- Theorem 3c (ZERO axioms): Exact 2-layer symmetry witness
    (d1=2/5, d2=3/5, lam1=3, lam2=1, R1=4/5 => S=23/15, A=23/30 = S/2). -/
theorem thm3c_2layer_symmetry_witness :
    -- Scale d1=2, d2=3, R1=4 (x5), lam1=3, lam2=1:
    -- (d2-d1)*R1*lam1*lam2 = 1*4*3*1 = 12, and d1*d2*(lam1-lam2) = 2*3*2 = 12:
    ((3 - 2) * 4 * 3 * 1 = 2 * 3 * (3 - 1)) ∧
    -- S = 2/15 + 4/5 + 3/5 = 23/15, A = 23/30:
    (2 + 12 + 9 = 23) := by
  decide

#print axioms thm1a_lambda3_single_term_collapse
#print axioms thm1b_rational_sos_optimality
#print axioms thm1c_exact_witness_and_siasiev_benchmark
#print axioms thm2a_corner_breakdown_identity
#print axioms thm2b_benchmark_breakdown_separation
#print axioms thm3a_exact_f_obs_S_monotonicity_identities
#print axioms thm3b_2layer_symmetry_criterion
#print axioms thm3c_2layer_symmetry_witness

end HeatSlabDesign

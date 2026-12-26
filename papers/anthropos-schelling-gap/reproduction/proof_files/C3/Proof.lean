-- CLAIM: "C3 (WITNESS_VERIFIED)"
-- PROVES: For the Figure 6 witness at eps = 1/10 and delta = 1/1000000,
-- the Boolean checks certify the affine endpoint conditions for (1, 0)
-- to be the unique Nash equilibrium, the original welfare bound of 1/4
-- and an attaining allocation, equilibrium welfare eps * opt = 1/40,
-- and L1 cost delta * eps / 8 = 1/80000000, exactly 4e-5 of eps^2 / 32.
-- DOES NOT PROVE: The translation to the paper's real-load model, the
-- real-variable arguments interpreting the certificates, the construction
-- for arbitrary delta and its limit as delta tends to zero, or general n.

noncomputable section

namespace C3

private structure Fraction where
  num : Nat
  den : Nat

private def sameFraction (a b : Fraction) : Bool :=
  decide (0 < a.den) &&
  decide (0 < b.den) &&
  (a.num * b.den == b.num * a.den)

private def multiply (a b : Fraction) : Fraction :=
  ⟨a.num * b.num, a.den * b.den⟩

-- Loads and utility heights are in units of 1 / scale.
private def scale : Nat := 1000000
private def population : Nat := 1000000
private def capacities : Nat × Nat := (1000000, 1000000)
private def siteTwoUtility : Nat := 0

private def eps : Fraction := ⟨1, 10⟩
private def delta : Fraction := ⟨1, 1000000⟩
private def opt : Fraction := ⟨1, 4⟩
private def equilibriumWelfare : Fraction := ⟨1, 40⟩
private def referenceCost : Fraction := ⟨1, 3200⟩
private def rampCost : Fraction := ⟨1, 80000000⟩
private def costRatio : Fraction := ⟨4, 100000⟩

private def equilibriumLoads : Nat × Nat := (1000000, 0)
private def optimalLoads : Nat × Nat := (500000, 500000)

private structure Knot where
  load : Nat
  original : Nat
  upgraded : Nat

private def left : Knot := ⟨0, 1000000, 1000000⟩
private def hinge : Knot := ⟨999999, 1, 1⟩
private def right : Knot := ⟨1000000, 0, 25000⟩

private def feasible (loads : Nat × Nat) : Bool :=
  (loads.1 + loads.2 == population) &&
  decide (loads.1 ≤ capacities.1) &&
  decide (loads.2 ≤ capacities.2)

private def knotCheck (knot : Knot) : Bool :=
  (knot.load + knot.original == scale) &&
  decide (knot.original ≤ knot.upgraded) &&
  decide (siteTwoUtility < knot.upgraded)

-- Both utility columns are interpolated affinely on the two consecutive
-- segments. The shared hinge gives continuity. Strict endpoint comparisons
-- give strict preference for site 1 throughout both segments.
-- Below the right knot, site 1 has spare capacity and site 2 has positive
-- load. At the right knot, all agents are on the strictly preferred site.
def equilibriumCertificate : Bool :=
  (population == scale) &&
  (capacities.1 == population) &&
  (capacities.2 == population) &&
  (siteTwoUtility == 0) &&
  (left.load == 0) &&
  decide (left.load < hinge.load) &&
  decide (hinge.load < right.load) &&
  (right.load == population) &&
  (equilibriumLoads.1 == right.load) &&
  (equilibriumLoads.2 == 0) &&
  feasible equilibriumLoads &&
  knotCheck left &&
  knotCheck hinge &&
  knotCheck right &&
  (left.original == left.upgraded) &&
  (hinge.original == hinge.upgraded) &&
  sameFraction ⟨right.load - hinge.load, scale⟩ delta

-- Coefficients are ordered by increasing degree.
private def affineProduct (a0 a1 b0 b1 : Int) : Int × Int × Int :=
  (a0 * b0, a0 * b1 + a1 * b0, a1 * b1)

-- For an unscaled load numerator t and s = scale, the original welfare
-- has numerator t * (s - t) and denominator s^2. The coefficient checks
-- certify 4 * t * (s - t) + (2 * t - s)^2 = s^2.
def optimumCertificate : Bool :=
  let s := Int.ofNat scale
  let (w0, w1, w2) := affineProduct 0 1 (Int.ofNat left.original) (-1)
  let (q0, q1, q2) := affineProduct (-s) 2 (-s) 2
  let t := optimalLoads.1
  (4 * w0 + q0 == s * s) &&
  (4 * w1 + q1 == 0) &&
  (4 * w2 + q2 == 0) &&
  sameFraction opt ⟨1, 4⟩ &&
  feasible optimalLoads &&
  sameFraction ⟨t * (scale - t), scale * scale⟩ opt

-- The endpoint checks ensure that the upgrade gap is nonnegative on
-- each segment, so its trapezoid area gives the L1 cost.
private def twiceAreaNumerator (a b : Knot) : Nat :=
  (b.load - a.load) * ((a.upgraded - a.original) + (b.upgraded - b.original))

def welfareAndCostCertificate : Bool :=
  let area : Fraction :=
    ⟨twiceAreaNumerator left hinge + twiceAreaNumerator hinge right,
     2 * scale * scale⟩
  sameFraction ⟨right.upgraded, scale⟩ (multiply eps ⟨1, 4⟩) &&
  sameFraction
    ⟨equilibriumLoads.1 * right.upgraded, scale * scale⟩
    equilibriumWelfare &&
  sameFraction equilibriumWelfare (multiply eps opt) &&
  sameFraction area rampCost &&
  sameFraction rampCost (multiply (multiply delta eps) ⟨1, 8⟩) &&
  sameFraction referenceCost (multiply (multiply eps eps) ⟨1, 32⟩) &&
  decide (0 < referenceCost.num) &&
  sameFraction rampCost (multiply costRatio referenceCost)

theorem equilibriumCertificate_true : equilibriumCertificate = true := by
  decide +kernel

theorem optimumCertificate_true : optimumCertificate = true := by
  decide +kernel

theorem welfareAndCostCertificate_true : welfareAndCostCertificate = true := by
  decide +kernel

end C3

end

#print axioms C3.equilibriumCertificate_true
#print axioms C3.optimumCertificate_true
#print axioms C3.welfareAndCostCertificate_true

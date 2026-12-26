-- CLAIM: "C2" (WITNESS_VERIFIED)
-- PROVES: The literal n = 2 witness has greedy optimum 1 and exact normalized quadratic minimum 5/8 for each of the two greedy target-order constraints below. The checkers also verify the supplied polynomial identities, the exact golden-ratio benchmark brackets, and a maximum of 5/8 over the supplied grid of more than 1,000 rational cases.
-- DOES NOT PROVE: The modelling step connecting the greedy target-order constraints and quadratic objective to the original dynamics, general-n or general-f_i tightness, the hand-proof steps of the general 5/8 upper bound, or the Figure 6 regularity claim.

noncomputable section

namespace C2

set_option maxRecDepth 8192
set_option maxHeartbeats 4000000

structure Fraction where
  num : Nat
  den : Nat

def valid (x : Fraction) : Bool :=
  decide (0 < x.den)

def fracEq (x y : Fraction) : Bool :=
  x.num * y.den == y.num * x.den

def fracLe (x y : Fraction) : Bool :=
  decide (x.num * y.den ≤ y.num * x.den)

def fracLt (x y : Fraction) : Bool :=
  decide (x.num * y.den < y.num * x.den)

def fracAdd (x y : Fraction) : Fraction :=
  ⟨x.num * y.den + y.num * x.den, x.den * y.den⟩

def fracMul (x y : Fraction) : Fraction :=
  ⟨x.num * y.num, x.den * y.den⟩

structure TwoFractions where
  one : Fraction
  two : Fraction

def validPair (x : TwoFractions) : Bool :=
  valid x.one && valid x.two

def dot (x y : TwoFractions) : Fraction :=
  fracAdd (fracMul x.one y.one) (fracMul x.two y.two)

def dimension : Nat := 2
def capacities : TwoFractions := ⟨⟨1, 2⟩, ⟨1, 1⟩⟩
def heights : TwoFractions := ⟨⟨6, 5⟩, ⟨4, 5⟩⟩
def population : Fraction := ⟨1, 1⟩
def optimum : Fraction := ⟨1, 1⟩
def targetRatio : Fraction := ⟨5, 8⟩

-- The objective in normalized coordinates t = tau / eps is
-- costScale * (quadraticWeights.one * t_1^2 + quadraticWeights.two * t_2^2).
def costScale : Fraction := ⟨5, 24⟩
def quadraticWeights : TwoFractions := ⟨⟨1, 1⟩, ⟨3, 1⟩⟩

structure OrderCertificate where
  firstIsOne : Bool
  mass : TwoFractions
  tauOverEps : TwoFractions
  policyCoefficients : TwoFractions
  multiplier : Fraction

-- All pairs are indexed by the original target labels.
def orderCertificates : List OrderCertificate :=
  [ { firstIsOne := true
      mass := ⟨⟨1, 2⟩, ⟨1, 2⟩⟩
      tauOverEps := ⟨⟨3, 2⟩, ⟨1, 2⟩⟩
      policyCoefficients := ⟨⟨5, 4⟩, ⟨5, 8⟩⟩
      multiplier := ⟨6, 1⟩ },
    { firstIsOne := false
      mass := ⟨⟨0, 1⟩, ⟨1, 1⟩⟩
      tauOverEps := ⟨⟨0, 1⟩, ⟨1, 1⟩⟩
      policyCoefficients := ⟨⟨0, 1⟩, ⟨5, 4⟩⟩
      multiplier := ⟨6, 1⟩ } ]

def firstCoordinate (firstIsOne : Bool) (x : TwoFractions) : Fraction :=
  if firstIsOne then x.one else x.two

def greedyMassCheck (firstIsOne : Bool) (mass : TwoFractions) : Bool :=
  let firstCap := firstCoordinate firstIsOne capacities
  let firstMass := firstCoordinate firstIsOne mass
  let greedyFirst := if fracLe firstCap population then firstCap else population
  validPair mass &&
  fracLe mass.one capacities.one &&
  fracLe mass.two capacities.two &&
  fracEq (fracAdd mass.one mass.two) population &&
  fracEq firstMass greedyFirst

def objectiveCheck : Bool :=
  let twiceScale := fracMul ⟨2, 1⟩ costScale
  valid costScale &&
  validPair quadraticWeights &&
  decide (0 < costScale.num) &&
  decide (0 < quadraticWeights.one.num) &&
  decide (0 < quadraticWeights.two.num) &&
  fracEq (fracMul (fracMul twiceScale quadraticWeights.one) heights.one)
    capacities.one &&
  fracEq (fracMul (fracMul twiceScale quadraticWeights.two) heights.two)
    capacities.two

def stationarityCheck (weight tau multiplier mass : Fraction) : Bool :=
  fracEq (fracMul (fracMul ⟨2, 1⟩ weight) tau) (fracMul multiplier mass)

-- The feasible region checked for an order is t >= 0 and mass dot t >= optimum.
-- At the certified t*, mass dot t* = optimum. Stationarity gives the exact gap
--   sum_i w_i (t_i^2 - t_i*^2)
--     = sum_i w_i (t_i - t_i*)^2 + multiplier * (mass dot t - optimum)
-- for the objective before multiplication by costScale.
def orderCheck (cert : OrderCertificate) : Bool :=
  let t := cert.tauOverEps
  let c := cert.policyCoefficients
  let tSquared : TwoFractions := ⟨fracMul t.one t.one, fracMul t.two t.two⟩
  greedyMassCheck cert.firstIsOne cert.mass &&
  validPair t &&
  validPair c &&
  valid cert.multiplier &&
  fracEq t.one (fracMul c.one heights.one) &&
  fracEq t.two (fracMul c.two heights.two) &&
  (if cert.firstIsOne then fracLe c.two c.one else fracLe c.one c.two) &&
  fracEq (dot cert.mass t) optimum &&
  stationarityCheck quadraticWeights.one t.one cert.multiplier cert.mass.one &&
  stationarityCheck quadraticWeights.two t.two cert.multiplier cert.mass.two &&
  fracEq (fracMul costScale (dot quadraticWeights tSquared))
    (fracMul optimum targetRatio)

def witnessChecker : Bool :=
  (dimension == 2) &&
  validPair capacities &&
  validPair heights &&
  valid population &&
  valid optimum &&
  valid targetRatio &&
  fracEq population ⟨1, 1⟩ &&
  fracEq optimum ⟨1, 1⟩ &&
  fracEq targetRatio ⟨5, 8⟩ &&
  fracLt ⟨0, 1⟩ heights.two &&
  fracLe heights.two heights.one &&
  objectiveCheck &&
  (match orderCertificates with
   | [forward, reverse] =>
       forward.firstIsOne &&
       !reverse.firstIsOne &&
       orderCheck forward &&
       orderCheck reverse &&
       -- h_2 * N + (h_1 - h_2) * x_1 is maximized by the greedy x_1.
       fracEq (dot heights forward.mass) optimum
   | _ => false)

theorem witness_verified : witnessChecker = true := by decide +kernel

structure Affine where
  c0 : Int
  c1 : Int

structure Quadratic where
  c0 : Int
  c1 : Int
  c2 : Int

def liftAffine (p : Affine) : Quadratic :=
  ⟨p.c0, p.c1, 0⟩

def mulAffine (p q : Affine) : Quadratic :=
  ⟨p.c0 * q.c0, p.c0 * q.c1 + p.c1 * q.c0, p.c1 * q.c1⟩

def addPoly (p q : Quadratic) : Quadratic :=
  ⟨p.c0 + q.c0, p.c1 + q.c1, p.c2 + q.c2⟩

def subPoly (p q : Quadratic) : Quadratic :=
  ⟨p.c0 - q.c0, p.c1 - q.c1, p.c2 - q.c2⟩

def scalePoly (k : Int) (p : Quadratic) : Quadratic :=
  ⟨k * p.c0, k * p.c1, k * p.c2⟩

def polyEq (p q : Quadratic) : Bool :=
  (p.c0 == q.c0) && (p.c1 == q.c1) && (p.c2 == q.c2)

-- With x = tau / h, the extension difference is u*h/2 times
-- x^2 - 2*x + 1. The certificate compares every coefficient.
def extensionChecker : Bool :=
  let x : Affine := ⟨0, 1⟩
  let oneMinusX : Affine := ⟨1, -1⟩
  let lhs := subPoly (addPoly (mulAffine x x) (liftAffine ⟨1, 0⟩))
    (liftAffine ⟨0, 2⟩)
  polyEq lhs (mulAffine oneMinusX oneMinusX)

theorem extension_identity_verified : extensionChecker = true := by decide +kernel

-- Multiply the Regime 2D difference by 20. The resulting polynomial
-- 20*S + 25*(1-S)^2 - 16 equals (5*S-3)^2.
def regime2DChecker : Bool :=
  let oneMinusS : Affine := ⟨1, -1⟩
  let fiveSMinusThree : Affine := ⟨-3, 5⟩
  let lhs := subPoly
    (addPoly (liftAffine ⟨0, 20⟩) (scalePoly 25 (mulAffine oneMinusS oneMinusS)))
    (liftAffine ⟨16, 0⟩)
  polyEq lhs (mulAffine fiveSMinusThree fiveSMinusThree)

theorem regime_2d_identity_verified : regime2DChecker = true := by decide +kernel

-- P(g) = 4*g^2 - 2*g - 1 is strictly increasing for g > 1/4.
-- Its root on that interval is the benchmark (1 + sqrt 5) / 4.
def belowBenchmark (q : Fraction) : Bool :=
  valid q &&
  fracLt ⟨1, 4⟩ q &&
  decide (4 * q.num * q.num < 2 * q.num * q.den + q.den * q.den)

def aboveBenchmark (q : Fraction) : Bool :=
  valid q &&
  fracLt ⟨1, 4⟩ q &&
  decide (2 * q.num * q.den + q.den * q.den < 4 * q.num * q.num)

def benchmarkChecker : Bool :=
  let onePlusPhi : Affine := ⟨1, 1⟩
  let fourGMinusOne : Affine := ⟨-1, 4⟩
  let pAtHalfOnePlusPhi := subPoly
    (subPoly (mulAffine onePlusPhi onePlusPhi) (liftAffine onePlusPhi))
    (liftAffine ⟨1, 0⟩)
  let relativeLo : Fraction := ⟨22745, 100000⟩
  let relativeHi : Fraction := ⟨22746, 100000⟩
  let one : Fraction := ⟨1, 1⟩
  let complement := fun (q : Fraction) => (⟨q.den - q.num, q.den⟩ : Fraction)
  -- For 0 <= r < 1, comparing 1 - targetRatio/g with r is
  -- equivalent to comparing g with targetRatio / (1-r).
  let lowerCut : Fraction := ⟨12500, 15451⟩
  let upperCut : Fraction := ⟨31250, 38627⟩
  polyEq pAtHalfOnePlusPhi ⟨-1, 1, 1⟩ &&
  polyEq (subPoly (mulAffine fourGMinusOne fourGMinusOne) (liftAffine ⟨5, 0⟩))
    (scalePoly 4 ⟨-1, -2, 4⟩) &&
  belowBenchmark targetRatio &&
  belowBenchmark ⟨80901699, 100000000⟩ &&
  aboveBenchmark ⟨80901700, 100000000⟩ &&
  fracLt relativeLo one &&
  fracLt relativeHi one &&
  fracEq (fracMul lowerCut (complement relativeLo)) targetRatio &&
  fracEq (fracMul upperCut (complement relativeHi)) targetRatio &&
  belowBenchmark lowerCut &&
  aboveBenchmark upperCut

theorem benchmark_verified : benchmarkChecker = true := by decide +kernel

-- The grid indices s, a and b are numerators over 100. The b progression
-- in a cell starts at 100-s, advances by 4, and ends before 120.
def gridS : List Nat :=
  (List.range 49).map (fun i => 2 * (i + 1))

def gridA : List Nat :=
  (List.range 39).map (fun i => 2 * (i + 1))

def skippedB (s a : Nat) : Nat :=
  (a + 3 - (100 - s)) / 4

def firstAcceptedB (s a : Nat) : Nat :=
  100 - s + 4 * skippedB s a

-- Here U = 1/200, so h_3 = 2*b/199 and u_3 = 199*a/(200*b).
-- The u_3 guard is monotone in b. Once a <= b, r = min(a,b)/100
-- equals a/100 throughout the accepted suffix. In the last branch,
-- the denominator S + r^2/a_k is then (s+a)/100 > 1.
def gridRatio (s a : Nat) : Fraction :=
  if s + a ≤ 125 then
    ⟨s + a, 200⟩
  else if 80 ≤ s then
    ⟨50, s⟩
  else
    ⟨s * a + (100 - s) * (100 - s), 200 * a⟩

def gridCellCheck (s a : Nat) : Bool :=
  if 100 ≤ s + a then
    let b := firstAcceptedB s a
    let ratio := gridRatio s a
    decide (2 ≤ 100 - s) &&
    decide (b ≤ 119) &&
    ((skippedB s a == 0) || decide (200 * (b - 4) < 199 * a)) &&
    decide (199 * a ≤ 200 * b) &&
    decide (a ≤ b) &&
    -- h_1 = h_2 = 2*s, so the height guard holds even at b = 119.
    decide (119 ≤ 199 * s) &&
    valid ratio &&
    fracLe ratio targetRatio
  else
    true

def gridBoundsChecker : Bool :=
  gridS.all (fun s => gridA.all (fun a => gridCellCheck s a))

theorem grid_bounds_verified : gridBoundsChecker = true := by decide +kernel

def gridCellCount (s a : Nat) : Nat :=
  if 100 ≤ s + a then (119 - firstAcceptedB s a) / 4 + 1 else 0

def gridCount : Nat :=
  gridS.foldl
    (fun total s => gridA.foldl (fun count a => count + gridCellCount s a) total)
    0

def gridSizeAndMaximumChecker : Bool :=
  let s := 80
  let a := 46
  let b := 48
  decide (1000 < gridCount) &&
  gridS.contains s &&
  gridA.contains a &&
  decide (100 ≤ s + a) &&
  (firstAcceptedB s a == b) &&
  gridCellCheck s a &&
  fracEq (gridRatio s a) targetRatio

theorem grid_size_and_maximum_verified : gridSizeAndMaximumChecker = true := by
  decide +kernel

end C2

end

#print axioms C2.witness_verified
#print axioms C2.extension_identity_verified
#print axioms C2.regime_2d_identity_verified
#print axioms C2.benchmark_verified
#print axioms C2.grid_bounds_verified
#print axioms C2.grid_size_and_maximum_verified

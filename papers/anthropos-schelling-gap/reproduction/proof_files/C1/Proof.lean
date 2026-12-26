-- CLAIM: "C1 (REPORTED)"
-- PROVES: For five literal normalized affine instances, the checkers certify
-- the prescribed branch and floors, all finite Nash welfare cases, the exact
-- affine lift costs, and the 5/8 budget. They also check an above-peak lift,
-- two quadratic-program certificates for the literal two-site witness, and
-- rational bounds for the comparison with the reported GVZ constant.
-- DOES NOT PROVE: The universal claim for arbitrary n, utilities, or epsilon,
-- the modelling steps connecting Nash equilibria and integrals to the finite
-- arithmetic, or a global lower bound on investment cost.

noncomputable section

namespace C1

structure Fraction where
  num : Nat
  den : Nat

def Fraction.same (x y : Fraction) : Bool :=
  x.num * y.den == y.num * x.den

def Fraction.atMost (x y : Fraction) : Bool :=
  decide (x.num * y.den ≤ y.num * x.den)

def Fraction.add (x y : Fraction) : Fraction :=
  ⟨x.num * y.den + y.num * x.den, x.den * y.den⟩

structure Site where
  cap : Nat
  height : Nat
  low : Nat
  peakAtFull : Bool

def Site.area (s : Site) : Nat :=
  s.cap * s.height

def Site.fullValue (s : Site) : Nat :=
  if s.peakAtFull then s.height else s.low

-- The utilities interpolate between low and height across each site's capacity.
structure Profile where
  population : Nat
  heightScale : Nat
  sites : List Site

def Profile.scale (p : Profile) : Nat :=
  p.population * p.heightScale

def capacities (sites : List Site) : Nat :=
  sites.foldl (fun acc s => acc + s.cap) 0

def areas (sites : List Site) : Nat :=
  sites.foldl (fun acc s => acc + s.area) 0

def sortedHeights : List Site → Bool
  | [] => true
  | s :: rest =>
    rest.all (fun t => decide (t.height ≤ s.height)) && sortedHeights rest

def greedyValue : List Site → Nat → Nat
  | [], _ => 0
  | s :: rest, remaining =>
    let used := min s.cap remaining
    used * s.height + greedyValue rest (remaining - used)

def greedyAttainsHeights : List Site → Nat → Bool
  | [], remaining => remaining == 0
  | s :: rest, remaining =>
    let used := min s.cap remaining
    (used == 0 || s.low == s.height || (s.peakAtFull && used == s.cap)) &&
      greedyAttainsHeights rest (remaining - used)

def checkProfile (p : Profile) : Bool :=
  let totalCap := capacities p.sites
  let greedy := greedyValue p.sites p.population
  decide (0 < p.population) &&
  decide (0 < p.heightScale) &&
  p.sites.all (fun s =>
    decide (0 < s.cap) && decide (s.cap ≤ p.population) &&
      decide (s.low ≤ s.height)) &&
  decide (p.population ≤ totalCap) &&
  sortedHeights p.sites &&
  decide (p.scale ≤ greedy) &&
  (if totalCap == p.population then
    p.sites.foldl (fun acc s => acc + s.cap * s.fullValue) 0 == p.scale
  else
    greedy == p.scale && greedyAttainsHeights p.sites p.population)

inductive Branch where
  | single
  | uniform
  | prefixOnly
  | weighted
  | clamped

structure Sample where
  profile : Profile
  epsilon : Fraction
  branch : Branch
  pivot : Nat
  firstCoeff : Fraction
  lastCoeff : Fraction
  exactCost : Fraction

-- The target is measured in height units. The cost is in normalized welfare units.
def target (epsilon : Fraction) (s : Site) (coeff : Fraction) : Fraction :=
  ⟨epsilon.num * coeff.num * s.height, epsilon.den * coeff.den⟩

def affineLiftCost (p : Profile) (s : Site) (tau : Fraction) : Fraction :=
  if tau.num ≤ tau.den * s.low then
    ⟨0, 1⟩
  else if tau.den * s.height ≤ tau.num then
    ⟨s.cap * (2 * tau.num - tau.den * (s.height + s.low)),
      2 * p.scale * tau.den⟩
  else
    ⟨s.cap * (tau.num - tau.den * s.low) ^ 2,
      2 * p.scale * (s.height - s.low) * tau.den ^ 2⟩

def quadraticLiftBound (p : Profile) (s : Site) (tau : Fraction) : Fraction :=
  ⟨s.cap * tau.num ^ 2, 2 * p.scale * s.height * tau.den ^ 2⟩

def checkCosts (w : Sample) (upgrades : List (Site × Fraction)) : Bool :=
  let lifts := upgrades.map fun (s, coeff) =>
    (s, target w.epsilon s coeff)
  let costs := lifts.map fun (s, tau) => affineLiftCost w.profile s tau
  let total := costs.foldl Fraction.add ⟨0, 1⟩
  costs.all (fun c => decide (0 < c.den)) &&
  lifts.all (fun (s, tau) =>
    let cost := affineLiftCost w.profile s tau
    if s.height == 0 then
      tau.num == 0 && cost.num == 0
    else
      cost.atMost (quadraticLiftBound w.profile s tau)) &&
  total.same w.exactCost &&
  total.atMost ⟨5 * w.epsilon.num ^ 2, 8 * w.epsilon.den ^ 2⟩

-- One local inequality for each possible first non-full site of the prefix.
-- The bound is divided by epsilon and expressed in units of p.scale.
def checkFirstNonFull (scale : Nat) (coeff : Fraction) :
    List Site → Nat → Nat → Bool
  | [], _, _ => true
  | s :: rest, remaining, filledArea =>
    decide (s.cap ≤ remaining) &&
    decide (coeff.den * scale ≤ coeff.num * (filledArea + remaining * s.height)) &&
    checkFirstNonFull scale coeff rest (remaining - s.cap) (filledArea + s.area)

def checkQuadraticBudget (scale preArea lastArea : Nat)
    (c₁ c₂ : Fraction) : Bool :=
  decide
    (4 * (preArea * c₁.num ^ 2 * c₂.den ^ 2 + lastArea * c₂.num ^ 2 * c₁.den ^ 2)
      ≤ 5 * scale * c₁.den ^ 2 * c₂.den ^ 2)

def checkSingle (w : Sample) : Bool :=
  let p := w.profile
  match p.sites.drop w.pivot with
  | [] => false
  | s :: _ =>
    p.sites.all (fun t => decide (t.area ≤ s.area)) &&
    decide (4 * p.scale ≤ 5 * s.area) &&
    w.firstCoeff.same ⟨p.scale, s.area⟩ &&
    w.lastCoeff.same ⟨0, 1⟩ &&
    decide (p.scale * w.firstCoeff.den ≤ s.area * w.firstCoeff.num) &&
    checkQuadraticBudget p.scale s.area 0 w.firstCoeff w.lastCoeff &&
    checkCosts w [(s, w.firstCoeff)]

def checkPrefixCoeffs (w : Sample) (preArea lastArea r : Nat) : Bool :=
  let scale := w.profile.scale
  let sumArea := preArea + lastArea
  let denomNum := preArea * lastArea + r ^ 2
  let denomDen := scale * lastArea
  let pastUniform := decide (5 * scale < 4 * sumArea)
  let belowPrefix := decide (5 * preArea < 4 * scale)
  match w.branch with
  | .single => false
  | .uniform =>
    decide (4 * sumArea ≤ 5 * scale) &&
    w.firstCoeff.same ⟨1, 1⟩ &&
    w.lastCoeff.same ⟨1, 1⟩
  | .prefixOnly =>
    pastUniform && decide (4 * scale ≤ 5 * preArea) &&
    w.firstCoeff.same ⟨scale, preArea⟩ &&
    w.lastCoeff.same ⟨0, 1⟩
  | .weighted =>
    pastUniform && belowPrefix && decide (denomNum ≤ denomDen) &&
    w.firstCoeff.same ⟨denomDen, denomNum⟩ &&
    w.lastCoeff.same ⟨scale * r, denomNum⟩
  | .clamped =>
    pastUniform && belowPrefix && decide (denomDen < denomNum) &&
    w.firstCoeff.same ⟨1, 1⟩ &&
    w.lastCoeff.same ⟨scale - preArea, r⟩

def checkPrefix (w : Sample) : Bool :=
  let p := w.profile
  let pre := p.sites.take w.pivot
  match p.sites.drop w.pivot with
  | [] => false
  | last :: _ =>
    let used := capacities pre
    let preArea := areas pre
    let r := min last.area ((p.population - used) * last.height)
    let c₁ := w.firstCoeff
    let c₂ := w.lastCoeff
    p.sites.all (fun s => decide (5 * s.area < 4 * p.scale)) &&
    decide (0 < preArea) &&
    decide (preArea < p.scale) &&
    decide (p.scale ≤ preArea + last.area) &&
    decide (used < p.population) &&
    decide (p.scale - preArea ≤ r) &&
    checkPrefixCoeffs w preArea last.area r &&
    (⟨1, 1⟩ : Fraction).atMost c₁ &&
    c₂.atMost c₁ &&
    checkFirstNonFull p.scale c₁ pre p.population 0 &&
    -- A full prefix leaves at least c₂ times r in either boundary-site case.
    decide (p.scale * c₁.den * c₂.den ≤
      c₁.num * preArea * c₂.den + c₂.num * r * c₁.den) &&
    checkQuadraticBudget p.scale preArea last.area c₁ c₂ &&
    checkCosts w ((pre.map fun s => (s, c₁)) ++ [(last, c₂)])

def checkPolicy (w : Sample) : Bool :=
  checkProfile w.profile &&
  decide (0 < w.epsilon.num) &&
  decide (w.epsilon.num ≤ w.epsilon.den) &&
  decide (0 < w.firstCoeff.den) &&
  decide (0 < w.lastCoeff.den) &&
  decide (0 < w.exactCost.den) &&
  (match w.branch with
   | .single => checkSingle w
   | _ => checkPrefix w)

def singleSample : Sample :=
  ⟨⟨2, 5, [⟨1, 8, 0, true⟩, ⟨2, 2, 2, false⟩]⟩,
    ⟨1, 1⟩, .single, 0, ⟨5, 4⟩, ⟨0, 1⟩, ⟨3, 5⟩⟩

def uniformSample : Sample :=
  ⟨⟨4, 5, [⟨2, 5, 5, false⟩, ⟨3, 5, 5, false⟩]⟩,
    ⟨1, 1⟩, .uniform, 1, ⟨1, 1⟩, ⟨1, 1⟩, ⟨0, 1⟩⟩

def prefixSample : Sample :=
  ⟨⟨5, 10, [⟨2, 10, 0, true⟩, ⟨2, 10, 0, true⟩, ⟨3, 10, 10, false⟩]⟩,
    ⟨3, 4⟩, .prefixOnly, 2, ⟨5, 4⟩, ⟨0, 1⟩, ⟨45, 128⟩⟩

def weightedSample : Sample :=
  ⟨⟨2, 50, [⟨1, 61, 0, true⟩, ⟨2, 39, 39, false⟩]⟩,
    ⟨1, 1⟩, .weighted, 1, ⟨200, 161⟩, ⟨100, 161⟩, ⟨14579, 32200⟩⟩

def clampedSample : Sample :=
  ⟨⟨2, 10, [⟨1, 14, 10, false⟩, ⟨1, 13, 10, false⟩]⟩,
    ⟨1, 1⟩, .clamped, 1, ⟨1, 1⟩, ⟨6, 13⟩, ⟨1, 10⟩⟩

def checkAbovePeak : Bool :=
  let w := singleSample
  match w.profile.sites.drop w.pivot with
  | [] => false
  | s :: _ =>
    let tau := target w.epsilon s w.firstCoeff
    let peak := tau.den * s.height
    let cost := affineLiftCost w.profile s tau
    let bound := quadraticLiftBound w.profile s tau
    decide (5 * w.epsilon.den ^ 2 < (2 * w.epsilon.num + w.epsilon.den) ^ 2) &&
    decide (peak < tau.num) &&
    cost.same ⟨3, 5⟩ &&
    bound.same ⟨5, 8⟩ &&
    cost.atMost bound &&
    (2 * peak * tau.num + (tau.num - peak) ^ 2 == tau.num ^ 2 + peak ^ 2)

def constantWitness : Profile :=
  ⟨2, 5, [⟨1, 6, 6, false⟩, ⟨2, 4, 4, false⟩]⟩

-- X and Y are twice the two floors divided by epsilon.
-- The quadratic cost ratio is (5/96) * (X^2 + 3*Y^2).
structure SquareCertificate where
  pointX : Nat
  pointY : Nat
  linearX : Nat
  linearY : Nat
  rhs : Nat
  multiplier : Nat

def firstOrderCertificate : SquareCertificate :=
  ⟨3, 1, 1, 1, 4, 6⟩

def secondOrderCertificate : SquareCertificate :=
  ⟨0, 2, 0, 1, 2, 12⟩

-- The checks match coefficients of
-- X^2 + 3*Y^2 - 12 =
-- (X - pointX)^2 + 3*(Y - pointY)^2 +
-- multiplier * (linearX*X + linearY*Y - rhs).
-- Each ordering uses its own binding linear welfare constraint.
def checkSquare (firstOrder : Bool) (c : SquareCertificate) : Bool :=
  (if firstOrder then
    c.linearX == 1 && c.linearY == 1 && c.rhs == 4 &&
    decide (c.pointY ≤ c.pointX) && decide (2 ≤ c.pointX)
  else
    c.linearX == 0 && c.linearY == 1 && c.rhs == 2 &&
    decide (c.pointX ≤ c.pointY)) &&
  (c.linearX * c.pointX + c.linearY * c.pointY == c.rhs) &&
  (2 * c.pointX == c.multiplier * c.linearX) &&
  (6 * c.pointY == c.multiplier * c.linearY) &&
  (c.pointX ^ 2 + 3 * c.pointY ^ 2 == 12) &&
  (12 + c.pointX ^ 2 + 3 * c.pointY ^ 2 == c.multiplier * c.rhs)

def checkConstantWitness : Bool :=
  let p := constantWitness
  checkProfile p &&
  (match p.sites with
   | [first, second] =>
     first.low == first.height && second.low == second.height &&
     2 * first.cap == p.population && second.cap == p.population &&
     decide (second.height < first.height) &&
     (first.area + (p.population - first.cap) * second.height == p.scale) &&
     (first.cap * p.heightScale * 96 == 5 * 8 * p.population * first.height) &&
     (second.cap * p.heightScale * 96 == 15 * 8 * p.population * second.height) &&
     (5 * 12 * 8 == 5 * 96) &&
     checkSquare true firstOrderCertificate &&
     checkSquare false secondOrderCertificate
   | _ => false)

-- The relative reduction is (13 - 5*sqrt(5))/8.
-- The rounding interval for 22.75 percent is (4549/20000, 4551/20000).
def checkComparison : Bool :=
  let scale : Nat := 1000000
  let lower : Nat := 2236067
  let upper : Nat := 2236068
  decide (lower ^ 2 < 5 * scale ^ 2) &&
  decide (5 * scale ^ 2 < upper ^ 2) &&
  decide (5 * scale < 2 * (scale + lower)) &&
  decide (5 * upper < 13 * scale) &&
  decide (8 * scale * 4549 < 20000 * (13 * scale - 5 * upper)) &&
  decide (20000 * (13 * scale - 5 * lower) < 8 * scale * 4551)

theorem single_checked : checkPolicy singleSample = true := by decide +kernel
theorem uniform_checked : checkPolicy uniformSample = true := by decide +kernel
theorem prefix_checked : checkPolicy prefixSample = true := by decide +kernel
theorem weighted_checked : checkPolicy weightedSample = true := by decide +kernel
theorem clamped_checked : checkPolicy clampedSample = true := by decide +kernel
theorem above_peak_checked : checkAbovePeak = true := by decide +kernel
theorem constant_witness_checked : checkConstantWitness = true := by decide +kernel
theorem comparison_checked : checkComparison = true := by decide +kernel

end C1

end

#print axioms C1.single_checked
#print axioms C1.uniform_checked
#print axioms C1.prefix_checked
#print axioms C1.weighted_checked
#print axioms C1.clamped_checked
#print axioms C1.above_peak_checked
#print axioms C1.constant_witness_checked
#print axioms C1.comparison_checked

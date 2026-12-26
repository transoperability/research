-- CLAIM: "C2 (WITNESS_VERIFIED)"
-- PROVES: The summary has exactly one cell for each of the 36 benchmark
-- keys and reports 20 trials per cell, giving a reported total of 720.
-- At L/W = 0.5 and n = 20 the recorded order-only t1 medians are 60.0 yr
-- for Thera and 133.5 yr for Hallstatt. For n in {5, 10, 20} the recorded
-- known-span median at L/W = 2 is at most 5 yr above that at L/W = 0.5.
-- Across all 12 endpoint comparisons, nine medians strictly decrease.
-- Thera at n = 3 and Hallstatt at n = 10 increase, and Hallstatt at n = 20
-- is equal. The witness dates are increasing and inside their nominal
-- windows, with the claimed spans and shifts. Their recorded A scores are
-- zero and their recorded B scores are 1.547025 and 3.674661, both within
-- epsilon = 4 and rounding to 1.547 and 3.675. Thera reaches W/4 exactly.
-- The specified Hallstatt shift has magnitude 60 yr, 40 yr short of W/4.
-- DOES NOT PROVE: Execution of the 720 trials, the actual trial optima or
-- medians, or the scores recomputed from official IntCal20. The supplied
-- material contains no trial observations, DP tables, or calibration knots.
-- The evidence checkers below take those inputs explicitly. Calibration
-- provenance, RNG replay, the modelling step, general n, and hand-proof
-- arguments are outside these theorems.

noncomputable section

namespace C2

inductive Plateau where
  | thera
  | hallstatt
  | hallstattCore
  deriving BEq

inductive SpanRatio where
  | half
  | one
  | two
  deriving BEq

def plateauWidth : Plateau → Nat
  | .thera => 80
  | .hallstatt => 400
  | .hallstattCore => 150

def plateauMidpointBP : Plateau → Nat
  | .thera => 3530
  | .hallstatt => 2550
  | .hallstattCore => 2480

def twiceRatio : SpanRatio → Nat
  | .half => 1
  | .one => 2
  | .two => 4

def sigmaMeas : Nat := 20
def epsilonChi2 : Nat := 4
def runsPerCell : Nat := 20

structure Cell where
  plateau : Plateau
  width : Nat
  ratio : SpanRatio
  span : Nat
  n : Nat
  freeOrderT1Twice : Nat
  freeOrderMidTwice : Nat
  knownSpanTwice : Nat

-- Each row gives plateau, W, L/W, L, n, then the three medians in half-years.
def cells : List Cell :=
  [ ⟨.thera, 80, .half, 40, 3, 194, 174, 121⟩
  , ⟨.thera, 80, .half, 40, 5, 186, 154, 94⟩
  , ⟨.thera, 80, .half, 40, 10, 169, 134, 73⟩
  , ⟨.thera, 80, .half, 40, 20, 120, 105, 56⟩
  , ⟨.thera, 80, .one, 80, 3, 201, 195, 90⟩
  , ⟨.thera, 80, .one, 80, 5, 206, 168, 58⟩
  , ⟨.thera, 80, .one, 80, 10, 174, 139, 32⟩
  , ⟨.thera, 80, .one, 80, 20, 134, 114, 23⟩
  , ⟨.thera, 80, .two, 160, 3, 166, 219, 135⟩
  , ⟨.thera, 80, .two, 160, 5, 164, 200, 49⟩
  , ⟨.thera, 80, .two, 160, 10, 165, 154, 30⟩
  , ⟨.thera, 80, .two, 160, 20, 158, 140, 18⟩
  , ⟨.hallstatt, 400, .half, 200, 3, 562, 404, 186⟩
  , ⟨.hallstatt, 400, .half, 200, 5, 514, 304, 102⟩
  , ⟨.hallstatt, 400, .half, 200, 10, 500, 287, 28⟩
  , ⟨.hallstatt, 400, .half, 200, 20, 267, 188, 16⟩
  , ⟨.hallstatt, 400, .one, 400, 3, 41, 460, 28⟩
  , ⟨.hallstatt, 400, .one, 400, 5, 42, 405, 28⟩
  , ⟨.hallstatt, 400, .one, 400, 10, 40, 382, 19⟩
  , ⟨.hallstatt, 400, .one, 400, 20, 40, 210, 16⟩
  , ⟨.hallstatt, 400, .two, 800, 3, 375, 460, 82⟩
  , ⟨.hallstatt, 400, .two, 800, 5, 373, 462, 24⟩
  , ⟨.hallstatt, 400, .two, 800, 10, 372, 417, 33⟩
  , ⟨.hallstatt, 400, .two, 800, 20, 263, 401, 16⟩
  , ⟨.hallstattCore, 150, .half, 75, 3, 626, 657, 416⟩
  , ⟨.hallstattCore, 150, .half, 75, 5, 614, 641, 88⟩
  , ⟨.hallstattCore, 150, .half, 75, 10, 274, 594, 33⟩
  , ⟨.hallstattCore, 150, .half, 75, 20, 245, 460, 21⟩
  , ⟨.hallstattCore, 150, .one, 150, 3, 626, 666, 164⟩
  , ⟨.hallstattCore, 150, .one, 150, 5, 565, 660, 124⟩
  , ⟨.hallstattCore, 150, .one, 150, 10, 271, 626, 66⟩
  , ⟨.hallstattCore, 150, .one, 150, 20, 229, 470, 26⟩
  , ⟨.hallstattCore, 150, .two, 300, 3, 324, 667, 247⟩
  , ⟨.hallstattCore, 150, .two, 300, 5, 322, 650, 52⟩
  , ⟨.hallstattCore, 150, .two, 300, 10, 321, 480, 26⟩
  , ⟨.hallstattCore, 150, .two, 300, 20, 322, 478, 16⟩
  ]

def plateaus : List Plateau := [.thera, .hallstatt, .hallstattCore]
def ratios : List SpanRatio := [.half, .one, .two]
def sampleSizes : List Nat := [3, 5, 10, 20]

def expectedCellKeys : List (Plateau × SpanRatio × Nat) :=
  plateaus.flatMap fun plateau =>
    ratios.flatMap fun ratio =>
      sampleSizes.map fun n => (plateau, ratio, n)

def benchmarkTableCheck : Bool :=
  (sigmaMeas == 20) &&
  (epsilonChi2 == 4) &&
  (runsPerCell == 20) &&
  (cells.length == 36) &&
  (cells.length * runsPerCell == 720) &&
  (cells.map (fun cell => (cell.plateau, cell.ratio, cell.n)) == expectedCellKeys) &&
  cells.all (fun cell =>
    (cell.width == plateauWidth cell.plateau) &&
    (2 * cell.span == twiceRatio cell.ratio * cell.width))

def distinct [BEq α] : List α → Bool
  | [] => true
  | key :: rest => !(rest.any (fun other => key == other)) && distinct rest

def benchmarkKeysCheck : Bool :=
  distinct (cells.map (fun cell => (cell.plateau, cell.ratio, cell.n)))

def findCell (plateau : Plateau) (ratio : SpanRatio) (n : Nat) : Option Cell :=
  cells.find? fun cell =>
    (cell.plateau == plateau) && (cell.ratio == ratio) && (cell.n == n)

def halfSpanT1Check (plateau : Plateau) (expectedTwice : Nat) : Bool :=
  match findCell plateau .half 20 with
  | some cell => cell.freeOrderT1Twice == expectedTwice
  | none => false

def orderOnlySpreadCheck : Bool :=
  halfSpanT1Check .thera 120 && halfSpanT1Check .hallstatt 267

-- The Python assertion gives an upper bound with a five-year allowance.
def knownSpanComparisonCheck (plateau : Plateau) (n : Nat) : Bool :=
  match findCell plateau .half n, findCell plateau .two n with
  | some halfSpan, some doubleSpan =>
      decide (doubleSpan.knownSpanTwice ≤ halfSpan.knownSpanTwice + 10)
  | _, _ => false

def knownSpanCollapseCheck : Bool :=
  plateaus.all fun plateau =>
    ([5, 10, 20] : List Nat).all fun n => knownSpanComparisonCheck plateau n

inductive MedianChange where
  | decreases
  | equal
  | increases
  deriving BEq

def knownSpanChange (plateau : Plateau) (n : Nat) : Option MedianChange :=
  match findCell plateau .half n, findCell plateau .two n with
  | some halfSpan, some doubleSpan =>
      if doubleSpan.knownSpanTwice < halfSpan.knownSpanTwice then
        some .decreases
      else if doubleSpan.knownSpanTwice == halfSpan.knownSpanTwice then
        some .equal
      else
        some .increases
  | _, _ => none

-- Each line gives the changes from L/W = 0.5 to L/W = 2 for n = 3, 5, 10, 20.
def endpointComparisonCheck : Bool :=
  (plateaus.flatMap fun plateau => sampleSizes.map (knownSpanChange plateau)) ==
    [ some .increases, some .decreases, some .decreases, some .decreases
    , some .decreases, some .decreases, some .increases, some .equal
    , some .decreases, some .decreases, some .decreases, some .decreases
    ]

structure WitnessPair where
  plateau : Plateau
  span : Nat
  n : Nat
  shiftYr : Int
  sigma : Nat
  epsilon : Nat
  thetaA : List Nat
  thetaB : List Nat
  observations : List Nat
  chi2AMillionths : Nat
  chi2BMillionths : Nat

-- Calendar coordinates are in cal BP, observations in radiocarbon years BP,
-- and scores in millionths of one chi-squared unit.
def theraWitness : WitnessPair :=
  { plateau := .thera
    span := 40
    n := 10
    shiftYr := 20
    sigma := 20
    epsilon := 4
    thetaA := [3497, 3501, 3506, 3510, 3515, 3519, 3524, 3528, 3533, 3537]
    thetaB := [3517, 3521, 3526, 3530, 3535, 3539, 3544, 3548, 3553, 3557]
    observations := [3321, 3321, 3310, 3316, 3322, 3325, 3318, 3313, 3311, 3308]
    chi2AMillionths := 0
    chi2BMillionths := 1547025 }

def hallstattWitness : WitnessPair :=
  { plateau := .hallstatt
    span := 200
    n := 5
    shiftYr := -60
    sigma := 20
    epsilon := 4
    thetaA := [2433, 2483, 2533, 2583, 2633]
    thetaB := [2373, 2423, 2473, 2523, 2573]
    observations := [2428, 2431, 2488, 2495, 2494]
    chi2AMillionths := 0
    chi2BMillionths := 3674661 }

def strictlyIncreasing : List Nat → Bool
  | [] => true
  | first :: rest =>
      match rest with
      | [] => true
      | next :: _ => decide (first < next) && strictlyIncreasing rest

def hasSpan (dates : List Nat) (span : Nat) : Bool :=
  match dates, dates.reverse with
  | first :: _, last :: _ => first + span == last
  | _, _ => false

def inNominalPlateau (plateau : Plateau) (age : Nat) : Bool :=
  let midpoint := plateauMidpointBP plateau
  let width := plateauWidth plateau
  decide (2 * midpoint - width ≤ 2 * age) &&
  decide (2 * age ≤ 2 * midpoint + width)

def recordedPairCheck (witness : WitnessPair) : Bool :=
  (witness.sigma == sigmaMeas) &&
  (witness.epsilon == epsilonChi2) &&
  (2 * witness.span == plateauWidth witness.plateau) &&
  (witness.thetaA.length == witness.n) &&
  (witness.thetaB.length == witness.n) &&
  (witness.observations.length == witness.n) &&
  strictlyIncreasing witness.thetaA &&
  strictlyIncreasing witness.thetaB &&
  hasSpan witness.thetaA witness.span &&
  hasSpan witness.thetaB witness.span &&
  witness.thetaA.all (inNominalPlateau witness.plateau) &&
  witness.thetaB.all (inNominalPlateau witness.plateau) &&
  decide (witness.shiftYr ≠ 0) &&
  (witness.thetaB.map Int.ofNat ==
    witness.thetaA.map (fun age => Int.ofNat age + witness.shiftYr)) &&
  (witness.chi2AMillionths == 0) &&
  decide (witness.chi2BMillionths ≤ witness.epsilon * 1000000)

def witnessClaimCheck
    (witness : WitnessPair) (plateau : Plateau) (span n : Nat) (shift : Int)
    (scoreMillionths scoreThousandths : Nat) : Bool :=
  recordedPairCheck witness &&
  (witness.plateau == plateau) &&
  (witness.span == span) &&
  (witness.n == n) &&
  (witness.shiftYr == shift) &&
  (witness.chi2BMillionths == scoreMillionths) &&
  ((witness.chi2BMillionths + 500) / 1000 == scoreThousandths)

def shiftedWitnessesCheck : Bool :=
  witnessClaimCheck theraWitness .thera 40 10 20 1547025 1547 &&
  witnessClaimCheck hallstattWitness .hallstatt 200 5 (-60) 3674661 3675

def reachesQuarterWidth (witness : WitnessPair) : Bool :=
  decide (plateauWidth witness.plateau ≤ 4 * witness.shiftYr.natAbs)

def quarterWidthAuditCheck : Bool :=
  reachesQuarterWidth theraWitness && !(reachesQuarterWidth hallstattWitness)

def quarterWidthValuesCheck : Bool :=
  (plateauWidth theraWitness.plateau == 4 * theraWitness.shiftYr.natAbs) &&
  (plateauWidth hallstattWitness.plateau == 4 * 100) &&
  (hallstattWitness.shiftYr.natAbs + 40 == 100)

-- Calibration and trial evidence can be checked with exact rational
-- arithmetic. Curve means, curve uncertainties, and trial observations
-- use the same positive scale of integer units per radiocarbon year.

structure CurveKnot where
  age : Nat
  mean : Int
  uncertainty : Nat

structure CalibrationInput where
  scale : Nat
  knots : List CurveKnot

structure InterpolatedPoint where
  meanNumerator : Int
  uncertaintyNumerator : Nat
  denominator : Nat

def calibrationInputCheck (curve : CalibrationInput) : Bool :=
  decide (0 < curve.scale) &&
  strictlyIncreasing (curve.knots.map CurveKnot.age)

def knotsAt (age : Nat) : List CurveKnot → List CurveKnot
  | [] => []
  | knot :: rest =>
      match rest with
      | [] => [knot]
      | next :: _ =>
          if next.age ≤ age then knotsAt age rest else knot :: rest

def interpolateAtHead (age : Nat) : List CurveKnot → Option InterpolatedPoint
  | [] => none
  | left :: rest =>
      if age == left.age then
        some ⟨left.mean, left.uncertainty, 1⟩
      else
        match rest with
        | [] => none
        | right :: _ =>
            if left.age < age ∧ age < right.age then
              let leftWeight := right.age - age
              let rightWeight := age - left.age
              some ⟨Int.ofNat leftWeight * left.mean + Int.ofNat rightWeight * right.mean,
                    leftWeight * left.uncertainty + rightWeight * right.uncertainty,
                    right.age - left.age⟩
            else
              none

def calibrationAt (curve : CalibrationInput) (age : Nat) : Option InterpolatedPoint :=
  interpolateAtHead age (knotsAt age curve.knots)

def calibrationGrid (age : Nat) (knots : List CurveKnot) :
    Nat → Option (List InterpolatedPoint)
  | 0 => some []
  | count + 1 => do
      let nearby := knotsAt age knots
      let point ← interpolateAtHead age nearby
      let rest ← calibrationGrid (age + 1) nearby count
      pure (point :: rest)

def roundNearestEven (numerator denominator : Nat) : Nat :=
  let quotient := numerator / denominator
  let twiceRemainder := 2 * (numerator % denominator)
  if twiceRemainder < denominator then quotient
  else if denominator < twiceRemainder then quotient + 1
  else quotient + quotient % 2

-- The pair is the numerator and denominator of
-- (observation - mean)^2 / (sigma_meas^2 + curve_uncertainty^2).
def chi2Term (scale sigma : Nat) (observation : Int) (point : InterpolatedPoint) :
    Nat × Nat :=
  let residual :=
    (observation * Int.ofNat point.denominator - point.meanNumerator).natAbs
  let measurement := sigma * scale * point.denominator
  let uncertainty := point.uncertaintyNumerator
  (residual * residual, measurement * measurement + uncertainty * uncertainty)

def addFractions (a b : Nat × Nat) : Nat × Nat :=
  (a.1 * b.2 + b.1 * a.2, a.2 * b.2)

def placementScore (curve : CalibrationInput) (sigma : Nat)
    (dates observations : List Nat) : Option (Nat × Nat) := do
  if dates.length == observations.length then
    let points ← dates.mapM (calibrationAt curve)
    let terms := List.zipWith
      (fun point observation =>
        chi2Term curve.scale sigma (Int.ofNat (observation * curve.scale)) point)
      points observations
    pure (terms.foldl addFractions (0, 1))
  else
    none

def recomputedPairScoresCheck (curve : CalibrationInput) (witness : WitnessPair) : Bool :=
  recordedPairCheck witness &&
  (match placementScore curve witness.sigma witness.thetaA witness.observations,
         placementScore curve witness.sigma witness.thetaB witness.observations with
   | some scoreA, some scoreB =>
       (scoreA.1 == 0) &&
       (roundNearestEven (1000000 * scoreB.1) scoreB.2 == witness.chi2BMillionths) &&
       decide (scoreB.1 ≤ witness.epsilon * scoreB.2)
   | _, _ => false)

def calibrationWitnessesCheck (curve : CalibrationInput) : Bool :=
  calibrationInputCheck curve &&
  recomputedPairScoresCheck curve theraWitness &&
  recomputedPairScoresCheck curve hallstattWitness

structure TrialCertificate where
  index : Nat
  observations : List Int
  scoreScale : Nat
  costs : List (List Nat)
  forwardRows : List (List (Option Nat))
  backwardRows : List (List (Option Nat))

structure TrialSpreads where
  first : Nat
  middle : Nat
  fixedOffsets : Nat

-- Each cost is checked by cross multiplication against its exact local
-- chi-squared term. Scores in a trial share the same positive denominator.
def costRowCheck (curveScale scoreScale : Nat) (observation : Int)
    (points : List InterpolatedPoint) (costs : List Nat) : Bool :=
  (costs.length == points.length) &&
  (List.zipWith (fun point cost =>
    let term := chi2Term curveScale sigmaMeas observation point
    cost * term.2 == scoreScale * term.1) points costs).all id

def trialCostsCheck (curveScale n : Nat) (points : List InterpolatedPoint)
    (trial : TrialCertificate) : Bool :=
  decide (0 < trial.scoreScale) &&
  (trial.observations.length == n) &&
  (trial.costs.length == n) &&
  (List.zipWith (fun observation row =>
    costRowCheck curveScale trial.scoreScale observation points row)
    trial.observations trial.costs).all id

-- A missing score represents an infeasible placement at that grid position.
def minimumScore : Option Nat → Option Nat → Option Nat
  | none, other => other
  | score, none => score
  | some a, some b => some (min a b)

def exclusivePrefixMin (best : Option Nat) : List (Option Nat) → List (Option Nat)
  | [] => []
  | score :: rest => best :: exclusivePrefixMin (minimumScore best score) rest

def dpStep (costs : List Nat) (previous : List (Option Nat)) : List (Option Nat) :=
  List.zipWith
    (fun (cost : Nat) (score : Option Nat) => score.map (fun prior => cost + prior))
    costs (exclusivePrefixMin none previous)

def dpStepsCheck (previous : List (Option Nat)) :
    List (List Nat) → List (List (Option Nat)) → Bool
  | [], [] => true
  | costs :: restCosts, row :: restRows =>
      (row == dpStep costs previous) && dpStepsCheck row restCosts restRows
  | _, _ => false

def dpTableCheck (costs : List (List Nat)) (rows : List (List (Option Nat))) : Bool :=
  match costs, rows with
  | firstCosts :: restCosts, firstRow :: restRows =>
      (firstRow == firstCosts.map some) && dpStepsCheck firstRow restCosts restRows
  | _, _ => false

-- Reversing both axes gives the strict-order suffix recurrence.
def trialDPCheck (trial : TrialCertificate) : Bool :=
  dpTableCheck trial.costs trial.forwardRows &&
  dpTableCheck (trial.costs.reverse.map List.reverse)
    (trial.backwardRows.reverse.map List.reverse)

def middleProfile (costs : List Nat) (forward backward : List (Option Nat)) :
    List (Option Nat) :=
  let combined := List.zipWith
    (fun (left : Option Nat) (right : Option Nat) =>
      left.bind (fun a => right.map (fun b => a + b)))
    forward backward
  List.zipWith
    (fun (cost : Nat) (score : Option Nat) => score.map (fun sum => sum - cost))
    costs combined

def nominalOffsets (cell : Cell) : List Nat :=
  let intervals := cell.n - 1
  let startNumerator := (2 * plateauMidpointBP cell.plateau - cell.span) * intervals
  let dates := (List.range cell.n).map fun i =>
    roundNearestEven (startNumerator + 2 * i * cell.span) (2 * intervals)
  match dates with
  | [] => []
  | first :: _ => dates.map (fun age => age - first)

def fixedOffsetProfile (gridLength : Nat) (offsets : List Nat)
    (costs : List (List Nat)) : List (Option Nat) :=
  let starts := match offsets.reverse with
    | last :: _ => gridLength - last
    | [] => 0
  let totals := (List.zip offsets costs).foldl
    (fun (totals : List Nat) (entry : Nat × List Nat) =>
      List.zipWith Nat.add totals ((entry.2.drop entry.1).take starts))
    (List.replicate starts 0)
  totals.map some

def profileSpread (delta : Nat) (profile : List (Option Nat)) : Option Nat :=
  match profile.foldl minimumScore none with
  | none => none
  | some best =>
      let accepted := (List.zip (List.range profile.length) profile).filterMap
        (fun (entry : Nat × Option Nat) =>
          match entry.2 with
          | some score => if score ≤ best + delta then some entry.1 else none
          | none => none)
      match accepted, accepted.reverse with
      | first :: _, last :: _ => some (last - first)
      | _, _ => none

def checkedTrialSpreads (curveScale : Nat) (cell : Cell) (points : List InterpolatedPoint)
    (trial : TrialCertificate) : Option TrialSpreads := do
  if trialCostsCheck curveScale cell.n points trial && trialDPCheck trial then
    let middle := cell.n / 2
    let first ← trial.backwardRows[0]?
    let middleCosts ← trial.costs[middle]?
    let left ← trial.forwardRows[middle]?
    let right ← trial.backwardRows[middle]?
    let delta := epsilonChi2 * trial.scoreScale
    let firstSpread ← profileSpread delta first
    let middleSpread ← profileSpread delta (middleProfile middleCosts left right)
    let fixedSpread ← profileSpread delta
      (fixedOffsetProfile points.length (nominalOffsets cell) trial.costs)
    pure ⟨firstSpread, middleSpread, fixedSpread⟩
  else
    none

structure MedianCertificate where
  lower : Nat
  upper : Nat

def orderStatisticCheck (values : List Nat) (rank value : Nat) : Bool :=
  decide ((values.filter (fun x => decide (x < value))).length ≤ rank) &&
  decide (rank < (values.filter (fun x => decide (x ≤ value))).length)

def medianCheck (values : List Nat) (certificate : MedianCertificate)
    (expectedTwice : Nat) : Bool :=
  orderStatisticCheck values 9 certificate.lower &&
  orderStatisticCheck values 10 certificate.upper &&
  (certificate.lower + certificate.upper == expectedTwice)

structure CellCertificate where
  plateau : Plateau
  ratio : SpanRatio
  n : Nat
  trials : List TrialCertificate
  firstMedian : MedianCertificate
  middleMedian : MedianCertificate
  fixedOffsetMedian : MedianCertificate

def gridLower : Nat := 1800
def gridUpper : Nat := 4200

def benchmarkWindow (cell : Cell) (grid : List InterpolatedPoint) :
    List InterpolatedPoint :=
  let midpoint := plateauMidpointBP cell.plateau
  let lower := max gridLower (midpoint - 2 * cell.width)
  let upper := min gridUpper (midpoint + 2 * cell.width)
  (grid.drop (lower - gridLower)).take (upper - lower + 1)

def cellTrialCheck (curveScale : Nat) (grid : List InterpolatedPoint) (cell : Cell)
    (evidence : CellCertificate) : Bool :=
  (evidence.plateau == cell.plateau) &&
  (evidence.ratio == cell.ratio) &&
  (evidence.n == cell.n) &&
  (evidence.trials.map TrialCertificate.index == List.range runsPerCell) &&
  (match evidence.trials.mapM (checkedTrialSpreads curveScale cell (benchmarkWindow cell grid)) with
   | none => false
   | some spreads =>
       medianCheck (spreads.map TrialSpreads.first) evidence.firstMedian
         cell.freeOrderT1Twice &&
       medianCheck (spreads.map TrialSpreads.middle) evidence.middleMedian
         cell.freeOrderMidTwice &&
       medianCheck (spreads.map TrialSpreads.fixedOffsets) evidence.fixedOffsetMedian
         cell.knownSpanTwice)

-- Acceptance requires one certificate for each cell, with all 20 distinct
-- trial indices present and all three reported medians checked from the profiles.
def benchmarkTrialsCheck (curve : CalibrationInput) (evidence : List CellCertificate) : Bool :=
  benchmarkTableCheck &&
  calibrationInputCheck curve &&
  (evidence.length == cells.length) &&
  (match calibrationGrid gridLower curve.knots (gridUpper - gridLower + 1) with
   | none => false
   | some grid => (List.zipWith (cellTrialCheck curve.scale grid) cells evidence).all id)

theorem benchmark_table_verified : benchmarkTableCheck = true := by decide +kernel

theorem benchmark_keys_distinct : benchmarkKeysCheck = true := by decide +kernel

theorem order_only_spreads_verified : orderOnlySpreadCheck = true := by decide +kernel

theorem known_span_collapse_verified : knownSpanCollapseCheck = true := by decide +kernel

theorem known_span_endpoint_comparisons_verified : endpointComparisonCheck = true := by
  decide +kernel

theorem shifted_witnesses_verified : shiftedWitnessesCheck = true := by decide +kernel

theorem quarter_width_audit_verified : quarterWidthAuditCheck = true := by decide +kernel

theorem quarter_width_values_verified : quarterWidthValuesCheck = true := by decide +kernel

end C2

end

#print axioms C2.benchmark_table_verified
#print axioms C2.benchmark_keys_distinct
#print axioms C2.order_only_spreads_verified
#print axioms C2.known_span_collapse_verified
#print axioms C2.known_span_endpoint_comparisons_verified
#print axioms C2.shifted_witnesses_verified
#print axioms C2.quarter_width_audit_verified
#print axioms C2.quarter_width_values_verified

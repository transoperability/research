-- CLAIM: "C3 (WITNESS_VERIFIED)"
-- PROVES: The 28 listed Jury rows satisfy the exact coefficient, sign, and
-- boundary cancellation checks. The simultaneous Eq. (30) update from uniform
-- play and zero regret at lambda = 1/2 yields x^(2) = y^(2) = (2/5, 3/10, 3/10, 0).
-- PROVES: At T = 500000, the core Float replay satisfies the slope, last-window
-- gap, and regret-ratio bounds on all seven listed A1 multipliers, and the
-- slope and last-window gap separation on all five listed K(19, 11000)
-- multipliers. The replay checks each reported decimal within half a unit
-- at its displayed precision.
-- DOES NOT PROVE: The modelling step leading to the characteristic polynomial,
-- the Jury root criterion, stability outside the grid, asymptotic convergence
-- or regret laws, general n, or agreement across floating-point implementations.

namespace C3

noncomputable section

private abbrev Fraction := Nat × Nat

private structure JuryRow where
  lambda : Fraction
  relativeMu : Fraction
  mu : Fraction
  negPMinusOne : Fraction
  bMinus : Fraction
  bPlus : Fraction

private def juryLambdas : List Fraction :=
  [(1, 3), (1, 2), (3, 4), (1, 1), (3, 2), (2, 1), (5, 1)]

private def juryRelativeMus : List Fraction :=
  [(1, 4), (1, 2), (9, 10), (1, 1)]

private def juryRows : List JuryRow :=
  [ ⟨(1, 3), (1, 4), (9, 25), (3, 1), (33, 125), (1083, 625)⟩,
    ⟨(1, 3), (1, 2), (18, 25), (2, 1), (72, 125), (882, 625)⟩,
    ⟨(1, 3), (9, 10), (162, 125), (2, 5), (3672, 3125), (12242, 15625)⟩,
    ⟨(1, 3), (1, 1), (36, 25), (0, 1), (168, 125), (378, 625)⟩,
    ⟨(1, 2), (1, 4), (1, 4), (3, 1), (9, 32), (219, 128)⟩,
    ⟨(1, 2), (1, 2), (1, 2), (2, 1), (5, 8), (43, 32)⟩,
    ⟨(1, 2), (9, 10), (9, 10), (2, 5), (261, 200), (19, 32)⟩,
    ⟨(1, 2), (1, 1), (1, 1), (0, 1), (3, 2), (3, 8)⟩,
    ⟨(3, 4), (1, 4), (4, 25), (3, 1), (69, 250), (8539, 5000)⟩,
    ⟨(3, 4), (1, 2), (8, 25), (2, 1), (78, 125), (1639, 1250)⟩,
    ⟨(3, 4), (9, 10), (72, 125), (2, 5), (4158, 3125), (14359, 31250)⟩,
    ⟨(3, 4), (1, 1), (16, 25), (0, 1), (192, 125), (128, 625)⟩,
    ⟨(1, 1), (1, 4), (1, 9), (3, 1), (7, 27), (139, 81)⟩,
    ⟨(1, 1), (1, 2), (2, 9), (2, 1), (16, 27), (106, 81)⟩,
    ⟨(1, 1), (9, 10), (2, 5), (2, 5), (32, 25), (2, 5)⟩,
    ⟨(1, 1), (1, 1), (4, 9), (0, 1), (40, 27), (10, 81)⟩,
    ⟨(3, 2), (1, 4), (1, 16), (3, 1), (57, 256), (3559, 2048)⟩,
    ⟨(3, 2), (1, 2), (1, 8), (2, 1), (33, 64), (679, 512)⟩,
    ⟨(3, 2), (9, 10), (9, 40), (2, 5), (1809, 1600), (4567, 12800)⟩,
    ⟨(3, 2), (1, 1), (1, 4), (0, 1), (21, 16), (7, 128)⟩,
    ⟨(2, 1), (1, 4), (1, 25), (3, 1), (24, 125), (1098, 625)⟩,
    ⟨(2, 1), (1, 2), (2, 25), (2, 1), (56, 125), (842, 625)⟩,
    ⟨(2, 1), (9, 10), (18, 125), (2, 5), (3096, 3125), (5402, 15625)⟩,
    ⟨(2, 1), (1, 1), (4, 25), (0, 1), (144, 125), (18, 625)⟩,
    ⟨(5, 1), (1, 4), (1, 121), (3, 1), (135, 1331), (26547, 14641)⟩,
    ⟨(5, 1), (1, 2), (2, 121), (2, 1), (320, 1331), (20762, 14641)⟩,
    ⟨(5, 1), (9, 10), (18, 605), (2, 5), (720, 1331), (5162, 14641)⟩,
    ⟨(5, 1), (1, 1), (4, 121), (0, 1), (840, 1331), (42, 14641)⟩ ]

private def matchesFraction (numerator denominator : Int) (expected : Fraction) : Bool :=
  decide (0 < expected.2) &&
    (numerator * Int.ofNat expected.2 == Int.ofNat expected.1 * denominator)

private def juryRowCheck (row : JuryRow) : Bool :=
  let l := Int.ofNat row.lambda.1
  let m := Int.ofNat row.lambda.2
  let r := Int.ofNat row.relativeMu.1
  let s := Int.ofNat row.relativeMu.2
  let z := m + 2 * l
  let zSquared := z * z
  -- D is a common denominator for mu and the three cubic coefficients.
  let d := s * zSquared
  let mu := 4 * r * m * m
  let a2 := 4 * r * (m + l) * (m + l) - 2 * d
  let a1 := d - 8 * r * l * (m + l)
  let a0 := 4 * r * l * l
  let pOne := d + a2 + a1 + a0
  let negPMinusOne := d - a2 + a1 - a0
  let dSquared := d * d
  let b0 := dSquared - a0 * a0
  let b2 := a1 * d - a0 * a2
  let bMinus := b0 - b2
  let bPlus := b0 + b2
  decide (0 < m) && decide (0 < d) &&
    matchesFraction mu d row.mu &&
    (pOne == mu) && decide (0 < pOne) &&
    decide (0 ≤ a0) && decide (a0 < d) &&
    matchesFraction negPMinusOne d row.negPMinusOne &&
    matchesFraction bMinus dSquared row.bMinus &&
    matchesFraction bPlus dSquared row.bPlus &&
    decide (0 < bMinus) && decide (0 < bPlus) &&
    (if r < s then
      decide (0 < negPMinusOne)
    else
      (r == s) && (negPMinusOne == 0) &&
        (bPlus * (zSquared * zSquared) ==
          (2 * m + 8 * l) * m * m * m * dSquared))

def juryGridCheck : Bool :=
  let keys := juryRows.map (fun row => (row.lambda, row.relativeMu))
  let grid := juryLambdas.flatMap (fun lam => juryRelativeMus.map (fun f => (lam, f)))
  (keys == grid) && juryRows.all juryRowCheck

theorem jury_grid_verified : juryGridCheck = true := by decide +kernel

private structure Four (α : Type) where
  first : α
  second : α
  third : α
  fourth : α

private def Four.map {α β : Type} (f : α → β) (x : Four α) : Four β :=
  ⟨f x.first, f x.second, f x.third, f x.fourth⟩

private def sumFour (x : Four Int) : Int :=
  x.first + x.second + x.third + x.fourth

private def transposeFour (a : Four (Four Int)) : Four (Four Int) :=
  ⟨⟨a.first.first, a.second.first, a.third.first, a.fourth.first⟩,
   ⟨a.first.second, a.second.second, a.third.second, a.fourth.second⟩,
   ⟨a.first.third, a.second.third, a.third.third, a.fourth.third⟩,
   ⟨a.first.fourth, a.second.fourth, a.third.fourth, a.fourth.fourth⟩⟩

private def eq30 : Four (Four Int) :=
  ⟨⟨0, -1, 1, 4⟩, ⟨1, 0, -1, 3⟩, ⟨-1, 1, 0, 3⟩, ⟨-4, -3, -3, 0⟩⟩

private def stepTwoTarget : Four Fraction :=
  ⟨(2, 5), (3, 10), (3, 10), (0, 1)⟩

private def simPrediction (payoffNumerators : Four Int) : Four Int :=
  -- Uniform play gives payoff denominator 4 and deviation denominator 16.
  -- The zero-regret update and lambda = 1/2 give prediction denominator 32.
  let total := sumFour payoffNumerators
  Four.map (fun payoff =>
    let deviation := 4 * payoff - total
    let regret := max 0 deviation
    max 0 (2 * regret + deviation)) payoffNumerators

private def simTargetCheck (prediction : Four Int) : Bool :=
  let total := sumFour prediction
  decide (0 < total) &&
    matchesFraction prediction.first total stepTwoTarget.first &&
    matchesFraction prediction.second total stepTwoTarget.second &&
    matchesFraction prediction.third total stepTwoTarget.third &&
    matchesFraction prediction.fourth total stepTwoTarget.fourth

def simStepTwoCheck : Bool :=
  let rowPayoffs := Four.map sumFour eq30
  let columnPayoffs := Four.map (fun column => -(sumFour column)) (transposeFour eq30)
  simTargetCheck (simPrediction rowPayoffs) &&
    simTargetCheck (simPrediction columnPayoffs)

theorem sim_step_two_verified : simStepTwoCheck = true := by decide +kernel

end

private structure A1Row where
  lambdaHundredths : Nat
  gapTenMillionths : Nat
  slopeTenThousandths : Nat
  regretThousandths : Nat
  ratioTenThousandths : Nat

private def a1Rows : List A1Row :=
  [ ⟨50, 67, 10000, 29019, 10000⟩,
    ⟨100, 102, 10000, 43458, 14976⟩,
    ⟨150, 137, 10000, 57898, 19952⟩,
    ⟨200, 166, 10000, 72362, 24936⟩,
    ⟨250, 191, 10000, 86841, 29926⟩,
    ⟨300, 217, 10000, 101325, 34917⟩,
    ⟨500, 318, 10000, 159312, 54899⟩ ]

private structure K19Row where
  lambdaHundredths : Nat
  gapMillionths : Nat
  slopeTenThousandths : Nat
  lastMaxHundredThousandths : Nat
  regretHundredths : Nat

private def k19Rows : List K19Row :=
  [ ⟨1, 9186, 7776, 1179830, 567387⟩,
    ⟨50, 1841, 10000, 0, 157716⟩,
    ⟨100, 2271, 10000, 0, 193953⟩,
    ⟨200, 4827, 10000, 0, 366156⟩,
    ⟨500, 4327, 10000, 0, 338681⟩ ]

def dynamicsGridCheck : Bool :=
  (a1Rows.map (fun row => row.lambdaHundredths) == [50, 100, 150, 200, 250, 300, 500]) &&
    (k19Rows.map (fun row => row.lambdaHundredths) == [1, 50, 100, 200, 500])

theorem dynamics_grids_verified : dynamicsGridCheck = true := by decide +kernel

private structure Triple where
  first : Float
  second : Float
  third : Float

private structure Matrix where
  first : Triple
  second : Triple
  third : Triple

private def a1 : Matrix :=
  ⟨⟨2.0, -1.0, 12.0⟩, ⟨1.0, 0.0, -8.0⟩, ⟨-4.0, 4.0, 0.0⟩⟩

private def k19 : Matrix :=
  ⟨⟨-1.0, 0.0, 2.0⟩, ⟨19.0, -1.0, -19.0⟩, ⟨-19.0, 2.0, -19.0⟩⟩

private def unitWeights : Triple := ⟨1.0, 1.0, 1.0⟩
private def k19XWeights : Triple := ⟨11000.0, 1.0, 1.0⟩
private def k19YWeights : Triple := ⟨1.0, 11000.0, 1.0⟩
private def zeroTriple : Triple := ⟨0.0, 0.0, 0.0⟩

@[inline] private def sumTriple (x : Triple) : Float :=
  x.first + x.second + x.third

@[inline] private def dotTriple (x y : Triple) : Float :=
  x.first * y.first + x.second * y.second + x.third * y.third

@[inline] private def addTriple (x y : Triple) : Triple :=
  ⟨x.first + y.first, x.second + y.second, x.third + y.third⟩

@[inline] private def divideTriple (x : Triple) (d : Float) : Triple :=
  ⟨x.first / d, x.second / d, x.third / d⟩

@[inline] private def matrixVector (a : Matrix) (x : Triple) : Triple :=
  ⟨dotTriple a.first x, dotTriple a.second x, dotTriple a.third x⟩

private def transposeMatrix (a : Matrix) : Matrix :=
  ⟨⟨a.first.first, a.second.first, a.third.first⟩,
   ⟨a.first.second, a.second.second, a.third.second⟩,
   ⟨a.first.third, a.second.third, a.third.third⟩⟩

@[inline] private def floatMax (x y : Float) : Float :=
  if x < y then y else x

@[inline] private def floatMin (x y : Float) : Float :=
  if y < x then y else x

@[inline] private def maxTriple (x : Triple) : Float :=
  floatMax (floatMax x.first x.second) x.third

@[inline] private def minTriple (x : Triple) : Float :=
  floatMin (floatMin x.first x.second) x.third

@[inline] private def positivePart (x : Float) : Float :=
  floatMax 0.0 x

private def regretUpdate (payoff current regret weights fallback : Triple)
    (lam : Float) : Triple × Triple :=
  let baseline := dotTriple payoff current
  let d0 := payoff.first - baseline
  let d1 := payoff.second - baseline
  let d2 := payoff.third - baseline
  let r0 := positivePart (regret.first + d0)
  let r1 := positivePart (regret.second + d1)
  let r2 := positivePart (regret.third + d2)
  let weightedPrediction : Triple :=
    ⟨weights.first * positivePart (r0 + lam * d0),
     weights.second * positivePart (r1 + lam * d1),
     weights.third * positivePart (r2 + lam * d2)⟩
  let mass := sumTriple weightedPrediction
  let strategy := if 0.0 < mass then divideTriple weightedPrediction mass else fallback
  (⟨r0, r1, r2⟩, strategy)

private structure ReplayConfig where
  matrix : Matrix
  transpose : Matrix
  xWeights : Triple
  yWeights : Triple
  initialX : Triple
  initialY : Triple
  lambda : Float

private structure ReplayState where
  x : Triple
  y : Triple
  xRegret : Triple
  yRegret : Triple
  xSum : Triple
  ySum : Triple
  midGap : Float
  lastMax : Float

private def averageGap (cfg : ReplayConfig) (xSum ySum : Triple) (t : Float) : Float :=
  let x := divideTriple xSum t
  let y := divideTriple ySum t
  maxTriple (matrixVector cfg.matrix y) - minTriple (matrixVector cfg.transpose x)

private def replaySteps (cfg : ReplayConfig) : Nat → ReplayState → ReplayState
  | 0, state => state
  | remaining + 1, state =>
    -- The sums use x before its update and y after its update.
    let xSum := addTriple state.xSum state.x
    let columnValues := matrixVector cfg.transpose state.x
    let yPayoff : Triple := ⟨-columnValues.first, -columnValues.second, -columnValues.third⟩
    let (yRegret, y) :=
      regretUpdate yPayoff state.y state.yRegret cfg.yWeights cfg.initialY cfg.lambda
    let ySum := addTriple state.ySum y
    let xPayoff := matrixVector cfg.matrix y
    let (xRegret, x) :=
      regretUpdate xPayoff state.x state.xRegret cfg.xWeights cfg.initialX cfg.lambda
    let lastMax :=
      if remaining < 1000 then
        floatMax state.lastMax (maxTriple xPayoff - minTriple columnValues)
      else
        state.lastMax
    let midGap :=
      if remaining == 400000 then averageGap cfg xSum ySum 100000.0 else state.midGap
    replaySteps cfg remaining
      { x := x, y := y, xRegret := xRegret, yRegret := yRegret
        xSum := xSum, ySum := ySum, midGap := midGap, lastMax := lastMax }

private structure RunResult where
  endGap : Float
  slope : Float
  lastMax : Float
  terminalRegret : Float

private def runAlternating (a : Matrix) (xWeights yWeights : Triple) (lam : Float) :
    RunResult :=
  let x := divideTriple xWeights (sumTriple xWeights)
  let y := divideTriple yWeights (sumTriple yWeights)
  let cfg : ReplayConfig := ⟨a, transposeMatrix a, xWeights, yWeights, x, y, lam⟩
  let initial : ReplayState :=
    ⟨x, y, zeroTriple, zeroTriple, zeroTriple, zeroTriple, 0.0, 0.0⟩
  let state := replaySteps cfg 500000 initial
  let endGap := averageGap cfg state.xSum state.ySum 500000.0
  let ratio := floatMax endGap 1.0e-18 / floatMax state.midGap 1.0e-18
  let slope := -(Float.log ratio) / Float.log 5.0
  let terminalRegret :=
    state.xRegret.first + state.xRegret.second + state.xRegret.third +
      state.yRegret.first + state.yRegret.second + state.yRegret.third
  ⟨endGap, slope, state.lastMax, terminalRegret⟩

private def decimal (units : Nat) (scale : Float) : Float :=
  (@OfNat.ofNat Float units inferInstance) / scale

private def floatAbs (x : Float) : Float :=
  if x < 0.0 then -x else x

private def within (actual expected tolerance : Float) : Bool :=
  decide (floatAbs (actual - expected) < tolerance)

private def matchesDisplayed (actual : Float) (units : Nat) (scale : Float) : Bool :=
  within actual (decimal units scale) (0.5 / scale)

private def a1Run (row : A1Row) : RunResult :=
  runAlternating a1 unitWeights unitWeights (decimal row.lambdaHundredths 100.0)

private def a1RunCheck (row : A1Row) (result : RunResult) (baseline : Float) : Bool :=
  let lam := decimal row.lambdaHundredths 100.0
  let ratio := result.terminalRegret / baseline
  within result.slope 1.0 0.005 &&
    decide (result.lastMax < 0.0001) &&
    within ratio (lam + 0.5) 0.02 &&
    matchesDisplayed result.endGap row.gapTenMillionths 10000000.0 &&
    matchesDisplayed result.slope row.slopeTenThousandths 10000.0 &&
    matchesDisplayed result.terminalRegret row.regretThousandths 1000.0 &&
    matchesDisplayed ratio row.ratioTenThousandths 10000.0

def a1ReplayCheck : Bool :=
  match a1Rows with
  | [] => false
  | first :: rest =>
    let baselineRun := a1Run first
    let baseline := baselineRun.terminalRegret
    (first.lambdaHundredths == 50) && decide (0.0 < baseline) &&
      a1RunCheck first baselineRun baseline &&
      rest.all (fun row => a1RunCheck row (a1Run row) baseline)

private def k19RunCheck (row : K19Row) : Bool :=
  let lam := decimal row.lambdaHundredths 100.0
  let result := runAlternating k19 k19XWeights k19YWeights lam
  (if row.lambdaHundredths == 1 then
    decide (result.slope < 0.85) && decide (1.0 < result.lastMax)
  else
    decide (50 ≤ row.lambdaHundredths) &&
      decide (0.99 < result.slope) && decide (result.lastMax < 0.0001)) &&
    matchesDisplayed result.endGap row.gapMillionths 1000000.0 &&
    matchesDisplayed result.slope row.slopeTenThousandths 10000.0 &&
    matchesDisplayed result.lastMax row.lastMaxHundredThousandths 100000.0 &&
    matchesDisplayed result.terminalRegret row.regretHundredths 100.0

def k19ReplayCheck : Bool :=
  k19Rows.all k19RunCheck

set_option maxHeartbeats 0 in
-- NATIVE: The A1 replay uses core Float operations that do not reduce in the kernel.
theorem a1_replay_verified : a1ReplayCheck = true := by native_decide

set_option maxHeartbeats 0 in
-- NATIVE: The K(19, 11000) replay uses core Float operations that do not reduce in the kernel.
theorem k19_replay_verified : k19ReplayCheck = true := by native_decide

end C3

#print axioms C3.jury_grid_verified
#print axioms C3.sim_step_two_verified
#print axioms C3.dynamics_grids_verified
#print axioms C3.a1_replay_verified
#print axioms C3.k19_replay_verified

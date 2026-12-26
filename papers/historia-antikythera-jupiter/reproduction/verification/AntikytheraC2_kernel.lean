-- CLAIM: "C2 (WITNESS_VERIFIED)"
-- PROVES: For 1 ≤ Pi,Y < 1600, the five literal pair lists are exactly the
-- pairs with prime factors < 100 and |eps_y| < 0.01 for the stated periods.
-- Their counts are Mercury 17, Venus 17, Mars 14, Jupiter 15, and Saturn 19.
-- The common Saturn (427,442) and Mars (133,284) fixed gears are exactly
-- [14,21,28,35,42,49,56,63,70,84,98] with all gears in 12..99.
-- Among the 42 coprime Jupiter pairs with 1 ≤ Pi,Y < 5000 and the same
-- factor and error constraints, only (315,344) can share a year gear
-- with Mars at a common fixed gear. It can do so at each of the 11 gears.
-- DOES NOT PROVE: The historical or mechanical modelling assumptions,
-- the accuracy of the adopted periods, or claims beyond the stated bounds.

noncomputable section
namespace AntikytheraC2

set_option maxRecDepth 4096
set_option maxHeartbeats 0

abbrev PeriodPair := Nat × Nat

def interval (start count : Nat) : List Nat :=
  (List.range count).map (fun offset => start + offset)

def smallPrimes : List Nat :=
  [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
   43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

def primeTableCheck : Bool :=
  ((interval 2 98).filter (fun n =>
    (interval 2 (n - 2)).all (fun d => !(n % d == 0)))) == smallPrimes

theorem primes_below_100_checked : primeTableCheck = true := by decide +kernel

def strip (p : Nat) : Nat → Nat → Nat
  | 0, n => n
  | fuel + 1, n =>
      if n % p == 0 then strip p fuel (n / p) else n

-- Every input is positive and below 5000, so no prime exponent exceeds 12.
def smooth (n : Nat) : Bool :=
  smallPrimes.foldl (fun remaining p => strip p 12 remaining) n == 1

def euclid : Nat → Nat → Nat → Nat
  | 0, _, _ => 0
  | fuel + 1, a, b =>
      if b == 0 then a else euclid fuel b (a % b)

-- For inputs below 5000, 32 steps suffice. After an initial swap if needed,
-- every two nonterminal Euclidean steps more than halve the larger operand.
def gcd (a b : Nat) : Nat :=
  euclid 32 a b

def mercury : List PeriodPair :=
  [(145, 46), (290, 92), (435, 138), (539, 171), (580, 184),
   (684, 217), (725, 230), (870, 276), (1015, 322), (1078, 342),
   (1160, 368), (1305, 414), (1368, 434), (1450, 460), (1513, 480),
   (1554, 493), (1595, 506)]

def venus : List PeriodPair :=
  [(147, 235), (152, 243), (289, 462), (294, 470), (304, 486),
   (441, 705), (456, 729), (578, 924), (588, 940), (608, 972),
   (725, 1159), (735, 1175), (740, 1183), (760, 1215), (867, 1386),
   (882, 1410), (912, 1458)]

def mars : List PeriodPair :=
  [(133, 284), (170, 363), (207, 442), (266, 568), (340, 726),
   (377, 805), (399, 852), (414, 884), (510, 1089), (532, 1136),
   (584, 1247), (621, 1326), (665, 1420), (680, 1452)]

def jupiter : List PeriodPair :=
  [(315, 344), (391, 427), (630, 688), (782, 854), (847, 925),
   (869, 949), (880, 961), (923, 1008), (945, 1032), (1032, 1127),
   (1162, 1269), (1173, 1281), (1260, 1376), (1314, 1435), (1369, 1495)]

def saturn : List PeriodPair :=
  [(256, 265), (427, 442), (512, 530), (711, 736), (712, 737),
   (768, 795), (825, 854), (854, 884), (882, 913), (1024, 1060),
   (1166, 1207), (1280, 1325), (1281, 1326), (1394, 1443), (1395, 1444),
   (1422, 1472), (1424, 1474), (1536, 1590), (1537, 1591)]

def errorDenom : Nat := 36000 * 1000000

-- With period = periodMillionths / 1000000, the strict error condition is
-- 35999 * periodMillionths * Pi < errorDenom * Y
-- and errorDenom * Y < 36001 * periodMillionths * Pi.
-- The width test in pairTableCheck gives at most one integer Y per Pi.
-- The candidate below is the least integer above the strict lower endpoint.
def candidateAt (bound periodMillionths : Nat) (coprimeOnly : Bool)
    (pi : Nat) : Option PeriodPair :=
  let scaled := periodMillionths * pi
  let y := (35999 * scaled) / errorDenom + 1
  if decide (y < bound) &&
      decide (errorDenom * y < 36001 * scaled) &&
      (!coprimeOnly || gcd pi y == 1) &&
      smooth pi && smooth y then
    some (pi, y)
  else
    none

def pairBlockCheck (bound periodMillionths : Nat) (coprimeOnly : Bool)
    (rows : List PeriodPair) (block : Nat) : Bool :=
  let start := 1 + 64 * block
  let stop := min bound (start + 64)
  let actual :=
    (interval start (stop - start)).filterMap
      (candidateAt bound periodMillionths coprimeOnly)
  let expected := rows.filter (fun row =>
    decide (start ≤ row.1) && decide (row.1 < stop))
  actual == expected

def pairTableCheck (bound periodMillionths : Nat) (coprimeOnly : Bool)
    (expectedCount : Nat) (rows : List PeriodPair) : Bool :=
  decide (0 < periodMillionths) &&
  decide (2 * periodMillionths * (bound - 1) ≤ errorDenom) &&
  (rows.length == expectedCount) &&
  (rows.all (fun row => decide (1 ≤ row.1) && decide (row.1 < bound))) &&
  ((List.range ((bound - 1 + 63) / 64)).all
    (pairBlockCheck bound periodMillionths coprimeOnly rows))

theorem mercury_table_checked :
    pairTableCheck 1600 317246 false 17 mercury = true := by decide +kernel

theorem venus_table_checked :
    pairTableCheck 1600 1598654 false 17 venus = true := by decide +kernel

theorem mars_table_checked :
    pairTableCheck 1600 2135312 false 14 mars = true := by decide +kernel

theorem jupiter_table_checked :
    pairTableCheck 1600 1092066 false 15 jupiter = true := by decide +kernel

theorem saturn_table_checked :
    pairTableCheck 1600 1035141 false 19 saturn = true := by decide +kernel

def gears : List Nat := interval 12 88

def gearOK (teeth : Nat) : Bool :=
  decide (12 ≤ teeth) && decide (teeth ≤ 99)

def trainOK (pi y gf gs h k : Nat) : Bool :=
  gearOK gf && gearOK gs && gearOK h && gearOK k &&
  (gf * gs * y == pi * h * k)

-- For coprime Pi and Y, a train requires Pi to divide gf * gs.
-- Thus the complete list of possible gs consists of the in-range multiples
-- of Pi / gcd(Pi,gf). For each such gs, the year-gear product is forced.
def firstStages (pi gf : Nat) : List Nat :=
  let step := pi / gcd pi gf
  let firstIndex := 11 / step + 1
  (interval firstIndex (99 / step + 1 - firstIndex)).map
    (fun i => step * i)

def yearProduct (pi y gf gs : Nat) : Nat :=
  (gf * gs / pi) * y

def yearGearOK (product teeth : Nat) : Bool :=
  gearOK teeth && (product % teeth == 0) && gearOK (product / teeth)

def hasTrain (pi y gf : Nat) : Bool :=
  (firstStages pi gf).any (fun gs =>
    let product := yearProduct pi y gf gs
    gears.any (yearGearOK product))

def commonFixedGears : List Nat :=
  [14, 21, 28, 35, 42, 49, 56, 63, 70, 84, 98]

structure CommonRow where
  fixed : Nat
  saturnYearA : Nat
  saturnYearB : Nat
  marsInput : Nat
  sharedYear : Nat
  jupiterOtherYear : Nat
  marsYears : List Nat

-- Saturn's input gear is 61, Mars's other year gear is 71, and the
-- winning Jupiter pair's input gear is 45 in each of these certificates.
def commonRows : List CommonRow :=
  [⟨14, 26, 34, 38, 16, 43, [16, 24, 32, 40, 71]⟩,
   ⟨21, 26, 51, 19, 12, 86, [12, 24, 36, 48, 60, 71]⟩,
   ⟨28, 52, 34, 19, 16, 86, [16, 32, 48, 64, 71, 80]⟩,
   ⟨35, 34, 65, 19, 20, 86, [20, 40, 60, 71, 80]⟩,
   ⟨42, 51, 52, 19, 24, 86, [24, 48, 71, 72, 96]⟩,
   ⟨49, 34, 91, 19, 28, 86, [28, 56, 71, 84]⟩,
   ⟨56, 52, 68, 38, 64, 43, [32, 64, 71, 96]⟩,
   ⟨63, 51, 78, 19, 36, 86, [36, 71, 72]⟩,
   ⟨70, 65, 68, 19, 40, 86, [40, 71, 80]⟩,
   ⟨84, 68, 78, 19, 48, 86, [48, 71, 96]⟩,
   ⟨98, 68, 91, 19, 56, 86, [56, 71]⟩]

-- Outside the common list, the empty first-stage list certifies failure
-- for at least one planet, except at 77 and 91. At those two gears the
-- Saturn year pairs are checked using the forced year product.
def commonFixedCheck : Bool :=
  (gcd 133 284 == 1) &&
  (gcd 427 442 == 1) &&
  (commonFixedGears.length == 11) &&
  (commonRows.map CommonRow.fixed == commonFixedGears) &&
  (commonRows.all (fun row =>
    trainOK 427 442 row.fixed 61 row.saturnYearA row.saturnYearB &&
    trainOK 133 284 row.fixed row.marsInput row.sharedYear 71)) &&
  (gears.all (fun gf =>
    commonFixedGears.contains gf ||
    (firstStages 133 gf).isEmpty ||
    (firstStages 427 gf).isEmpty ||
    (([77, 91] : List Nat).contains gf && !(hasTrain 427 442 gf))))

theorem common_fixed_gears_checked : commonFixedCheck = true := by decide +kernel

def marsYearTableCheck : Bool :=
  commonRows.all (fun row =>
    let products := (firstStages 133 row.fixed).map (yearProduct 133 284 row.fixed)
    let actual := gears.filter (fun teeth =>
      products.any (fun product => yearGearOK product teeth))
    actual == row.marsYears)

theorem mars_year_gear_sets_checked : marsYearTableCheck = true := by decide +kernel

structure JupiterFailure where
  pair : PeriodPair
  stages : List (Nat × Nat)

-- Each stages list certifies the complete set of (gf,gs) satisfying
-- Pi ∣ gf * gs over the common fixed gears. An empty list rules out a train
-- immediately. Otherwise each listed stage forces a year product, and
-- every Mars year gear at that gf must fail the corresponding partner test.
def jupiterFailures : List JupiterFailure :=
  [⟨(391, 427), []⟩,
   ⟨(847, 925), []⟩,
   ⟨(869, 949), []⟩,
   ⟨(880, 961), [(70, 88)]⟩,
   ⟨(923, 1008), []⟩,
   ⟨(1032, 1127), [(84, 86)]⟩,
   ⟨(1162, 1269), [(14, 83), (28, 83), (42, 83), (56, 83),
                    (70, 83), (84, 83), (98, 83)]⟩,
   ⟨(1314, 1435), []⟩,
   ⟨(1369, 1495), []⟩,
   ⟨(1488, 1625), []⟩,
   ⟨(1705, 1862), []⟩,
   ⟨(2107, 2301), [(49, 43), (49, 86), (98, 43), (98, 86)]⟩,
   ⟨(2226, 2431), [(42, 53), (84, 53)]⟩,
   ⟨(2314, 2527), []⟩,
   ⟨(2378, 2597), []⟩,
   ⟨(2401, 2622), [(49, 49), (49, 98), (98, 49), (98, 98)]⟩,
   ⟨(2553, 2788), []⟩,
   ⟨(2596, 2835), []⟩,
   ⟨(2662, 2907), []⟩,
   ⟨(2813, 3072), []⟩,
   ⟨(2911, 3179), []⟩,
   ⟨(3008, 3285), []⟩,
   ⟨(3009, 3286), []⟩,
   ⟨(3160, 3451), []⟩,
   ⟨(3400, 3713), []⟩,
   ⟨(3596, 3927), []⟩,
   ⟨(3705, 4046), []⟩,
   ⟨(3834, 4187), []⟩,
   ⟨(3857, 4212), []⟩,
   ⟨(3944, 4307), []⟩,
   ⟨(4029, 4400), []⟩,
   ⟨(4096, 4473), []⟩,
   ⟨(4116, 4495), [(42, 98), (49, 84), (84, 49), (84, 98),
                    (98, 42), (98, 84)]⟩,
   ⟨(4160, 4543), []⟩,
   ⟨(4161, 4544), []⟩,
   ⟨(4268, 4661), []⟩,
   ⟨(4355, 4756), []⟩,
   ⟨(4356, 4757), []⟩,
   ⟨(4465, 4876), []⟩,
   ⟨(4485, 4898), []⟩,
   ⟨(4551, 4970), []⟩]

def jupiterWinner : PeriodPair := (315, 344)

def jupiterCandidates : List PeriodPair :=
  jupiterWinner :: jupiterFailures.map JupiterFailure.pair

theorem jupiter_candidate_list_checked :
    pairTableCheck 5000 1092066 true 42 jupiterCandidates = true := by decide +kernel

def failureCheck (row : JupiterFailure) : Bool :=
  let actual := commonFixedGears.flatMap (fun gf =>
    (firstStages row.pair.1 gf).map (fun gs => (gf, gs)))
  (actual == row.stages) &&
  (row.stages.all (fun stage =>
    let product := yearProduct row.pair.1 row.pair.2 stage.1 stage.2
    commonRows.any (fun common =>
      (common.fixed == stage.1) &&
      (common.marsYears.all (fun teeth => !(yearGearOK product teeth))))))

def jupiterFailuresCheck : Bool :=
  jupiterFailures.all failureCheck

theorem other_jupiter_candidates_excluded :
    jupiterFailuresCheck = true := by decide +kernel

def jupiterWinnerCheck : Bool :=
  commonRows.all (fun row =>
    trainOK jupiterWinner.1 jupiterWinner.2 row.fixed 45
      row.sharedYear row.jupiterOtherYear &&
    trainOK 133 284 row.fixed row.marsInput row.sharedYear 71)

theorem jupiter_winner_shares_at_all_common_gears :
    jupiterWinnerCheck = true := by decide +kernel

end AntikytheraC2
end

#print axioms AntikytheraC2.primes_below_100_checked
#print axioms AntikytheraC2.mercury_table_checked
#print axioms AntikytheraC2.venus_table_checked
#print axioms AntikytheraC2.mars_table_checked
#print axioms AntikytheraC2.jupiter_table_checked
#print axioms AntikytheraC2.saturn_table_checked
#print axioms AntikytheraC2.common_fixed_gears_checked
#print axioms AntikytheraC2.mars_year_gear_sets_checked
#print axioms AntikytheraC2.jupiter_candidate_list_checked
#print axioms AntikytheraC2.other_jupiter_candidates_excluded
#print axioms AntikytheraC2.jupiter_winner_shares_at_all_common_gears

-- CLAIM: "C1 (WITNESS_VERIFIED)"
-- PROVES: The listed 19 distinct sensors have aperture 66. Every integer
-- lag from 0 through 66 is realized before deletion and after deletion of
-- any one of the 17 interior sensors.
-- DOES NOT PROVE: Optimality, results for general sensor counts, or the
-- modelling step from physical sensors to integer difference coarrays.

noncomputable section

namespace C1

def sensorCount : Nat := 19

def aperture : Nat := 66

def sensors : List Nat :=
  [0, 1, 4, 5, 8, 9, 22, 24, 28, 38, 44, 53, 54, 55, 56, 63, 64, 65, 66]

-- Entry d gives two ordered sensor pairs for lag d. A pair may be
-- repeated if it uses only endpoint sensors.
def lagWitnesses : List ((Nat × Nat) × (Nat × Nat)) := [
  ((0, 0), (0, 0)),
  ((0, 1), (4, 5)),
  ((22, 24), (53, 55)),
  ((1, 4), (5, 8)),
  ((0, 4), (1, 5)),
  ((0, 5), (4, 9)),
  ((22, 28), (38, 44)),
  ((1, 8), (56, 63)),
  ((0, 8), (1, 9)),
  ((0, 9), (44, 53)),
  ((28, 38), (44, 54)),
  ((44, 55), (53, 64)),
  ((44, 56), (53, 65)),
  ((9, 22), (53, 66)),
  ((8, 22), (24, 38)),
  ((9, 24), (38, 53)),
  ((8, 24), (22, 38)),
  ((5, 22), (38, 55)),
  ((4, 22), (38, 56)),
  ((5, 24), (9, 28)),
  ((4, 24), (8, 28)),
  ((1, 22), (44, 65)),
  ((0, 22), (44, 66)),
  ((1, 24), (5, 28)),
  ((0, 24), (4, 28)),
  ((28, 53), (38, 63)),
  ((28, 54), (38, 64)),
  ((1, 28), (38, 65)),
  ((0, 28), (38, 66)),
  ((9, 38), (24, 53)),
  ((8, 38), (24, 54)),
  ((22, 53), (24, 55)),
  ((22, 54), (24, 56)),
  ((5, 38), (22, 55)),
  ((4, 38), (22, 56)),
  ((9, 44), (28, 63)),
  ((8, 44), (28, 64)),
  ((1, 38), (28, 65)),
  ((0, 38), (28, 66)),
  ((5, 44), (24, 63)),
  ((4, 44), (24, 64)),
  ((22, 63), (24, 65)),
  ((22, 64), (24, 66)),
  ((1, 44), (22, 65)),
  ((0, 44), (9, 53)),
  ((8, 53), (9, 54)),
  ((8, 54), (9, 55)),
  ((8, 55), (9, 56)),
  ((5, 53), (8, 56)),
  ((4, 53), (5, 54)),
  ((4, 54), (5, 55)),
  ((4, 55), (5, 56)),
  ((1, 53), (4, 56)),
  ((0, 53), (1, 54)),
  ((0, 54), (1, 55)),
  ((0, 55), (1, 56)),
  ((0, 56), (8, 64)),
  ((8, 65), (9, 66)),
  ((5, 63), (8, 66)),
  ((4, 63), (5, 64)),
  ((4, 64), (5, 65)),
  ((4, 65), (5, 66)),
  ((1, 63), (4, 66)),
  ((0, 63), (1, 64)),
  ((0, 64), (1, 65)),
  ((0, 65), (1, 66)),
  ((0, 66), (0, 66))
]

def arrayShapeOK : Bool :=
  (sensors.length == sensorCount) &&
  (sensors.head? == some 0) &&
  (sensors.getLast? == some aperture) &&
  (sensors.zip (sensors.drop 1)).all (fun (a, b) => decide (a < b))

def realizesLag (lag : Nat) (pair : Nat × Nat) : Bool :=
  sensors.contains pair.1 && sensors.contains pair.2 &&
  (pair.1 + lag == pair.2)

def isEndpoint (sensor : Nat) : Bool :=
  (sensor == 0) || (sensor == aperture)

def avoids (pair : Nat × Nat) (sensor : Nat) : Bool :=
  (pair.1 != sensor) && (pair.2 != sensor)

def lagWitnessOK (lag : Nat) (p q : Nat × Nat) : Bool :=
  realizesLag lag p && realizesLag lag q &&
  (isEndpoint p.1 || avoids q p.1) &&
  (isEndpoint p.2 || avoids q p.2)

-- A deleted interior sensor can occur in at most one pair, so the
-- other pair still realizes the lag. The length check makes the zip
-- cover every lag in the range, including zero and the aperture.
def lagCoverageOK : Bool :=
  (lagWitnesses.length == aperture + 1) &&
  ((List.range (aperture + 1)).zip lagWitnesses).all
    (fun (lag, (p, q)) => lagWitnessOK lag p q)

def witnessOK : Bool :=
  arrayShapeOK && lagCoverageOK

theorem witness_verified : witnessOK = true := by decide +kernel

end C1

end

#print axioms C1.witness_verified

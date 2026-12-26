-- CLAIM: "C1 (WITNESS_VERIFIED)"
-- PROVES: The listed array has 20 distinct sensors with endpoints 0 and 72.
-- Every absolute difference from 0 through 72 occurs in the array and still
-- occurs after deleting any one interior sensor.
-- DOES NOT PROVE: Optimality of aperture 72 among 20-sensor arrays, results
-- for other sensor counts, or the modelling step that identifies the coarray
-- with the sensor differences.

noncomputable section

namespace C1

def sensorCount : Nat := 20
def aperture : Nat := 72

def sensors : List Nat :=
  [0, 1, 5, 6, 11, 16, 21, 24, 29, 36, 43, 51, 58, 60, 62, 68, 69, 70, 71, 72]

def increasingTo (last : Nat) (previous : Nat) : List Nat → Bool
  | [] => previous == last
  | next :: rest =>
    decide (previous < next) && increasingTo last next rest

def checkArray (count last : Nat) (positions : List Nat) : Bool :=
  (positions.length == count) &&
    (match positions with
     | [] => false
     | first :: rest => (first == 0) && increasingTo last first rest)

-- For each distance d from 1 through 71, the entry (a, b) gives the
-- lower endpoints of the pairs (a, a + d) and (b, b + d).
def distanceCertificates : List (Nat × Nat) :=
  [ -- 1–10
    (0, 5), (58, 68), (21, 68), (1, 58), (0, 6),
    (0, 5), (29, 51), (16, 43), (51, 62), (1, 6),
    -- 11–20
    (0, 5), (24, 58), (11, 16), (29, 58), (1, 6),
    (0, 5), (43, 51), (6, 11), (5, 43), (1, 16),
    -- 21–30
    (0, 51), (21, 29), (1, 6), (0, 5), (11, 43),
    (36, 43), (16, 24), (1, 43), (0, 43), (6, 21),
    -- 31–40
    (5, 29), (11, 36), (29, 36), (24, 36), (1, 16),
    (0, 24), (6, 21), (5, 24), (21, 29), (11, 29),
    -- 41–50
    (21, 29), (1, 16), (0, 29), (16, 24), (6, 24),
    (5, 16), (11, 21), (21, 24), (11, 21), (1, 21),
    -- 51–60
    (0, 11), (6, 16), (5, 16), (6, 16), (5, 16),
    (6, 16), (1, 5), (0, 11), (1, 11), (0, 11),
    -- 61–71
    (1, 11), (0, 6), (5, 6), (5, 6), (5, 6),
    (5, 6), (1, 5), (0, 1), (0, 1), (0, 1), (0, 1)]

-- For positive d, a < b and a + d ≠ b make the two pairs disjoint.
-- Each deletion can therefore hit at most one of the two pairs.
def checkDisjointPairs (positions : List Nat) (d a b : Nat) : Bool :=
  decide (a < b) &&
    decide (a + d ≠ b) &&
    positions.contains a &&
    positions.contains (a + d) &&
    positions.contains b &&
    positions.contains (b + d)

-- Starting at 1 and requiring the empty list at the aperture checks that
-- there is exactly one entry for each positive distance below the aperture.
-- The array endpoints give the remaining distances 0 and 72 and survive
-- every interior deletion.
def checkDistances (last : Nat) (positions : List Nat) :
    Nat → List (Nat × Nat) → Bool
  | d, [] => d == last
  | d, (a, b) :: rest =>
    checkDisjointPairs positions d a b &&
      checkDistances last positions (d + 1) rest

theorem array_ok : checkArray sensorCount aperture sensors = true :=
  by decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1000000 in
theorem distance_certificates_ok :
    checkDistances aperture sensors 1 distanceCertificates = true :=
  by decide +kernel

end C1

end

#print axioms C1.array_ok
#print axioms C1.distance_certificates_ok

-- CLAIM: "C4 (WITNESS_VERIFIED): gamma(J(10,4)) <= 14."
-- PROVES: The witness consists of 14 distinct 4-subsets of {0,...,9}.
-- Each of the 210 4-subsets of {0,...,9} intersects its certified witness
-- block in at least three elements.
-- DOES NOT PROVE: Bounds for general n, a matching lower bound, or the
-- modelling step identifying this intersection condition with domination.

noncomputable section

namespace C4

def n : Nat := 10
def k : Nat := 14

def witness : List (List Nat) :=
  [ [5, 6, 8, 9], [3, 4, 5, 7], [1, 2, 4, 9], [0, 2, 3, 8],
    [1, 2, 6, 7], [0, 1, 4, 6], [0, 1, 7, 9], [1, 3, 5, 8],
    [3, 4, 6, 9], [0, 2, 5, 9], [0, 4, 7, 8], [2, 5, 6, 8],
    [3, 7, 8, 9], [0, 3, 6, 7] ]

def isVertex (v : List Nat) : Bool :=
  decide (v.length = 4 ∧ v.Pairwise (· < ·)) &&
    v.all (fun x => decide (x < n))

def witnessCheck : Bool :=
  decide (witness.length = k ∧ witness.Nodup) && witness.all isVertex

def largerElements (x : Nat) : List Nat :=
  List.range' (x + 1) (n - (x + 1))

-- Each 4-subset has one increasing representative.
-- The nested ranges enumerate these representatives in lexicographic order.
def vertices : List (List Nat) :=
  (List.range n).flatMap fun a =>
    (largerElements a).flatMap fun b =>
      (largerElements b).flatMap fun c =>
        (largerElements c).map fun d => [a, b, c, d]

-- One zero-based witness index per vertex, in the order above.
def coverIndices : List Nat :=
  [ 3, 2, 9, 4, 4, 3, 2, 5, 7, 5, 6, 3, 6, 5, 5, 5, 5, 2, 5, 6, 7,
    6, 4, 5, 5, 6, 6, 6, 3, 3, 3, 3, 3, 3, 9, 5, 10, 3, 2, 9, 9, 3,
    9, 4, 3, 9, 3, 6, 3, 1, 5, 1, 3, 8, 13, 1, 3, 9, 13, 3, 8, 3, 6,
    3, 5, 1, 10, 9, 5, 5, 5, 10, 6, 10, 13, 0, 0, 10, 6, 0, 10, 6, 0, 6,
    2, 7, 4, 4, 3, 2, 2, 2, 2, 2, 2, 4, 4, 7, 2, 4, 4, 2, 4, 2, 2,
    1, 5, 1, 7, 2, 7, 1, 7, 7, 4, 7, 8, 7, 6, 7, 5, 1, 7, 2, 4, 5,
    2, 10, 2, 2, 4, 0, 0, 7, 6, 0, 4, 4, 0, 6,
    1, 8, 1, 3, 2, 11, 1, 3, 9, 4, 3, 8, 3, 12, 3, 11, 1, 11, 2, 4, 11,
    2, 10, 2, 2, 4, 0, 0, 11, 9, 0, 4, 4, 0, 12,
    1, 1, 1, 1, 1, 8, 8, 1, 1, 8, 1, 0, 0, 1, 1, 0, 12, 8, 0, 12,
    1, 0, 0, 1, 1, 0, 10, 8, 0, 10,
    0, 0, 0, 0,
    0 ]

def intersectionSize (t w : List Nat) : Nat :=
  (t.filter fun x => w.contains x).length

def checkRow (t : List Nat) (i : Nat) : Bool :=
  match (witness.drop i).head? with
  | none => false
  | some w => decide (3 ≤ intersectionSize t w)

-- Equal lengths ensure that zip pairs every vertex with an index.
def coverageCheck : Bool :=
  decide (vertices.length = 210 ∧ coverIndices.length = vertices.length) &&
    (vertices.zip coverIndices).all (fun (t, i) => checkRow t i)

theorem witness_check : witnessCheck = true := by decide +kernel

theorem coverage_check : coverageCheck = true := by decide +kernel

end C4

end

#print axioms C4.witness_check
#print axioms C4.coverage_check

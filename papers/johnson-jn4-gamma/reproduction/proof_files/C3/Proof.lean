-- CLAIM: "C3 (WITNESS_VERIFIED): gamma(J(n,4)) = 1, 1, 3, 4 for n = 4, 5, 6, 7 (full enumeration)."
-- PROVES: Each supplied family dominates all 4-subsets of {0, ..., n - 1}
-- under the closed-neighborhood test |S ∩ T| ≥ 3. The checked failure
-- certificates cover every smaller family and establish the four minima.
-- DOES NOT PROVE: Results for other n, the modelling step that leads to
-- the Johnson graphs, or hand-proof claims beyond these finite instances.

noncomputable section

namespace C3

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

abbrev Vertex := List Nat

def anchor : Vertex := [0, 1, 2, 3]

def vertices4 : List Vertex :=
  [[0, 1, 2, 3]]

def vertices5 : List Vertex :=
  [[0, 1, 2, 3], [0, 1, 2, 4], [0, 1, 3, 4], [0, 2, 3, 4], [1, 2, 3, 4]]

def vertices6 : List Vertex :=
  [[0, 1, 2, 3], [0, 1, 2, 4], [0, 1, 2, 5],
   [0, 1, 3, 4], [0, 1, 3, 5], [0, 1, 4, 5],
   [0, 2, 3, 4], [0, 2, 3, 5], [0, 2, 4, 5], [0, 3, 4, 5],
   [1, 2, 3, 4], [1, 2, 3, 5], [1, 2, 4, 5], [1, 3, 4, 5], [2, 3, 4, 5]]

def vertices7 : List Vertex :=
  [[0, 1, 2, 3], [0, 1, 2, 4], [0, 1, 2, 5], [0, 1, 2, 6],
   [0, 1, 3, 4], [0, 1, 3, 5], [0, 1, 3, 6],
   [0, 1, 4, 5], [0, 1, 4, 6], [0, 1, 5, 6],
   [0, 2, 3, 4], [0, 2, 3, 5], [0, 2, 3, 6],
   [0, 2, 4, 5], [0, 2, 4, 6], [0, 2, 5, 6],
   [0, 3, 4, 5], [0, 3, 4, 6], [0, 3, 5, 6], [0, 4, 5, 6],
   [1, 2, 3, 4], [1, 2, 3, 5], [1, 2, 3, 6],
   [1, 2, 4, 5], [1, 2, 4, 6], [1, 2, 5, 6],
   [1, 3, 4, 5], [1, 3, 4, 6], [1, 3, 5, 6], [1, 4, 5, 6],
   [2, 3, 4, 5], [2, 3, 4, 6], [2, 3, 5, 6], [2, 4, 5, 6], [3, 4, 5, 6]]

def witness4 : List Vertex :=
  [[0, 1, 2, 3]]

def witness5 : List Vertex :=
  [[0, 1, 2, 3]]

def witness6 : List Vertex :=
  [[0, 1, 2, 3], [0, 1, 4, 5], [0, 2, 3, 4]]

def witness7 : List Vertex :=
  [[0, 1, 2, 3], [0, 4, 5, 6], [1, 2, 3, 4], [1, 2, 3, 5]]

def labelsAfter (n x : Nat) : List Nat :=
  (List.range n).filter (fun y => decide (x < y))

def allFourSets (n : Nat) : List Vertex :=
  (List.range n).flatMap (fun a =>
    (labelsAfter n a).flatMap (fun b =>
      (labelsAfter n b).flatMap (fun c =>
        (labelsAfter n c).map (fun d => [a, b, c, d]))))

def covers (center target : Vertex) : Bool :=
  decide (3 ≤ (target.filter (fun x => center.contains x)).length)

def distinctVertices : List Vertex → Bool
  | [] => true
  | v :: rest => !(rest.contains v) && distinctVertices rest

def checkUpper (n k vertexCount : Nat) (vertices witness : List Vertex) : Bool :=
  (vertices == allFourSets n) &&
  (vertices.length == vertexCount) &&
  (witness.length == k) &&
  distinctVertices witness &&
  witness.all (fun v => vertices.contains v) &&
  vertices.all (fun target => witness.any (fun center => covers center target))

def checkEmptyFailure (vertices : List Vertex) : Bool :=
  vertices.contains anchor

structure PairCase where
  second : Vertex
  missed : List Vertex

structure TripleCase where
  pair : PairCase
  choices : List Nat

def pairCases6 : List PairCase :=
  [{ second := [0, 1, 4, 5], missed := [[2, 3, 4, 5]] },
   { second := [0, 1, 2, 4], missed := [[2, 3, 4, 5]] },
   { second := [0, 1, 2, 3], missed := [[2, 3, 4, 5]] }]

-- Each entry in choices indexes a missed vertex for the third center at
-- the same position in vertices7. Both indices start at zero.
def tripleCases7 : List TripleCase :=
  [{ pair :=
       { second := [0, 4, 5, 6]
         missed := [[2, 3, 5, 6], [1, 3, 4, 6], [1, 2, 4, 5]] }
     choices :=
       [0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 1, 1, 0, 0, 1, 0, 0, 1, 0,
        0, 1, 2, 0, 0, 1, 0, 0, 2, 0,
        1, 2, 1, 1, 2] },
   { pair :=
       { second := [0, 1, 4, 5]
         missed := [[1, 3, 5, 6], [0, 2, 4, 6]] }
     choices :=
       [0, 0, 0, 0, 0, 1, 1, 0, 0, 1,
        0, 0, 0, 0, 0, 0, 0, 0, 1, 0,
        0, 1, 1, 0, 0, 1, 1, 1, 1, 1,
        0, 0, 1, 0, 1] },
   { pair :=
       { second := [0, 1, 2, 4]
         missed := [[2, 3, 4, 6], [0, 1, 5, 6]] }
     choices :=
       [0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        1, 0, 1, 0, 1, 0, 0, 1, 0, 0,
        1, 0, 1, 0, 1, 0, 0, 1, 0, 0,
        1, 1, 1, 1, 1] },
   { pair :=
       { second := [0, 1, 2, 3]
         missed := [[2, 3, 5, 6], [0, 1, 4, 6]] }
     choices :=
       [0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 1, 1, 0, 0, 1, 0, 0, 1, 0,
        0, 1, 1, 0, 0, 1, 0, 0, 1, 0,
        1, 1, 1, 1, 1] }]

def sameSet (a b : Vertex) : Bool :=
  a.all (fun x => b.contains x) && b.all (fun x => a.contains x)

def isPermutation (n : Nat) (labels : List Nat) : Bool :=
  (labels.length == n) && (List.range n).all (fun x => labels.contains x)

def relabel (labels : List Nat) (v : Vertex) : Vertex :=
  v.map (fun x => (labels[x]?).getD labels.length)

def checkFirstImage (n : Nat) (v : Vertex) : Bool :=
  let labels := v ++ (List.range n).filter (fun x => !(v.contains x))
  isPermutation n labels && sameSet (relabel labels anchor) v

def checkSecondImage (n : Nat) (representatives : List Vertex) (v : Vertex) : Bool :=
  let labels :=
    anchor.filter (fun x => v.contains x) ++
    anchor.filter (fun x => !(v.contains x)) ++
    v.filter (fun x => !(anchor.contains x)) ++
    (List.range n).filter (fun x => !(anchor.contains x) && !(v.contains x))
  isPermutation n labels &&
  sameSet (relabel labels anchor) anchor &&
  representatives.any (fun r => sameSet (relabel labels r) v)

-- Pull a pair back by the first permutation to make its first center the
-- anchor. The second permutation fixes the anchor and exhibits its second
-- center as the image of a listed representative. Both permutations
-- preserve intersections, and the third center ranges over the full
-- vertex list after the relabeling.
def checkRelabelings
    (n : Nat) (vertices representatives : List Vertex) : Bool :=
  vertices.contains anchor &&
  vertices.all (fun v => checkFirstImage n v && checkSecondImage n representatives v)

def checkPairCase (vertices : List Vertex) (row : PairCase) : Bool :=
  vertices.contains row.second &&
  !(row.missed.isEmpty) &&
  row.missed.all (fun v =>
    vertices.contains v && !(covers anchor v) && !(covers row.second v))

def checkPairFailures (n : Nat) (vertices : List Vertex) (rows : List PairCase) : Bool :=
  checkRelabelings n vertices (rows.map (fun row => row.second)) &&
  rows.all (checkPairCase vertices)

def checkThirdChoices (vertices : List Vertex) (row : TripleCase) : Bool :=
  (row.choices.length == vertices.length) &&
  (vertices.zip row.choices).all (fun (third, i) =>
    match row.pair.missed[i]? with
    | some v => !(covers third v)
    | none => false)

def checkTripleFailures
    (n : Nat) (vertices : List Vertex) (rows : List TripleCase) : Bool :=
  checkPairFailures n vertices (rows.map (fun row => row.pair)) &&
  rows.all (checkThirdChoices vertices)

-- The lower-bound cases allow repeated centers. A nonempty smaller family
-- can be padded by repeating a center, and the empty family misses the anchor.
theorem gamma_j4_4_checked :
    (checkUpper 4 1 1 vertices4 witness4 && checkEmptyFailure vertices4) = true := by
  decide +kernel

theorem gamma_j5_4_checked :
    (checkUpper 5 1 5 vertices5 witness5 && checkEmptyFailure vertices5) = true := by
  decide +kernel

theorem gamma_j6_4_checked :
    (checkUpper 6 3 15 vertices6 witness6 &&
      checkPairFailures 6 vertices6 pairCases6) = true := by
  decide +kernel

theorem gamma_j7_4_checked :
    (checkUpper 7 4 35 vertices7 witness7 &&
      checkTripleFailures 7 vertices7 tripleCases7) = true := by
  decide +kernel

end C3

end

#print axioms C3.gamma_j4_4_checked
#print axioms C3.gamma_j5_4_checked
#print axioms C3.gamma_j6_4_checked
#print axioms C3.gamma_j7_4_checked

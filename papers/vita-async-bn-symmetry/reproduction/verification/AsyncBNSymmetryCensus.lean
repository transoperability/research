-- CLAIM: "C2" (WITNESS_VERIFIED)
-- PROVES: On each of the 16 two-node wirings, the single- and general-asynchronous
-- admissible relabelings lie in B_2. Exactly 10 of the wirings have a synchronous
-- admissible relabeling outside B_2. On the three-node wiring where every node
-- reads node 0, there are 16 single-asynchronous admissible relabelings, all in
-- B_3, and 1152 synchronous admissible relabelings. Over all 40320 state
-- bijections, the cube automorphisms and the product-Bernoulli preservers both
-- equal B_3, of order 48.
-- DOES NOT PROVE: The modeling step connecting these finite definitions to the
-- research claim, general-n or other hand-proof conclusions, or the separate
-- empty-wiring and ring censuses.

noncomputable section

namespace C2

set_option maxRecDepth 8192
set_option maxHeartbeats 10000000

def states2 : List Nat := [0, 1, 2, 3]
def states3 : List Nat := [0, 1, 2, 3, 4, 5, 6, 7]
def axes2 : List Nat := [0, 1]
def axes3 : List Nat := [0, 1, 2]

abbrev Table := List Nat

def lookup (fallback : α) : List α → Nat → α
  | [], _ => fallback
  | x :: _, 0 => x
  | _ :: xs, i + 1 => lookup fallback xs i

def atState (t : Table) (x : Nat) : Nat := lookup 0 t x

def bit (x i : Nat) : Bool := x / (2 ^ i) % 2 == 1

def flipBit (x i : Nat) : Nat :=
  if bit x i then x - 2 ^ i else x + 2 ^ i

def adjacent (axes : List Nat) (x y : Nat) : Bool :=
  axes.any fun i => flipBit x i == y

def isPermutation (states : List Nat) (g : Table) : Bool :=
  g.length == states.length && states.all (fun x => g.contains x)

def signed (states order : List Nat) (flip : Nat) : Table :=
  states.map fun x =>
    order.zipIdx.foldl (fun y (i, j) =>
      y + if bit x i != bit flip j then 2 ^ j else 0) 0

def orders2 : List (List Nat) := [[0, 1], [1, 0]]
def orders3 : List (List Nat) :=
  [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]]

def signedTables (states : List Nat) (orders : List (List Nat)) : List Table :=
  orders.flatMap fun order => states.map (signed states order)

def b2 : List Table := signedTables states2 orders2
def b3 : List Table := signedTables states3 orders3

def completeOfSize (states : List Nat) (tables : List Table) (size : Nat) : Bool :=
  tables.length == size && tables.eraseDups.length == size &&
    tables.all (isPermutation states)

def permutations2 : List Table :=
  [[0, 1, 2, 3], [0, 1, 3, 2], [0, 2, 1, 3], [0, 2, 3, 1],
   [0, 3, 1, 2], [0, 3, 2, 1], [1, 0, 2, 3], [1, 0, 3, 2],
   [1, 2, 0, 3], [1, 2, 3, 0], [1, 3, 0, 2], [1, 3, 2, 0],
   [2, 0, 1, 3], [2, 0, 3, 1], [2, 1, 0, 3], [2, 1, 3, 0],
   [2, 3, 0, 1], [2, 3, 1, 0], [3, 0, 1, 2], [3, 0, 2, 1],
   [3, 1, 0, 2], [3, 1, 2, 0], [3, 2, 0, 1], [3, 2, 1, 0]]

def outside2 : List Table := permutations2.filter fun g => !b2.contains g

-- A column is the four local output bits in state order. A wire mask selects
-- the coordinates on which its column may depend.
def columns2 : List (List Nat) :=
  [[0, 15], [0, 5, 10, 15], [0, 3, 12, 15],
   [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]]

def sameInputs (axes : List Nat) (wire x y : Nat) : Bool :=
  axes.all fun i => !bit wire i || bit x i == bit y i

def fitsColumn (wire col : Nat) : Bool :=
  states2.all fun x => states2.all fun y =>
    !sameInputs axes2 wire x y || bit col x == bit col y

def setup2 : Bool :=
  states2 == List.range 4 && axes2 == List.range 2 &&
  completeOfSize states2 permutations2 24 &&
  completeOfSize axes2 orders2 2 &&
  completeOfSize states2 b2 8 &&
  columns2.length == states2.length &&
  states2.all (fun wire =>
    lookup [] columns2 wire == (List.range 16).filter (fitsColumn wire))

def updateState (axes : List Nat) (mask x f : Nat) : Nat :=
  axes.foldl (fun y i =>
    y + if bit (if bit mask i then f else x) i then 2 ^ i else 0) 0

def row (axes masks : List Nat) (x f : Nat) : List Nat :=
  masks.map fun m => updateState axes m x f

def singleMasks2 : List Nat := [1, 2]
def generalMasks2 : List Nat := [1, 2, 3]

-- Each entry gives the value y of a constant network and the row at x = 0
-- is the counterexample. Each mode is checked against all possible target rows.
def asyncCounterexamples2 : List Nat :=
  [2, 2, 1, 1, 2, 1, 1, 2, 2, 1, 1, 2, 1, 1, 2, 2]

def sameMultiset2 (a b : List Nat) : Bool :=
  states2.all fun z => a.count z == b.count z

def sameSet2 (a b : List Nat) : Bool :=
  states2.all fun z => a.contains z == b.contains z

def rejectsRow2 (masks : List Nat) (sameRow : List Nat → List Nat → Bool)
    (g : Table) (y : Nat) : Bool :=
  let source := row axes2 masks 0 y
  let moved := source.map (atState g)
  states2.all fun f => !sameRow moved (row axes2 masks (atState g 0) f)

def asyncCheck2 : Bool :=
  singleMasks2 == axes2.map (fun i => 2 ^ i) &&
  generalMasks2 == states2.drop 1 &&
  columns2.all (fun cols => cols.contains 0 && cols.contains 15) &&
  outside2.length == asyncCounterexamples2.length &&
  (outside2.zip asyncCounterexamples2).all (fun (g, y) =>
    states2.contains y &&
    rejectsRow2 singleMasks2 sameMultiset2 g y &&
    rejectsRow2 generalMasks2 sameSet2 g y)

def decode2 (cols : Nat × Nat) (x : Nat) : Nat :=
  (if bit cols.1 x then 1 else 0) + (if bit cols.2 x then 2 else 0)

def encode2 (f : Nat → Nat) (i : Nat) : Nat :=
  states2.foldl (fun col x => col + if bit (f x) i then 2 ^ x else 0) 0

def conjugatedColumns2 (g : Table) (cols : Nat × Nat) : Nat × Nat :=
  let moved := fun x => atState g (decode2 cols (g.idxOf x))
  (encode2 moved 0, encode2 moved 1)

inductive SyncCertificate where
  | survives (g : Table)
  | rejects (cols : Nat × Nat)

def syncWitnessA : Table := [0, 1, 3, 2]
def syncWitnessB : Table := [0, 3, 2, 1]

-- Order is lexicographic in the pair of wire masks.
def syncCertificates2 : List SyncCertificate :=
  [.survives syncWitnessA, .survives syncWitnessB, .rejects (0, 3),
   .survives syncWitnessB, .rejects (5, 0), .survives syncWitnessB,
   .rejects (0, 3), .survives syncWitnessB, .survives syncWitnessA,
   .rejects (3, 5), .survives syncWitnessA, .rejects (3, 1),
   .survives syncWitnessA, .rejects (1, 5), .survives syncWitnessA,
   .survives syncWitnessA]

def wirings2 : List (Nat × Nat) :=
  states2.flatMap fun a => states2.map fun b => (a, b)

def validatesSync2 (wire : Nat × Nat) (c : SyncCertificate) : Bool :=
  let a := lookup [] columns2 wire.1
  let b := lookup [] columns2 wire.2
  let allowed := fun (cols : Nat × Nat) => a.contains cols.1 && b.contains cols.2
  match c with
  | .survives g =>
    outside2.contains g &&
    a.all (fun c0 => b.all fun c1 => allowed (conjugatedColumns2 g (c0, c1)))
  | .rejects cols =>
    allowed cols && outside2.all (fun g => !allowed (conjugatedColumns2 g cols))

def syncCheck2 : Bool :=
  wirings2.length == 16 && syncCertificates2.length == wirings2.length &&
  (wirings2.zip syncCertificates2).all (fun (wire, c) => validatesSync2 wire c) &&
  (syncCertificates2.filter (fun
    | .survives _ => true
    | .rejects _ => false)).length == 10

theorem allTwoNodeWirings : (setup2 && asyncCheck2 && syncCheck2) = true := by decide +kernel

-- Assign images in state order. A failed test certifies the exclusion of
-- every completion of that prefix. Each branch chooses one unused image.
def factorial : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * factorial n

def completions : List Nat := [1, 1, 2, 6, 24, 120, 720, 5040, 40320]

def addTally : Nat × Nat → Nat × Nat → Nat × Nat
  | (a, b), (c, d) => (a + c, b + d)

def audit (test : Table → α → Bool) :
    List (List α) → List Nat → Table → Nat × Nat
  | [], _, _ => (1, 0)
  | checks :: later, unused, assigned =>
    unused.foldl (fun tally y =>
      let next := assigned ++ [y]
      let branch :=
        if checks.all (test next) then audit test later (unused.erase y) next
        else (0, atState completions later.length)
      addTally tally branch) (0, 0)

def scheduleOK (last : α → Nat) (schedule : List (List α)) : Bool :=
  schedule.length == states3.length &&
  schedule.zipIdx.all (fun (tests, depth) =>
    tests.all (fun t => last t == depth))

def enumeration3 : Bool :=
  completions == (List.range 9).map factorial &&
  states3 == List.range 8 && axes3 == List.range 3 &&
  completeOfSize axes3 orders3 6 &&
  completeOfSize states3 b3 48

-- Undirected cube edges, scheduled when their second endpoint is assigned.
def cubeSchedule : List (List (Nat × Nat)) :=
  [[], [(0, 1)], [(0, 2)], [(1, 3), (2, 3)], [(0, 4)],
   [(1, 5), (4, 5)], [(2, 6), (4, 6)], [(3, 7), (5, 7), (6, 7)]]

def cubeEdgeTest (g : Table) (e : Nat × Nat) : Bool :=
  adjacent axes3 (atState g e.1) (atState g e.2)

def cubeEdges : List (Nat × Nat) :=
  states3.flatMap fun y => (states3.filter fun x =>
    decide (x < y) && adjacent axes3 x y).map fun x => (x, y)

def cubeCheck3 : Bool :=
  scheduleOK Prod.snd cubeSchedule &&
  cubeSchedule.flatten == cubeEdges &&
  b3.all (fun g => cubeEdges.all (cubeEdgeTest g)) &&
  audit cubeEdgeTest cubeSchedule states3 [] == (48, 40272)

-- These are the unnormalized product weights with odds 2, 3, 5.
-- Normalizing multiplies all eight entries by the same positive constant.
def weights3 : Table := [1, 2, 3, 6, 5, 10, 15, 30]
def odds3 : Table := [2, 3, 5]

abbrev Minor := Nat × Nat × Nat × Nat

-- A tuple (a,b,c,d) requires w(g(a))*w(g(b)) = w(g(c))*w(g(d)).
-- Here g is the inverse relabeling, which also ranges over all bijections.
def minorSchedule : List (List Minor) :=
  [[], [], [], [(0, 3, 1, 2)], [], [(0, 5, 1, 4)], [(0, 6, 2, 4)], []]

def indicator (v : Bool) : Nat := if v then 1 else 0

def balanced (m : Minor) : Bool :=
  let (a, b, c, d) := m
  axes3.all fun i =>
    indicator (bit a i) + indicator (bit b i) ==
    indicator (bit c i) + indicator (bit d i)

def minorLast (m : Minor) : Nat :=
  let (a, b, c, d) := m
  max (max a b) (max c d)

def minorTest (g : Table) (m : Minor) : Bool :=
  let (a, b, c, d) := m
  let w := fun x => atState weights3 (atState g x)
  w a * w b == w c * w d

-- This checks the signed coordinate formula. It gives both product
-- factor transport and equivariance of a one-coordinate update.
def signedTransport3 : Bool :=
  orders3.all fun order => states3.all fun flip =>
    let g := signed states3 order flip
    states3.all fun x => order.zipIdx.all fun (i, j) =>
      bit (atState g x) j == (bit x i != bit flip j)

-- Every product law satisfies the balanced identities. A relabeling that
-- fails even one on these particular weights cannot preserve all product laws.
-- Signed coordinate maps preserve every product law by reordering and swapping
-- bit factors. The signed family also contains the inverse of each member.
def segreCheck3 : Bool :=
  weights3 == states3.map (fun x =>
    axes3.foldl (fun acc i => acc * if bit x i then atState odds3 i else 1) 1) &&
  signedTransport3 &&
  b3.all (fun g => b3.contains (states3.map (fun x => g.idxOf x))) &&
  scheduleOK minorLast minorSchedule &&
  minorSchedule.flatten.all balanced &&
  b3.all (fun g => minorSchedule.flatten.all (minorTest g)) &&
  audit minorTest minorSchedule states3 [] == (48, 40272)

-- A repeated-input synchronous table chooses one output on each bit-0 fiber.
-- The probe takes distinct values on the two fibers, so its conjugate belongs
-- to the family exactly when the permutation preserves or exchanges the
-- fibers. Such a permutation conjugates all repeated-input tables into it.
def probe3 : Table := [0, 1, 0, 1, 0, 1, 0, 1]
def fiberSchedule : List (List Nat) := [[], [1], [2], [3], [4], [5], [6], [7]]

def fiberTest (g : Table) (x : Nat) : Bool :=
  (bit (atState g x) 0 == bit (atState g 0) 0) == !bit x 0

def fitsRepeated3 (f : Table) : Bool :=
  states3.all fun x => atState f x == atState f (x % 2)

def movedProbe3 (g : Table) : Table :=
  states3.map fun x => atState g (atState probe3 (g.idxOf x))

def repeatedSyncCheck3 : Bool :=
  probe3 == states3.map (fun x => x % 2) &&
  scheduleOK id fiberSchedule &&
  fiberSchedule.flatten == [1, 2, 3, 4, 5, 6, 7] &&
  audit fiberTest fiberSchedule states3 [] == (1152, 39168)

def singleMasks3 : List Nat := [1, 2, 4]

-- All nonloop edges lie in the cube, and each cube edge occurs in the
-- family (use the constant network with value equal to its endpoint).
-- The nonloop neighbors in any row identify exactly the changed bits.
def repeatedRowCheck3 : Bool :=
  singleMasks3 == axes3.map (fun i => 2 ^ i) &&
  states3.all fun x =>
    (states3.all fun f =>
      let r := row axes3 singleMasks3 x f
      r.all (fun z => z == x || adjacent axes3 x z) &&
      axes3.all (fun i =>
        r.contains (flipBit x i) == (bit x i != bit f i))) &&
    (axes3.all fun i =>
      let z := flipBit x i
      (row axes3 singleMasks3 x z).contains z)

-- Thus any asynchronous relabeling lies in B_3. By signed transport and
-- row recovery, a B_3 element is admissible here exactly when it is
-- admissible synchronously. For failures within B_3 use the same probe.
def repeatedAsyncCheck3 : Bool :=
  repeatedRowCheck3 &&
  b3.all (fun g => fitsRepeated3 (movedProbe3 g) == states3.all (fiberTest g)) &&
  (b3.filter (fun g => states3.all (fiberTest g))).length == 16

theorem threeNodePermutationSpace : enumeration3 = true := by decide +kernel
theorem cubeAutomorphisms : cubeCheck3 = true := by decide +kernel
theorem productBernoulliPreservers : segreCheck3 = true := by decide +kernel
theorem repeatedInputSynchronous : repeatedSyncCheck3 = true := by decide +kernel
theorem repeatedInputSingleAsynchronous : repeatedAsyncCheck3 = true := by decide +kernel

end C2

end

#print axioms C2.allTwoNodeWirings
#print axioms C2.threeNodePermutationSpace
#print axioms C2.cubeAutomorphisms
#print axioms C2.productBernoulliPreservers
#print axioms C2.repeatedInputSynchronous
#print axioms C2.repeatedInputSingleAsynchronous

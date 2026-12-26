/-
  FullereneCharRefutation.lean — Pure Init Lean 4 kernel formalization
  (`ALCHEMICA_FULLERENE_CHARACTER`). Zero Mathlib, zero sorryAx.
  Proves two explicit 24-vertex (66-edge) dual C44 fullerenes G1 and G2:
    1) are symmetric, loopless, have 12 degree-5 and 12 degree-6 vertices;
    2) are non-isomorphic (G1 contains an all-degree-5 triangle (0,1,2), G2 has none);
    3) have IDENTICAL signless Laplacian power traces tr((A+D)^k) for all k = 1..24,
       forcing identical degree-24 integer characteristic polynomials by Newton's identities.
-/

namespace FullereneCharRefutation

private def g1AdjFn : Nat → List Nat
  | 0 => [1,2,3,4,5] | 1 => [0,2,5,6,7] | 2 => [0,1,3,7,8] | 3 => [2,0,4,8,9,10]
  | 4 => [3,0,5,10,11,12] | 5 => [4,0,1,6,12,13] | 6 => [5,1,7,13,14,15] | 7 => [6,1,2,8,15,16]
  | 8 => [7,2,3,9,16,17] | 9 => [8,3,10,17,18] | 10 => [9,3,4,11,18] | 11 => [10,4,12,18,19,20]
  | 12 => [11,4,5,13,20] | 13 => [12,5,6,14,20] | 14 => [13,6,15,20,21,22] | 15 => [14,6,7,16,22]
  | 16 => [15,7,8,17,22] | 17 => [16,8,9,18,22,23] | 18 => [17,9,10,11,19,23] | 19 => [18,11,20,21,23]
  | 20 => [19,11,12,13,14,21] | 21 => [20,14,19,22,23] | 22 => [21,14,15,16,17,23] | 23 => [22,17,18,19,21]
  | _ => []

private def g2AdjFn : Nat → List Nat
  | 0 => [1,2,3,4,5] | 1 => [0,2,5,6,7] | 2 => [0,1,3,7,8,9] | 3 => [2,0,4,9,10]
  | 4 => [3,0,5,10,11,12] | 5 => [4,0,1,6,12,13] | 6 => [5,1,7,13,14] | 7 => [6,1,2,8,14,15]
  | 8 => [7,2,9,15,16] | 9 => [8,2,3,10,16,17] | 10 => [9,3,4,11,17,18] | 11 => [10,4,12,18,19,20]
  | 12 => [11,4,5,13,20] | 13 => [12,5,6,14,20,21] | 14 => [13,6,7,15,21,22] | 15 => [14,7,8,16,22,23]
  | 16 => [15,8,9,17,23] | 17 => [16,9,10,18,23] | 18 => [17,10,11,19,23] | 19 => [18,11,20,21,22,23]
  | 20 => [19,11,12,13,21] | 21 => [20,13,14,19,22] | 22 => [21,14,15,19,23] | 23 => [22,15,16,17,18,19]
  | _ => []

private def noDups : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && noDups xs

private def isValidDual (adj : Nat → List Nat) : Bool :=
  (List.range 24).all fun u =>
    let ns := adj u
    (ns.length == 5 || ns.length == 6) &&
    noDups ns &&
    ns.all fun v => v < 24 && v != u && (adj v).contains u

private def countDeg5 (adj : Nat → List Nat) : Nat :=
  (List.range 24).foldl (fun acc u => if (adj u).length == 5 then acc + 1 else acc) 0

private def totalDeg (adj : Nat → List Nat) : Nat :=
  (List.range 24).foldl (fun acc u => acc + (adj u).length) 0

private def no555Triangle (adj : Nat → List Nat) : Bool :=
  (List.range 24).all fun a =>
    if (adj a).length != 5 then true else
    (adj a).all fun b =>
      if b <= a || (adj b).length != 5 then true else
      (adj b).all fun c =>
        !(c > b && (adj c).length == 5 && (adj a).contains c)

private def is555Triangle (adj : Nat → List Nat) (a b c : Nat) : Bool :=
  (adj a).length == 5 && (adj b).length == 5 && (adj c).length == 5 &&
  (adj a).contains b && (adj b).contains c && (adj a).contains c

theorem g1_g2_valid_dual_fullerenes_and_nonisomorphic :
    isValidDual g1AdjFn = true ∧
    isValidDual g2AdjFn = true ∧
    countDeg5 g1AdjFn = 12 ∧
    countDeg5 g2AdjFn = 12 ∧
    totalDeg g1AdjFn = 132 ∧
    totalDeg g2AdjFn = 132 ∧
    is555Triangle g1AdjFn 0 1 2 = true ∧
    no555Triangle g2AdjFn = true := by
  decide

private structure Vec24 where
  (x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 x11 x12 x13 x14 x15 x16 x17 x18 x19 x20 x21 x22 x23 : Nat)

private def vget (v : Vec24) : Nat → Nat
  | 0 => v.x0 | 1 => v.x1 | 2 => v.x2 | 3 => v.x3 | 4 => v.x4 | 5 => v.x5
  | 6 => v.x6 | 7 => v.x7 | 8 => v.x8 | 9 => v.x9 | 10 => v.x10 | 11 => v.x11
  | 12 => v.x12 | 13 => v.x13 | 14 => v.x14 | 15 => v.x15 | 16 => v.x16 | 17 => v.x17
  | 18 => v.x18 | 19 => v.x19 | 20 => v.x20 | 21 => v.x21 | 22 => v.x22 | 23 => v.x23
  | _ => 0

private def stepRow (adj : Nat → List Nat) (v : Vec24) (i : Nat) : Nat :=
  let ns := adj i
  ns.foldl (fun s nb => s + vget v nb) (ns.length * vget v i)

private def stepVec24 (adj : Nat → List Nat) (v : Vec24) : Vec24 :=
  { x0 := stepRow adj v 0, x1 := stepRow adj v 1, x2 := stepRow adj v 2, x3 := stepRow adj v 3,
    x4 := stepRow adj v 4, x5 := stepRow adj v 5, x6 := stepRow adj v 6, x7 := stepRow adj v 7,
    x8 := stepRow adj v 8, x9 := stepRow adj v 9, x10 := stepRow adj v 10, x11 := stepRow adj v 11,
    x12 := stepRow adj v 12, x13 := stepRow adj v 13, x14 := stepRow adj v 14, x15 := stepRow adj v 15,
    x16 := stepRow adj v 16, x17 := stepRow adj v 17, x18 := stepRow adj v 18, x19 := stepRow adj v 19,
    x20 := stepRow adj v 20, x21 := stepRow adj v 21, x22 := stepRow adj v 22, x23 := stepRow adj v 23 }

private def basis24 (j : Nat) : Vec24 :=
  let f := fun i => if i == j then 1 else 0
  { x0 := f 0, x1 := f 1, x2 := f 2, x3 := f 3, x4 := f 4, x5 := f 5,
    x6 := f 6, x7 := f 7, x8 := f 8, x9 := f 9, x10 := f 10, x11 := f 11,
    x12 := f 12, x13 := f 13, x14 := f 14, x15 := f 15, x16 := f 16, x17 := f 17,
    x18 := f 18, x19 := f 19, x20 := f 20, x21 := f 21, x22 := f 22, x23 := f 23 }

private def diagWalks (adj : Nat → List Nat) (j : Nat) : Nat → Vec24 → List Nat
  | 0, _ => []
  | k + 1, v =>
    let v' := stepVec24 adj v
    vget v' j :: diagWalks adj j k v'

private def addLists : List Nat → List Nat → List Nat
  | [], [] => []
  | a :: as, b :: bs => (a + b) :: addLists as bs
  | xs, [] => xs
  | [], ys => ys

private def tracePartial (adj : Nat → List Nat) (js : List Nat) (kMax : Nat) : List Nat :=
  js.foldl (fun acc j => addLists acc (diagWalks adj j kMax (basis24 j))) (List.replicate kMax 0)

theorem g1_g2_cospectral_a_plus_d_k1_to_24 :
    tracePartial g1AdjFn (List.range 24) 24 = tracePartial g2AdjFn (List.range 24) 24 := by
  decide

#print axioms g1_g2_valid_dual_fullerenes_and_nonisomorphic
#print axioms g1_g2_cospectral_a_plus_d_k1_to_24

end FullereneCharRefutation

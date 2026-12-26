/- Integer-scaled replay of the two Shannon dual certificates.
The paper justifies the inequalities for perfect secret sharing. -/
namespace GraphEntropyDual

inductive Inequality
  | cap (i w : Nat)
  | mono (base i w : Nat)
  | submod (base i j w : Nat)

def valid : Inequality → Bool
  | .cap i w => i < 7 && w > 0
  | .mono a i w => a < 128 && i < 7 && !(a.testBit i) && w > 0
  | .submod a i j w =>
      a < 128 && i < j && j < 7 && !(a.testBit i) && !(a.testBit j) && w > 0

def qualification (edges : List (Nat × Nat)) (a : Nat) : Int :=
  if edges.any (fun (i, j) => a.testBit i && a.testBit j) then 1 else 0

def terms : Inequality → List (Nat × Int)
  | .cap i w => [(128, Int.ofNat w), (2^i, -(Int.ofNat w))]
  | .mono a i w => [(a + 2^i, Int.ofNat w), (a, -(Int.ofNat w))]
  | .submod a i j w =>
      [(a + 2^i, Int.ofNat w), (a + 2^j, Int.ofNat w),
       (a, -(Int.ofNat w)), (a + 2^i + 2^j, -(Int.ofNat w))]

def bound (edges : List (Nat × Nat)) : Inequality → Int
  | .cap _ _ => 0
  | .mono a i w => Int.ofNat w * (qualification edges (a + 2^i) - qualification edges a)
  | .submod a i j w => Int.ofNat w * max 0
      (qualification edges (a + 2^i) + qualification edges (a + 2^j)
       - qualification edges a - qualification edges (a + 2^i + 2^j))

def check (edges : List (Nat × Nat)) (rows : List Inequality) (scale rhs : Nat) : Bool :=
  let all := rows.flatMap terms
  let coeff := fun (i : Nat) =>
    (all.map (fun (j, w) => if i == j then w else 0)).sum
  rows.all valid && ((List.range 127).all (fun i => coeff (i + 1) == 0))
    && coeff 128 == Int.ofNat scale && (rows.map (bound edges)).sum == Int.ofNat rhs

def edges62 : List (Nat × Nat) := [(0, 1), (0, 5), (0, 6), (1, 2), (2, 3), (2, 5), (4, 5), (5, 6)]
def rows62 : List Inequality := [
  .cap 0 2,
  .cap 1 2,
  .cap 2 2,
  .cap 5 2,
  .submod 0 0 1 1,
  .submod 0 0 5 2,
  .submod 0 1 2 1,
  .submod 0 2 5 2,
  .submod 0 4 5 2,
  .submod 1 1 6 1,
  .submod 4 1 3 1,
  .submod 12 1 4 1,
  .submod 16 0 6 1,
  .submod 16 2 3 1,
  .submod 17 2 3 1,
  .submod 20 0 6 1,
  .mono 21 5 1,
  .submod 21 1 5 1,
  .submod 23 3 5 1,
  .submod 24 0 1 1,
  .mono 25 5 1,
  .submod 25 1 2 1,
  .mono 26 2 1,
  .submod 32 0 2 2,
  .submod 32 0 4 2,
  .submod 33 2 4 2,
  .mono 57 1 1,
  .mono 59 2 1,
  .submod 65 1 4 1,
  .submod 80 1 2 1,
  .mono 82 0 1,
  .mono 84 0 1,
  .submod 84 0 1 1,
  .submod 85 1 3 1,
  .mono 93 1 1]

set_option maxHeartbeats 1500000 in
set_option maxRecDepth 2048 in
theorem dual62 : check edges62 rows62 8 14 = true := by decide

def edges68 : List (Nat × Nat) := [(0, 1), (0, 5), (0, 6), (1, 2), (1, 4), (2, 3), (3, 5), (4, 5)]
def rows68 : List Inequality := [
  .cap 0 7,
  .cap 1 7,
  .cap 2 3,
  .cap 3 2,
  .cap 4 2,
  .cap 5 7,
  .submod 0 0 1 7,
  .submod 0 0 5 6,
  .submod 0 0 6 6,
  .submod 0 1 2 2,
  .submod 0 2 3 3,
  .submod 0 3 5 2,
  .submod 0 4 6 2,
  .submod 1 1 6 6,
  .submod 1 5 6 6,
  .submod 2 0 2 1,
  .submod 2 3 5 1,
  .submod 4 0 5 1,
  .submod 4 1 3 1,
  .submod 5 1 3 1,
  .submod 8 1 4 1,
  .submod 8 2 5 2,
  .submod 10 2 4 1,
  .submod 10 4 5 1,
  .submod 13 1 5 1,
  .submod 24 0 6 1,
  .mono 25 5 1,
  .submod 26 2 6 1,
  .submod 32 1 2 1,
  .submod 34 2 4 2,
  .submod 36 0 3 2,
  .submod 37 3 4 1,
  .submod 38 0 4 1,
  .submod 39 3 4 1,
  .submod 50 0 2 1,
  .submod 50 0 3 1,
  .submod 51 3 6 2,
  .mono 53 1 1,
  .submod 57 2 6 1,
  .submod 59 2 6 1,
  .submod 64 1 4 2,
  .submod 64 2 3 2,
  .submod 64 3 5 2,
  .submod 64 4 5 2,
  .submod 65 1 5 6,
  .submod 66 3 5 2,
  .submod 68 4 5 2,
  .submod 72 1 4 2,
  .submod 72 2 5 2,
  .mono 74 0 1,
  .mono 74 4 1,
  .mono 74 5 2,
  .mono 75 5 1,
  .submod 80 1 5 2,
  .mono 84 5 1,
  .submod 84 1 5 1,
  .submod 86 3 5 1,
  .mono 88 0 1,
  .mono 88 5 2,
  .submod 96 1 2 4,
  .mono 98 0 3,
  .submod 98 0 4 3,
  .mono 100 1 4,
  .mono 100 3 2,
  .mono 107 4 1,
  .submod 114 0 3 1,
  .mono 120 0 2,
  .mono 121 1 1,
  .mono 121 2 2,
  .mono 122 2 1,
  .mono 125 1 1]

set_option maxHeartbeats 1500000 in
set_option maxRecDepth 2048 in
theorem dual68 : check edges68 rows68 28 49 = true := by decide

end GraphEntropyDual

#print axioms GraphEntropyDual.dual62
#print axioms GraphEntropyDual.dual68

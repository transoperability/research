/-! Finite certificates for the affine-plane step in the point-deletion proof. -/
namespace InverseGold

def four : List Nat := List.range 4

def mul4 (a b : Nat) : Nat :=
  let timesX := if a < 2 then 2 * a else Nat.xor (2 * a) 7
  Nat.xor (if b % 2 == 1 then a else 0) (if b ≥ 2 then timesX else 0)

abbrev Point := Nat × Nat

def grid : List Point := four.flatMap fun x => four.map fun y => (x, y)

def lines : List (List Point) :=
  (four.map fun c => four.map fun y => (c, y)) ++
  (four.flatMap fun a => four.map fun c =>
    four.map fun x => (x, Nat.xor (mul4 a x) c))

def witness : List Point := grid.filter fun (x, y) => x == 1 || y == 1

theorem plane_size : lines.length = 20 ∧ lines.all (fun l => l.length == 4) = true := by
  decide

theorem origin_avoiding_seven :
    witness.length = 7 ∧
    witness.any (fun p => p == (0, 0)) = false ∧
    lines.all (fun line => line.any (fun p => witness.any (· == p))) = true := by
  decide

def positiveProfiles : List (List Nat) :=
  [1, 2, 3].flatMap fun a =>
    [1, 2, 3].flatMap fun b =>
      [1, 2, 3].flatMap fun c =>
        ([1, 2, 3].filter fun d => a + b + c + d == 6).map fun d => [a, b, c, d]

def pairs (counts : List Nat) : Nat :=
  (counts.map fun c => c * (c - 1) / 2).sum

theorem class_pairs :
    positiveProfiles.all (fun counts =>
      decide (pairs counts ≤ 3) &&
      (pairs counts != 3 || counts.filter (· == 3) == [3])) = true := by
  decide

theorem five_pairs_are_not_twice_a_triple_count (r : Nat) : 2 * r ≠ 5 := by
  omega

theorem headline_arithmetic :
    (4 ^ 2 - 1) / 3 = 5 ∧ 2 ^ (5 - 2 * 2) * 7 = 14 ∧ 91800 + 5355 = 97155 := by
  decide

end InverseGold

#print axioms InverseGold.origin_avoiding_seven
#print axioms InverseGold.class_pairs
#eval IO.println "AFFINE_PLANE_LEAN_PASS"

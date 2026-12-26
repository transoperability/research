namespace TernaryBoundary

def orderedSubwords : Nat → List Nat → List (List Nat)
  | 0, _ => [[]]
  | _ + 1, [] => []
  | k + 1, x :: xs =>
      (orderedSubwords k xs).map (List.cons x) ++ orderedSubwords (k + 1) xs

def support (length : Nat) (word : List Nat) : List (List Nat) :=
  (orderedSubwords length word).eraseDups

def common (length : Nat) (a b : List Nat) : List (List Nat) :=
  (support length a).filter (fun w => (support length b).contains w)

def first : List Nat := [0, 1, 2, 0, 1, 2, 0]
def witness : List Nat := [0, 2, 1, 0, 2, 1, 0]
def originalPair : List Nat := [1, 0, 2, 1, 0, 2, 0]

theorem first_distance_gate : common 6 first witness = [] := by decide
theorem exceeding_bound : (common 3 first witness).length = 21 := by decide
theorem original_value : (common 3 first originalPair).length = 20 := by decide

#print axioms first_distance_gate
#print axioms exceeding_bound
#print axioms original_value

end TernaryBoundary

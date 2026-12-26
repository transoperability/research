namespace TwoRights

-- Orders are listed from best to worst by putting an endpoint last.
def axisOrders : Nat → List (List Nat)
  | 0 => [[]]
  | n + 1 =>
    if n = 0 then [[0]] else
      let shorter := axisOrders n
      shorter.map (fun order => order ++ [n]) ++
        shorter.map (fun order => order.map Nat.succ ++ [0])

def before (order : List Nat) (a b : Nat) : Bool :=
  decide (order.idxOf a < order.idxOf b)

def orient (order : List Nat) (right : Nat × Nat) : Nat × Nat :=
  if before order right.1 right.2 then right else (right.2, right.1)

def paretoPath (first second : List Nat) (a b : Nat) : Bool :=
  (a == b) || (before first a b && before second a b)

def closesCycle (first second : List Nat) (a b : Nat × Nat) : Bool :=
  let x := orient first a
  let y := orient second b
  paretoPath first second x.2 y.1 && paretoPath first second y.2 x.1

def cycleCount (n : Nat) (a b : Nat × Nat) : Nat :=
  let orders := axisOrders n
  (orders.flatMap (fun first =>
    orders.filter (fun second => closesCycle first second a b))).length

theorem identical : cycleCount 2 (0, 1) (0, 1) = 2 := by decide
theorem sharedLeft : cycleCount 3 (0, 1) (0, 2) = 1 := by decide
theorem sharedMiddle : cycleCount 3 (0, 1) (1, 2) = 0 := by decide
theorem sharedRight : cycleCount 3 (0, 2) (1, 2) = 1 := by decide
theorem separated : cycleCount 4 (0, 1) (2, 3) = 0 := by decide
theorem crossing : cycleCount 4 (0, 2) (1, 3) = 1 := by decide
theorem nested : cycleCount 4 (0, 3) (1, 2) = 0 := by decide

theorem crossingWitness :
    closesCycle [1, 0, 2, 3] [2, 3, 1, 0] (0, 2) (1, 3) = true := by decide

#print axioms identical
#print axioms sharedLeft
#print axioms sharedMiddle
#print axioms sharedRight
#print axioms separated
#print axioms crossing
#print axioms nested
#print axioms crossingWitness

end TwoRights

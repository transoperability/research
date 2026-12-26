-- Local 1-identifying witness in the six-cube.

def code : List Nat := [6, 7, 16, 23, 24, 26, 28, 33, 38, 41, 43, 45, 54, 55]
def nbhd (v : Nat) : List Nat := v :: (List.range 6).map (fun j => v ^^^ (1 <<< j))
def iset (v : Nat) : List Nat := (nbhd v).filter (fun w => code.contains w)
def covering : Bool := (List.range 64).all (fun v => !(iset v).isEmpty)
def sameSet (a b : List Nat) : Bool := a.all (fun x => b.contains x) && b.all (fun x => a.contains x)
def separates : Bool := (List.range 64).all (fun u => (List.range 6).all (fun j => !sameSet (iset u) (iset (u ^^^ (1 <<< j)))))
theorem code_card : code.length = 14 := by decide
theorem code_nodup : code.Nodup := by decide
theorem code_in_range : code.all (· < 64) = true := by decide
theorem code_covering : covering = true := by decide
theorem code_separates : separates = true := by decide

#print axioms code_covering
#print axioms code_separates

-- Locating-dominating witness in the six-cube.

def code : List Nat := [2, 9, 12, 15, 19, 21, 22, 24, 32, 35, 37, 46, 52, 57, 58, 63]
def nbhd (v : Nat) : List Nat := v :: (List.range 6).map (fun j => v ^^^ (1 <<< j))
def iset (v : Nat) : List Nat := (nbhd v).filter (fun w => code.contains w)
def sameSet (a b : List Nat) : Bool := a.all (fun x => b.contains x) && b.all (fun x => a.contains x)
def dominating : Bool := (List.range 64).all (fun v => !(iset v).isEmpty)
def locating : Bool := (List.range 64).all (fun u => (List.range 64).all (fun v =>
  u == v || code.contains u || code.contains v || !sameSet (iset u) (iset v)))
theorem code_card : code.length = 16 := by decide
theorem code_nodup : code.Nodup := by decide
theorem code_in_range : code.all (· < 64) = true := by decide
theorem code_dominating : dominating = true := by decide
theorem code_locating : locating = true := by decide
#print axioms code_locating

import Init

namespace PrivateEquality

def admitsBudget (r e b : Nat) : Bool :=
  decide (r + e ≤ 19 ∧ (11-b)*(b-3-e/2) ≤ 2*(r-12))

def survivors : List (Nat × Nat × Nat) :=
  ((List.range 6).map (14 + ·)).flatMap fun r =>
    (List.range (20-r)).flatMap fun e =>
      ((List.range 3).map (7 + ·)).filterMap fun b =>
        if admitsBudget r e b then some (r,e,b) else none

theorem finiteBudgetSurvivors :
    survivors = [(17,2,9),(18,0,9),(18,1,9),(19,0,9)] := by decide

theorem neighborhoodTripleContradiction (n u : Nat) (hn : 7 ≤ n)
    (lower : 3*n ≤ u+9) (upper : u+3 ≤ 2*n) : False := by omega

theorem shortestOddCycleContradiction (n l : Nat) (hn : 7 ≤ n) (hl : 5 ≤ l)
    (degreeSum : l*(n-1) ≤ 4*n) : False := by
  have h : 5*(n-1) ≤ l*(n-1) := Nat.mul_le_mul_right (n-1) hl
  omega

#print axioms finiteBudgetSurvivors
#print axioms neighborhoodTripleContradiction
#print axioms shortestOddCycleContradiction

end PrivateEquality

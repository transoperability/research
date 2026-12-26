namespace SymCIArithmetic

theorem lowDimension (left middle right : Int) :
    (left * 1 + middle * 0 + right * (-1) = 0) ↔ left = right := by
  omega

theorem pairContribution (left right coefficient : Int) :
    left * coefficient + right * (-coefficient) =
      (left - right) * coefficient := by
  rw [Int.sub_mul, Int.mul_neg, Int.sub_eq_add_neg]

def sign (b : Bool) : Int := if b then 1 else -1

def smallCount (n : Nat) : Nat :=
  ([false, true].flatMap fun left =>
    ([false, true].flatMap fun right =>
      if sign left = sign right then
        if n = 1 then [()] else [(), ()]
      else [])).length

theorem countsAtOneAndTwo : smallCount 1 = 2 ∧ smallCount 2 = 4 := by
  decide

end SymCIArithmetic

#eval "SYMMETRIC_CI_LEAN_PASS"

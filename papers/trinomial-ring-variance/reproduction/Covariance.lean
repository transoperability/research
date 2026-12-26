import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.Ring

theorem cancel_shared (a b c shared : ℚ) :
    (a + shared + c) + (b + shared) + 2*(-shared) = a+b+c := by
  ring

theorem unit_variance (m k : ℚ) :
    (3*m-1-k) + 3*m + 2*(-(2*m-1-k)) = 2*m+1+k := by
  ring

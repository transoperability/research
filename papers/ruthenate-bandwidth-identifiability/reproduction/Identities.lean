import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

theorem quadratic_jacobian (w d g : ℚ) :
    (g*d^2)*0 - (d^2)*(-w*d^2) = w*d^4 := by
  ring

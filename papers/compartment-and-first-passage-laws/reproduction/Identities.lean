import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

theorem three_stage_variance (x y z : ℚ) :
    3*(x^2+y^2+z^2)-(x+y+z)^2 = (x-y)^2+(x-z)^2+(y-z)^2 := by
  ring

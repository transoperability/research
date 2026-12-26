import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

theorem moment_plateau_gate (a b c : ℚ) :
    c * (1 - 2*a + b) - (b - a^2) = (a-c)^2 - (1-c)*(b-c) := by
  ring

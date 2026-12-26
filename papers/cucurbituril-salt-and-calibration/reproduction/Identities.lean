import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

theorem doubled_salt_difference (s : ℚ) :
    (2*s-1)^2-(2*s^2-1) = 2*(s-1)^2 := by
  ring

theorem reciprocal_secant_witness :
    (1 : ℚ)/(10/5470-9/9710) = 5311370/4787 := by
  norm_num

import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

theorem width_sign_numerator (r₁ r₂ k : ℚ) :
    (r₂-k)*r₁^2 - (r₁-k)*r₂^2 = (r₂-r₁)*(k*(r₁+r₂)-r₁*r₂) := by
  ring

theorem relative_sign_numerator (r₁ r₂ k : ℚ) :
    (r₂-k)*r₁^3 - (r₁-k)*r₂^3 =
      (r₂-r₁)*(k*(r₁^2+r₁*r₂+r₂^2)-r₁*r₂*(r₁+r₂)) := by
  ring

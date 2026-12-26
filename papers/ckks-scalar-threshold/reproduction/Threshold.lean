import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ScalarThreshold

def solve (lam : ℚ) : ℕ → ℚ
  | 0 => 1
  | n+1 => let e := solve lam n; 2*e + lam*e*e + 1/2

theorem linear_six : solve 0 6 = 191/2 := by norm_num [solve]

theorem step_strict (g b x y a c : ℚ)
    (hg : 0 < g) (hx : 0 < x) (hxy : x ≤ y) (ha : 0 ≤ a) (hac : a < c) :
    g*x + a*x*x + b < g*y + c*y*y + b := by
  have hxy₂ : 0 ≤ y*y-x*x := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hxy) (show 0 ≤ y+x by linarith)]
  have h₁ : 0 ≤ g*(y-x) := mul_nonneg (le_of_lt hg) (sub_nonneg.mpr hxy)
  have h₂ : 0 ≤ a*(y*y-x*x) := mul_nonneg ha hxy₂
  have h₃ : 0 < (c-a)*(y*y) := mul_pos (sub_pos.mpr hac) (mul_pos (by linarith) (by linarith))
  linarith only [show g*y + c*y*y + b - (g*x + a*x*x + b) =
    g*(y-x)+a*(y*y-x*x)+(c-a)*(y*y) by ring, h₁, h₂, h₃]

theorem exclude_4096 : (101/100 : ℚ) < solve (1/4096) 6 / solve 0 6 := by norm_num [solve]

theorem accept_8192 : solve (1/8192) 6 / solve 0 6 < (101/100 : ℚ) := by norm_num [solve]

end ScalarThreshold

#print axioms ScalarThreshold.linear_six
#print axioms ScalarThreshold.step_strict
#print axioms ScalarThreshold.exclude_4096
#print axioms ScalarThreshold.accept_8192

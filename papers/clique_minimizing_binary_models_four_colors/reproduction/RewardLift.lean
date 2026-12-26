import Mathlib.Analysis.Convex.Jensen
import Mathlib.Analysis.Convex.Mul
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace RewardLift

def surrogate (r : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![0, r, 1; r, 0, 1; 1, 1, 1]

theorem endpoint_eigenvectors :
    (surrogate 2).mulVec ![1, 1, 1] = (3 : ℝ) • ![1, 1, 1] ∧
    (surrogate 2).mulVec ![1, 1, -2] = (0 : ℝ) • ![1, 1, -2] ∧
    (surrogate 2).mulVec ![1, -1, 0] = (-2 : ℝ) • ![1, -1, 0] := by
  constructor
  · ext i
    fin_cases i <;> norm_num [surrogate, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  constructor
  · ext i
    fin_cases i <;> norm_num [surrogate, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  · ext i
    fin_cases i <;> norm_num [surrogate, Matrix.mulVec, dotProduct, Fin.sum_univ_three]

theorem endpoint_basis (x y z : ℝ) :
    ((x + y + z) / 3) • (![1, 1, 1] : Fin 3 → ℝ) +
    ((x + y - 2*z) / 6) • ![1, 1, -2] +
    ((x - y) / 2) • ![1, -1, 0] = ![x, y, z] := by
  ext i
  fin_cases i <;> simp <;> ring

theorem quadratic_identity (r x y z : ℝ) :
    (![x, y, z] ⬝ᵥ (surrogate r).mulVec ![x, y, z]) =
      (x + y + z)^2 - (1 - r/2)*(x + y)^2 - (r/2)*(x - y)^2 := by
  simp [surrogate, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  ring

theorem nonpositive_on_plane (r x y z : ℝ) (hr : 0 ≤ r) (hr' : r ≤ 2)
    (hplane : x + y + z = 0) :
    (![x, y, z] ⬝ᵥ (surrogate r).mulVec ![x, y, z]) ≤ 0 := by
  rw [quadratic_identity, hplane]
  have h₁ : 0 ≤ (1 - r/2)*(x + y)^2 :=
    mul_nonneg (by linarith) (sq_nonneg _)
  have h₂ : 0 ≤ (r/2)*(x - y)^2 :=
    mul_nonneg (by linarith) (sq_nonneg _)
  nlinarith

theorem mean_power {ι : Type*} (s : Finset ι) (w b : ι → ℝ) (n : ℕ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hsum : ∑ i ∈ s, w i = 1)
    (hb : ∀ i ∈ s, 0 ≤ b i) :
    (∑ i ∈ s, w i * b i)^n ≤ ∑ i ∈ s, w i * b i^n := by
  exact (convexOn_pow (𝕜 := ℝ) n).map_sum_le hw hsum hb

#print axioms endpoint_eigenvectors
#print axioms endpoint_basis
#print axioms quadratic_identity
#print axioms nonpositive_on_plane
#print axioms mean_power

end RewardLift

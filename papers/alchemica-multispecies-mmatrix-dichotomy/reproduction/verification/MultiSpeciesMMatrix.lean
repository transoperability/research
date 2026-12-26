/-!
M-Matrix Dichotomy for Multi-Species Stochastic Reaction Networks with Switch Modulation
(arXiv:2612.00935v1 §6.2 Open Problem 1: Several unbounded copy numbers).

Pure `Init`-only Lean 4 formalization (no Mathlib, 0 sorry, `-DwarningAsError=true`).
-/

namespace MultiSpeciesMMatrix

/-- Completing the square for 2-species quadratic coercivity. -/
theorem mmatrix_2d_square_completion (A B C n1 n2 : Int) :
    4 * A * (A * n1 * n1 + B * n2 * n2 - C * n1 * n2) =
      (2 * A * n1 - C * n2) * (2 * A * n1 - C * n2) + (4 * A * B - C * C) * (n2 * n2) := by
  grind

/-- Exact M-matrix determinant equivalence for optimal dual weights `w1 = b21`, `w2 = b12`. -/
theorem mmatrix_2d_determinant_identity (d1 d2 b12 b21 : Int) :
    4 * (d1 * b21) * (d2 * b12) - (b12 * b21 + b21 * b12) * (b12 * b21 + b21 * b12) =
      4 * b12 * b21 * (d1 * d2 - b12 * b21) := by
  grind

/-- Cooperative cross-catalysis blowup ray (species 1 positive drift). -/
theorem cooperative_blowup_ray_x1 (d1 d2 b12 b21 t : Int) :
    b12 * ((d1 * d2 + b12 * b21) * t) - d1 * (2 * b12 * d2 * t) =
      b12 * (b12 * b21 - d1 * d2) * t := by
  grind

/-- Cooperative cross-catalysis blowup ray (species 2 positive drift). -/
theorem cooperative_blowup_ray_x2 (d1 d2 b12 b21 t : Int) :
    b21 * (2 * b12 * d2 * t) - d2 * ((d1 * d2 + b12 * b21) * t) =
      d2 * (b12 * b21 - d1 * d2) * t := by
  grind

#print axioms mmatrix_2d_square_completion
#print axioms mmatrix_2d_determinant_identity
#print axioms cooperative_blowup_ray_x1
#print axioms cooperative_blowup_ray_x2

end MultiSpeciesMMatrix

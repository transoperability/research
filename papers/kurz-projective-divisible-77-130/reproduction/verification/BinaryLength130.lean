import Lean

/-- If the binary projective moment identity holds, the shifted dimension
    (the dimension minus one) is at least nine. -/
theorem binary_length_130_shifted_dimension (d S : Nat)
    (moment : 512 * (10 + S) = 35 * 2 ^ d) : 9 ≤ d := by
  apply Nat.le_of_not_gt
  intro smaller
  have cases : d = 0 ∨ d = 1 ∨ d = 2 ∨ d = 3 ∨ d = 4 ∨
      d = 5 ∨ d = 6 ∨ d = 7 ∨ d = 8 := by omega
  rcases cases with h | h | h | h | h | h | h | h | h <;>
    subst d <;> simp only [Nat.reducePow, Nat.reduceMul] at moment <;> omega

#print axioms binary_length_130_shifted_dimension

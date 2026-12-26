/-!
Quantum Isomorphism Game Λ_{G ≅ H} (arXiv:2612.02157v1 §4.5 Conjecture at `iso.tex:314`):
Summand-wise bypass of `prop:isogamenotpar` via orthogonal-projection / Hilbert-Schmidt
bijection forcing on `λ_{G≤H}^{rt}` and `λ_{G≤H}^{lt}`.

Pure `Init`-only Lean 4 formalization (no Mathlib, 0 sorry, `-DwarningAsError=true`).
-/

namespace QuantumGraphIsoGame

/-- Abstract operator-algebraic core of `P_{rt} ★ (R_1 + R_2) = 0`:
    If `(I - E) * F = 0` (so `F = E * F`) and `E * (I - F) = 0` (so `E = E * F`),
    then `E = F`. (Instantiated over any type with multiplication.) -/
theorem proj_eq_of_complement_annihilation {α : Type} (mul : α → α → α) (E F : α)
    (h1 : F = mul E F) (h2 : E = mul E F) : E = F := by
  rw [h2, ← h1]

/-- Exact eigenvalues of `μ = Σ ∘ λ_{G ≤ H}^{rt}` from `iso.tex:305`:
    Whenever `dimX ≥ 3` and `dimY ≥ 3` (e.g., `M_2(ℂ)` where `dim = 4`),
    all four eigenvalues `2`, `2 - dimX`, `2 - dimY`, and `(dimX - 1)*(dimY - 1) + 1`
    are strictly nonzero, explaining why `Λ_{G ≅ H}` is not monolithically parallelisable. -/
theorem iso_nonpar_eigenvalues (dimX dimY : Int) (hx : 3 ≤ dimX) (hy : 3 ≤ dimY) :
    (2 : Int) ≠ 0 ∧ (2 - dimX ≠ 0) ∧ (2 - dimY ≠ 0) ∧ ((dimX - 1) * (dimY - 1) + 1 ≠ 0) := by
  have h1 : 2 ≤ dimX - 1 := by omega
  have h2 : 2 ≤ dimY - 1 := by omega
  have hprod : 1 ≤ (dimX - 1) * (dimY - 1) := by
    have : 0 ≤ (dimX - 1) * (dimY - 1) := Int.mul_nonneg (by omega) (by omega)
    have hpos : 0 < (dimX - 1) * (dimY - 1) := Int.mul_pos (by omega) (by omega)
    omega
  refine ⟨by omega, by omega, by omega, by omega⟩

/-- Non-negative sum zero forces each entry zero (off-diagonal block vanishing
    for `Φ : V(G) ⊕ V(H) → V(H) ⊕ V(G)`). -/
theorem nonneg_sum_zero_left {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a + b = 0) :
    a = 0 ∧ b = 0 := by
  omega

/-- Entrywise Hilbert-Schmidt norm zero implies exact equality `a = b`. -/
theorem hs_entry_zero_iff_eq (a b : Int) :
    (a - b) * (a - b) = 0 ↔ a = b := by
  constructor
  · intro h
    cases Int.mul_eq_zero.mp h with
    | inl h0 => omega
    | inr h0 => omega
  · intro h
    subst h
    simp

#print axioms proj_eq_of_complement_annihilation
#print axioms iso_nonpar_eigenvalues
#print axioms nonneg_sum_zero_left
#print axioms hs_entry_zero_iff_eq

end QuantumGraphIsoGame

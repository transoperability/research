import Mathlib.Data.Finset.Max
import Mathlib.Data.Int.Order.Basic
import Lean.Elab.Tactic.Omega

namespace MarkerTranslation

theorem finite_forward_invariance_forces_zero (s : Finset ℤ) (hs : s.Nonempty)
    (k : ℤ) (h : ∀ x ∈ s, x + k ∈ s) : k = 0 := by
  have hmax := Finset.le_max' s (s.max' hs + k) (h _ (Finset.max'_mem s hs))
  have hmin := Finset.min'_le s (s.min' hs + k) (h _ (Finset.min'_mem s hs))
  omega

theorem move_some_marker (s : Finset ℤ) (hs : s.Nonempty) (k : ℤ) (hk : k ≠ 0) :
    ∃ x ∈ s, x + k ∉ s := by
  by_contra h
  apply hk
  apply finite_forward_invariance_forces_zero s hs k
  intro x hx
  by_contra hm
  exact h ⟨x, hx, hm⟩

#print axioms finite_forward_invariance_forces_zero
#print axioms move_some_marker

end MarkerTranslation

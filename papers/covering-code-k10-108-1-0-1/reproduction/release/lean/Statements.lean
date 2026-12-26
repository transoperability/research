/-
K(10,1) ≥ 108 — statement file (specification only), in the style of a Mathlib-only statement file.
The two main claims are stated as `Prop`s with Mathlib definitions and are NOT proved here:
the proof of `Statement108` is the certificate chain of the manuscript, not a Lean proof.
The arithmetic facts used in the text are proved below by `decide`.
-/
import Mathlib

namespace K10

/-- Binary words of length 10. -/
abbrev Word := Fin 10 → ZMod 2

/-- `C` has covering radius at most 1: every word is within Hamming distance 1 of a codeword. -/
def IsCovering (C : Finset Word) : Prop :=
  ∀ x : Word, ∃ c ∈ C, hammingDist x c ≤ 1

/-- Theorem 1 of the manuscript: K(10,1) ≥ 108. -/
def Statement108 : Prop :=
  ∀ C : Finset Word, IsCovering C → 108 ≤ C.card

/-- Theorem 2, lower bound: a covering invariant under translation by a subspace of dimension ≥ 3
has at least 128 words. -/
def Statement128 : Prop :=
  ∀ (C : Finset Word) (V : Submodule (ZMod 2) Word),
    3 ≤ Module.finrank (ZMod 2) V → (∀ c ∈ C, ∀ v ∈ V, c + v ∈ C) → IsCovering C → 128 ≤ C.card

/-- Theorem 2, sharpness: such a covering with exactly 128 words exists. -/
def Statement128Sharp : Prop :=
  ∃ (C : Finset Word) (V : Submodule (ZMod 2) Word),
    3 ≤ Module.finrank (ZMod 2) V ∧ (∀ c ∈ C, ∀ v ∈ V, c + v ∈ C) ∧ IsCovering C ∧ C.card = 128

/-! ### Arithmetic used in the manuscript (checked) -/

/-- Corollary 6: the cells 47 ≤ c ≤ 53, 432 − 8c ≤ u ≤ 103 − c number 7c − 328 per c, 154 in all. -/
theorem cells_per_c : (List.range 7).map (fun i => (103 - (47 + i)) + 1 - (432 - 8 * (47 + i))) = [1, 8, 15, 22, 29, 36, 43] := by
  decide

theorem cells_total : ([1, 8, 15, 22, 29, 36, 43] : List ℕ).sum = 154 := by
  decide

/-- Theorem 5: for u* = 1..10 (and w ≤ 10 − u*), twice the per-unit constants are ≤ 2·25 and ≤ 2·33. -/
theorem cut_constant_25 : ∀ u ∈ List.range' 1 10,
    2 * (2 * (10 - u) + 1) + (12 - u) * (u - 1) ≤ 50 := by
  decide

theorem cut_constant_33 : ∀ u ∈ List.range' 1 10,
    2 * (2 * (10 - u) + 1) + (12 - u) * (u - 1) + 8 + 2 * (u - 1) ≤ 66 := by
  decide

/-- Theorem 5: total excess of a 107-word covering, the weight bound and the final rounding. -/
theorem excess_107 : 11 * 107 - 1024 = 153 := by decide
theorem weight_bound : 10 * (9 * 54 - 405) = 810 := by decide
theorem f_sigma : (810 + 2 * 153 + 32) / 33 = 34 ∧ (34 + 9) / 10 = 4 := by decide

/-- Proposition 4(i): 512 − (8c + 80) = 432 − 8c. -/
theorem row_i (c : ℕ) (h : 8 * c + 80 ≤ 512) : 512 - (8 * c + 80) = 432 - 8 * c := by omega

end K10

#print axioms K10.cells_per_c
#print axioms K10.cut_constant_25
#print axioms K10.cut_constant_33
#print axioms K10.f_sigma
#print axioms K10.row_i

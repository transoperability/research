/-
K₂(10,1) ≥ 108 — top-level assembly.
Proves Statement108 from the global cut, row (i) and the certificate-closed cell exclusion.
Padding (≤107 → exactly 107) and the smaller-half bound are proved here.
-/
import Warp.K10.Defs

namespace Warp.K10

lemma covering_mono {C D : Finset Word} (h : C ⊆ D) (hC : IsCovering C) : IsCovering D := by
  intro x
  obtain ⟨c, hc, hd⟩ := hC x
  exact ⟨c, h hc, hd⟩

lemma card_word : Fintype.card Word = 1024 := by
  simp [Word, ZMod.card]

/-- Link 1: a covering with at most 107 words gives one with exactly 107. -/
theorem padding (C : Finset Word) (hC : IsCovering C) (h : C.card ≤ 107) :
    ∃ D : Finset Word, IsCovering D ∧ D.card = 107 := by
  obtain ⟨D, hCD, hD⟩ := Finset.exists_superset_card_eq h (by rw [card_word]; norm_num)
  exact ⟨D, covering_mono hCD hC, hD⟩

lemma zmod2_ne_zero (a : ZMod 2) : a ≠ 0 ↔ a = 1 := by
  revert a; decide

lemma S_card_add (C : Finset Word) (j : Fin 10) : (S C j 0).card + (S C j 1).card = C.card := by
  have h1 : S C j 1 = C.filter (fun x => ¬ x j = 0) := by
    unfold S; congr 1; ext x; exact (zmod2_ne_zero (x j)).symm
  rw [h1]; unfold S
  exact Finset.card_filter_add_card_filter_not _

/-- The smaller half of a 107-word code has at most 53 words. -/
theorem cc_le (C : Finset Word) (hC : C.card = 107) (j : Fin 10) : cc C j ≤ 53 := by
  have h := S_card_add C j
  unfold cc small
  split_ifs with hle <;> omega

/-- Corollary 6 from the global cut and row (i). -/
theorem cells_of_cut (C : Finset Word) (hC : C.card = 107) (j : Fin 10)
    (hf : 4 ≤ ff C j) (hr : 432 ≤ 8 * cc C j + uu C j) : InCells154 (cc C j) (uu C j) := by
  have h53 := cc_le C hC j
  unfold ff at hf
  rw [hC] at hf
  refine ⟨?_, h53, hr, ?_⟩ <;> omega

/-- **Theorem 1 (assembly).** K(10,1) ≥ 108 follows from the global cut, row (i) and the cell exclusion. -/
theorem statement108_of (hG : GlobalCutStmt) (hR : RowIStmt) (hX : CellsExcludedStmt) : Statement108 := by
  intro C hC
  by_contra hlt
  obtain ⟨D, hD, hDc⟩ := padding C hC (by omega)
  obtain ⟨j, hj⟩ := hG D hD hDc
  exact hX D hD hDc j hj (cells_of_cut D hDc j hj (hR D hD hDc j))

end Warp.K10

#print axioms Warp.K10.statement108_of
#print axioms Warp.K10.padding
#print axioms Warp.K10.cells_of_cut

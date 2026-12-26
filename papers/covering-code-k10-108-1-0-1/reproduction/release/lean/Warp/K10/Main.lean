/-
K₂(10,1) ≥ 108 — main theorem with every hypothesis named.
  * `LitA93`            : A(9,3) ≤ 40 in F₂⁹ (Best 1980) — literature, stated in its own space.
  * `GlobalCutStmt`     : Theorem 5 (global cut) — proved in GlobalCut.lean and applied in Final.lean.
  * `CellsExcludedStmt` : Section 5 — closed outside Lean by integer certificates and the two-verifier gate.
Everything else in the chain (padding, smaller half, row (i), the 154 cells, the isometry of a half with F₂⁹)
is proved in Lean here and in `Assembly.lean`, `Rows.lean`.
-/
import Warp.K10.Assembly
import Warp.K10.Rows

namespace Warp.K10
open Finset

/-- Delete coordinate `j`. -/
def restrict (j : Fin 10) (x : Word) : Fin 9 → ZMod 2 := fun i => x (j.succAbove i)

lemma dist_restrict (j : Fin 10) (x y : Word) (h : x j = y j) :
    hammingDist x y = hammingDist (restrict j x) (restrict j y) := by
  unfold hammingDist restrict
  rw [card_filter, card_filter, Fin.sum_univ_succAbove _ j]
  simp [h]

/-- The literature bound in its own space transfers to every half of the 10-cube. -/
theorem litA93half_of_litA93 (hA : LitA93) : LitA93half := by
  intro j b T hT hd
  have hj : ∀ x ∈ T, x j = b := fun x hx => mem_half.mp (hT hx)
  have hinj : Set.InjOn (restrict j) T := by
    intro x hx y hy hxy
    have h0 : hammingDist x y = 0 := by
      rw [dist_restrict j x y ((hj x hx).trans (hj y hy).symm), hxy, hammingDist_self]
    exact hammingDist_eq_zero.mp h0
  rw [← card_image_of_injOn hinj]
  apply hA
  intro u hu v hv huv
  obtain ⟨x, hx, rfl⟩ := mem_image.mp hu
  obtain ⟨y, hy, rfl⟩ := mem_image.mp hv
  have hxy : x ≠ y := fun h => huv (by rw [h])
  rw [← dist_restrict j x y ((hj x hx).trans (hj y hy).symm)]
  exact hd x hx y hy hxy

/-- **Theorem 1.** K₂(10,1) ≥ 108, from A(9,3) ≤ 40, the global cut, and the certificate-closed cell exclusion. -/
theorem statement108 (hA : LitA93) (hG : GlobalCutStmt) (hX : CellsExcludedStmt) : Statement108 :=
  statement108_of hG (rowI_of_lit (litA93half_of_litA93 hA)) hX

end Warp.K10

#print axioms Warp.K10.statement108
#print axioms Warp.K10.litA93half_of_litA93

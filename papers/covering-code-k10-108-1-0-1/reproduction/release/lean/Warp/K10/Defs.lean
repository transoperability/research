/-
K₂(10,1) ≥ 108 — shared definitions and the interface statements of the proof chain.
Every `Prop` below named `…Stmt` is an obligation. It is proved in Lean, or it is
closed outside Lean (certificates, literature) and appears as an explicit hypothesis of the final theorem.
-/
import Mathlib

namespace Warp.K10

/-- Binary words of length 10. -/
abbrev Word := Fin 10 → ZMod 2

/-- `C` has covering radius at most 1. -/
def IsCovering (C : Finset Word) : Prop :=
  ∀ x : Word, ∃ c ∈ C, hammingDist x c ≤ 1

/-- Theorem 1: K(10,1) ≥ 108. -/
def Statement108 : Prop :=
  ∀ C : Finset Word, IsCovering C → 108 ≤ C.card

/-- Unit vector. -/
def e (j : Fin 10) : Word := Pi.single j 1

/-- The half `{x : x j = b}` (512 points). -/
def half (j : Fin 10) (b : ZMod 2) : Finset Word := Finset.univ.filter (fun x => x j = b)

/-- Words of `C` in the half `{x j = b}`. -/
def S (C : Finset Word) (j : Fin 10) (b : ZMod 2) : Finset Word := C.filter (fun x => x j = b)

/-- Points of the half not covered from inside the half. -/
def U (C : Finset Word) (j : Fin 10) (b : ZMod 2) : Finset Word :=
  (half j b).filter (fun x => ∀ s ∈ S C j b, 1 < hammingDist x s)

/-- The side with fewer words (ties go to 0). -/
def small (C : Finset Word) (j : Fin 10) : ZMod 2 :=
  if (S C j 0).card ≤ (S C j 1).card then 0 else 1

/-- `c_j`, `u_j`, `f_j` of the manuscript for the smaller half of cut `j`. -/
def cc (C : Finset Word) (j : Fin 10) : ℕ := (S C j (small C j)).card
def uu (C : Finset Word) (j : Fin 10) : ℕ := (U C j (small C j)).card
def ff (C : Finset Word) (j : Fin 10) : ℤ := (C.card : ℤ) - cc C j - uu C j

/-- The 154 cells of Corollary 6. -/
def InCells154 (c u : ℕ) : Prop := 47 ≤ c ∧ c ≤ 53 ∧ 432 ≤ 8 * c + u ∧ c + u ≤ 103

/-! ### Obligations -/

/-- Lemma 3 (half reduction). Not used by the main theorem. -/
def HalfReductionStmt : Prop :=
  ∀ C : Finset Word, IsCovering C → ∀ (j : Fin 10) (b : ZMod 2),
    U C j b ⊆ (C \ S C j b).image (fun y => y + e j)

/-- Theorem 5 (global cut). Input to the modular assembly in Main.lean. -/
def GlobalCutStmt : Prop :=
  ∀ C : Finset Word, IsCovering C → C.card = 107 → ∃ j : Fin 10, 4 ≤ ff C j

/-- Literature: A(9,3) = 40 (Best 1980), used as an upper bound. -/
def LitA93 : Prop :=
  ∀ T : Finset (Fin 9 → ZMod 2), (∀ x ∈ T, ∀ y ∈ T, x ≠ y → 3 ≤ hammingDist x y) → T.card ≤ 40

/-- Proposition 4(i). Proved in `Rows.lean` from `LitA93`. -/
def RowIStmt : Prop :=
  ∀ C : Finset Word, IsCovering C → C.card = 107 → ∀ j : Fin 10, 432 ≤ 8 * cc C j + uu C j

/-- Section 5: every cell is excluded. Closed OUTSIDE Lean by the integer certificates and the gate. -/
def CellsExcludedStmt : Prop :=
  ∀ C : Finset Word, IsCovering C → C.card = 107 → ∀ j : Fin 10,
    4 ≤ ff C j → InCells154 (cc C j) (uu C j) → False

end Warp.K10

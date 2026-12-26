import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Fintype.Prod

open Finset
open scoped BigOperators

namespace CoveringCodes.Class21

theorem layer_count {X I : Type*} [Fintype X] [DecidableEq X] [Fintype I]
    (n : X → ℕ) (shift : I → X ↪ X)
    (d : ℕ) (hd : Fintype.card I = d) (hdpos : 0 < d)
    (demand : ∀ x, n x = 0 → 2*d ≤ ∑ i : I, n (shift i x)) :
    Fintype.card X ≤ ∑ x : X, n x := by
  classical
  let E : Finset X := univ.filter (fun x => n x = 0)
  let excess (x : X) : ℕ := n x - 1
  have hcount : (∑ x : X, n x) + E.card = Fintype.card X + ∑ x : X, excess x := by
    have hp : ∀ x : X, n x + (if n x = 0 then 1 else 0) = 1 + excess x := by
      intro x
      by_cases h : n x = 0
      · simp [excess, h]
      · simp only [h, ite_false, excess]
        omega
    have hs := Finset.sum_congr (s₁ := (univ : Finset X)) rfl (fun x _ => hp x)
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib] at hs
    simpa [E, Finset.sum_ite, ← Finset.card_eq_sum_ones] using hs
  have hex (x : X) (hx : x ∈ E) : d ≤ ∑ i : I, excess (shift i x) := by
    have hz : n x = 0 := (Finset.mem_filter.mp hx).2
    have hb : (∑ i : I, n (shift i x)) ≤ ∑ i : I, (1 + excess (shift i x)) := by
      apply Finset.sum_le_sum
      intro i _
      simp only [excess]
      omega
    rw [Finset.sum_add_distrib] at hb
    simp [hd] at hb
    have hh := demand x hz
    omega
  have hlow : E.card * d ≤ ∑ x ∈ E, ∑ i : I, excess (shift i x) := by
    simpa using (Finset.sum_le_sum (s := E) (fun x hx => hex x hx) :
      (∑ _x ∈ E, d) ≤ ∑ x ∈ E, ∑ i : I, excess (shift i x))
  have hup : (∑ x ∈ E, ∑ i : I, excess (shift i x)) ≤ d * ∑ y : X, excess y := by
    rw [Finset.sum_comm]
    calc
      (∑ i : I, ∑ x ∈ E, excess (shift i x)) ≤ ∑ _i : I, ∑ y : X, excess y := by
        apply Finset.sum_le_sum
        intro i _
        rw [← Finset.sum_map]
        exact Finset.sum_le_sum_of_subset (Finset.subset_univ _)
      _ = _ := by simp [hd]
  have hmul : d * E.card ≤ d * ∑ x : X, excess x := by
    rw [Nat.mul_comm d E.card]
    exact hlow.trans hup
  have hE : E.card ≤ ∑ x : X, excess x :=
    Nat.le_of_mul_le_mul_left hmul hdpos
  omega

abbrev Layer := Fin 16
abbrev Colour := Fin 8
abbrev Point := Layer × Colour

def step (i : Fin 4) (x : Layer) : Layer :=
  ⟨(x.val ^^^ (2^i.val)) % 16, Nat.mod_lt _ (by decide)⟩

theorem step_involutive : ∀ (i : Fin 4) (x : Layer), step i (step i x) = x := by
  decide

def stepEmb (i : Fin 4) : Layer ↪ Layer where
  toFun := step i
  inj' := by
    intro x y h
    simpa only [step_involutive] using congrArg (step i) h

def mask (p : Point) : ℕ := p.1.val + 16 * p.2.val

def directions : List ℕ := [0, 1, 2, 4, 8, 16, 32, 48, 64, 80, 96]

def Covers (s p : Point) : Prop :=
  (mask s ^^^ mask p) ∈ directions

instance (s p : Point) : Decidable (Covers s p) := by
  unfold Covers
  infer_instance

theorem cross_shape : ∀ (s p : Point), s.1 = p.1 ∨ ¬ Covers s p ∨
    (s.2 = p.2 ∧ ∃ i : Fin 4, s.1 = step i p.1) := by
  native_decide

def colours (S : Finset Point) (x : Layer) : Finset Colour :=
  univ.filter (fun c => (x,c) ∈ S)

theorem layer_colours_sum (S : Finset Point) : (∑ x : Layer, (colours S x).card) = S.card := by
  have hs := Finset.card_eq_sum_card_fiberwise
    (s := S) (t := (univ : Finset Layer)) (f := Prod.fst) (by simp)
  rw [hs]
  apply Finset.sum_congr rfl
  intro x _
  let e : Colour ↪ Point := ⟨fun c => (x,c), fun _ _ h => (Prod.mk.inj h).2⟩
  have hmap : (colours S x).map e = S.filter (fun p => p.1 = x) := by
    ext p
    rcases p with ⟨y,c⟩
    simp only [colours, Finset.mem_map, Finset.mem_filter, Finset.mem_univ, true_and]
    change (∃ a, (x,a) ∈ S ∧ (x,a) = (y,c)) ↔ (y,c) ∈ S ∧ y = x
    constructor
    · rintro ⟨a,h,hp⟩
      exact ⟨hp ▸ h, (Prod.mk.inj hp).1.symm⟩
    · rintro ⟨h,rfl⟩
      exact ⟨c,h,rfl⟩
  rw [← hmap, Finset.card_map]

theorem lower (S : Finset Point) (h : ∀ p : Point, ∃ s ∈ S, Covers s p) : 16 ≤ S.card := by
  have hd (x : Layer) (hz : (colours S x).card = 0) :
      2*4 ≤ ∑ i : Fin 4, (colours S (stepEmb i x)).card := by
    have huy : (univ : Finset Colour) ⊆ univ.biUnion (fun i : Fin 4 => colours S (stepEmb i x)) := by
      intro c _
      obtain ⟨s, hs, hcov⟩ := h (x,c)
      have empty : colours S x = ∅ := Finset.card_eq_zero.mp hz
      rcases cross_shape s (x,c) with h1 | h2 | ⟨h3,i,h4⟩
      · obtain ⟨y,a⟩ := s
        change y = x at h1
        subst y
        have hm : a ∈ colours S x := by simpa [colours] using hs
        simp [empty] at hm
      · exact (h2 hcov).elim
      · apply Finset.mem_biUnion.mpr
        refine ⟨i, Finset.mem_univ _, ?_⟩
        have he : s = (step i x,c) := Prod.ext h4 h3
        rw [he] at hs
        exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hs⟩
    have h8 := Finset.card_le_card huy
    exact h8.trans Finset.card_biUnion_le
  have hh := layer_count (fun x => (colours S x).card) stepEmb 4 (by decide) (by decide) hd
  rw [layer_colours_sum] at hh
  exact hh

def witness : Finset Point :=
  univ.image (fun x : Layer => (x, if x.val % 2 = 0 then (0 : Colour) else 7))

theorem witness_size : witness.card = 16 := by native_decide

theorem witness_cover : ∀ p : Point, ∃ s ∈ witness, Covers s p := by native_decide

theorem exact_minimum :
    (∀ S : Finset Point, (∀ p : Point, ∃ s ∈ S, Covers s p) → 16 ≤ S.card) ∧
    (∃ S : Finset Point, S.card = 16 ∧ ∀ p : Point, ∃ s ∈ S, Covers s p) :=
  ⟨lower, ⟨witness,witness_size,witness_cover⟩⟩

#print axioms layer_count
#print axioms exact_minimum

end CoveringCodes.Class21

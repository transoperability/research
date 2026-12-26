/-
  extension · PARITY COLLAPSE — Lean 4 / Mathlib v4.35.0 formalisation skeleton (, 2026-11-29)
  Concepts are subsets of a finite domain α (a concept c : Finset α is its set of 1-coordinates), a class is
  C : Finset (Finset α).  Shattering and VC dimension are Mathlib's `Finset.Shatters` / `Finset.vcDim`.
  Main claim (VC dimension ≤ 2 ⇒ some concept has a teaching set of size ≤ 5) is stated with `sorry` for now;
  the recursive-teaching corollary (RTD ≤ 5) is proved from it here.
-/
import Mathlib.Combinatorics.SetFamily.Shatter

open Finset

namespace extension

variable {α : Type*} [DecidableEq α]

/-- `T` teaches `c` inside `C`: every concept of `C` that agrees with `c` on `T` is `c`. -/
def Teaches (C : Finset (Finset α)) (c T : Finset α) : Prop :=
  ∀ c' ∈ C, c' ∩ T = c ∩ T → c' = c

/-- Some concept of `C` has a teaching set of size at most `k` (TSmin(C) ≤ k). -/
def TSminLE (C : Finset (Finset α)) (k : ℕ) : Prop :=
  ∃ c ∈ C, ∃ T : Finset α, T.card ≤ k ∧ Teaches C c T

/-- Recursive teaching with sets of size ≤ k: peel one concept with a small teaching set, then recurse. -/
def RecTeach (k : ℕ) : Finset (Finset α) → Prop := fun C =>
  ∀ D ⊆ C, D.Nonempty → TSminLE D k

/-- Teaching sets are inherited by subclasses. -/
lemma Teaches.mono {C D : Finset (Finset α)} {c T : Finset α} (hDC : D ⊆ C) (h : Teaches C c T) :
    Teaches D c T := fun c' hc' he => h c' (hDC hc') he

/-- The VC dimension does not increase under passing to a subclass. -/
lemma vcDim_le_of_subset {C D : Finset (Finset α)} (hDC : D ⊆ C) : D.vcDim ≤ C.vcDim :=
  Finset.vcDim_mono hDC


/-- The fibre of `C` through `c` on the coordinate set `Y`: concepts agreeing with `c` on `Y`. -/
def fiber (C : Finset (Finset α)) (Y c : Finset α) : Finset (Finset α) :=
  C.filter (fun c' => c' ∩ Y = c ∩ Y)

lemma mem_fiber {C : Finset (Finset α)} {Y c c' : Finset α} :
    c' ∈ fiber C Y c ↔ c' ∈ C ∧ c' ∩ Y = c ∩ Y := Finset.mem_filter

lemma self_mem_fiber {C : Finset (Finset α)} {Y c : Finset α} (hc : c ∈ C) : c ∈ fiber C Y c :=
  mem_fiber.2 ⟨hc, rfl⟩

/-- Ring 0: if the fibre through `c` on `Y` is a single concept, `Y` teaches `c`. -/
lemma teaches_of_fiber_eq_singleton {C : Finset (Finset α)} {Y c : Finset α}
    (h : fiber C Y c = {c}) : Teaches C c Y := by
  intro c' hc' he
  have : c' ∈ fiber C Y c := mem_fiber.2 ⟨hc', he⟩
  rw [h] at this
  exact Finset.mem_singleton.1 this

/-- Ring 0′: the whole domain teaches every concept. -/
lemma teaches_univ [Fintype α] {C : Finset (Finset α)} {c : Finset α} : Teaches C c Finset.univ := by
  intro c' _ he
  simpa using he

/-- Small domains: with at most five coordinates the whole domain is a teaching set of size ≤ 5. -/
lemma tsmin_of_card_le_five [Fintype α] (C : Finset (Finset α)) (hC : C.Nonempty)
    (hα : Fintype.card α ≤ 5) : TSminLE C 5 := by
  obtain ⟨c, hc⟩ := hC
  exact ⟨c, hc, Finset.univ, by simpa using hα, teaches_univ⟩


/-! ### Ring 1(a): a fixed coordinate whose both sides shatter a pair gives a shattered triple -/

/-- If the concepts without `i` and the concepts with `i` both shatter `e` (with `i ∉ e`),
then `C` shatters `insert i e`. -/
lemma shatters_insert_of_both_sides {C : Finset (Finset α)} {e : Finset α} {i : α} (hi : i ∉ e)
    (h0 : (C.filter (fun u => i ∉ u)).Shatters e) (h1 : (C.filter (fun u => i ∈ u)).Shatters e) :
    C.Shatters (insert i e) := by
  intro t ht
  by_cases hit : i ∈ t
  · have hsub : t.erase i ⊆ e := by
      intro x hx
      have hx' := Finset.mem_erase.1 hx
      have := ht hx'.2
      rcases Finset.mem_insert.1 this with h | h
      · exact absurd h hx'.1
      · exact h
    obtain ⟨u, hu, hut⟩ := h1 hsub
    rw [Finset.mem_filter] at hu
    refine ⟨u, hu.1, ?_⟩
    rw [Finset.insert_inter_of_mem hu.2, hut, Finset.insert_erase hit]
  · have hsub : t ⊆ e := by
      intro x hx
      have := ht hx
      rcases Finset.mem_insert.1 this with h | h
      · exact absurd (h ▸ hx) hit
      · exact h
    obtain ⟨u, hu, hut⟩ := h0 hsub
    rw [Finset.mem_filter] at hu
    refine ⟨u, hu.1, ?_⟩
    rw [Finset.insert_inter_of_notMem hu.2, hut]

/-- Consequently, under VC dimension ≤ 2, the two sides of a coordinate `i ∉ e` cannot both shatter a pair `e`. -/
lemma not_both_sides_shatter {C : Finset (Finset α)} {e : Finset α} {i : α} (hvc : C.vcDim ≤ 2)
    (he : e.card = 2) (hi : i ∉ e)
    (h0 : (C.filter (fun u => i ∉ u)).Shatters e) (h1 : (C.filter (fun u => i ∈ u)).Shatters e) : False := by
  have hs := shatters_insert_of_both_sides hi h0 h1
  have := hs.card_le_vcDim
  rw [Finset.card_insert_of_notMem hi, he] at this
  omega

/-- MAIN THEOREM (PARITY COLLAPSE, internal v1.0 sha256 6850aae8…): to be formalised ring by ring. -/
theorem parity_collapse [Fintype α] (C : Finset (Finset α)) (hC : C.Nonempty) (hvc : C.vcDim ≤ 2) :
    TSminLE C 5 := by
  sorry

/-- COROLLARY: every class of VC dimension ≤ 2 has recursive teaching dimension ≤ 5. -/
theorem rtd_le_five [Fintype α] (C : Finset (Finset α)) (hvc : C.vcDim ≤ 2) : RecTeach 5 C := by
  intro D hDC hD
  exact parity_collapse D hD ((vcDim_le_of_subset hDC).trans hvc)

end extension

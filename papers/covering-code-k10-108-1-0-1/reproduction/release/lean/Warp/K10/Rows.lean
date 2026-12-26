/-
K₂(10,1) ≥ 108 — Proposition 4(i): 8c + u ≥ 432.
Proof = the deletion argument of the manuscript. The literature value A(9,3) = 40 (Best 1980) enters only as
the hypothesis `LitA93half` (distance-3 codes inside a half have at most 40 words).
-/
import Warp.K10.Defs

namespace Warp.K10
open Finset

/-- Points of the half `{x j = b}` within distance one of `S`. -/
def Nh (j : Fin 10) (b : ZMod 2) (S : Finset Word) : Finset Word :=
  (half j b).filter (fun x => ∃ s ∈ S, hammingDist x s ≤ 1)

/-- A(9,3) ≤ 40, read inside a half of the 10-cube. -/
def LitA93half : Prop :=
  ∀ (j : Fin 10) (b : ZMod 2) (T : Finset Word), T ⊆ half j b →
    (∀ x ∈ T, ∀ y ∈ T, x ≠ y → 3 ≤ hammingDist x y) → T.card ≤ 40

lemma zmod2_eq_add_one {a c : ZMod 2} (h : a ≠ c) : a = c + 1 := by
  revert a c; decide

lemma zmod2_ne_add_one (a : ZMod 2) : a ≠ a + 1 := by
  revert a; decide

lemma e_self (i : Fin 10) : e i i = 1 := by simp [e]

lemma e_ne {i k : Fin 10} (h : k ≠ i) : e i k = 0 := by simp [e, h]

lemma diff_add_e (s : Word) (i : Fin 10) :
    (univ.filter fun k => s k ≠ (s + e i) k) = {i} := by
  ext k
  by_cases h : k = i
  · subst h; simp [e_self, zmod2_ne_add_one]
  · simp [e_ne h, h]

lemma dist_add_e (s : Word) (i : Fin 10) : hammingDist s (s + e i) = 1 := by
  unfold hammingDist; rw [diff_add_e]; simp

lemma dist_add_e' (s : Word) (i : Fin 10) : hammingDist (s + e i) s = 1 := by
  rw [hammingDist_comm]; exact dist_add_e s i

lemma eq_add_e_of_dist_one {x s : Word} (h : hammingDist x s = 1) : ∃ i, x = s + e i := by
  unfold hammingDist at h
  obtain ⟨i, hi⟩ := Finset.card_eq_one.mp h
  refine ⟨i, funext fun k => ?_⟩
  have hk := Finset.ext_iff.mp hi k
  simp only [mem_filter, mem_univ, true_and, mem_singleton] at hk
  by_cases hki : k = i
  · subst hki
    have hne : x k ≠ s k := hk.mpr rfl
    simp [e_self, zmod2_eq_add_one hne]
  · have heq : x k = s k := by
      by_contra hne; exact hki (hk.mp hne)
    simp [e_ne hki, heq]

lemma mem_half {j : Fin 10} {b : ZMod 2} {x : Word} : x ∈ half j b ↔ x j = b := by
  simp [half]

/-- A point of the half has at most ten points of the half within distance one. -/
lemma Nh_single_card (j : Fin 10) (b : ZMod 2) (s : Word) (hs : s ∈ half j b) :
    (Nh j b {s}).card ≤ 10 := by
  have hsub : Nh j b {s} ⊆ insert s ((univ.erase j).image (fun i => s + e i)) := by
    intro x hx
    simp only [Nh, mem_filter, mem_singleton, exists_eq_left] at hx
    obtain ⟨hxh, hd⟩ := hx
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp hd with h0 | h1
    · exact mem_insert.mpr (Or.inl (hammingDist_eq_zero.mp h0))
    · obtain ⟨i, rfl⟩ := eq_add_e_of_dist_one h1
      refine mem_insert.mpr (Or.inr (mem_image.mpr ⟨i, mem_erase.mpr ⟨?_, mem_univ _⟩, rfl⟩))
      intro hij; subst hij
      rw [mem_half] at hxh hs
      simp [e_self] at hxh
      exact zmod2_ne_add_one (s i) (hs.trans hxh.symm)
  calc (Nh j b {s}).card ≤ (insert s ((univ.erase j).image (fun i => s + e i))).card := card_le_card hsub
    _ ≤ ((univ.erase j).image (fun i => s + e i)).card + 1 := card_insert_le _ _
    _ ≤ (univ.erase j).card + 1 := by gcongr; exact card_image_le
    _ = 10 := by simp

lemma mem_Nh_single {j : Fin 10} {b : ZMod 2} {x s : Word} :
    x ∈ Nh j b {s} ↔ x ∈ half j b ∧ hammingDist x s ≤ 1 := by
  simp [Nh]

/-- Two words of a half at distance one or two share at least two points of the half within distance one. -/
lemma Nh_sdiff_card (j : Fin 10) (b : ZMod 2) (s t : Word) (hs : s ∈ half j b) (ht : t ∈ half j b)
    (hst : s ≠ t) (hd : hammingDist s t ≤ 2) : (Nh j b {s} \ Nh j b {t}).card ≤ 8 := by
  have key : ∃ p q : Word, p ≠ q ∧ p ∈ Nh j b {s} ∩ Nh j b {t} ∧ q ∈ Nh j b {s} ∩ Nh j b {t} := by
    have hpos : hammingDist s t ≠ 0 := fun h => hst (hammingDist_eq_zero.mp h)
    rcases (by omega : hammingDist s t = 1 ∨ hammingDist s t = 2) with h1 | h2
    · refine ⟨s, t, hst, ?_, ?_⟩
      · simp only [mem_inter, mem_Nh_single]; exact ⟨⟨hs, by simp⟩, ⟨hs, by omega⟩⟩
      · simp only [mem_inter, mem_Nh_single]
        exact ⟨⟨ht, by rw [hammingDist_comm]; omega⟩, ⟨ht, by simp⟩⟩
    · have h2' := h2
      unfold hammingDist at h2'
      obtain ⟨i, k, hik, hfk⟩ := Finset.card_eq_two.mp h2'
      have hmem := fun m => Finset.ext_iff.mp hfk m
      simp only [mem_filter, mem_univ, true_and, mem_insert, mem_singleton] at hmem
      have hj : s j = t j := by rw [mem_half] at hs ht; rw [hs, ht]
      have hij : i ≠ j := by intro h; subst h; exact (hmem i).mpr (Or.inl rfl) hj
      have hkj : k ≠ j := by intro h; subst h; exact (hmem k).mpr (Or.inr rfl) hj
      have ht_eq : t = s + e i + e k := by
        funext m
        by_cases hmi : m = i
        · subst hmi
          have hne : s m ≠ t m := (hmem m).mpr (Or.inl rfl)
          have := zmod2_eq_add_one (Ne.symm hne)
          simp [e_self, e_ne hik, this]
        · by_cases hmk : m = k
          · subst hmk
            have hne : s m ≠ t m := (hmem m).mpr (Or.inr rfl)
            have := zmod2_eq_add_one (Ne.symm hne)
            simp [e_self, e_ne hmi, this]
          · have heq : s m = t m := by
              by_contra hne; rcases (hmem m).mp hne with h | h <;> contradiction
            simp [e_ne hmi, e_ne hmk, heq]
      have hp_half : s + e i ∈ half j b := by
        rw [mem_half] at hs ⊢; simp [e_ne (Ne.symm hij), hs]
      have hq_half : s + e k ∈ half j b := by
        rw [mem_half] at hs ⊢; simp [e_ne (Ne.symm hkj), hs]
      have hpt : hammingDist (s + e i) t = 1 := by
        rw [ht_eq]; exact dist_add_e (s + e i) k
      have hqt : hammingDist (s + e k) t = 1 := by
        rw [ht_eq, show s + e i + e k = s + e k + e i by abel]; exact dist_add_e (s + e k) i
      refine ⟨s + e i, s + e k, ?_, ?_, ?_⟩
      · intro h
        have := congrFun h i
        simp only [Pi.add_apply, e_self, e_ne hik] at this
        exact absurd (add_left_cancel this) (by decide)
      · simp only [mem_inter, mem_Nh_single]
        exact ⟨⟨hp_half, by rw [dist_add_e']⟩, ⟨hp_half, by rw [hpt]⟩⟩
      · simp only [mem_inter, mem_Nh_single]
        exact ⟨⟨hq_half, by rw [dist_add_e']⟩, ⟨hq_half, by rw [hqt]⟩⟩
  obtain ⟨p, q, hpq, hp, hq⟩ := key
  have h2 : 2 ≤ (Nh j b {s} ∩ Nh j b {t}).card := by
    have : ({p, q} : Finset Word) ⊆ Nh j b {s} ∩ Nh j b {t} := by
      intro x hx; simp only [mem_insert, mem_singleton] at hx; rcases hx with rfl | rfl <;> assumption
    have := card_le_card this
    rw [card_pair hpq] at this; exact this
  have h10 := Nh_single_card j b s hs
  have hsplit := card_sdiff_add_card_inter (Nh j b {s}) (Nh j b {t})
  omega

/-- The deletion lemma: |N(S) ∩ half| ≤ 8|S| + 80 for every set S of words of the half. -/
theorem Nh_card_le (hA : LitA93half) (j : Fin 10) (b : ZMod 2) :
    ∀ S : Finset Word, S ⊆ half j b → (Nh j b S).card ≤ 8 * S.card + 80 := by
  intro S
  induction S using Finset.strongInduction with
  | H S ih =>
    intro hS
    by_cases hpair : ∃ s ∈ S, ∃ t ∈ S, s ≠ t ∧ hammingDist s t ≤ 2
    · obtain ⟨s, hs, t, ht, hst, hd⟩ := hpair
      have hsub : Nh j b S ⊆ Nh j b (S.erase s) ∪ (Nh j b {s} \ Nh j b {t}) := by
        intro x hx
        simp only [Nh, mem_filter] at hx
        obtain ⟨hxh, s', hs', hd'⟩ := hx
        by_cases hss : s' = s
        · subst hss
          by_cases hxt : x ∈ Nh j b {t}
          · refine mem_union.mpr (Or.inl ?_)
            simp only [Nh, mem_filter]
            exact ⟨hxh, t, mem_erase.mpr ⟨Ne.symm hst, ht⟩, (mem_Nh_single.mp hxt).2⟩
          · exact mem_union.mpr (Or.inr (mem_sdiff.mpr ⟨mem_Nh_single.mpr ⟨hxh, hd'⟩, hxt⟩))
        · refine mem_union.mpr (Or.inl ?_)
          simp only [Nh, mem_filter]
          exact ⟨hxh, s', mem_erase.mpr ⟨hss, hs'⟩, hd'⟩
      have h1 := ih (S.erase s) (erase_ssubset hs) (fun x hx => hS (mem_of_mem_erase hx))
      have h2 := Nh_sdiff_card j b s t (hS hs) (hS ht) hst hd
      have hc := card_erase_of_mem hs
      have hu := (card_le_card hsub).trans (card_union_le _ _)
      have hpos : 1 ≤ S.card := card_pos.mpr ⟨s, hs⟩
      omega
    · push_neg at hpair
      have hcode : S.card ≤ 40 :=
        hA j b S hS (fun x hx y hy hxy => by have := hpair x hx y hy hxy; omega)
      have hsub : Nh j b S ⊆ S.biUnion (fun s => Nh j b {s}) := by
        intro x hx
        simp only [Nh, mem_filter] at hx
        obtain ⟨hxh, s, hs, hd⟩ := hx
        exact mem_biUnion.mpr ⟨s, hs, mem_Nh_single.mpr ⟨hxh, hd⟩⟩
      have hb : (S.biUnion (fun s => Nh j b {s})).card ≤ 10 * S.card := by
        calc (S.biUnion (fun s => Nh j b {s})).card ≤ ∑ s ∈ S, (Nh j b {s}).card := card_biUnion_le
          _ ≤ ∑ _s ∈ S, 10 := sum_le_sum (fun s hs => Nh_single_card j b s (hS hs))
          _ = 10 * S.card := by rw [sum_const, smul_eq_mul, mul_comm]
      have := (card_le_card hsub).trans hb
      omega

lemma e_add_e (j : Fin 10) (x : Word) : x + e j + e j = x := by
  funext m
  by_cases h : m = j
  · subst h
    have h2 : (1 : ZMod 2) + 1 = 0 := by decide
    simp [e_self, add_assoc, h2]
  · simp [e_ne h]

/-- Each half has 512 points. -/
lemma half_card (j : Fin 10) (b : ZMod 2) : (half j b).card = 512 := by
  have hsum : (half j 0).card + (half j 1).card = 1024 := by
    have h1 : half j 1 = univ.filter (fun x : Word => ¬ x j = 0) := by
      unfold half; congr 1; ext x
      constructor
      · intro h; rw [h]; decide
      · intro h; exact (zmod2_eq_add_one h).trans (by decide)
    rw [h1]; unfold half
    rw [card_filter_add_card_filter_not, card_univ]
    simp [Word, ZMod.card]
  have himg : (half j 0).image (fun x => x + e j) = half j 1 := by
    ext y
    simp only [mem_image, mem_half]
    constructor
    · rintro ⟨x, hx, rfl⟩; simp [e_self, hx]
    · intro hy
      refine ⟨y + e j, ?_, e_add_e j y⟩
      simp [e_self, hy]; decide
  have hinj : (half j 1).card = (half j 0).card := by
    rw [← himg]; exact card_image_of_injective _ (add_left_injective (e j))
  have hb : b = 0 ∨ b = 1 := by revert b; decide
  rcases hb with rfl | rfl <;> omega

/-- **Proposition 4(i)** for any code and any cut: 8c + u ≥ 432 (no covering hypothesis needed). -/
theorem row_i (hA : LitA93half) (C : Finset Word) (j : Fin 10) :
    432 ≤ 8 * cc C j + uu C j := by
  unfold cc uu
  set b := small C j
  have hS : S C j b ⊆ half j b := by
    intro x hx; simp only [S, mem_filter] at hx; exact mem_half.mpr hx.2
  have hcov : half j b ⊆ Nh j b (S C j b) ∪ U C j b := by
    intro x hx
    by_cases h : ∃ s ∈ S C j b, hammingDist x s ≤ 1
    · exact mem_union.mpr (Or.inl (by simp only [Nh, mem_filter]; exact ⟨hx, h⟩))
    · push_neg at h
      exact mem_union.mpr (Or.inr (by simp only [U, mem_filter]; exact ⟨hx, h⟩))
  have h1 := (card_le_card hcov).trans (card_union_le _ _)
  have h2 := Nh_card_le hA j b (S C j b) hS
  rw [half_card] at h1
  omega

theorem rowI_of_lit (hA : LitA93half) : RowIStmt := fun C _ _ j => row_i hA C j

end Warp.K10

#print axioms Warp.K10.row_i
#print axioms Warp.K10.Nh_card_le

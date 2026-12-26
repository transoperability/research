/-
K₂(10,1) ≥ 108 — Theorem 5 (Global cut): ∃ j, 4 ≤ ff C j.
 Proves `GlobalCutStmt` (and `HalfReductionStmt` along the way) from `Warp.K10.Defs`.
Method: translate coordinates so `{x_j = 1}` is the larger half for every `j`, then execute the four
combinatorial identities/inequalities of §4 to obtain `W + 2E ≤ 33 F_Σ`, `E = 153`, `W ≥ 810`, hence `F_Σ ≥ 34`.
-/
import Warp.K10.Defs

namespace Warp.K10
open Finset

section GlobalCutProof

/-! ### Elementary `ZMod 2` and Hamming-ball helpers -/

private lemma zmod2_cases (a : ZMod 2) : a = 0 ∨ a = 1 := by revert a; decide
private lemma zmod2_ne_zero_iff (a : ZMod 2) : a ≠ 0 ↔ a = 1 := by revert a; decide
private lemma zmod2_ne_one_iff (a : ZMod 2) : a ≠ 1 ↔ a = 0 := by revert a; decide
private lemma zmod2_eq_add_one {a c : ZMod 2} (h : a ≠ c) : a = c + 1 := by revert a c; decide
private lemma zmod2_ne_add_one (a : ZMod 2) : a ≠ a + 1 := by revert a; decide
private lemma zmod2_add_self (a : ZMod 2) : a + a = 0 := by revert a; decide
private lemma zmod2_add_cancel (a b : ZMod 2) : a + b + b = a := by revert a b; decide
private lemma zmod2_add2_cancel (a b c : ZMod 2) : (a + b + c) + b + c = a := by revert a b c; decide
private lemma zmod2_add_swap_cancel (a b c : ZMod 2) : a + b + c + b = a + c := by revert a b c; decide
private lemma zmod2_add_iff (a b c : ZMod 2) : a + c = b ↔ a = b + c := by revert a b c; decide

private lemma word_add_cancel (x r : Word) : x + r + r = x :=
  funext fun k => zmod2_add_cancel (x k) (r k)

private lemma word_add2_cancel (x u v : Word) : (x + u + v) + u + v = x :=
  funext fun k => zmod2_add2_cancel (x k) (u k) (v k)

private lemma word_add_swap_cancel (x u v : Word) : x + u + v + u = x + v :=
  funext fun k => zmod2_add_swap_cancel (x k) (u k) (v k)

private lemma e_self' (i : Fin 10) : e i i = 1 := by simp [e]
private lemma e_ne' {i k : Fin 10} (h : k ≠ i) : e i k = 0 := by simp [e, h]

private lemma add_e_eval_self (x : Word) (j : Fin 10) : (x + e j) j = x j + 1 := by
  simp [e_self']

private lemma add_e_eval_ne (x : Word) {j k : Fin 10} (h : k ≠ j) : (x + e j) k = x k := by
  simp [e_ne' h]

private lemma add_e_ne_self (x : Word) (j : Fin 10) : x + e j ≠ x := by
  intro h
  have := congrFun h j
  rw [add_e_eval_self] at this
  exact zmod2_ne_add_one (x j) this.symm

private lemma add_e_injOn (x : Word) : Function.Injective (fun j : Fin 10 => x + e j) := by
  intro i j hij
  by_contra hne
  have h0 : (x + e i) i = (x + e j) i := congrFun hij i
  rw [add_e_eval_self, add_e_eval_ne x hne] at h0
  exact zmod2_ne_add_one (x i) h0.symm

private lemma diff_add_e' (s : Word) (i : Fin 10) :
    (univ.filter fun k => s k ≠ (s + e i) k) = {i} := by
  ext k
  by_cases h : k = i
  · subst h; simp [e_self']
  · simp [e_ne' h, h]

private lemma dist_add_e_eq (s : Word) (i : Fin 10) : hammingDist s (s + e i) = 1 := by
  unfold hammingDist; rw [diff_add_e']; simp

private lemma dist_add_e_comm (s : Word) (i : Fin 10) : hammingDist (s + e i) s = 1 := by
  rw [hammingDist_comm]; exact dist_add_e_eq s i

private lemma eq_add_e_of_dist_one' {x s : Word} (h : hammingDist x s = 1) : ∃ i, s = x + e i := by
  unfold hammingDist at h
  obtain ⟨i, hi⟩ := Finset.card_eq_one.mp h
  refine ⟨i, funext fun k => ?_⟩
  have hk := Finset.ext_iff.mp hi k
  simp only [mem_filter, mem_univ, true_and, mem_singleton] at hk
  by_cases hki : k = i
  · subst hki
    have hne : s k ≠ x k := (hk.mpr rfl).symm
    simp [e_self', zmod2_eq_add_one hne]
  · have heq : x k = s k := by
      by_contra hne; exact hki (hk.mp hne)
    simp [e_ne' hki, heq]

private lemma eq_add_e_of_dist_le_one_coord_ne {x y : Word} {j : Fin 10}
    (hd : hammingDist x y ≤ 1) (hj : x j ≠ y j) : y = x + e j := by
  have hne : x ≠ y := fun h => hj (congrFun h j)
  have hpos : hammingDist x y ≠ 0 := fun h => hne (hammingDist_eq_zero.mp h)
  have hd1 : hammingDist x y = 1 := by omega
  obtain ⟨i, rfl⟩ := eq_add_e_of_dist_one' hd1
  by_cases hij : i = j
  · subst hij; rfl
  · exfalso; apply hj
    rw [add_e_eval_ne x (Ne.symm hij)]

private lemma hammingDist_add_right (x y r : Word) : hammingDist (x + r) (y + r) = hammingDist x y := by
  unfold hammingDist
  congr 1; ext k
  simp only [mem_filter, mem_univ, true_and, Pi.add_apply, ne_eq]
  exact not_congr (add_left_inj (r k))

private lemma mem_ball_iff (x y : Word) :
    hammingDist x y ≤ 1 ↔ y = x ∨ ∃ j : Fin 10, y = x + e j := by
  constructor
  · intro hd
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp hd with h0 | h1
    · exact Or.inl (hammingDist_eq_zero.mp h0).symm
    · exact Or.inr (eq_add_e_of_dist_one' h1)
  · rintro (rfl | ⟨j, rfl⟩)
    · simp
    · rw [dist_add_e_eq]

private lemma ball_card_eq_eleven (x : Word) :
    (univ.filter (fun y => hammingDist x y ≤ 1)).card = 11 := by
  have heq : univ.filter (fun y => hammingDist x y ≤ 1) = insert x (univ.image (fun j => x + e j)) := by
    ext y
    simp only [mem_filter, mem_univ, true_and, mem_insert, mem_image, mem_ball_iff]
    constructor
    · rintro (rfl | ⟨j, rfl⟩)
      · exact Or.inl rfl
      · exact Or.inr ⟨j, rfl⟩
    · rintro (rfl | ⟨j, rfl⟩)
      · exact Or.inl rfl
      · exact Or.inr ⟨j, rfl⟩
  rw [heq, card_insert_of_notMem, card_image_of_injective _ (add_e_injOn x)]
  · simp
  · simp only [mem_image, mem_univ, true_and, not_exists]
    intro j hj
    exact add_e_ne_self x j hj

private lemma mem_half' {j : Fin 10} {b : ZMod 2} {x : Word} : x ∈ half j b ↔ x j = b := by
  simp [half]

/-! ### Translation symmetry to align the larger half at `b = 1` -/

private def translate (r : Word) (C : Finset Word) : Finset Word :=
  C.image (fun x => x + r)

private lemma translate_bij (r : Word) : Function.Bijective (fun x : Word => x + r) :=
  ⟨fun x y h => by simpa [word_add_cancel] using congrArg (· + r) h,
   fun y => ⟨y + r, word_add_cancel y r⟩⟩

private lemma translate_card (r : Word) (C : Finset Word) : (translate r C).card = C.card :=
  card_image_of_injective C (translate_bij r).injective

private lemma translate_covering (r : Word) {C : Finset Word} (hC : IsCovering C) :
    IsCovering (translate r C) := by
  intro x
  obtain ⟨c, hc, hd⟩ := hC (x + r)
  refine ⟨c + r, mem_image_of_mem _ hc, ?_⟩
  have hx : x = (x + r) + r := (word_add_cancel x r).symm
  conv_lhs => rw [hx]
  rw [hammingDist_add_right]
  exact hd

private lemma S_translate (r : Word) (C : Finset Word) (j : Fin 10) (b : ZMod 2) :
    S (translate r C) j b = (S C j (b + r j)).image (fun x => x + r) := by
  ext y
  simp only [S, translate, mem_filter, mem_image]
  constructor
  · rintro ⟨⟨x, hx, rfl⟩, hy⟩
    refine ⟨x, ⟨hx, ?_⟩, rfl⟩
    change x j + r j = b at hy
    exact (zmod2_add_iff (x j) b (r j)).mp hy
  · rintro ⟨x, ⟨hx, hxj⟩, rfl⟩
    refine ⟨⟨x, hx, rfl⟩, ?_⟩
    change x j + r j = b
    rw [hxj, zmod2_add_cancel]

private lemma S_translate_card (r : Word) (C : Finset Word) (j : Fin 10) (b : ZMod 2) :
    (S (translate r C) j b).card = (S C j (b + r j)).card := by
  rw [S_translate]
  exact card_image_of_injective _ (translate_bij r).injective

private lemma U_translate (r : Word) (C : Finset Word) (j : Fin 10) (b : ZMod 2) :
    U (translate r C) j b = (U C j (b + r j)).image (fun x => x + r) := by
  ext y
  simp only [U, half, mem_filter, mem_univ, true_and, mem_image]
  constructor
  · rintro ⟨hy, hdist⟩
    refine ⟨y + r, ⟨?_, ?_⟩, word_add_cancel y r⟩
    · change y j + r j = b + r j
      rw [hy]
    · intro s hs
      have hs' : s + r ∈ S (translate r C) j b := by
        rw [S_translate]
        exact mem_image_of_mem _ hs
      have := hdist (s + r) hs'
      rwa [← hammingDist_add_right (y + r) s r, word_add_cancel]
  · rintro ⟨x, ⟨hx, hdist⟩, rfl⟩
    refine ⟨?_, ?_⟩
    · change x j + r j = b
      rw [hx, zmod2_add_cancel]
    · intro s hs
      rw [S_translate] at hs
      obtain ⟨s0, hs0, rfl⟩ := mem_image.mp hs
      rw [hammingDist_add_right]
      exact hdist s0 hs0

private lemma U_translate_card (r : Word) (C : Finset Word) (j : Fin 10) (b : ZMod 2) :
    (U (translate r C) j b).card = (U C j (b + r j)).card := by
  rw [U_translate]
  exact card_image_of_injective _ (translate_bij r).injective

private lemma aligned_of_translate_small (C : Finset Word) :
    let C' := translate (fun j => small C j) C
    (∀ j : Fin 10, (S C' j 0).card ≤ (S C' j 1).card) ∧
      (∀ j : Fin 10, cc C' j = cc C j ∧ uu C' j = uu C j ∧ ff C' j = ff C j) := by
  intro C'
  let r : Word := fun j => small C j
  have hle : ∀ j : Fin 10, (S C' j 0).card ≤ (S C' j 1).card := by
    intro j
    rw [S_translate_card, S_translate_card]
    dsimp [r, small]
    split_ifs with h
    · simpa [zero_add] using h
    · simp only [Nat.not_le] at h
      have h10 : (1 : ZMod 2) + 1 = 0 := by decide
      simpa [zero_add, h10] using le_of_lt h
  refine ⟨hle, fun j => ?_⟩
  have hsm : small C' j = 0 := by simp [small, hle j]
  have hcc : cc C' j = cc C j := by
    unfold cc
    rw [hsm, S_translate_card]
    simp [zero_add]
  have huu : uu C' j = uu C j := by
    unfold uu
    rw [hsm, U_translate_card]
    simp [zero_add]
  have hff : ff C' j = ff C j := by
    unfold ff
    rw [translate_card, hcc, huu]
  exact ⟨hcc, huu, hff⟩

/-! ### Half-reduction (general `b`) and local counts -/

private lemma half_reduction_gen (C : Finset Word) (hC : IsCovering C) (j : Fin 10) (b : ZMod 2) :
    ∀ x ∈ U C j b, x + e j ∈ C := by
  intro x hx
  simp only [U, half, mem_filter, mem_univ, true_and] at hx
  obtain ⟨hxb, hfar⟩ := hx
  obtain ⟨c, hc, hd⟩ := hC x
  have hne : x j ≠ c j := by
    intro heq
    have hcs : c ∈ S C j b := mem_filter.mpr ⟨hc, heq.symm.trans hxb⟩
    have := hfar c hcs
    omega
  have hce : c = x + e j := eq_add_e_of_dist_le_one_coord_ne hd hne
  rwa [← hce]

private def mCnt (C : Finset Word) (x : Word) : ℕ :=
  (C.filter (fun c => hammingDist x c ≤ 1)).card

private def exCnt (C : Finset Word) (x : Word) : ℕ := mCnt C x - 1

private def wt (x : Word) : ℕ := (univ.filter (fun j : Fin 10 => x j = 1)).card

private def sPt (C : Finset Word) (x : Word) : ℕ := if x ∈ C then 1 else 0

private def uSet (C : Finset Word) (x : Word) : Finset (Fin 10) :=
  univ.filter (fun j : Fin 10 => x j = 0 ∧ x + e j ∈ C)

private def dSet (C : Finset Word) (x : Word) : Finset (Fin 10) :=
  univ.filter (fun j : Fin 10 => x j = 1 ∧ x + e j ∈ C)

private def uCnt (C : Finset Word) (x : Word) : ℕ := (uSet C x).card
private def dCnt (C : Finset Word) (x : Word) : ℕ := (dSet C x).card
private def uStar (C : Finset Word) (x : Word) : ℕ := if 2 ≤ mCnt C x then uCnt C x else 0

private lemma mem_uSet {C : Finset Word} {x : Word} {j : Fin 10} :
    j ∈ uSet C x ↔ x j = 0 ∧ x + e j ∈ C := by
  unfold uSet; rw [mem_filter]; simp

private lemma mem_dSet {C : Finset Word} {x : Word} {j : Fin 10} :
    j ∈ dSet C x ↔ x j = 1 ∧ x + e j ∈ C := by
  unfold dSet; rw [mem_filter]; simp

private lemma S_card_add' (C : Finset Word) (j : Fin 10) :
    (S C j 0).card + (S C j 1).card = C.card := by
  have h1 : S C j 1 = C.filter (fun x => ¬ x j = 0) := by
    ext x; simp only [S, mem_filter, zmod2_ne_zero_iff]
  rw [h1]; unfold S
  exact Finset.card_filter_add_card_filter_not _

private lemma mCnt_pos {C : Finset Word} (hC : IsCovering C) (x : Word) : 1 ≤ mCnt C x := by
  obtain ⟨c, hc, hd⟩ := hC x
  exact Finset.card_pos.mpr ⟨c, mem_filter.mpr ⟨hc, hd⟩⟩

private lemma mCnt_eq_add (C : Finset Word) (x : Word) :
    mCnt C x = sPt C x + uCnt C x + dCnt C x := by
  let S0 : Finset Word := C.filter (· = x)
  let SU : Finset Word := (uSet C x).image (fun j => x + e j)
  let SD : Finset Word := (dSet C x).image (fun j => x + e j)
  have hpart : C.filter (fun c => hammingDist x c ≤ 1) = S0 ∪ (SU ∪ SD) := by
    ext c
    simp only [S0, SU, SD, uSet, dSet, mem_union, mem_filter, mem_image, mem_univ, true_and,
      mem_ball_iff]
    constructor
    · rintro ⟨hc, rfl | ⟨j, rfl⟩⟩
      · exact Or.inl ⟨hc, rfl⟩
      · rcases zmod2_cases (x j) with hj | hj
        · exact Or.inr (Or.inl ⟨j, ⟨hj, hc⟩, rfl⟩)
        · exact Or.inr (Or.inr ⟨j, ⟨hj, hc⟩, rfl⟩)
    · rintro (⟨hc, rfl⟩ | ⟨j, ⟨_, hc⟩, rfl⟩ | ⟨j, ⟨_, hc⟩, rfl⟩)
      · exact ⟨hc, Or.inl rfl⟩
      · exact ⟨hc, Or.inr ⟨j, rfl⟩⟩
      · exact ⟨hc, Or.inr ⟨j, rfl⟩⟩
  have hdisjUD : Disjoint SU SD := by
    rw [disjoint_left]
    rintro c hcU hcD
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hcU
    obtain ⟨j, hj, hij⟩ := mem_image.mp hcD
    have hji : i = j := add_e_injOn x hij.symm
    subst hji
    rw [mem_uSet] at hi; rw [mem_dSet] at hj
    have : (0 : ZMod 2) = 1 := hi.1.symm.trans hj.1
    exact absurd this (by decide)
  have hdisj0 : Disjoint S0 (SU ∪ SD) := by
    rw [disjoint_left]
    intro c hc0 hcUD
    simp only [S0, mem_filter] at hc0
    rcases mem_union.mp hcUD with hcU | hcD
    · obtain ⟨j, _, hj⟩ := mem_image.mp hcU
      exact add_e_ne_self x j (hj.trans hc0.2)
    · obtain ⟨j, _, hj⟩ := mem_image.mp hcD
      exact add_e_ne_self x j (hj.trans hc0.2)
  have hS0 : S0.card = sPt C x := by
    unfold sPt
    by_cases hx : x ∈ C
    · have heq : S0 = {x} := by
        ext c; simp only [S0, mem_filter, mem_singleton]
        exact ⟨fun h => h.2, fun h => ⟨h.symm ▸ hx, h⟩⟩
      simp only [hx, ↓reduceIte, heq, card_singleton]
    · have heq : S0 = ∅ := by
        ext c; simp only [S0, mem_filter, notMem_empty, iff_false]
        rintro ⟨hc, rfl⟩; exact hx hc
      simp only [hx, ↓reduceIte, heq, card_empty]
  have hSU : SU.card = uCnt C x := card_image_of_injective _ (add_e_injOn x)
  have hSD : SD.card = dCnt C x := card_image_of_injective _ (add_e_injOn x)
  unfold mCnt
  rw [hpart, card_union_of_disjoint hdisj0, card_union_of_disjoint hdisjUD, hS0, hSU, hSD, add_assoc]

/-! ### Step (1): `∑ x, u* x = ∑ j, (|S C j 1| - |U C j 0|)` -/

private def freeSet (C : Finset Word) (j : Fin 10) : Finset Word :=
  (half j 0).filter (fun x => x + e j ∈ C ∧ 2 ≤ mCnt C x)

private lemma freeSet_card_eq {C : Finset Word} (hC : IsCovering C) (j : Fin 10) :
    (freeSet C j).card = (S C j 1).card - (U C j 0).card ∧
      (U C j 0).card ≤ (S C j 1).card := by
  let extSet : Finset Word := (half j 0).filter (fun x => x + e j ∈ C)
  have hS1 : extSet.card = (S C j 1).card := by
    refine card_bij (fun x _ => x + e j) ?_ ?_ ?_
    · intro x hx
      simp only [extSet, half, mem_filter, mem_univ, true_and] at hx
      simp only [S, mem_filter, hx.2, true_and]
      rw [add_e_eval_self, hx.1]; decide
    · intro x y _ _ hxy
      simpa [word_add_cancel] using congrArg (· + e j) hxy
    · intro c hc
      simp only [S, mem_filter] at hc
      refine ⟨c + e j, ?_, word_add_cancel c (e j)⟩
      simp only [extSet, half, mem_filter, mem_univ, true_and, word_add_cancel]
      refine ⟨?_, hc.1⟩
      rw [add_e_eval_self, hc.2]; decide
  have hUsub : U C j 0 ⊆ extSet := by
    intro x hx
    have hmem : x ∈ half j 0 := (mem_filter.mp hx).1
    exact mem_filter.mpr ⟨hmem, half_reduction_gen C hC j 0 x hx⟩
  have hdiff : extSet \ U C j 0 = freeSet C j := by
    ext x
    simp only [extSet, freeSet, U, mem_sdiff, mem_filter]
    constructor
    · rintro ⟨⟨hx0, hxe⟩, hnot⟩
      refine ⟨hx0, hxe, ?_⟩
      have hhex : ∃ s ∈ S C j 0, hammingDist x s ≤ 1 := by
        by_contra hnone
        push Not at hnone
        exact hnot ⟨hx0, hnone⟩
      obtain ⟨s, hs, hds⟩ := hhex
      have hsC : s ∈ C := (mem_filter.mp hs).1
      have hs0 : s j = 0 := (mem_filter.mp hs).2
      have hne : s ≠ x + e j := by
        intro heq
        have := congrFun heq j
        rw [hs0, add_e_eval_self, mem_half'.mp hx0] at this
        exact absurd this (by decide)
      have hsub : ({s, x + e j} : Finset Word) ⊆ C.filter (fun c => hammingDist x c ≤ 1) := by
        intro c hc
        rcases mem_insert.mp hc with rfl | hc'
        · exact mem_filter.mpr ⟨hsC, hds⟩
        · rw [mem_singleton.mp hc']
          exact mem_filter.mpr ⟨hxe, by rw [dist_add_e_eq]⟩
      calc 2 = ({s, x + e j} : Finset Word).card := (card_pair hne).symm
        _ ≤ mCnt C x := card_le_card hsub
    · rintro ⟨hx0, hxe, hm2⟩
      refine ⟨⟨hx0, hxe⟩, fun hU => ?_⟩
      have hfar := hU.2
      unfold mCnt at hm2
      have hne1 : ((C.filter (fun c => hammingDist x c ≤ 1)).erase (x + e j)).Nonempty := by
        rw [← card_pos, card_erase_of_mem (mem_filter.mpr ⟨hxe, by rw [dist_add_e_eq]⟩)]
        omega
      obtain ⟨s, hs⟩ := hne1
      rw [mem_erase, mem_filter] at hs
      rcases hs with ⟨hsne, hsC, hds⟩
      have hs0 : s j = 0 := by
        rcases zmod2_cases (s j) with h0 | h1
        · exact h0
        · exfalso; apply hsne
          exact eq_add_e_of_dist_le_one_coord_ne hds (by rw [mem_half'.mp hx0, h1]; decide)
      have hbad := hfar s (mem_filter.mpr ⟨hsC, hs0⟩)
      omega
  have hle : (U C j 0).card ≤ (S C j 1).card := by
    rw [← hS1]; exact card_le_card hUsub
  refine ⟨?_, hle⟩
  rw [← hS1, ← hdiff, card_sdiff_of_subset hUsub]

private lemma sum_freeSet_eq_sum_uStar (C : Finset Word) :
    (∑ j : Fin 10, (freeSet C j).card) = ∑ x : Word, uStar C x := by
  have h1 : ∀ j : Fin 10, (freeSet C j).card =
      ∑ x : Word, (if x j = 0 ∧ x + e j ∈ C ∧ 2 ≤ mCnt C x then 1 else 0) := by
    intro j
    rw [← card_filter]
    congr 1; ext x
    simp only [freeSet, half, mem_filter, mem_univ, true_and]
  have h2 : ∀ x : Word, uStar C x =
      ∑ j : Fin 10, (if x j = 0 ∧ x + e j ∈ C ∧ 2 ≤ mCnt C x then 1 else 0) := by
    intro x
    unfold uStar uCnt uSet
    split_ifs with hm
    · rw [← card_filter]
      congr 1; ext j
      simp only [mem_filter, mem_univ, true_and, hm, and_true]
    · symm
      apply Finset.sum_eq_zero
      intro j _
      simp only [hm, and_false, ↓reduceIte]
  simp_rw [h1]
  rw [Finset.sum_comm]
  simp_rw [← h2]

/-! ### Step (2): Pointwise bound on excess -/

private lemma sPt_le_one (C : Finset Word) (x : Word) : sPt C x ≤ 1 := by
  unfold sPt; split_ifs <;> omega

private lemma excess_pointwise_le (C : Finset Word) (x : Word) :
    exCnt C x ≤ uStar C x + (dCnt C x - 1) + (if 1 ≤ dCnt C x then sPt C x else 0) := by
  have hm := mCnt_eq_add C x
  have hs := sPt_le_one C x
  unfold exCnt uStar
  split_ifs with h2 hd <;> omega

/-! ### Step (3): Lower pairs = active upper pairs (`w(x) = w(y) + 2`) via `Finset.sigma` -/

private lemma wt_add_e_of_zero {x : Word} {j : Fin 10} (hj : x j = 0) :
    wt (x + e j) = wt x + 1 := by
  unfold wt
  have heq : univ.filter (fun k : Fin 10 => (x + e j) k = 1) =
      insert j (univ.filter (fun k : Fin 10 => x k = 1)) := by
    ext k
    simp only [mem_filter, mem_univ, true_and, mem_insert]
    by_cases hkj : k = j
    · subst hkj
      rw [add_e_eval_self, hj]
      exact ⟨fun _ => Or.inl rfl, fun _ => by decide⟩
    · rw [add_e_eval_ne x hkj]
      exact ⟨fun h => Or.inr h, fun h => by rcases h with rfl | h; exact absurd rfl hkj; exact h⟩
  rw [heq, card_insert_of_notMem]
  simp [mem_filter, hj]

private lemma wt_add_e_of_one {x : Word} {j : Fin 10} (hj : x j = 1) :
    wt x = wt (x + e j) + 1 := by
  have h0 : (x + e j) j = 0 := by rw [add_e_eval_self, hj]; decide
  have := wt_add_e_of_zero h0
  rwa [word_add_cancel x (e j)] at this

private lemma wt_add_two_e_of_one {x : Word} {i j : Fin 10} (hij : i ≠ j)
    (hi : x i = 1) (hj : x j = 1) : wt x = wt (x + e i + e j) + 2 := by
  have hj' : (x + e i) j = 1 := by rw [add_e_eval_ne x hij.symm, hj]
  have h1 := wt_add_e_of_one hi
  have h2 := wt_add_e_of_one hj'
  omega

private lemma offDiag_card_mul {α : Type*} [DecidableEq α] (A : Finset α) :
    A.offDiag.card = A.card * (A.card - 1) := by
  rw [Finset.offDiag_card, Nat.mul_sub_left_distrib, mul_one]

private def flipEquiv : Word × Fin 10 × Fin 10 ≃ Word × Fin 10 × Fin 10 where
  toFun t := (t.1 + e t.2.1 + e t.2.2, t.2)
  invFun t := (t.1 + e t.2.1 + e t.2.2, t.2)
  left_inv t := by rcases t with ⟨x, i, j⟩; simp only [word_add2_cancel]
  right_inv t := by rcases t with ⟨x, i, j⟩; simp only [word_add2_cancel]

private abbrev isDPair (C : Finset Word) (x : Word) (i j : Fin 10) : Prop :=
  i ∈ dSet C x ∧ j ∈ dSet C x ∧ i ≠ j

private abbrev isUPair (C : Finset Word) (y : Word) (i j : Fin 10) : Prop :=
  2 ≤ mCnt C y ∧ i ∈ uSet C y ∧ j ∈ uSet C y ∧ i ≠ j

private lemma sum_offDiag_ite (A : Finset (Fin 10)) (c : ℕ) :
    (∑ i : Fin 10, ∑ j : Fin 10, if i ∈ A ∧ j ∈ A ∧ i ≠ j then c else 0) =
      c * (A.card * (A.card - 1)) := by
  have hp : (∑ i : Fin 10, ∑ j : Fin 10, if i ∈ A ∧ j ∈ A ∧ i ≠ j then c else 0) =
      ∑ p : Fin 10 × Fin 10, if p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 ≠ p.2 then c else 0 := by
    rw [Fintype.sum_prod_type]
  rw [hp]
  have hf : (univ : Finset (Fin 10 × Fin 10)).filter (fun p => p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 ≠ p.2) =
      A.offDiag := by
    ext ⟨i, j⟩
    simp [Finset.mem_offDiag]
  have hs : (∑ p : Fin 10 × Fin 10, if p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 ≠ p.2 then c else 0) =
      ∑ _p ∈ A.offDiag, c := by
    rw [← hf, ← Finset.sum_filter]
  rw [hs, Finset.sum_const, smul_eq_mul, offDiag_card_mul, mul_comm]

private lemma sum_isDPair_eq (C : Finset Word) (f : Word → ℕ) :
    (∑ t : Word × Fin 10 × Fin 10, if isDPair C t.1 t.2.1 t.2.2 then f t.1 else 0) =
      ∑ x : Word, f x * (dCnt C x * (dCnt C x - 1)) := by
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [Fintype.sum_prod_type]
  exact sum_offDiag_ite (dSet C x) (f x)

private lemma sum_isUPair_eq (C : Finset Word) (g : Word → ℕ) :
    (∑ t : Word × Fin 10 × Fin 10, if isUPair C t.1 t.2.1 t.2.2 then g t.1 else 0) =
      ∑ y : Word, g y * (uStar C y * (uStar C y - 1)) := by
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [Fintype.sum_prod_type]
  by_cases hm : 2 ≤ mCnt C y
  · have hu : uStar C y = uCnt C y := by simp [uStar, hm]
    rw [hu]
    refine (Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_).trans
      (sum_offDiag_ite (uSet C y) (g y))
    simp [isUPair, hm]
  · have hu : uStar C y = 0 := by simp [uStar, hm]
    simp [isUPair, hm, hu]

private lemma eval_add2_one_to_zero_left {x : Word} {i j : Fin 10} (hij : i ≠ j) (hi : x i = 1) :
    (x + e i + e j) i = 0 := by
  rw [add_e_eval_ne _ hij, add_e_eval_self, hi]; decide

private lemma eval_add2_one_to_zero_right {x : Word} {i j : Fin 10} (hij : i ≠ j) (hj : x j = 1) :
    (x + e i + e j) j = 0 := by
  rw [add_e_eval_self, add_e_eval_ne _ hij.symm, hj]; decide

private lemma eval_add2_zero_to_one_left {y : Word} {i j : Fin 10} (hij : i ≠ j) (hy : y i = 0) :
    (y + e i + e j) i = 1 := by
  rw [add_e_eval_ne _ hij, add_e_eval_self, hy]; decide

private lemma eval_add2_zero_to_one_right {y : Word} {i j : Fin 10} (hij : i ≠ j) (hy : y j = 0) :
    (y + e i + e j) j = 1 := by
  rw [add_e_eval_self, add_e_eval_ne _ hij.symm, hy]; decide

private lemma two_le_mCnt_of_pair {C : Finset Word} {y a b : Word} (hab : a ≠ b)
    (ha : a ∈ C) (hda : hammingDist y a ≤ 1) (hb : b ∈ C) (hdb : hammingDist y b ≤ 1) :
    2 ≤ mCnt C y := by
  have hsub : ({a, b} : Finset Word) ⊆ C.filter (fun c => hammingDist y c ≤ 1) := by
    intro c hc
    rcases mem_insert.mp hc with rfl | hc'
    · exact mem_filter.mpr ⟨ha, hda⟩
    · rw [mem_singleton.mp hc']
      exact mem_filter.mpr ⟨hb, hdb⟩
  calc 2 = ({a, b} : Finset Word).card := (card_pair hab).symm
    _ ≤ mCnt C y := card_le_card hsub

private lemma isDPair_iff_isUPair {C : Finset Word} {x : Word} {i j : Fin 10} :
    isDPair C x i j ↔ isUPair C (x + e i + e j) i j := by
  constructor
  · rintro ⟨hi, hj, hij⟩
    rcases mem_dSet.mp hi with ⟨hxi1, hxiC⟩
    rcases mem_dSet.mp hj with ⟨hxj1, hxjC⟩
    have hyi0 : (x + e i + e j) i = 0 := eval_add2_one_to_zero_left hij hxi1
    have hyj0 : (x + e i + e j) j = 0 := eval_add2_one_to_zero_right hij hxj1
    have hy_eiC : (x + e i + e j) + e i ∈ C := by
      rw [word_add_swap_cancel x (e i) (e j)]; exact hxjC
    have hy_ejC : (x + e i + e j) + e j ∈ C := by
      rw [word_add_cancel (x + e i) (e j)]; exact hxiC
    have hne : (x + e i + e j) + e i ≠ (x + e i + e j) + e j :=
      fun h => hij (add_e_injOn _ h)
    have hm2 : 2 ≤ mCnt C (x + e i + e j) :=
      two_le_mCnt_of_pair hne hy_eiC (by rw [dist_add_e_eq]) hy_ejC (by rw [dist_add_e_eq])
    exact ⟨hm2, mem_uSet.mpr ⟨hyi0, hy_eiC⟩, mem_uSet.mpr ⟨hyj0, hy_ejC⟩, hij⟩
  · rintro ⟨_, hi, hj, hij⟩
    rcases mem_uSet.mp hi with ⟨hyi0, hyiC⟩
    rcases mem_uSet.mp hj with ⟨hyj0, hyjC⟩
    have hxi1 : x i = 1 := by
      rw [← word_add2_cancel x (e i) (e j)]
      exact eval_add2_zero_to_one_left hij hyi0
    have hxj1 : x j = 1 := by
      rw [← word_add2_cancel x (e i) (e j)]
      exact eval_add2_zero_to_one_right hij hyj0
    have hxi : x + e i ∈ C := by
      rw [← word_add_cancel (x + e i) (e j)]; exact hyjC
    have hxj : x + e j ∈ C := by
      rw [← word_add_swap_cancel x (e i) (e j)]; exact hyiC
    exact ⟨mem_dSet.mpr ⟨hxi1, hxi⟩, mem_dSet.mpr ⟨hxj1, hxj⟩, hij⟩

private lemma sum_offDiag_pairs (C : Finset Word) :
    (∑ x : Word, dCnt C x * (dCnt C x - 1)) = ∑ y : Word, uStar C y * (uStar C y - 1) ∧
    (∑ x : Word, wt x * (dCnt C x * (dCnt C x - 1))) =
      ∑ y : Word, (wt y + 2) * (uStar C y * (uStar C y - 1)) := by
  constructor
  · have hbij :
        (∑ t : Word × Fin 10 × Fin 10, if isDPair C t.1 t.2.1 t.2.2 then (1 : ℕ) else 0) =
          ∑ t : Word × Fin 10 × Fin 10, if isUPair C t.1 t.2.1 t.2.2 then (1 : ℕ) else 0 := by
      refine Fintype.sum_equiv flipEquiv _ _ fun ⟨x, i, j⟩ => ?_
      change (if isDPair C x i j then (1 : ℕ) else 0) =
        if isUPair C (x + e i + e j) i j then (1 : ℕ) else 0
      by_cases h1 : isDPair C x i j
      · have h2 : isUPair C (x + e i + e j) i j := isDPair_iff_isUPair.mp h1
        rw [ite_eq_left_of_eq_true (1 : ℕ) 0 (eq_true h1),
          ite_eq_left_of_eq_true (1 : ℕ) 0 (eq_true h2)]
      · have h2 : ¬ isUPair C (x + e i + e j) i j := mt isDPair_iff_isUPair.mpr h1
        rw [ite_eq_right_of_eq_false (1 : ℕ) 0 (eq_false h1),
          ite_eq_right_of_eq_false (1 : ℕ) 0 (eq_false h2)]
    rw [sum_isDPair_eq C (fun _ => 1), sum_isUPair_eq C (fun _ => 1)] at hbij
    simpa only [one_mul] using hbij
  · have hbij :
        (∑ t : Word × Fin 10 × Fin 10, if isDPair C t.1 t.2.1 t.2.2 then wt t.1 else 0) =
          ∑ t : Word × Fin 10 × Fin 10,
            if isUPair C t.1 t.2.1 t.2.2 then wt t.1 + 2 else 0 := by
      refine Fintype.sum_equiv flipEquiv _ _ fun ⟨x, i, j⟩ => ?_
      change (if isDPair C x i j then wt x else 0) =
        if isUPair C (x + e i + e j) i j then wt (x + e i + e j) + 2 else 0
      by_cases h1 : isDPair C x i j
      · have h2 : isUPair C (x + e i + e j) i j := isDPair_iff_isUPair.mp h1
        rw [ite_eq_left_of_eq_true (wt x) 0 (eq_true h1),
          ite_eq_left_of_eq_true (wt (x + e i + e j) + 2) 0 (eq_true h2)]
        rcases h1 with ⟨hi, hj, hij⟩
        rw [mem_dSet] at hi hj
        exact wt_add_two_e_of_one hij hi.1 hj.1
      · have h2 : ¬ isUPair C (x + e i + e j) i j := mt isDPair_iff_isUPair.mpr h1
        rw [ite_eq_right_of_eq_false (wt x) 0 (eq_false h1),
          ite_eq_right_of_eq_false (wt (x + e i + e j) + 2) 0 (eq_false h2)]
    rw [sum_isDPair_eq C wt, sum_isUPair_eq C (fun y => wt y + 2)] at hbij
    exact hbij

/-! ### Step (4): Injection from `{x ∈ C | 1 ≤ d(x)}` to active upper events via `Finset.sigma` -/

private def activeQ (C : Finset Word) : Finset Word :=
  univ.filter (fun x => x ∈ C ∧ 1 ≤ dCnt C x)

private def sigR (C : Finset Word) : Finset (Σ _y : Word, Fin 10) :=
  (univ : Finset Word).sigma (fun y => if 2 ≤ mCnt C y then uSet C y else ∅)

private noncomputable def pickLower (C : Finset Word) (x : Word) : Fin 10 :=
  if hx : (dSet C x).Nonempty then (dSet C x).min' hx else 0

private noncomputable def injSig (C : Finset Word) (x : Word) : Σ _y : Word, Fin 10 :=
  ⟨x + e (pickLower C x), pickLower C x⟩

private lemma mem_sigR {C : Finset Word} {y : Word} {j : Fin 10} :
    (⟨y, j⟩ : Σ _y : Word, Fin 10) ∈ sigR C ↔ 2 ≤ mCnt C y ∧ j ∈ uSet C y := by
  unfold sigR
  rw [Finset.mem_sigma]
  simp only [mem_univ, true_and]
  by_cases hm : 2 ≤ mCnt C y
  · simp only [hm, ↓reduceIte, true_and]
  · simp only [hm, ↓reduceIte, notMem_empty, false_and]

private lemma sum_sigR_eq (C : Finset Word) (g : Word → ℕ) :
    (∑ p ∈ sigR C, g p.1) = ∑ y : Word, g y * uStar C y := by
  unfold sigR
  rw [Finset.sum_sigma]
  refine Finset.sum_congr rfl fun y _ => ?_
  unfold uStar uCnt
  split_ifs with hm
  · simp only [Finset.sum_const, smul_eq_mul, mul_comm]
  · simp

private lemma pickLower_mem {C : Finset Word} {x : Word} (hx : (dSet C x).Nonempty) :
    pickLower C x ∈ dSet C x := by
  unfold pickLower
  simp only [hx, ↓reduceDIte]
  exact min'_mem _ hx

private lemma sum_sPt_active_le (C : Finset Word) :
    (∑ x : Word, (if 1 ≤ dCnt C x then sPt C x else 0)) ≤ (∑ y : Word, uStar C y) ∧
    (∑ x : Word, wt x * (if 1 ≤ dCnt C x then sPt C x else 0)) ≤
      ∑ y : Word, (wt y + 1) * uStar C y := by
  classical
  have hj_ex : ∀ x ∈ activeQ C, (dSet C x).Nonempty := by
    intro x hx
    rw [← Finset.card_pos]
    exact (mem_filter.mp hx).2.2
  have hψ_mem : ∀ x ∈ activeQ C, injSig C x ∈ sigR C := by
    intro x hx
    have hne : (dSet C x).Nonempty := hj_ex x hx
    have hmem : pickLower C x ∈ dSet C x := pickLower_mem hne
    have hxC : x ∈ C := (mem_filter.mp hx).2.1
    rw [mem_dSet] at hmem
    rcases hmem with ⟨hxj1, hxej⟩
    let j := pickLower C x
    let y := x + e j
    have hyj0 : y j = 0 := by
      change (x + e j) j = 0
      rw [add_e_eval_self, hxj1]; decide
    have hyej : y + e j = x := word_add_cancel x (e j)
    have hne_pair : x ≠ y := (add_e_ne_self x j).symm
    have hm2 : 2 ≤ mCnt C y := by
      have hsub : ({x, y} : Finset Word) ⊆ C.filter (fun c => hammingDist y c ≤ 1) := by
        intro c hc
        rcases mem_insert.mp hc with rfl | hc'
        · exact mem_filter.mpr ⟨hxC, by rw [← hyej, dist_add_e_eq]⟩
        · rw [mem_singleton.mp hc']
          exact mem_filter.mpr ⟨hxej, by simp⟩
      calc 2 = ({x, y} : Finset Word).card := (card_pair hne_pair).symm
        _ ≤ mCnt C y := card_le_card hsub
    change (⟨y, j⟩ : Σ _y : Word, Fin 10) ∈ sigR C
    rw [mem_sigR, mem_uSet]
    exact ⟨hm2, hyj0, hyej ▸ hxC⟩
  have hψ_inj : Set.InjOn (injSig C) (activeQ C) := by
    intro x1 _ x2 _ h
    have hj : pickLower C x1 = pickLower C x2 := congrArg Sigma.snd h
    have hx : x1 + e (pickLower C x1) = x2 + e (pickLower C x2) := congrArg Sigma.fst h
    rw [hj] at hx
    have := congrArg (· + e (pickLower C x2)) hx
    rwa [word_add_cancel, word_add_cancel] at this
  have hQ_sum : ∀ f : Word → ℕ,
      (∑ x : Word, f x * (if 1 ≤ dCnt C x then sPt C x else 0)) = ∑ x ∈ activeQ C, f x := by
    intro f
    have hterm : (∑ x : Word, f x * (if 1 ≤ dCnt C x then sPt C x else 0)) =
        ∑ x ∈ activeQ C, f x * (if 1 ≤ dCnt C x then sPt C x else 0) := by
      symm
      apply Finset.sum_subset (subset_univ (activeQ C))
      intro x _ hxQ
      simp only [activeQ, mem_filter, mem_univ, true_and, not_and] at hxQ
      by_cases hxC : x ∈ C
      · have hd0 : ¬ 1 ≤ dCnt C x := hxQ hxC
        simp only [hd0, ↓reduceIte, mul_zero]
      · simp only [sPt, hxC, ↓reduceIte, ite_self, mul_zero]
    rw [hterm]
    refine Finset.sum_congr rfl fun x hx => ?_
    simp only [activeQ, mem_filter, mem_univ, true_and] at hx
    simp only [sPt, hx.1, hx.2, ↓reduceIte, mul_one]
  have hQ1 : (∑ x : Word, (if 1 ≤ dCnt C x then sPt C x else 0)) = (activeQ C).card := by
    have h := hQ_sum (fun _ => 1)
    simp only [one_mul, Finset.sum_const, smul_eq_mul, mul_one] at h
    exact h
  have hR1 : (∑ y : Word, uStar C y) = (sigR C).card := by
    have h := sum_sigR_eq C (fun _ => 1)
    simp only [one_mul, Finset.sum_const, smul_eq_mul, mul_one] at h
    exact h.symm
  constructor
  · rw [hQ1, hR1]
    exact card_le_card_of_injOn (injSig C) hψ_mem hψ_inj
  · rw [hQ_sum wt, ← sum_sigR_eq C (fun y => wt y + 1)]
    have hmap : ∑ x ∈ activeQ C, wt x =
        ∑ x ∈ activeQ C, (fun p : Σ _y : Word, Fin 10 => wt p.1 + 1) (injSig C x) := by
      refine Finset.sum_congr rfl fun x hx => ?_
      have hmem := pickLower_mem (hj_ex x hx)
      rw [mem_dSet] at hmem
      exact wt_add_e_of_one hmem.1
    have himg : ∑ x ∈ activeQ C, (fun p : Σ _y : Word, Fin 10 => wt p.1 + 1) (injSig C x) =
        ∑ p ∈ (activeQ C).image (injSig C), (wt p.1 + 1) := by
      symm
      exact Finset.sum_image (f := fun p : Σ _y : Word, Fin 10 => wt p.1 + 1)
        (fun x hx y hy h => hψ_inj hx hy h)
    rw [hmap, himg]
    exact Finset.sum_le_sum_of_subset (Finset.image_subset_iff.mpr hψ_mem)

/-! ### Combining `W + 2E ≤ 33 F_Σ` and exact `E = 153`, `W ≥ 810` -/

private lemma uStar_add_wt_le_ten (C : Finset Word) (x : Word) : wt x + uStar C x ≤ 10 := by
  have hu : uStar C x ≤ (univ.filter (fun j : Fin 10 => x j = 0)).card := by
    unfold uStar uCnt uSet
    split_ifs
    · exact card_le_card (fun j hj => mem_filter.mpr ⟨mem_univ j, (mem_filter.mp hj).2.1⟩)
    · exact Nat.zero_le _
  have hpart : (univ.filter (fun j : Fin 10 => x j = 1)).card +
      (univ.filter (fun j : Fin 10 => x j = 0)).card = 10 := by
    have h0 : univ.filter (fun j : Fin 10 => x j = 0) =
        univ.filter (fun j : Fin 10 => ¬ x j = 1) := by
      ext j; simp [zmod2_ne_one_iff]
    rw [h0, card_filter_add_card_filter_not]
    simp
  unfold wt
  generalize (univ.filter (fun j : Fin 10 => x j = 1)).card = a at hpart ⊢
  generalize (univ.filter (fun j : Fin 10 => x j = 0)).card = b at hpart hu
  generalize uStar C x = u at hu ⊢
  omega

private lemma point_const_66 (w u : ℕ) (hw : w + u ≤ 10) :
    2 * (2 * w + 1) * u + (w + 2) * (u * (u - 1)) + 2 * (4 * u + u * (u - 1)) ≤ 66 * u := by
  have hu : u ≤ 10 := by omega
  interval_cases u <;> omega

private lemma d_sub_one_mul_two (d : ℕ) : 2 * (d - 1) ≤ d * (d - 1) := by
  rcases d with _ | _ | d
  · omega
  · omega
  · nlinarith

private lemma global_cut_upper_33 (C : Finset Word) :
    (∑ x : Word, wt x * exCnt C x) + 2 * (∑ x : Word, exCnt C x) ≤ 33 * (∑ x : Word, uStar C x) := by
  have hE_pt : ∑ x : Word, 2 * exCnt C x ≤
      ∑ x : Word, (2 * uStar C x + dCnt C x * (dCnt C x - 1) +
        2 * (if 1 ≤ dCnt C x then sPt C x else 0)) := by
    refine Finset.sum_le_sum fun x _ => ?_
    have hpt := excess_pointwise_le C x
    have hd2 := d_sub_one_mul_two (dCnt C x)
    generalize exCnt C x = e0 at hpt ⊢
    generalize uStar C x = u0 at hpt ⊢
    generalize dCnt C x * (dCnt C x - 1) = p0 at hd2 ⊢
    generalize (if 1 ≤ dCnt C x then sPt C x else 0) = s0 at hpt ⊢
    generalize dCnt C x - 1 = dm at hpt hd2
    omega
  have hW_pt : ∑ x : Word, 2 * (wt x * exCnt C x) ≤
      ∑ x : Word, (2 * wt x * uStar C x + wt x * (dCnt C x * (dCnt C x - 1)) +
        2 * (wt x * (if 1 ≤ dCnt C x then sPt C x else 0))) := by
    refine Finset.sum_le_sum fun x _ => ?_
    have hpt := excess_pointwise_le C x
    have hd2 := d_sub_one_mul_two (dCnt C x)
    have h2 : 2 * exCnt C x ≤ 2 * uStar C x + 2 * (dCnt C x - 1) +
        2 * (if 1 ≤ dCnt C x then sPt C x else 0) := by
      generalize exCnt C x = e0 at hpt ⊢
      generalize uStar C x = u0 at hpt ⊢
      generalize (if 1 ≤ dCnt C x then sPt C x else 0) = s0 at hpt ⊢
      generalize dCnt C x - 1 = dm at hpt ⊢
      omega
    have hmul : 2 * (wt x * exCnt C x) ≤
        wt x * (2 * uStar C x + 2 * (dCnt C x - 1) + 2 * (if 1 ≤ dCnt C x then sPt C x else 0)) := by
      calc 2 * (wt x * exCnt C x) = wt x * (2 * exCnt C x) := by ring
        _ ≤ wt x * _ := Nat.mul_le_mul_left _ h2
    calc 2 * (wt x * exCnt C x)
        ≤ wt x * (2 * uStar C x + 2 * (dCnt C x - 1) +
            2 * (if 1 ≤ dCnt C x then sPt C x else 0)) := hmul
      _ = 2 * wt x * uStar C x + wt x * (2 * (dCnt C x - 1)) +
            2 * (wt x * (if 1 ≤ dCnt C x then sPt C x else 0)) := by ring
      _ ≤ _ := by gcongr
  have ⟨hPair_0, hPair_w⟩ := sum_offDiag_pairs C
  have ⟨hInj_0, hInj_w⟩ := sum_sPt_active_le C
  have h2E : 2 * (∑ x : Word, exCnt C x) ≤
      ∑ x : Word, (4 * uStar C x + uStar C x * (uStar C x - 1)) := by
    rw [Finset.mul_sum]
    calc ∑ x : Word, 2 * exCnt C x
        ≤ ∑ x : Word, (2 * uStar C x + dCnt C x * (dCnt C x - 1) +
            2 * (if 1 ≤ dCnt C x then sPt C x else 0)) := hE_pt
      _ = 2 * (∑ x : Word, uStar C x) + (∑ x : Word, dCnt C x * (dCnt C x - 1)) +
            2 * (∑ x : Word, (if 1 ≤ dCnt C x then sPt C x else 0)) := by
          simp only [Finset.sum_add_distrib, Finset.mul_sum]
      _ ≤ 2 * (∑ x : Word, uStar C x) + (∑ y : Word, uStar C y * (uStar C y - 1)) +
            2 * (∑ y : Word, uStar C y) := by
          rw [hPair_0]; gcongr
      _ = ∑ x : Word, (4 * uStar C x + uStar C x * (uStar C x - 1)) := by
          rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun x _ => ?_; ring
  have h2W : 2 * (∑ x : Word, wt x * exCnt C x) ≤
      ∑ x : Word, (2 * (2 * wt x + 1) * uStar C x + (wt x + 2) * (uStar C x * (uStar C x - 1))) := by
    rw [Finset.mul_sum]
    calc ∑ x : Word, 2 * (wt x * exCnt C x)
        ≤ ∑ x : Word, (2 * wt x * uStar C x + wt x * (dCnt C x * (dCnt C x - 1)) +
            2 * (wt x * (if 1 ≤ dCnt C x then sPt C x else 0))) := hW_pt
      _ = (∑ x : Word, 2 * wt x * uStar C x) + (∑ x : Word, wt x * (dCnt C x * (dCnt C x - 1))) +
            2 * (∑ x : Word, wt x * (if 1 ≤ dCnt C x then sPt C x else 0)) := by
          simp only [Finset.sum_add_distrib, Finset.mul_sum]
      _ ≤ (∑ x : Word, 2 * wt x * uStar C x) +
            (∑ y : Word, (wt y + 2) * (uStar C y * (uStar C y - 1))) +
            2 * (∑ y : Word, (wt y + 1) * uStar C y) := by
          rw [hPair_w]; gcongr
      _ = ∑ x : Word, (2 * (2 * wt x + 1) * uStar C x +
            (wt x + 2) * (uStar C x * (uStar C x - 1))) := by
          rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun x _ => ?_
          ring
  have h66 : 2 * ((∑ x : Word, wt x * exCnt C x) + 2 * (∑ x : Word, exCnt C x)) ≤
      2 * (33 * (∑ x : Word, uStar C x)) := by
    calc 2 * ((∑ x : Word, wt x * exCnt C x) + 2 * (∑ x : Word, exCnt C x))
        = 2 * (∑ x : Word, wt x * exCnt C x) + 2 * (2 * (∑ x : Word, exCnt C x)) := by ring
      _ ≤ (∑ x : Word, (2 * (2 * wt x + 1) * uStar C x +
            (wt x + 2) * (uStar C x * (uStar C x - 1)))) +
            2 * (∑ x : Word, (4 * uStar C x + uStar C x * (uStar C x - 1))) := by gcongr
      _ = ∑ x : Word, (2 * (2 * wt x + 1) * uStar C x +
            (wt x + 2) * (uStar C x * (uStar C x - 1)) +
            2 * (4 * uStar C x + uStar C x * (uStar C x - 1))) := by
          rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      _ ≤ ∑ x : Word, 66 * uStar C x := by
          refine Finset.sum_le_sum fun x _ => point_const_66 (wt x) (uStar C x) (uStar_add_wt_le_ten C x)
      _ = 2 * (33 * (∑ x : Word, uStar C x)) := by
          rw [← Finset.mul_sum]; ring
  exact Nat.le_of_mul_le_mul_left h66 (by decide)

private lemma total_excess_eq {C : Finset Word} (hC : IsCovering C) (hc : C.card = 107) :
    (∑ x : Word, exCnt C x) = 153 := by
  have hm_sum : (∑ x : Word, mCnt C x) = 11 * C.card := by
    have h1 : ∀ x : Word, mCnt C x = ∑ c ∈ C, (if hammingDist x c ≤ 1 then 1 else 0) := by
      intro x; unfold mCnt; rw [← Finset.card_filter]
    simp_rw [h1]
    rw [Finset.sum_comm]
    calc ∑ c ∈ C, ∑ x : Word, (if hammingDist x c ≤ 1 then 1 else 0)
        = ∑ c ∈ C, (univ.filter (fun x : Word => hammingDist c x ≤ 1)).card := by
          refine Finset.sum_congr rfl fun c _ => ?_
          rw [← Finset.card_filter]; congr 1; ext x; simp [hammingDist_comm]
      _ = ∑ _c ∈ C, 11 := Finset.sum_congr rfl fun c _ => ball_card_eq_eleven c
      _ = 11 * C.card := by simp [mul_comm]
  have hadd : (∑ x : Word, exCnt C x) + (univ : Finset Word).card = ∑ x : Word, mCnt C x := by
    have hones : (univ : Finset Word).card = ∑ _x : Word, (1 : ℕ) := by simp
    rw [hones, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun x _ => ?_
    have hp := mCnt_pos hC x
    unfold exCnt
    exact Nat.sub_add_cancel hp
  have hcard : (univ : Finset Word).card = 1024 := by
    simp [Word, ZMod.card]
  rw [hcard, hm_sum, hc] at hadd
  generalize ∑ x : Word, exCnt C x = E at hadd ⊢
  omega

private lemma half_one_ball_card (j : Fin 10) (c : Word) :
    ((half j 1).filter (fun x => hammingDist x c ≤ 1)).card = if c j = 1 then 10 else 1 := by
  by_cases hcj : c j = 1
  · simp only [hcj, ↓reduceIte]
    have heq : (half j 1).filter (fun x => hammingDist x c ≤ 1) =
        insert c ((univ.erase j).image (fun i => c + e i)) := by
      ext x
      simp only [mem_filter, half, mem_univ, true_and, mem_insert, mem_image, mem_erase]
      constructor
      · rintro ⟨hx1, hd⟩
        rcases (mem_ball_iff c x).mp (hammingDist_comm x c ▸ hd) with rfl | ⟨i, rfl⟩
        · exact Or.inl rfl
        · refine Or.inr ⟨i, ?_, rfl⟩
          refine ⟨?_, trivial⟩
          intro hij; subst hij
          rw [add_e_eval_self, hcj] at hx1
          exact absurd hx1 (by decide)
      · rintro (rfl | ⟨i, hij, rfl⟩)
        · exact ⟨hcj, by simp⟩
        · exact ⟨by rw [add_e_eval_ne c hij.1.symm, hcj], by rw [dist_add_e_comm]⟩
    rw [heq, card_insert_of_notMem, card_image_of_injective _ (add_e_injOn c)]
    · simp
    · simp only [mem_image, mem_erase, not_exists, not_and]
      intro i _ hi
      exact add_e_ne_self c i hi
  · simp only [hcj, ↓reduceIte]
    have hcj0 : c j = 0 := (zmod2_ne_one_iff (c j)).mp hcj
    have heq : (half j 1).filter (fun x => hammingDist x c ≤ 1) = {c + e j} := by
      ext x
      simp only [mem_filter, half, mem_univ, true_and, mem_singleton]
      constructor
      · rintro ⟨hx1, hd⟩
        rw [hammingDist_comm] at hd
        exact eq_add_e_of_dist_le_one_coord_ne hd (by rw [hcj0, hx1]; decide)
      · rintro rfl
        exact ⟨by rw [add_e_eval_self, hcj0]; decide, by rw [dist_add_e_comm]⟩
    rw [heq, card_singleton]

private lemma half_one_card (j : Fin 10) : (half j 1).card = 512 := by
  have hbij : (half j 0).card = (half j 1).card := by
    refine card_bij (fun x _ => x + e j) ?_ ?_ ?_
    · intro x hx
      rw [mem_half'] at hx ⊢
      rw [add_e_eval_self, hx]; decide
    · intro x y _ _ hxy
      simpa [word_add_cancel] using congrArg (· + e j) hxy
    · intro y hy
      rw [mem_half'] at hy
      refine ⟨y + e j, ?_, word_add_cancel y (e j)⟩
      rw [mem_half', add_e_eval_self, hy]; decide
  have hadd : (half j 0).card + (half j 1).card = (univ : Finset Word).card := by
    have h1 : half j 1 = univ.filter (fun x : Word => ¬ x j = 0) := by
      ext x; simp only [half, mem_filter, mem_univ, true_and, zmod2_ne_zero_iff]
    rw [h1]; unfold half
    exact Finset.card_filter_add_card_filter_not _
  have hcard : (univ : Finset Word).card = 1024 := by
    simp [Word, ZMod.card]
  rw [hcard] at hadd
  generalize (half j 0).card = a at hbij hadd
  generalize (half j 1).card = b at hbij hadd ⊢
  omega

private lemma weight_excess_ge {C : Finset Word} (hC : IsCovering C) (hc : C.card = 107)
    (halign : ∀ j : Fin 10, (S C j 0).card ≤ (S C j 1).card) :
    810 ≤ ∑ x : Word, wt x * exCnt C x := by
  have hswap : (∑ x : Word, wt x * exCnt C x) = ∑ j : Fin 10, ∑ x ∈ half j 1, exCnt C x := by
    have h1 : ∀ x : Word, wt x * exCnt C x = ∑ j : Fin 10, (if x j = 1 then exCnt C x else 0) := by
      intro x
      unfold wt
      rw [← Finset.sum_filter, Finset.sum_const, smul_eq_mul]
    have h2 : ∀ j : Fin 10, ∑ x ∈ half j 1, exCnt C x =
        ∑ x : Word, (if x j = 1 then exCnt C x else 0) := by
      intro j
      rw [← Finset.sum_filter]
      simp [half]
    simp_rw [h1]
    rw [Finset.sum_comm]
    simp_rw [← h2]
  have hhalf_ge : ∀ j : Fin 10, 81 ≤ ∑ x ∈ half j 1, exCnt C x := by
    intro j
    have hm_sum : (∑ x ∈ half j 1, mCnt C x) = 9 * (S C j 1).card + C.card := by
      have h1 : ∀ x : Word, mCnt C x = ∑ c ∈ C, (if hammingDist x c ≤ 1 then 1 else 0) := by
        intro x; unfold mCnt; rw [← Finset.card_filter]
      simp_rw [h1]
      rw [Finset.sum_comm]
      calc ∑ c ∈ C, ∑ x ∈ half j 1, (if hammingDist x c ≤ 1 then 1 else 0)
          = ∑ c ∈ C, ((half j 1).filter (fun x => hammingDist x c ≤ 1)).card := by
            refine Finset.sum_congr rfl fun c _ => ?_
            rw [← Finset.sum_filter]; simp
        _ = ∑ c ∈ C, (if c j = 1 then 10 else 1) := by
            refine Finset.sum_congr rfl fun c _ => half_one_ball_card j c
        _ = ∑ c ∈ C, (9 * (if c j = 1 then 1 else 0) + 1) := by
            refine Finset.sum_congr rfl fun c _ => by split_ifs <;> ring
        _ = 9 * (S C j 1).card + C.card := by
            rw [Finset.sum_add_distrib, ← Finset.mul_sum]
            have hS : (∑ c ∈ C, (if c j = 1 then 1 else 0)) = (S C j 1).card := by
              rw [← Finset.sum_filter]; simp [S]
            simp [hS]
    have hadd : (∑ x ∈ half j 1, exCnt C x) + (half j 1).card = ∑ x ∈ half j 1, mCnt C x := by
      have hones : (half j 1).card = ∑ _x ∈ half j 1, (1 : ℕ) := by simp
      rw [hones, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun x _ => ?_
      have hp := mCnt_pos hC x
      unfold exCnt
      exact Nat.sub_add_cancel hp
    have hS01 := S_card_add' C j
    have h512 := half_one_card j
    have hcalc : (∑ x ∈ half j 1, exCnt C x) + 512 = 9 * (S C j 1).card + 107 := by
      rw [← h512, hadd, hm_sum, hc]
    have ha := halign j
    rw [hc] at hS01
    generalize (S C j 0).card = s0 at ha hS01
    generalize (S C j 1).card = s1 at ha hS01 hcalc
    generalize ∑ x ∈ half j 1, exCnt C x = Eh at hcalc ⊢
    omega
  rw [hswap]
  calc 810 = ∑ _j : Fin 10, 81 := by simp
    _ ≤ ∑ j : Fin 10, ∑ x ∈ half j 1, exCnt C x := Finset.sum_le_sum fun j _ => hhalf_ge j

private lemma globalCut_aligned (C : Finset Word) (hC : IsCovering C) (hc : C.card = 107)
    (halign : ∀ j : Fin 10, (S C j 0).card ≤ (S C j 1).card) :
    ∃ j : Fin 10, 4 ≤ ff C j := by
  have hE := total_excess_eq hC hc
  have hW := weight_excess_ge hC hc halign
  have h33 := global_cut_upper_33 C
  have h1116 : 1116 ≤ 33 * ∑ x : Word, uStar C x := by
    calc 1116 = 810 + 2 * 153 := by decide
      _ ≤ (∑ x : Word, wt x * exCnt C x) + 2 * (∑ x : Word, exCnt C x) := by
          rw [hE]; exact Nat.add_le_add_right hW _
      _ ≤ 33 * ∑ x : Word, uStar C x := h33
  have hF : 34 ≤ ∑ j : Fin 10, (freeSet C j).card := by
    rw [sum_freeSet_eq_sum_uStar]
    generalize ∑ x : Word, uStar C x = U at h1116 ⊢
    omega
  have hex : ∃ j : Fin 10, 4 ≤ (freeSet C j).card := by
    by_contra hlt
    push Not at hlt
    have hle : ∑ j : Fin 10, (freeSet C j).card ≤ ∑ _j : Fin 10, 3 :=
      Finset.sum_le_sum fun j _ => Nat.le_of_lt_succ (hlt j)
    simp only [Finset.sum_const, card_univ, Fintype.card_fin, smul_eq_mul] at hle
    generalize ∑ j : Fin 10, (freeSet C j).card = Fs at hF hle
    omega
  obtain ⟨j, hj⟩ := hex
  refine ⟨j, ?_⟩
  have hsm : small C j = 0 := by simp [small, halign j]
  have hS01 := S_card_add' C j
  have ⟨hfc, hUle⟩ := freeSet_card_eq hC j
  unfold ff cc uu
  rw [hsm]
  generalize (freeSet C j).card = fs at hj hfc
  generalize (S C j 0).card = s0 at hS01
  generalize (S C j 1).card = s1 at hS01 hfc hUle
  generalize (U C j 0).card = u0 at hfc hUle
  generalize C.card = cc0 at hS01 ⊢
  omega

end GlobalCutProof

/-- **Lemma 3 (half reduction).** Every point of `U C j b` is covered from outside by `y + e j`. -/
theorem halfReduction : HalfReductionStmt := by
  intro C hC j b x hx
  have hxe := half_reduction_gen C hC j b x hx
  have hxb : x j = b := (mem_filter.mp (mem_filter.mp hx).1).2
  refine mem_image.mpr ⟨x + e j, mem_sdiff.mpr ⟨hxe, ?_⟩, word_add_cancel x (e j)⟩
  intro hS
  have hx1 := (mem_filter.mp hS).2
  rw [add_e_eval_self, hxb] at hx1
  exact zmod2_ne_add_one b hx1.symm

/-- **Theorem 5 (global cut).** Any 107-word covering of `𝔽₂¹⁰` has a coordinate cut with `f_j ≥ 4`. -/
theorem globalCut : GlobalCutStmt := by
  intro C hC hc
  let r : Word := fun j => small C j
  let C' := translate r C
  obtain ⟨halign, hpres⟩ := aligned_of_translate_small C
  obtain ⟨j, hj⟩ := globalCut_aligned C' (translate_covering r hC)
    (by rw [translate_card, hc]) halign
  exact ⟨j, by rwa [← (hpres j).2.2]⟩

end Warp.K10

#print axioms Warp.K10.globalCut
#print axioms Warp.K10.halfReduction

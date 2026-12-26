/-
  extension · TWIN-FRONT BRIDGE — Lean 4 / Mathlib v4.35.0 (, 2026-11-29)
  Statement (this check §1 "TWIN-FRONT"; ·hand PASS; re-derivation in
  ops/extension/target_PLAYBOOK_RTD_20261129_0700.md §0):
    if FRONT_r holds for every VC ≤ 2 class over α, then every nonempty VC ≤ 2 class over α has a
    concept taught by at most r coordinates.
  FRONT_r(U): VC(U) ≤ 2, every concept of U needs ≥ r coordinates, and some concept is taught by ≤ r
  coordinates  ⇒  the set of concepts taught by ≤ r coordinates shatters a pair.
  With r = 3 and RTD = max over subclasses of TDmin (VC ≤ 2 is hereditary) this is: E₃-FRONT ⇒ RTD(VC2) ≤ 3.
  Concepts are subsets of α (a concept is its set of 1-coordinates); classes are Finset (Finset α).
-/
import Mathlib.Combinatorics.SetFamily.Shatter

open Finset

namespace TwinFront

variable {α : Type*} [DecidableEq α]

/-- `T` teaches `c` inside `C`. -/
def Teaches (C : Finset (Finset α)) (c T : Finset α) : Prop :=
  ∀ c' ∈ C, c' ∩ T = c ∩ T → c' = c

/-- VC dimension at most 2. -/
def VCle2 (C : Finset (Finset α)) : Prop := ∀ e : Finset α, C.Shatters e → e.card ≤ 2

/-- Some concept of `C` is taught by at most `k` coordinates. -/
def TSminLE (C : Finset (Finset α)) (k : ℕ) : Prop :=
  ∃ c ∈ C, ∃ T : Finset α, T.card ≤ k ∧ Teaches C c T

/-- The easy part `E_r(C)`: concepts taught by at most `r` coordinates. -/
noncomputable def Easy (C : Finset (Finset α)) (r : ℕ) : Finset (Finset α) :=
  @Finset.filter _ (fun c => ∃ T : Finset α, T.card ≤ r ∧ Teaches C c T)
    (fun _ => Classical.propDecidable _) C

lemma mem_easy {C : Finset (Finset α)} {r : ℕ} {c : Finset α} :
    c ∈ Easy C r ↔ c ∈ C ∧ ∃ T : Finset α, T.card ≤ r ∧ Teaches C c T := by
  unfold Easy; exact @Finset.mem_filter _ _ (fun _ => Classical.propDecidable _) _ _

/-- FRONT_r over the domain type α. -/
def Front (α : Type*) [DecidableEq α] (r : ℕ) : Prop :=
  ∀ U : Finset (Finset α), VCle2 U → (∀ u ∈ U, ∀ T : Finset α, Teaches U u T → r ≤ T.card) →
    (Easy U r).Nonempty → ∃ e : Finset α, e.card = 2 ∧ (Easy U r).Shatters e

open Classical in
/-- Active coordinates: some concept has the coordinate and some concept lacks it. -/
noncomputable def act (C : Finset (Finset α)) : Finset α :=
  (C.biUnion id).filter (fun y => ∃ c ∈ C, y ∉ c)

lemma mem_act {C : Finset (Finset α)} {y : α} :
    y ∈ act C ↔ (∃ c ∈ C, y ∈ c) ∧ ∃ c ∈ C, y ∉ c := by
  unfold act; rw [Finset.mem_filter, Finset.mem_biUnion]; simp

/-- Deleting coordinate `y`. -/
def proj (C : Finset (Finset α)) (y : α) : Finset (Finset α) := C.image (fun c => c.erase y)

lemma not_mem_of_mem_proj {C : Finset (Finset α)} {y : α} {u : Finset α} (hu : u ∈ proj C y) :
    y ∉ u := by
  obtain ⟨c, -, rfl⟩ := Finset.mem_image.1 hu
  simp

lemma erase_inter' (s t : Finset α) (a : α) : s.erase a ∩ t = (s ∩ t).erase a := by
  ext x; simp only [mem_inter, mem_erase]; tauto

lemma eq_of_erase_eq {s t : Finset α} {a : α} (h1 : s.erase a = t.erase a) (h2 : a ∈ s ↔ a ∈ t) :
    s = t := by
  ext x
  by_cases hx : x = a
  · subst hx; exact h2
  · have := Finset.ext_iff.1 h1 x
    simpa [Finset.mem_erase, hx] using this

/-- Ring 1: a teaching set of the projection plus `y` teaches every preimage. -/
lemma teaches_insert {C : Finset (Finset α)} {y : α} {c T : Finset α} (_hc : c ∈ C)
    (ht : Teaches (proj C y) (c.erase y) T) : Teaches C c (insert y T) := by
  intro c' hc' he
  have hy : y ∈ c' ↔ y ∈ c := by
    have := Finset.ext_iff.1 he y
    simpa using this
  have hT : c' ∩ T = c ∩ T := by
    ext x
    have h := Finset.ext_iff.1 he x
    simp only [mem_inter, mem_insert] at h ⊢
    by_cases hxy : x = y
    · subst hxy; tauto
    · tauto
  have h2 : c'.erase y ∩ T = c.erase y ∩ T := by rw [erase_inter', erase_inter', hT]
  have h3 : c'.erase y = c.erase y := ht _ (Finset.mem_image_of_mem _ hc') h2
  exact eq_of_erase_eq h3 hy

/-- Ring 2: a unique preimage is taught by the projection's teaching set itself. -/
lemma teaches_single {C : Finset (Finset α)} {y : α} {c T : Finset α}
    (huniq : ∀ c' ∈ C, c'.erase y = c.erase y → c' = c)
    (ht : Teaches (proj C y) (c.erase y) T) : Teaches C c T := by
  intro c' hc' he
  apply huniq c' hc'
  apply ht _ (Finset.mem_image_of_mem _ hc')
  rw [erase_inter', erase_inter', he]

lemma preimage_cases {y : α} {c c' : Finset α} (h : c'.erase y = c.erase y) :
    c' = c.erase y ∨ c' = insert y (c.erase y) := by
  by_cases hy : y ∈ c'
  · right; rw [← h, Finset.insert_erase hy]
  · left; rw [← h, Finset.erase_eq_of_notMem hy]

/-- Twin: both lifts of `u` lie in `C`. -/
def Twin (C : Finset (Finset α)) (y : α) (u : Finset α) : Prop := u ∈ C ∧ insert y u ∈ C

lemma unique_of_not_twin {C : Finset (Finset α)} {y : α} {c : Finset α} (hc : c ∈ C)
    (hnt : ¬ Twin C y (c.erase y)) : ∀ c' ∈ C, c'.erase y = c.erase y → c' = c := by
  intro c' hc' h
  have hc2 := preimage_cases (c' := c) (c := c) (y := y) rfl
  rcases preimage_cases h with h1 | h1 <;> rcases hc2 with h2 | h2
  · rw [h1, ← h2]
  · exact absurd ⟨h1 ▸ hc', h2 ▸ hc⟩ hnt
  · exact absurd ⟨h2 ▸ hc, h1 ▸ hc'⟩ hnt
  · rw [h1, ← h2]

/-- Deleting a coordinate does not create shattered sets. -/
lemma shatters_of_proj {C : Finset (Finset α)} {y : α} {e : Finset α}
    (h : (proj C y).Shatters e) : C.Shatters e := by
  have hye : y ∉ e := by
    intro hy
    obtain ⟨u, hu, hu'⟩ := h (Finset.singleton_subset_iff.2 hy)
    have : y ∈ e ∩ u := by rw [hu']; exact Finset.mem_singleton_self y
    exact not_mem_of_mem_proj hu (Finset.mem_inter.1 this).2
  intro t ht
  obtain ⟨u, hu, hut⟩ := h ht
  obtain ⟨c, hc, rfl⟩ := Finset.mem_image.1 hu
  refine ⟨c, hc, ?_⟩
  rw [← hut]
  ext x
  simp only [mem_inter, mem_erase]
  constructor
  · rintro ⟨hx, hxc⟩; exact ⟨hx, fun hxy => hye (hxy ▸ hx), hxc⟩
  · rintro ⟨hx, -, hxc⟩; exact ⟨hx, hxc⟩

lemma vcle2_proj {C : Finset (Finset α)} {y : α} (h : VCle2 C) : VCle2 (proj C y) :=
  fun e he => h e (shatters_of_proj he)

/-- Ring 3: the twins shatter no pair (else `C` shatters a triple). -/
lemma twins_shatter {C : Finset (Finset α)} {y : α} {D : Finset (Finset α)} {e : Finset α}
    (hD : ∀ u ∈ D, u ∈ proj C y ∧ Twin C y u) (h : D.Shatters e) (_hne : D.Nonempty) :
    y ∉ e ∧ C.Shatters (insert y e) := by
  have hye : y ∉ e := by
    intro hy
    obtain ⟨u, hu, hu'⟩ := h (Finset.singleton_subset_iff.2 hy)
    have : y ∈ e ∩ u := by rw [hu']; exact Finset.mem_singleton_self y
    exact not_mem_of_mem_proj (hD u hu).1 (Finset.mem_inter.1 this).2
  refine ⟨hye, ?_⟩
  intro t ht
  have ht' : t.erase y ⊆ e := by
    intro x hx
    obtain ⟨hxy, hxt⟩ := Finset.mem_erase.1 hx
    rcases Finset.mem_insert.1 (ht hxt) with h1 | h1
    · exact absurd h1 hxy
    · exact h1
  obtain ⟨u, hu, hut⟩ := h ht'
  obtain ⟨hup, hu0, hu1⟩ := hD u hu
  have hyu : y ∉ u := not_mem_of_mem_proj hup
  by_cases hyt : y ∈ t
  · refine ⟨insert y u, hu1, ?_⟩
    rw [← Finset.insert_inter_distrib, hut, Finset.insert_erase hyt]
  · refine ⟨u, hu0, ?_⟩
    rw [Finset.insert_inter_of_notMem hyu, hut, Finset.erase_eq_of_notMem hyt]

lemma act_proj_lt {C : Finset (Finset α)} {y : α} (hy : y ∈ act C) :
    (act (proj C y)).card < (act C).card := by
  have hsub : act (proj C y) ⊆ (act C).erase y := by
    intro z hz
    obtain ⟨⟨u, hu, hzu⟩, ⟨u', hu', hzu'⟩⟩ := mem_act.1 hz
    obtain ⟨c, hc, rfl⟩ := Finset.mem_image.1 hu
    obtain ⟨c', hc', rfl⟩ := Finset.mem_image.1 hu'
    obtain ⟨hzy, hzc⟩ := Finset.mem_erase.1 hzu
    refine Finset.mem_erase.2 ⟨hzy, mem_act.2 ⟨⟨c, hc, hzc⟩, ⟨c', hc', fun h => hzu' ?_⟩⟩⟩
    exact Finset.mem_erase.2 ⟨hzy, h⟩
  exact Finset.card_lt_card (hsub.trans_ssubset (Finset.erase_ssubset hy))

lemma eq_of_act_empty {C : Finset (Finset α)} (h : act C = ∅) {c c' : Finset α} (hc : c ∈ C)
    (hc' : c' ∈ C) : c' = c := by
  by_contra hne
  obtain ⟨a, ha⟩ : ∃ a, ¬ (a ∈ c' ↔ a ∈ c) := by
    by_contra hall; push Not at hall; exact hne (Finset.ext hall)
  have : a ∈ act C := by
    by_cases hac : a ∈ c
    · exact mem_act.2 ⟨⟨c, hc, hac⟩, ⟨c', hc', fun h' => ha ⟨fun _ => hac, fun _ => h'⟩⟩⟩
    · exact mem_act.2 ⟨⟨c', hc', by tauto⟩, ⟨c, hc, hac⟩⟩
  rw [h] at this; simp at this

/-- **TWIN-FRONT bridge.** -/
theorem bridge (r : ℕ) (hF : Front α r) :
    ∀ n : ℕ, ∀ C : Finset (Finset α), (act C).card ≤ n → VCle2 C → C.Nonempty → TSminLE C r := by
  intro n
  induction n with
  | zero =>
    intro C hn _ hne
    obtain ⟨c, hc⟩ := hne
    have h0 : act C = ∅ := Finset.card_eq_zero.1 (Nat.le_zero.1 hn)
    exact ⟨c, hc, ∅, by simp, fun c' hc' _ => eq_of_act_empty h0 hc hc'⟩
  | succ n ih =>
    intro C hn hvc hne
    by_cases h0 : act C = ∅
    · obtain ⟨c, hc⟩ := hne
      exact ⟨c, hc, ∅, by simp, fun c' hc' _ => eq_of_act_empty h0 hc hc'⟩
    obtain ⟨y, hy⟩ := Finset.nonempty_iff_ne_empty.2 h0
    by_contra hno
    set U := proj C y with hU
    have hUne : U.Nonempty := hne.image _
    have hUn : (act U).card ≤ n := by
      have h := act_proj_lt hy; rw [← hU] at h; omega
    obtain ⟨u0, hu0, T0, hT0, ht0⟩ := ih U hUn (vcle2_proj hvc) hUne
    -- every concept of U needs ≥ r coordinates
    have hall : ∀ u ∈ U, ∀ T : Finset α, Teaches U u T → r ≤ T.card := by
      intro u hu T hT
      by_contra hlt
      obtain ⟨c, hc, rfl⟩ := Finset.mem_image.1 hu
      exact hno ⟨c, hc, insert y T, (Finset.card_insert_le _ _).trans (by omega),
        teaches_insert hc hT⟩
    -- the easy part of U consists of twins
    have htw : ∀ u ∈ Easy U r, u ∈ U ∧ Twin C y u := by
      intro u hu
      obtain ⟨huU, T, hT, htu⟩ := mem_easy.1 hu
      refine ⟨huU, ?_⟩
      by_contra hnt
      obtain ⟨c, hc, rfl⟩ := Finset.mem_image.1 huU
      exact hno ⟨c, hc, T, hT, teaches_single (unique_of_not_twin hc hnt) htu⟩
    have hEne : (Easy U r).Nonempty := ⟨u0, mem_easy.2 ⟨hu0, T0, hT0, ht0⟩⟩
    obtain ⟨e, he2, hes⟩ := hF U (vcle2_proj hvc) hall hEne
    obtain ⟨hye, hC3⟩ := twins_shatter htw hes hEne
    have := hvc _ hC3
    rw [Finset.card_insert_of_notMem hye, he2] at this
    omega

/-- Corollary: FRONT_r ⇒ every nonempty VC ≤ 2 class has TSmin ≤ r. -/
theorem tsmin_le_of_front (r : ℕ) (hF : Front α r) (C : Finset (Finset α)) (hvc : VCle2 C)
    (hne : C.Nonempty) : TSminLE C r :=
  bridge r hF _ C le_rfl hvc hne


/-- **Twin-free descent (11-29 10:45, formal).** If no concept of `C` has a twin in direction `y`,
deleting `y` keeps every teaching size at least `r`: TDmin(C) ≥ r ⇒ TDmin(proj C y) ≥ r. With
`vcle2_proj` and `act_proj_lt`, a counterexample of least active dimension has twins in every active direction. -/
theorem tdmin_proj_of_twin_free {C : Finset (Finset α)} {y : α} {r : ℕ}
    (htf : ∀ c ∈ C, ¬ Twin C y (c.erase y))
    (hC : ∀ c ∈ C, ∀ T : Finset α, Teaches C c T → r ≤ T.card) :
    ∀ u ∈ proj C y, ∀ T : Finset α, Teaches (proj C y) u T → r ≤ T.card := by
  intro u hu T hT
  obtain ⟨c, hc, rfl⟩ := Finset.mem_image.1 hu
  exact hC c hc T (teaches_single (unique_of_not_twin hc (htf c hc)) hT)

/-- Least-dimension form: a VC ≤ 2 class with TDmin ≥ r whose active coordinates are all twin-free in
some direction descends to a strictly smaller active set with the same two properties. -/
theorem descend_of_twin_free {C : Finset (Finset α)} {y : α} {r : ℕ} (hy : y ∈ act C)
    (htf : ∀ c ∈ C, ¬ Twin C y (c.erase y)) (hvc : VCle2 C)
    (hC : ∀ c ∈ C, ∀ T : Finset α, Teaches C c T → r ≤ T.card) :
    VCle2 (proj C y) ∧ (act (proj C y)).card < (act C).card ∧
      ∀ u ∈ proj C y, ∀ T : Finset α, Teaches (proj C y) u T → r ≤ T.card :=
  ⟨vcle2_proj hvc, act_proj_lt hy, tdmin_proj_of_twin_free htf hC⟩

/-- Recursive-teaching form (RTD ≤ r): every nonempty subclass of a VC ≤ 2 class has TSmin ≤ r. -/
theorem recteach_of_front (r : ℕ) (hF : Front α r) (C : Finset (Finset α)) (hvc : VCle2 C) :
    ∀ D ⊆ C, D.Nonempty → TSminLE D r :=
  fun D hDC hne => tsmin_le_of_front r hF D (fun e he => hvc e (he.mono_left hDC)) hne

end TwinFront

#print axioms TwinFront.bridge
#print axioms TwinFront.tsmin_le_of_front
#print axioms TwinFront.recteach_of_front
#print axioms TwinFront.descend_of_twin_free

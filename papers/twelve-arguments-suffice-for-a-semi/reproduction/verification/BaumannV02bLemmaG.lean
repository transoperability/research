/-
  /BaumannV02bLemmaG.lean
  Pure Lean 4 (Init-only, 0 sorryAx) formalization of:
  1. independent's Non-Tightness Clique Gate (cf-closure from pairwise coverage)
  2. Baumann (AIJ 2016) B-Gate obstruction against stb / stg
  3. independent's Lemma G (1, 2, 3, 4(i)) for arbitrary finite AFs (∀ n : Nat)
-/

namespace BaumannV02bLemmaG

structure AF (n : Nat) where
  att : Fin n → Fin n → Bool

def cf {n : Nat} (F : AF n) (S : Fin n → Bool) : Prop :=
  ∀ u v, S u = true → S v = true → F.att u v = false

def attacksSet {n : Nat} (F : AF n) (S : Fin n → Bool) (x : Fin n) : Prop :=
  ∃ u, S u = true ∧ F.att u x = true

def inRange {n : Nat} (F : AF n) (S : Fin n → Bool) (x : Fin n) : Prop :=
  S x = true ∨ attacksSet F S x

def adm {n : Nat} (F : AF n) (S : Fin n → Bool) : Prop :=
  cf F S ∧ ∀ u y, S u = true → F.att y u = true → attacksSet F S y

def stb {n : Nat} (F : AF n) (S : Fin n → Bool) : Prop :=
  cf F S ∧ ∀ x, S x = false → attacksSet F S x

def rangeSub {n : Nat} (F : AF n) (S T : Fin n → Bool) : Prop :=
  ∀ x, inRange F S x → inRange F T x

def rangeStrictSub {n : Nat} (F : AF n) (S T : Fin n → Bool) : Prop :=
  rangeSub F S T ∧ ∃ x, inRange F T x ∧ ¬ inRange F S x

def sem {n : Nat} (F : AF n) (E : Fin n → Bool) : Prop :=
  adm F E ∧ ∀ T, adm F T → ¬ rangeStrictSub F E T

def stg {n : Nat} (F : AF n) (E : Fin n → Bool) : Prop :=
  cf F E ∧ ∀ T, cf F T → ¬ rangeStrictSub F E T

def BGatePair {n : Nat} (S : (Fin n → Bool) → Prop) (E : Fin n → Bool) (a : Fin n) : Prop :=
  S E ∧ E a = false ∧ ∀ e, E e = true → ∃ E', S E' ∧ E' e = true ∧ E' a = true

theorem non_tight_clique_cf {n : Nat} (F : AF n) (S : (Fin n → Bool) → Prop)
    (hcf : ∀ E, S E → cf F E) (K : Fin n → Bool)
    (hpair : ∀ u v, K u = true → K v = true → ∃ E, S E ∧ E u = true ∧ E v = true) :
    cf F K := by
  intro u v hKu hKv
  obtain ⟨E, hSE, hEu, hEv⟩ := hpair u v hKu hKv
  exact hcf E hSE u v hEu hEv

theorem b_gate_no_conflict_with_E {n : Nat} (F : AF n) (S : (Fin n → Bool) → Prop)
    (hcf : ∀ E, S E → cf F E) {E : Fin n → Bool} {a : Fin n}
    (hbg : BGatePair S E a) :
    (∀ e, E e = true → F.att e a = false ∧ F.att a e = false) ∧ ¬ inRange F E a := by
  have hnc : ∀ e, E e = true → F.att e a = false ∧ F.att a e = false := by
    intro e he
    obtain ⟨E', hSE', hE'e, hE'a⟩ := hbg.2.2 e he
    exact ⟨hcf E' hSE' e a hE'e hE'a, hcf E' hSE' a e hE'a hE'e⟩
  refine ⟨hnc, ?_⟩
  intro hrange
  rcases hrange with hEa | ⟨u, hEu, hua⟩
  · rw [hbg.2.1] at hEa
    cases hEa
  · have hfa := (hnc u hEu).1
    rw [hfa] at hua
    cases hua

theorem b_gate_not_stb_and_not_stg {n : Nat} (F : AF n) (S : (Fin n → Bool) → Prop)
    (hcf : ∀ E, S E → cf F E) {E : Fin n → Bool} {a : Fin n}
    (hbg : BGatePair S E a) (hne : ∃ e₀, E e₀ = true) :
    ¬ stb F E ∧ ¬ stg F E := by
  obtain ⟨hnc, hnotin⟩ := b_gate_no_conflict_with_E F S hcf hbg
  have hnot_stb : ¬ stb F E := by
    intro hstb
    have hatt := hstb.2 a hbg.2.1
    exact hnotin (Or.inr hatt)
  have hnot_stg : ¬ stg F E := by
    intro hstg
    obtain ⟨e₀, he₀⟩ := hne
    obtain ⟨E', hSE', _, hE'a⟩ := hbg.2.2 e₀ he₀
    have haa : F.att a a = false := hcf E' hSE' a a hE'a hE'a
    let Ea : Fin n → Bool := fun x => E x || decide (x = a)
    have hcfEa : cf F Ea := by
      intro u v hu hv
      simp only [Ea, Bool.or_eq_true, decide_eq_true_eq] at hu hv
      rcases hu with hEu | rfl
      · rcases hv with hEv | rfl
        · exact hstg.1 u v hEu hEv
        · exact (hnc u hEu).1
      · rcases hv with hEv | rfl
        · exact (hnc v hEv).2
        · exact haa
    have hsub : rangeStrictSub F E Ea := by
      refine ⟨?_, a, Or.inl ?_, hnotin⟩
      · intro x hx
        rcases hx with hEx | ⟨u, hEu, hux⟩
        · exact Or.inl (by simp [Ea, hEx])
        · exact Or.inr ⟨u, by simp [Ea, hEu], hux⟩
      · simp [Ea]
    exact hstg.2 Ea hcfEa hsub
  exact ⟨hnot_stb, hnot_stg⟩

theorem adm_implies_not_strict_below_stb {n : Nat} (F : AF n) {E T : Fin n → Bool}
    (hsem : sem F E) (hstb : stb F T) : ¬ ∃ a, ¬ inRange F E a := by
  intro ⟨a, hna⟩
  have hadmT : adm F T := by
    refine ⟨hstb.1, ?_⟩
    intro u y hTu hyu
    by_cases hTy : T y = true
    · have hfyu := hstb.1 y u hTy hTu
      rw [hfyu] at hyu
      cases hyu
    · have hTyf : T y = false := Bool.eq_false_iff.mpr hTy
      exact hstb.2 y hTyf
  have hsub : rangeStrictSub F E T := by
    refine ⟨?_, a, ?_, hna⟩
    · intro x _
      by_cases hTx : T x = true
      · exact Or.inl hTx
      · exact Or.inr (hstb.2 x (Bool.eq_false_iff.mpr hTx))
    · by_cases hTa : T a = true
      · exact Or.inl hTa
      · exact Or.inr (hstb.2 a (Bool.eq_false_iff.mpr hTa))
  exact hsem.2 T hadmT hsub

theorem lemma_G_1_no_stable {n : Nat} (F : AF n) {E : Fin n → Bool} {a : Fin n}
    (hsem : sem F E) (hbg : BGatePair (sem F) E a) :
    ∀ T, ¬ stb F T := by
  have hcf : ∀ X, sem F X → cf F X := fun _ hX => hX.1.1
  have hnotin := (b_gate_no_conflict_with_E F (sem F) hcf hbg).2
  intro T hstb
  exact adm_implies_not_strict_below_stb F hsem hstb ⟨a, hnotin⟩

theorem lemma_G_2_two_elements {n : Nat} (F : AF n) {E : Fin n → Bool} {a : Fin n}
    (hsem : sem F E) (hbg : BGatePair (sem F) E a) (hne : ∃ e₀, E e₀ = true) :
    ∃ e₀ e₁, E e₀ = true ∧ E e₁ = true ∧ e₀ ≠ e₁ := by
  have hcf : ∀ X, sem F X → cf F X := fun _ hX => hX.1.1
  have hnotin := (b_gate_no_conflict_with_E F (sem F) hcf hbg).2
  obtain ⟨e₀, he₀⟩ := hne
  by_cases huniq : ∀ e, E e = true → e = e₀
  · obtain ⟨E', hsemE', hE'e₀, hE'a⟩ := hbg.2.2 e₀ he₀
    have hsub : rangeStrictSub F E E' := by
      refine ⟨?_, a, Or.inl hE'a, hnotin⟩
      intro x hx
      rcases hx with hEx | ⟨u, hEu, hux⟩
      · exact Or.inl (by rw [huniq x hEx]; exact hE'e₀)
      · exact Or.inr ⟨e₀, hE'e₀, by rw [← huniq u hEu]; exact hux⟩
    exact False.elim (hsem.2 E' hsemE'.1 hsub)
  · have hnotall : ∃ e₁, E e₁ = true ∧ e₁ ≠ e₀ := by
      apply Classical.byContradiction
      intro hno
      apply huniq
      intro e he
      apply Classical.byContradiction
      intro hne'
      exact hno ⟨e, he, hne'⟩
    obtain ⟨e₁, he₁, hne'⟩ := hnotall
    exact ⟨e₀, e₁, he₀, he₁, hne'.symm⟩

theorem lemma_G_3_attacker_outside {n : Nat} (F : AF n) {E : Fin n → Bool} {a : Fin n}
    (hsem : sem F E) (hbg : BGatePair (sem F) E a) (hne : ∃ e₀, E e₀ = true) :
    ¬ inRange F E a ∧
    ∃ x, F.att x a = true ∧ ¬ attacksSet F E x ∧ ¬ inRange F E x ∧
      ∀ e, E e = true → F.att x e = false ∧ F.att e x = false := by
  have hcf : ∀ X, sem F X → cf F X := fun _ hX => hX.1.1
  obtain ⟨hnc, hnotin⟩ := b_gate_no_conflict_with_E F (sem F) hcf hbg
  refine ⟨hnotin, ?_⟩
  obtain ⟨e₀, he₀⟩ := hne
  obtain ⟨E', hsemE', _, hE'a⟩ := hbg.2.2 e₀ he₀
  have haa : F.att a a = false := hsemE'.1.1 a a hE'a hE'a
  have hex : ∃ x, F.att x a = true ∧ ¬ attacksSet F E x := by
    apply Classical.byContradiction
    intro hno
    have hdefa : ∀ x, F.att x a = true → attacksSet F E x := by
      intro x hxa
      apply Classical.byContradiction
      intro hna
      exact hno ⟨x, hxa, hna⟩
    let Ea : Fin n → Bool := fun z => E z || decide (z = a)
    have hcfEa : cf F Ea := by
      intro u v hu hv
      simp only [Ea, Bool.or_eq_true, decide_eq_true_eq] at hu hv
      rcases hu with hEu | rfl
      · rcases hv with hEv | rfl
        · exact hsem.1.1 u v hEu hEv
        · exact (hnc u hEu).1
      · rcases hv with hEv | rfl
        · exact (hnc v hEv).2
        · exact haa
    have hadmEa : adm F Ea := by
      refine ⟨hcfEa, ?_⟩
      intro u y hu hyu
      simp only [Ea, Bool.or_eq_true, decide_eq_true_eq] at hu
      rcases hu with hEu | rfl
      · obtain ⟨w, hEw, hwy⟩ := hsem.1.2 u y hEu hyu
        exact ⟨w, by simp [Ea, hEw], hwy⟩
      · obtain ⟨w, hEw, hwy⟩ := hdefa y hyu
        exact ⟨w, by simp [Ea, hEw], hwy⟩
    have hsub : rangeStrictSub F E Ea := by
      refine ⟨?_, a, Or.inl (by simp [Ea]), hnotin⟩
      intro x hx
      rcases hx with hEx | ⟨u, hEu, hux⟩
      · exact Or.inl (by simp [Ea, hEx])
      · exact Or.inr ⟨u, by simp [Ea, hEu], hux⟩
    exact hsem.2 Ea hadmEa hsub
  obtain ⟨x, hxa, hna⟩ := hex
  have hExf : E x = false := by
    by_cases hEx : E x = true
    · exact False.elim (hnotin (Or.inr ⟨x, hEx, hxa⟩))
    · exact Bool.eq_false_iff.mpr hEx
  have hnotin_x : ¬ inRange F E x := by
    intro hr
    rcases hr with hEx | hatt
    · rw [hExf] at hEx
      cases hEx
    · exact hna hatt
  have hnc_x : ∀ e, E e = true → F.att x e = false ∧ F.att e x = false := by
    intro e he
    constructor
    · by_cases hxe : F.att x e = true
      · exact False.elim (hna (hsem.1.2 e x he hxe))
      · exact Bool.eq_false_iff.mpr hxe
    · by_cases hex' : F.att e x = true
      · exact False.elim (hna ⟨e, he, hex'⟩)
      · exact Bool.eq_false_iff.mpr hex'
  exact ⟨x, hxa, hna, hnotin_x, hnc_x⟩

def reductAdm {n : Nat} (F : AF n) (E T : Fin n → Bool) : Prop :=
  (∀ t, T t = true → ¬ inRange F E t) ∧
  (∀ u v, T u = true → T v = true → F.att u v = false) ∧
  (∀ t y, T t = true → ¬ inRange F E y → F.att y t = true →
    ∃ t', T t' = true ∧ F.att t' y = true)

theorem lemma_G_4i_reduct_no_nonempty_adm {n : Nat} (F : AF n) {E T : Fin n → Bool}
    (hsem : sem F E) (hred : reductAdm F E T) :
    ∀ t, T t = false := by
  intro t₀
  by_cases ht₀ : T t₀ = true
  · let ET : Fin n → Bool := fun z => E z || T z
    have hno_Et : ∀ e t, E e = true → T t = true → F.att e t = false ∧ F.att t e = false := by
      intro e t he ht
      have hnt := hred.1 t ht
      constructor
      · by_cases het : F.att e t = true
        · exact False.elim (hnt (Or.inr ⟨e, he, het⟩))
        · exact Bool.eq_false_iff.mpr het
      · by_cases hte : F.att t e = true
        · obtain ⟨e', he', he't⟩ := hsem.1.2 e t he hte
          exact False.elim (hnt (Or.inr ⟨e', he', he't⟩))
        · exact Bool.eq_false_iff.mpr hte
    have hcfET : cf F ET := by
      intro u v hu hv
      simp only [ET, Bool.or_eq_true] at hu hv
      rcases hu with hEu | hTu
      · rcases hv with hEv | hTv
        · exact hsem.1.1 u v hEu hEv
        · exact (hno_Et u v hEu hTv).1
      · rcases hv with hEv | hTv
        · exact (hno_Et v u hEv hTu).2
        · exact hred.2.1 u v hTu hTv
    have hadmET : adm F ET := by
      refine ⟨hcfET, ?_⟩
      intro u y hu hyu
      simp only [ET, Bool.or_eq_true] at hu
      rcases hu with hEu | hTu
      · obtain ⟨w, hEw, hwy⟩ := hsem.1.2 u y hEu hyu
        exact ⟨w, by simp [ET, hEw], hwy⟩
      · by_cases hry : inRange F E y
        · rcases hry with hEy | ⟨w, hEw, hwy⟩
          · have hfu := (hno_Et y u hEy hTu).1
            rw [hfu] at hyu
            cases hyu
          · exact ⟨w, by simp [ET, hEw], hwy⟩
        · obtain ⟨t', hTt', ht'y⟩ := hred.2.2 u y hTu hry hyu
          exact ⟨t', by simp [ET, hTt'], ht'y⟩
    have hsub : rangeStrictSub F E ET := by
      refine ⟨?_, t₀, Or.inl (by simp [ET, ht₀]), hred.1 t₀ ht₀⟩
      intro x hx
      rcases hx with hEx | ⟨u, hEu, hux⟩
      · exact Or.inl (by simp [ET, hEx])
      · exact Or.inr ⟨u, by simp [ET, hEu], hux⟩
    exact False.elim (hsem.2 ET hadmET hsub)
  · exact Bool.eq_false_iff.mpr ht₀

#print axioms non_tight_clique_cf
#print axioms b_gate_not_stb_and_not_stg
#print axioms lemma_G_1_no_stable
#print axioms lemma_G_2_two_elements
#print axioms lemma_G_3_attacker_outside
#print axioms lemma_G_4i_reduct_no_nonempty_adm

end BaumannV02bLemmaG

import ResidualGate

namespace ResidualGate

/-- The bound and the absence of a directed triangle concern only vertices below `n`. -/
def IsDirectedTriangleFree (n : Nat) (G : Nat → Nat → Bool) : Prop :=
  ∀ a b c, a < n → b < n → c < n →
    G a b = true → G b c = true → G c a = false

theorem c3free_residual_ge_four {n : Nat} (G : Nat → Nat → Bool)
    (hloop : ∀ u < n, G u u = false) (htri : IsDirectedTriangleFree n G)
    (E : Nat → Bool) (hprf : isPrf n G E)
    {a : Nat} (ha : a < n) (haU : ¬ inRange n G E a) :
    ∃ b c d : Nat, b < n ∧ c < n ∧ d < n ∧
      ¬ inRange n G E b ∧ ¬ inRange n G E c ∧ ¬ inRange n G E d ∧
      a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d := by
  obtain ⟨b, hb, hbU, hba, hab⟩ := prf_residual_asym_attacker G hloop E hprf ha haU
  obtain ⟨c, hc, hcU, hcb, hbc⟩ := prf_residual_asym_attacker G hloop E hprf hb hbU
  obtain ⟨d, hd, hdU, hdc, _⟩ := prf_residual_asym_attacker G hloop E hprf hc hcU
  have hac : G a c = false := htri c b a hc hb ha hcb hba
  refine ⟨b, c, d, hb, hc, hd, hbU, hcU, hdU, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro h
    subst b
    simp [hloop a ha] at hba
  · intro h
    subst c
    simp [hab] at hcb
  · intro h
    subst d
    simp [hac] at hdc
  · intro h
    subst c
    simp [hloop b hb] at hcb
  · intro h
    subst d
    simp [hbc] at hdc
  · intro h
    subst d
    simp [hloop c hc] at hdc

theorem c3free_adm_misses_four_of_no_stb {n : Nat} (G : Nat → Nat → Bool)
    (hloop : ∀ u < n, G u u = false) (htri : IsDirectedTriangleFree n G)
    (hnostb : ∀ E : Nat → Bool, ¬ isStb n G E)
    (A : Nat → Bool) (hadmA : isAdm n G A) :
    ∃ a b c d : Nat, a < n ∧ b < n ∧ c < n ∧ d < n ∧
      ¬ inRange n G A a ∧ ¬ inRange n G A b ∧
      ¬ inRange n G A c ∧ ¬ inRange n G A d ∧
      a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d := by
  obtain ⟨E, hEprf, hsubAE⟩ := exists_prf_superset n G A hadmA
  have hnotfull : ¬ isRangeFull n G E := fun hfull => hnostb E ⟨hEprf.1.1, hfull⟩
  have hex : ∃ a < n, ¬ inRange n G E a := by
    by_cases h : ∃ a < n, ¬ inRange n G E a
    · exact h
    · exfalso
      apply hnotfull
      intro w hw
      by_cases hin : inRange n G E w
      · exact hin
      · exact False.elim (h ⟨w, hw, hin⟩)
  obtain ⟨a, ha, haU⟩ := hex
  obtain ⟨b, c, d, hb, hc, hd, hbU, hcU, hdU, hab, hac, had, hbc, hbd, hcd⟩ :=
    c3free_residual_ge_four G hloop htri E hEprf ha haU
  have hmono : ∀ w, ¬ inRange n G E w → w < n → ¬ inRange n G A w := by
    intro w hwU hw hwA
    apply hwU
    rcases hwA with hAw | ⟨u, hu, hAu, huw⟩
    · exact Or.inl (hsubAE w hw hAw)
    · exact Or.inr ⟨u, hu, hsubAE u hu hAu, huw⟩
  exact ⟨a, b, c, d, ha, hb, hc, hd, hmono a haU ha, hmono b hbU hb,
    hmono c hcU hc, hmono d hdU hd, hab, hac, had, hbc, hbd, hcd⟩

#print axioms c3free_residual_ge_four
#print axioms c3free_adm_misses_four_of_no_stb

end ResidualGate

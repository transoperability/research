import Init

namespace No154Independent

universe u
variable {A : Type u}

def iterate (h : A → A) : Nat → A → A
  | 0, x => x
  | n + 1, x => h (iterate h n x)

inductive Walk (add : A → A → A) (h : A → A) (seed zero : A) : A → Prop
  | base : Walk add h seed zero zero
  | step {x : A} (n : Nat) : Walk add h seed zero x →
      Walk add h seed zero (add x (iterate h n seed))

theorem iterate_commutes (h f : A → A) (comm : ∀ x, f (h x) = h (f x))
    (n : Nat) (x : A) : f (iterate h n x) = iterate h n (f x) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [iterate, comm, ih]

/-- Agreement at the orbit seed and the translation origin determines both
    components of a two-piece quandle map under the displayed equations. -/
theorem orbit_translation_unique
    (add : A → A → A) (h : A → A) (seed zero : A)
    (fA gA fB gB : A → A)
    (orbitF : ∀ x, fA (h x) = h (fA x))
    (orbitG : ∀ x, gA (h x) = h (gA x))
    (translateF : ∀ x n, fB (add x (iterate h n seed)) =
        add (fB x) (fA (iterate h n seed)))
    (translateG : ∀ x n, gB (add x (iterate h n seed)) =
        add (gB x) (gA (iterate h n seed)))
    (seedEq : fA seed = gA seed) (zeroEq : fB zero = gB zero)
    (generates : ∀ x, Walk add h seed zero x) :
    (∀ n, fA (iterate h n seed) = gA (iterate h n seed)) ∧ fB = gB := by
  have stepEq (n : Nat) : fA (iterate h n seed) = gA (iterate h n seed) := by
    rw [iterate_commutes h fA orbitF, iterate_commutes h gA orbitG, seedEq]
  refine ⟨stepEq, funext ?_⟩
  intro x
  induction generates x with
  | base => exact zeroEq
  | step n _ ih => rw [translateF, translateG, ih, stepEq]

#print axioms orbit_translation_unique

theorem representative_stabilizer_trivial {G X : Type u}
    (act : G → X → X) (identity : G) (rep : X → Prop)
    (comm : ∀ a b x, act a (act b x) = act b (act a x))
    (uniqueness : ∀ a x, rep x → rep (act a x) → act a x = x)
    (cover : ∀ x, ∃ r b, rep r ∧ act b r = x)
    (faithful : ∀ a, (∀ x, act a x = x) → a = identity)
    (a : G) (preserves : ∀ x, rep x → rep (act a x)) : a = identity := by
  apply faithful a
  intro x
  obtain ⟨r, b, hr, hx⟩ := cover x
  have fixed : act a r = r := uniqueness a r hr (preserves r hr)
  rw [← hx, comm, fixed]

#print axioms representative_stabilizer_trivial

end No154Independent

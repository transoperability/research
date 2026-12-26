import Init

namespace Militaru

universe u v
variable {A : Type u} {X : Type v}

def Preserves (act : A → X → X) (g : A) (selected : X → Prop) : Prop :=
  ∀ x, selected (act g x) ↔ selected x

def Selected (layers : List (X → Prop)) (x : X) : Prop :=
  ∃ layer ∈ layers, layer x

def Stage (act : A → X → X) (g : A) (layers : List (X → Prop)) : Prop :=
  ∀ layer ∈ layers, Preserves act g layer

/-- The union of separated selections preserves exactly the same group elements
    as requiring each selection to be preserved separately. -/
theorem cascade_split (act : A → X → X) (g : A)
    (layers : List (X → Prop)) (block : X → X → Prop)
    (layer_local : ∀ layer ∈ layers, ∀ x,
      layer x → ∀ y, block x y → (∀ other ∈ layers, other y → layer y))
    (same_block : ∀ x, block x (act g x))
    (same_block_back : ∀ x, block (act g x) x) :
    Preserves act g (Selected layers) ↔ Stage act g layers := by
  constructor
  · intro h layer member x
    constructor
    · intro hx
      obtain ⟨other, ho, hy⟩ := (h x).mp ⟨layer, member, hx⟩
      exact layer_local layer member (act g x) hx x (same_block_back x) other ho hy
    · intro hx
      obtain ⟨other, ho, hy⟩ := (h x).mpr ⟨layer, member, hx⟩
      exact layer_local layer member x hx (act g x) (same_block x) other ho hy
  · intro h x
    constructor
    · rintro ⟨layer, hl, hx⟩
      exact ⟨layer, hl, (h layer hl x).mp hx⟩
    · rintro ⟨layer, hl, hx⟩
      exact ⟨layer, hl, (h layer hl x).mpr hx⟩

/-- Choosing a representative in each residual orbit removes precisely the
    kernel on the current invariant block if the representative stabilizers
    fix their orbits pointwise. Commutative residual actions imply this. -/
theorem cascade_remove_kernel (act : A → X → X)
    (residual : A → Prop) (block reps : X → Prop)
    (cover : ∀ x, block x → ∃ r h, residual h ∧ reps r ∧ act h r = x)
    (unique : ∀ g r, residual g → reps r → reps (act g r) → act g r = r)
    (propagate : ∀ g h r, residual g → residual h →
      act g r = r → act g (act h r) = act h r)
    (g : A) (hg : residual g) (keeps : Preserves act g reps) :
    ∀ x, block x → act g x = x := by
  intro x hx
  obtain ⟨r, h, hh, hr, hx'⟩ := cover x hx
  have fixed := unique g r hg hr ((keeps r).mpr hr)
  rw [← hx']
  exact propagate g h r hg hh fixed

theorem commutative_propagation (act : A → X → X) (g h : A) (r : X)
    (comm : act g (act h r) = act h (act g r))
    (fixed : act g r = r) : act g (act h r) = act h r := by
  rw [comm, fixed]

/-- A chain with local implications proves arbitrary finite compositions.
    Each implication can instantiate cascade_remove_kernel on its block. -/
inductive Cascade (act : A → X → X) :
    (A → Prop) → List (X → Prop) → (A → Prop) → Prop where
  | done (P) : Cascade act P [] P
  | step {P Q R : A → Prop} {layer : X → Prop} {rest : List (X → Prop)} :
      (∀ g, P g → Preserves act g layer → Q g) →
      Cascade act Q rest R → Cascade act P (layer :: rest) R

theorem cascade_chain (act : A → X → X)
    {P Q : A → Prop} {layers : List (X → Prop)}
    (steps : Cascade act P layers Q) (g : A)
    (start : P g) (keeps : Stage act g layers) : Q g := by
  induction steps with
  | done => exact start
  | step move _ ih =>
    apply ih (move g start (keeps _ (by simp)))
    intro layer member
    exact keeps layer (by simp [member])

/-- Two separated selections, an orbit transversal on the second block,
    and faithfulness of the first stabilizer imply a trivial final stabilizer. -/
theorem two_stage_trivial (act : A → X → X) (identity : A)
    (base other reps : X → Prop)
    (base_invariant : ∀ g x, base (act g x) ↔ base x)
    (reps_outside : ∀ x, reps x → ¬ base x)
    (isBaseSelected : X → Prop)
    (base_inside : ∀ x, isBaseSelected x → base x)
    (cover : ∀ x, other x → ∃ r h,
      Preserves act h isBaseSelected ∧ reps r ∧ act h r = x)
    (unique : ∀ g r, Preserves act g isBaseSelected →
      reps r → reps (act g r) → act g r = r)
    (comm : ∀ g h r, Preserves act g isBaseSelected →
      Preserves act h isBaseSelected → act g (act h r) = act h (act g r))
    (faithful : ∀ g, Preserves act g isBaseSelected →
      (∀ x, other x → act g x = x) → g = identity)
    (g : A) (keeps : Preserves act g (fun x => isBaseSelected x ∨ reps x)) :
    g = identity := by
  have base_kept : Preserves act g isBaseSelected := by
    intro x
    constructor
    · intro hx
      rcases (keeps x).mp (.inl hx) with h | h
      · exact h
      · exact False.elim (reps_outside _ h ((base_invariant g x).mp (base_inside _ hx)))
    · intro hx
      rcases (keeps x).mpr (.inl hx) with h | h
      · exact h
      · exact False.elim (reps_outside _ h ((base_invariant g x).mpr (base_inside _ hx)))
  have reps_kept : Preserves act g reps := by
    intro x
    constructor
    · intro hx
      rcases (keeps x).mp (.inr hx) with h | h
      · exact False.elim (reps_outside _ hx ((base_invariant g x).mpr (base_inside _ h)))
      · exact h
    · intro hx
      rcases (keeps x).mpr (.inr hx) with h | h
      · exact False.elim (reps_outside _ hx ((base_invariant g x).mp (base_inside _ h)))
      · exact h
  apply faithful g base_kept
  exact cascade_remove_kernel act (fun a => Preserves act a isBaseSelected) other reps
    cover unique
    (fun a h r ha hh eq => commutative_propagation act a h r (comm a h r ha hh) eq)
    g base_kept reps_kept

#print axioms two_stage_trivial
#print axioms cascade_split
#print axioms cascade_remove_kernel
#print axioms cascade_chain

end Militaru

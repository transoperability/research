/-
  Odd-sum lower bound (paper Theorem 2, Section 4), collision core.
  Core Lean 4 only (no Mathlib).

  Static black-peg Mastermind on A × B × C.  `score q s` = number of agreeing pegs.
  The four lemmas below are the four cases of Step 3 of that proof: in the residual
  configuration, two *distinct* secrets receive the same answer from every question.
  Names match the rows of the paper's Step 3 table: collide_case1 = q₁ of type C,
  collide_case2 = q₂ of type B, collide_case3 = q₁ = q₂ of type A, collide_case4 = q₁ ≠ q₂ of type A
  (declared in the order 2, 1, 3, 4).
  The whole theorem, counting and case coverage included, is proved in `GJReview/OddFull.lean`
  (theorem `GJReview.OddFull.odd_lower`); this file is the earlier check of the four collisions alone.
-/
variable {A B C ι : Type} [DecidableEq A] [DecidableEq B] [DecidableEq C]

def score (q s : A × B × C) : Nat :=
  (if q.1 = s.1 then 1 else 0) + (if q.2.1 = s.2.1 then 1 else 0) + (if q.2.2 = s.2.2 then 1 else 0)

/-- Case 2: the A-question `Q i = (s, _, d)` and a B-question `Q j = (_, t, d)` share
    the peg-2 colour `d`.  Then `(s, t, γ)` and `(α, β, d)` are not separated. -/
theorem collide_case2 (Q : ι → A × B × C) (i j : ι) (hij : i ≠ j)
    (s α : A) (t β : B) (d γ : C)
    (hα : ∀ k, (Q k).1 ≠ α) (hβ : ∀ k, (Q k).2.1 ≠ β) (hγ : ∀ k, (Q k).2.2 ≠ γ)
    (hs : ∀ k, (Q k).1 = s ↔ k = i) (ht : ∀ k, (Q k).2.1 = t ↔ k = j)
    (hd : ∀ k, (Q k).2.2 = d ↔ (k = i ∨ k = j)) :
    (s, t, γ) ≠ (α, β, d) ∧ ∀ k, score (Q k) (s, t, γ) = score (Q k) (α, β, d) := by
  refine ⟨?_, ?_⟩
  · intro h
    have : s = α := congrArg Prod.fst h
    exact hα i (this ▸ (hs i).2 rfl)
  · intro k
    simp only [score, hs, ht, hd, hα, hβ, hγ]
    by_cases h1 : k = i <;> by_cases h2 : k = j <;> simp_all

/-- Case 1: the peg-1 colour `y` of `Q i = (s, y, _)` occurs again in a C-question
    `Q j = (_, y, σ)` with `σ` single on peg 2.  Then `(s, β, σ)` and `(α, y, γ)` collide. -/
theorem collide_case1 (Q : ι → A × B × C) (i j : ι) (hij : i ≠ j)
    (s α : A) (y β : B) (σ γ : C)
    (hα : ∀ k, (Q k).1 ≠ α) (hβ : ∀ k, (Q k).2.1 ≠ β) (hγ : ∀ k, (Q k).2.2 ≠ γ)
    (hs : ∀ k, (Q k).1 = s ↔ k = i) (hy : ∀ k, (Q k).2.1 = y ↔ (k = i ∨ k = j))
    (hσ : ∀ k, (Q k).2.2 = σ ↔ k = j) :
    (s, β, σ) ≠ (α, y, γ) ∧ ∀ k, score (Q k) (s, β, σ) = score (Q k) (α, y, γ) := by
  refine ⟨?_, ?_⟩
  · intro h
    have : s = α := congrArg Prod.fst h
    exact hα i (this ▸ (hs i).2 rfl)
  · intro k
    simp only [score, hs, hy, hσ, hα, hβ, hγ]
    by_cases h1 : k = i <;> by_cases h2 : k = j <;> simp_all

/-- Case 3: both the peg-1 colour `y` and the peg-2 colour `d` of `Q i` occur again in the
    same question `Q j`.  Then `(α, y, γ)` and `(α, β, d)` collide. -/
theorem collide_case3 (Q : ι → A × B × C) (i j : ι) (hij : i ≠ j)
    (α : A) (y β : B) (d γ : C)
    (hα : ∀ k, (Q k).1 ≠ α) (hβ : ∀ k, (Q k).2.1 ≠ β) (hγ : ∀ k, (Q k).2.2 ≠ γ)
    (hy : ∀ k, (Q k).2.1 = y ↔ (k = i ∨ k = j))
    (hd : ∀ k, (Q k).2.2 = d ↔ (k = i ∨ k = j)) :
    (α, y, γ) ≠ (α, β, d) ∧ ∀ k, score (Q k) (α, y, γ) = score (Q k) (α, β, d) := by
  refine ⟨?_, ?_⟩
  · intro h
    have h2 : (y, γ) = (β, d) := congrArg Prod.snd h
    have : y = β := congrArg Prod.fst h2
    exact hβ i (this ▸ (hy i).2 (Or.inl rfl))
  · intro k
    simp only [score, hy, hd, hα, hβ, hγ]
    by_cases h1 : k = i <;> by_cases h2 : k = j <;> simp_all

/-- Case 4: `y` occurs again in an A-question `Q j = (s', y, _)`, `d` occurs again in a different
    A-question `Q l = (s'', _, d)`.  Then `(s'', y, γ)` and `(s', β, d)` collide. -/
theorem collide_case4 (Q : ι → A × B × C) (i j l : ι) (hij : i ≠ j) (hil : i ≠ l) (hjl : j ≠ l)
    (s' s'' α : A) (y β : B) (d γ : C)
    (_hα : ∀ k, (Q k).1 ≠ α) (hβ : ∀ k, (Q k).2.1 ≠ β) (hγ : ∀ k, (Q k).2.2 ≠ γ)
    (hs' : ∀ k, (Q k).1 = s' ↔ k = j) (hs'' : ∀ k, (Q k).1 = s'' ↔ k = l)
    (hy : ∀ k, (Q k).2.1 = y ↔ (k = i ∨ k = j))
    (hd : ∀ k, (Q k).2.2 = d ↔ (k = i ∨ k = l)) :
    (s'', y, γ) ≠ (s', β, d) ∧ ∀ k, score (Q k) (s'', y, γ) = score (Q k) (s', β, d) := by
  refine ⟨?_, ?_⟩
  · intro h
    have h2 : (y, γ) = (β, d) := congrArg Prod.snd h
    have : y = β := congrArg Prod.fst h2
    exact hβ i (this ▸ (hy i).2 (Or.inl rfl))
  · intro k
    simp only [score, hs', hs'', hy, hd, hβ, hγ]
    by_cases h1 : k = i <;> by_cases h2 : k = j <;> by_cases h3 : k = l <;> simp_all

#print axioms collide_case1
#print axioms collide_case2
#print axioms collide_case3
#print axioms collide_case4

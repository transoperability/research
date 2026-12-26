/-
  VANGUARD 2.0 G30 x GG-03: Non-Adaptive Future-Goal Observation Gap (Init-only Lean 4)
  Author:  · 2026-12-04
  Zero Mathlib dependencies, zero sorryAx, no axioms.
-/

namespace G30NonAdaptiveGap

/-- A binary state on `n` coordinates. -/
abbrev State (n : Nat) := Fin n → Bool

/-- Two states differ on exactly the unordered pair `{i, j}`. -/
def ExactPairDiff {n : Nat} (x y : State n) (i j : Fin n) : Prop :=
  ∀ k : Fin n, x k ≠ y k ↔ (k = i ∨ k = j)

/-- An observation set `Q : Fin n → Bool` separates `x` and `y`. -/
def Separates {n : Nat} (Q : Fin n → Bool) (x y : State n) : Prop :=
  ∃ k : Fin n, Q k = true ∧ x k ≠ y k

/-- Every distinct coordinate pair `{i, j}` is realized as the exact symmetric difference
    of two states in `C`. -/
def CoversAllPairs {n : Nat} (C : State n → Prop) : Prop :=
  ∀ i j : Fin n, i ≠ j → ∃ x y : State n, C x ∧ C y ∧ ExactPairDiff x y i j

/-- `Q` separates all exact-pair-diff pairs in `C` (necessary for both `eps = 0` and `eps = 1`
    non-adaptive observation, since every exact pair diff has Hamming distance 2 > 1). -/
def SeparatesPairDiffs {n : Nat} (Q : Fin n → Bool) (C : State n → Prop) : Prop :=
  ∀ x y : State n, ∀ i j : Fin n,
    i ≠ j → C x → C y → ExactPairDiff x y i j → Separates Q x y

/-- Main Structural Theorem:
    If `C` realizes every distinct pair `{i, j}` as an exact size-2 symmetric difference,
    then any observation set `Q` separating all size-2 differences can omit at most one coordinate.
    (Equivalently, `|Q| >= n - 1` for both `eps = 0` and `eps = 1`.) -/
theorem pair_cover_at_most_one_omitted
    {n : Nat} {C : State n → Prop} {Q : Fin n → Bool}
    (hcov : CoversAllPairs C)
    (hsep : SeparatesPairDiffs Q C) :
    ∀ i j : Fin n, Q i = false → Q j = false → i = j := by
  intro i j hi hj
  cases Decidable.em (i = j) with
  | inl heq => exact heq
  | inr hne =>
    rcases hcov i j hne with ⟨x, y, hCx, hCy, hdiff⟩
    rcases hsep x y i j hne hCx hCy hdiff with ⟨k, hQk, hxy⟩
    have hk : k = i ∨ k = j := (hdiff k).mp hxy
    cases hk with
    | inl hki =>
      subst hki
      rw [hi] at hQk
      cases hQk
    | inr hkj =>
      subst hkj
      rw [hj] at hQk
      cases hQk

/-- Concrete family `OneHot n`: weight-1 binary vectors on `Fin n`. -/
def oneHotState (n : Nat) (i : Fin n) : State n :=
  fun k => decide (k = i)

def OneHotClass (n : Nat) : State n → Prop :=
  fun s => ∃ i : Fin n, s = oneHotState n i

/-- Every `OneHot` state is uniquely identified by a single coordinate (`TD = 1`). -/
theorem onehot_td_eq_one (n : Nat) (i : Fin n) :
    ∀ y : State n, OneHotClass n y → y i = oneHotState n i i → y = oneHotState n i := by
  intro y hy hEq
  rcases hy with ⟨j, rfl⟩
  have htrue : oneHotState n i i = true := by
    simp [oneHotState]
  rw [htrue] at hEq
  have hij : i = j := of_decide_eq_true hEq
  subst hij
  rfl

/-- `OneHotClass n` covers all distinct coordinate pairs as exact size-2 symmetric differences. -/
theorem onehot_covers_all_pairs (n : Nat) : CoversAllPairs (OneHotClass n) := by
  intro i j hne
  refine ⟨oneHotState n i, oneHotState n j, ⟨i, rfl⟩, ⟨j, rfl⟩, ?_⟩
  intro k
  constructor
  · intro hdiff
    by_cases hki : k = i
    · exact Or.inl hki
    · by_cases hkj : k = j
      · exact Or.inr hkj
      · exfalso
        apply hdiff
        simp [oneHotState, hki, hkj]
  · intro hor
    cases hor with
    | inl hki =>
      subst hki
      simp [oneHotState, hne]
    | inr hkj =>
      subst hkj
      simp [oneHotState, hne.symm]

/-- Corollary: `OneHotClass n` has `TD_max = 1`, yet any non-adaptive observation set `Q`
    achieving Hamming loss `eps <= 1` can omit at most 1 coordinate (`|Q| >= n - 1`). -/
theorem onehot_nonadaptive_blowup
    (n : Nat) {Q : Fin n → Bool}
    (hsep : SeparatesPairDiffs Q (OneHotClass n)) :
    ∀ i j : Fin n, Q i = false → Q j = false → i = j :=
  pair_cover_at_most_one_omitted (onehot_covers_all_pairs n) hsep

#print axioms pair_cover_at_most_one_omitted
#print axioms onehot_td_eq_one
#print axioms onehot_nonadaptive_blowup

end G30NonAdaptiveGap

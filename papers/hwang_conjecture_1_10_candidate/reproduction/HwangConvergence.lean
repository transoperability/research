import Lean

/-! Algebraic and discrete statements used in §§3–4 of the candidate proof. -/
namespace HwangConvergence

def incidenceNullity (degrees : List Nat) (points : Nat) : Nat :=
  (degrees.map (fun a => a + 1 - points)).sum

def atLeastDegree (degrees : List Nat) (degree : Nat) : Nat :=
  (degrees.filter (fun a => decide (degree ≤ a))).length

def exactDegree (degrees : List Nat) (degree : Nat) : Nat :=
  (degrees.filter (fun a => decide (a = degree))).length

/-- The first difference of the incidence nullities counts degrees at least j. -/
theorem first_difference (degrees : List Nat) (j : Nat) :
    incidenceNullity degrees j =
      incidenceNullity degrees (j + 1) + atLeastDegree degrees j := by
  induction degrees with
  | nil => rfl
  | cons a tail ih =>
    by_cases h : j ≤ a
    · simp [incidenceNullity, atLeastDegree, h] at ih ⊢
      omega
    · simp [incidenceNullity, atLeastDegree, h] at ih ⊢
      omega

theorem consecutive_counts (degrees : List Nat) (j : Nat) :
    atLeastDegree degrees j = atLeastDegree degrees (j + 1) + exactDegree degrees j := by
  induction degrees with
  | nil => rfl
  | cons a tail ih =>
    rcases Nat.lt_trichotomy a j with h | h | h
    · have ha : ¬ j ≤ a := by omega
      have hb : ¬ j + 1 ≤ a := by omega
      have he : a ≠ j := by omega
      simpa [atLeastDegree, exactDegree, ha, hb, he] using ih
    · subst a
      have hb : ¬ j + 1 ≤ j := by omega
      simp [atLeastDegree, exactDegree, hb] at ih ⊢
      omega
    · have ha : j ≤ a := by omega
      have hb : j + 1 ≤ a := by omega
      have he : a ≠ j := by omega
      simp [atLeastDegree, exactDegree, ha, hb, he] at ih ⊢
      omega

/-- Second differences recover every multiplicity, including degree zero. -/
theorem second_difference (degrees : List Nat) (j : Nat) :
    incidenceNullity degrees j - incidenceNullity degrees (j + 1) -
        (incidenceNullity degrees (j + 1) - incidenceNullity degrees (j + 2)) =
      exactDegree degrees j := by
  have diff (k : Nat) :
      incidenceNullity degrees k - incidenceNullity degrees (k + 1) =
        atLeastDegree degrees k :=
    (congrArg (fun n => n - incidenceNullity degrees (k + 1))
      (first_difference degrees k)).trans (by simp)
  rw [diff j, diff (j + 1)]
  have h₃ := consecutive_counts degrees j
  omega

theorem equal_nullities_give_equal_multiplicities
    (p q : List Nat) (same : ∀ j, incidenceNullity p j = incidenceNullity q j) :
    ∀ j, exactDegree p j = exactDegree q j := by
  intro j
  rw [← second_difference p j, ← second_difference q j, same j, same (j + 1), same (j + 2)]

theorem vanishing_at_cutoff (degrees : List Nat) (points : Nat)
    (h : ∀ a ∈ degrees, a < points) :
    incidenceNullity degrees points = 0 := by
  induction degrees with
  | nil => rfl
  | cons a tail ih =>
    have ha : a < points := h a (by simp)
    have ht : ∀ b ∈ tail, b < points := fun b hb => h b (by simp [hb])
    have hz := ih ht
    simp [incidenceNullity] at hz ⊢
    omega

theorem no_degrees_at_or_above_cutoff (degrees : List Nat) (points : Nat)
    (zero : incidenceNullity degrees points = 0) :
    ∀ a ∈ degrees, a < points := by
  induction degrees with
  | nil => simp
  | cons head tail ih =>
    have hz : head + 1 - points + incidenceNullity tail points = 0 := zero
    have head_lt : head < points := by omega
    have tail_zero : incidenceNullity tail points = 0 := by omega
    intro a ha
    rcases List.mem_cons.mp ha with h | h
    · exact h.symm ▸ head_lt
    · exact ih tail_zero a h

/-- Nullities through A+2 determine the full splitting histogram even without
    an assumed upper bound on the target degrees. -/
theorem finite_tomography (p q : List Nat) (A : Nat)
    (hp : ∀ a ∈ p, a ≤ A)
    (same : ∀ j, j ≤ A + 2 → incidenceNullity p j = incidenceNullity q j) :
    ∀ j, exactDegree p j = exactDegree q j := by
  have zeroP : incidenceNullity p (A + 1) = 0 :=
    vanishing_at_cutoff p (A + 1) (fun a ha => by have := hp a ha; omega)
  have zeroQ : incidenceNullity q (A + 1) = 0 :=
    (same (A + 1) (by omega)).symm.trans zeroP
  have qBound := no_degrees_at_or_above_cutoff q (A + 1) zeroQ
  apply equal_nullities_give_equal_multiplicities
  intro j
  by_cases h : j ≤ A + 2
  · exact same j h
  · rw [vanishing_at_cutoff p j (fun a ha => by have := hp a ha; omega),
        vanishing_at_cutoff q j (fun a ha => by have := qBound a ha; omega)]

/-- Two equal affine weights on the semisimple diagonal have equal indices. -/
theorem shifted_weight_zero_unique (a step shift i j : Int) (step_ne : step ≠ 0)
    (hi : step * (a - 2 * i) + shift = 0)
    (hj : step * (a - 2 * j) + shift = 0) : i = j := by
  have he : step * (a - 2 * i) = step * (a - 2 * j) := by omega
  have hz : step * ((a - 2 * i) - (a - 2 * j)) = 0 := by
    rw [Int.mul_sub, he, Int.sub_self]
  rcases Int.mul_eq_zero.mp hz with h | h
  · exact False.elim (step_ne h)
  · omega

theorem rank_threshold_ge_two (d m : Nat) (hd : 2 ≤ d) (hm : 1 ≤ m) :
    2 ≤ min d (m + 1) := by omega

theorem singleton_rank_one_threshold : min 1 (1 + 1) = 1 := by decide

/-- Once the Jacobi bracket inclusion is established, the saturated strong flag
    lies in the weak flag at word length at most 2^h. -/
theorem strong_in_weak {α : Type} (contained : α → α → Prop)
    (strong weak : Nat → α)
    (start : contained (strong 0) (weak 1))
    (double : ∀ h i, contained (strong h) (weak i) →
      contained (strong (h + 1)) (weak (i + i))) :
    ∀ h, contained (strong h) (weak (2 ^ h)) := by
  intro h
  induction h with
  | zero => exact start
  | succ h ih =>
    have hn : 2 ^ (h + 1) = 2 ^ h + 2 ^ h := by
      rw [Nat.pow_succ]
      omega
    rw [hn]
    exact double h (2 ^ h) ih

/-- A plateau in a recursively generated weak flag persists at every later step. -/
theorem plateau_persists {α : Type} (weak : Nat → α) (step : α → α)
    (recurrence : ∀ j, weak (j + 1) = step (weak j))
    (j : Nat) (plateau : weak (j + 1) = weak j) :
    ∀ k, weak (j + k) = weak j := by
  intro k
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [show j + (k + 1) = (j + k) + 1 from by omega, recurrence, ih, ← recurrence j]
    exact plateau

/-- Strict growth until full rank provides the finite word-length bound.
    Here index 0 is the first weak-flag term, whose word length is one. -/
theorem full_rank_by_dimension (rank : Nat → Nat) (ambient : Nat)
    (bounded : ∀ j, rank j ≤ ambient)
    (monotone : ∀ j, rank j ≤ rank (j + 1))
    (grow : ∀ j, rank j < ambient → rank j < rank (j + 1)) :
    rank (ambient - rank 0) = ambient := by
  have lower (j : Nat) : min ambient (rank 0 + j) ≤ rank j := by
    induction j with
    | zero => omega
    | succ j ih =>
      by_cases full : rank j = ambient
      · have m := monotone j
        omega
      · have lt : rank j < ambient := by have b := bounded j; omega
        have next := grow j lt
        omega
  have lo := lower (ambient - rank 0)
  have hi := bounded (ambient - rank 0)
  have initial := bounded 0
  omega

#print axioms first_difference
#print axioms second_difference
#print axioms equal_nullities_give_equal_multiplicities
#print axioms vanishing_at_cutoff
#print axioms no_degrees_at_or_above_cutoff
#print axioms finite_tomography
#print axioms shifted_weight_zero_unique
#print axioms rank_threshold_ge_two
#print axioms singleton_rank_one_threshold
#print axioms strong_in_weak
#print axioms plateau_persists
#print axioms full_rank_by_dimension

end HwangConvergence

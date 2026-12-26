namespace ParityCollision

variable {I : Type} [DecidableEq I]

def toggle (membership : I → Bool) (atIndex : I) (j : I) : Bool :=
  if j = atIndex then !membership j else membership j

theorem toggle_twice (membership : I → Bool) (i : I) :
    toggle (toggle membership i) i = membership := by
  funext j
  by_cases h : j = i <;> simp [toggle, h]

theorem toggle_keeps_distinct {S T : I → Bool} (h : S ≠ T) (i : I) :
    toggle S i ≠ toggle T i := by
  intro equal
  have hTwice := congrArg (fun membership => toggle membership i) equal
  rw [toggle_twice, toggle_twice] at hTwice
  exact h hTwice

theorem two_agreement_toggles_give_distinct_pairs
    {S T : I → Bool} {i j : I} (different : i ≠ j)
    (agree : S i = T i) :
    toggle S i ≠ toggle S j ∧ toggle S i ≠ toggle T j := by
  constructor
  · intro equal
    have values := congrArg (fun membership => membership i) equal
    simp [toggle, different] at values
  · intro equal
    have values := congrArg (fun membership => membership i) equal
    simp [toggle, different, ← agree] at values

theorem agreement_toggles_preserve_collision
    {S T : I → Bool} (score : (I → Bool) → Int)
    (increment : I → Bool → Int)
    (update : ∀ (membership : I → Bool) i,
      score (toggle membership i) = score membership + increment i (membership i))
    (i : I) (agree : S i = T i) (collision : score S = score T) :
    score (toggle S i) = score (toggle T i) := by
  rw [update, update, agree, collision]

theorem even_length_gate (deficit0 deficit1 required : Nat)
    (large : 3 ≤ required) (frequencyBound : required ≤ deficit0)
    (uniquenessGate : deficit1 ≤ 1 → deficit0 ≤ 2) :
    required + 2 ≤ deficit0 + deficit1 := by
  have lower : 2 ≤ deficit1 := by
    by_cases enough : 2 ≤ deficit1
    · exact enough
    · have upper := uniquenessGate (by omega)
      omega
  omega

#print axioms toggle_twice
#print axioms toggle_keeps_distinct
#print axioms two_agreement_toggles_give_distinct_pairs
#print axioms agreement_toggles_preserve_collision
#print axioms even_length_gate

end ParityCollision

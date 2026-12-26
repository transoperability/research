/-
Arithmetic core of Theorem 1 (equality structure at the endpoint).

If two cut sizes a, b are each at most 3t/2 (written 2a ≤ 3t, 2b ≤ 3t, since
sizes are integers) and their sum reaches 3t, then both equal 3t/2 exactly.
-/
theorem endpoint_forces_half (a b t : Nat) (hsum : 3 * t ≤ a + b)
    (ha : 2 * a ≤ 3 * t) (hb : 2 * b ≤ 3 * t) :
    2 * a = 3 * t ∧ 2 * b = 3 * t := by
  omega

#print axioms endpoint_forces_half
private theorem sum_at_least_three (counts : List (Nat × Nat))
    (lower : ∀ p ∈ counts, 3 ≤ p.1 + p.2) :
    3 * counts.length ≤ (counts.map fun p => p.1 + p.2).sum := by
  induction counts with
  | nil => simp
  | cons p ps ih =>
      have hp := lower p (by simp)
      have hs := ih (fun q hq => lower q (by simp [hq]))
      simp only [List.length_cons, List.map_cons, List.sum_cons]
      omega

theorem endpoint_packed_tree_counts (counts : List (Nat × Nat))
    (lower : ∀ p ∈ counts, 3 ≤ p.1 + p.2)
    (upper : (counts.map fun p => p.1 + p.2).sum ≤ 3 * counts.length) :
    ∀ p ∈ counts, p.1 + p.2 = 3 := by
  induction counts with
  | nil => simp
  | cons p ps ih =>
      have hp := lower p (by simp)
      have tailLower : ∀ q ∈ ps, 3 ≤ q.1 + q.2 :=
        fun q hq => lower q (by simp [hq])
      have hs := sum_at_least_three ps tailLower
      simp only [List.length_cons, List.map_cons, List.sum_cons] at upper
      have headEq : p.1 + p.2 = 3 := by omega
      have tailUpper : (ps.map fun q => q.1 + q.2).sum ≤ 3 * ps.length := by
        omega
      intro q hq
      rcases List.mem_cons.mp hq with rfl | ht
      · exact headEq
      · exact ih tailLower tailUpper q ht

theorem endpoint_opposite_colors (a b : Nat)
    (ha : 0 < a) (hb : 0 < b) (h : a + b = 3) :
    (a = 1 ∧ b = 2) ∨ (a = 2 ∧ b = 1) := by
  omega

#print axioms endpoint_packed_tree_counts
#print axioms endpoint_opposite_colors

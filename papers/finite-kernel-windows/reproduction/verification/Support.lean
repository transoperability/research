import Lean

namespace KernelSupport

def entry : List (Nat × Nat) → Nat
  | [] => 0
  | (a, b) :: rest => a * b + entry rest

theorem entry_pos (xs : List (Nat × Nat)) :
    0 < entry xs ↔ ∃ p ∈ xs, 0 < p.1 ∧ 0 < p.2 := by
  induction xs with
  | nil => simp [entry]
  | cons p ps ih =>
    obtain ⟨a, b⟩ := p
    change 0 < a * b + entry ps ↔ ∃ q ∈ (a, b) :: ps, 0 < q.1 ∧ 0 < q.2
    have hp : 0 < a * b ↔ 0 < a ∧ 0 < b := by
      constructor
      · intro h
        constructor
        · cases a with
          | zero => simp at h
          | succ n => exact Nat.zero_lt_succ n
        · cases b with
          | zero => simp at h
          | succ n => exact Nat.zero_lt_succ n
      · rintro ⟨h1, h2⟩
        exact Nat.mul_pos h1 h2
    rw [Nat.add_pos_iff_pos_or_pos, hp, ih]
    constructor
    · rintro (h | ⟨q, hm, h⟩)
      · exact ⟨(a, b), by simp, h⟩
      · exact ⟨q, by simp [hm], h⟩
    · rintro ⟨q, hm, h⟩
      rcases List.mem_cons.mp hm with he | ht
      · subst q
        exact Or.inl h
      · exact Or.inr ⟨q, ht, h⟩

example : entry [(2, 0), (0, 3)] = 0 := by decide
example : entry [(2, 0), (1, 2)] = 2 := by decide

#print axioms entry_pos

end KernelSupport

-- Revision 2 (2026-12-06): statements unchanged, proofs rewritten so that the file compiles
-- under -DwarningAsError=true with no sorry and no extra axioms.
namespace SymCIResidueExtinction

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

theorem binom_zero_succ (k : Nat) : binom 0 (k + 1) = 0 := rfl
theorem binom_succ_succ (n k : Nat) : binom (n + 1) (k + 1) = binom n k + binom n (k + 1) := rfl

theorem binom_one (m : Nat) : binom (m + 1) 1 = m + 1 := by
  induction m with
  | zero => decide
  | succ m ihm => rw [binom_succ_succ, ihm]; simp [binom]; omega

/-- (k + 1) * C(n + 1, k + 1) = (n + 1) * C(n, k). -/
theorem mul_binom_succ (n k : Nat) :
    (k + 1) * binom (n + 1) (k + 1) = (n + 1) * binom n k := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => decide
    | succ k' => simp [binom]
  | succ n ih =>
    cases k with
    | zero =>
      rw [binom_one (n + 1)]
      simp [binom]
    | succ k' =>
      have hL := ih (k' + 1)
      have hR := ih k'
      have e1 : binom (n + 1 + 1) (k' + 1 + 1) = binom (n + 1) (k' + 1) + binom (n + 1) (k' + 1 + 1) := rfl
      have e2 : binom (n + 1) (k' + 1) = binom n k' + binom n (k' + 1) := rfl
      have e3 : (k' + 1 + 1) * binom (n + 1) (k' + 1) = (k' + 1) * binom (n + 1) (k' + 1) + binom (n + 1) (k' + 1) := by
        rw [Nat.add_mul, Nat.one_mul]
      rw [e1, Nat.mul_add, e3, hR, hL, e2]
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul]
      omega

theorem mult3_ratio_identity (m : Nat) (hm : m ≥ 1) :
    (3 * m - 1) - (m - 1) = 2 * m := by
  omega

theorem quad_collision_algebra (m : Nat) (hm : m ≥ 3) :
    (m - 2) * (m + 1) + 1 + m = m * m - 1 := by
  obtain ⟨j, rfl⟩ : ∃ j, m = j + 3 := ⟨m - 3, by omega⟩
  have e1 : j + 3 - 2 = j + 1 := by omega
  rw [e1]
  have e2 : (j + 1) * (j + 3 + 1) + 1 + (j + 3) = (j + 3) * (j + 3) - 1 := by
    have : (j + 3) * (j + 3) = (j + 1) * (j + 3 + 1) + 1 + (j + 3) + 1 := by
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
    omega
  exact e2

theorem even_family_multiplicity (t : Nat) (ht : 1 ≤ t) :
    (2 : Nat) ^ (3 * t - (2 * t + 1)) * 2 * 2 = 2 ^ (t + 1) := by
  rw [← Nat.pow_succ, ← Nat.pow_succ]
  congr 1
  omega

#print axioms even_family_multiplicity
#print axioms mul_binom_succ
#print axioms mult3_ratio_identity
#print axioms quad_collision_algebra

end SymCIResidueExtinction

#eval "SYMCI_RESIDUE_LEAN_PASS"

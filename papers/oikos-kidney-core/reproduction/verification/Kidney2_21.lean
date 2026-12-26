-- Pure Lean 4 Core Proof (no Mathlib needed, zero external axioms):
-- For all a >= 1 and any donor count d <= 2*a - 2, any unmatched triple (u0, u1, u2)
-- satisfying u0 + u1 + u2 >= 5*a - d must violate single-org stability (u_i <= 3*a)
-- or admit a strictly improving pair-blocking split (p_i + p_j = 2*a, p_i < u_i, p_j < u_j).

def pairBlocks (a ui uj : Nat) : Prop :=
  ∃ pi pj : Nat, pi + pj = 2 * a ∧ pi < ui ∧ pj < uj

theorem kidney_pair_split (a ui uj : Nat) (hsum : 2 * a + 2 ≤ ui + uj) (hu1 : 1 ≤ ui) (hu2 : 1 ≤ uj) :
    pairBlocks a ui uj := by
  by_cases h : ui - 1 ≤ 2 * a
  · refine ⟨ui - 1, 2 * a - (ui - 1), ?_, ?_, ?_⟩
    · omega
    · omega
    · omega
  · refine ⟨2 * a, 0, ?_, ?_, ?_⟩
    · omega
    · omega
    · omega

theorem kidney_2_21_empty (a d u0 u1 u2 : Nat)
    (ha : 1 ≤ a) (hd : d ≤ 2 * a - 2) (htot : 5 * a - d ≤ u0 + u1 + u2)
    (hs0 : u0 ≤ 3 * a) (hs1 : u1 ≤ 3 * a) (hs2 : u2 ≤ 3 * a) :
    pairBlocks a u0 u1 ∨ pairBlocks a u0 u2 ∨ pairBlocks a u1 u2 := by
  have hsum : 3 * a + 2 ≤ u0 + u1 + u2 := by omega
  by_cases h0 : u0 = 0
  · right; right
    exact kidney_pair_split a u1 u2 (by omega) (by omega) (by omega)
  · by_cases h1 : u1 = 0
    · right; left
      exact kidney_pair_split a u0 u2 (by omega) (by omega) (by omega)
    · by_cases h2 : u2 = 0
      · left
        exact kidney_pair_split a u0 u1 (by omega) (by omega) (by omega)
      · -- All u0, u1, u2 >= 1; sum >= 3a + 2 => (u0+u1)+(u0+u2)+(u1+u2) >= 6a + 4 => max pair >= 2a + 2!
        by_cases p01 : 2 * a + 2 ≤ u0 + u1
        · left; exact kidney_pair_split a u0 u1 p01 (by omega) (by omega)
        · by_cases p02 : 2 * a + 2 ≤ u0 + u2
          · right; left; exact kidney_pair_split a u0 u2 p02 (by omega) (by omega)
          · right; right; exact kidney_pair_split a u1 u2 (by omega) (by omega) (by omega)

#print axioms kidney_pair_split
#print axioms kidney_2_21_empty

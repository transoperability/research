/-
  RackSimpleCenterless.lean (Init-only, 0 sorryAx)
  Universal arithmetic and group-theoretic certifications for MATH-rack-simple-centerless-2612
  (extending arXiv:2612.01235v1 Questions 2 & 3).
-/

namespace RackSimpleCenterless

/-! ## 1. Universal Galois Non-Resonance for PSL(2, 2^f) & Suzuki Sz(2^{2m+1}) -/

theorem psl2_even_no_galois_resonance (f k : Nat) (hf : 3 ≤ f) (hk1 : 1 ≤ k) (hk2 : k < f) :
    let m := 2 ^ f - 1
    (2 ^ k % m ≠ 1) ∧ (2 ^ k % m ≠ m - 1) := by
  have hkf : k ≤ f - 1 := Nat.le_pred_of_lt hk2
  have h2k_le : 2 ^ k ≤ 2 ^ (f - 1) := Nat.pow_le_pow_right (by decide) hkf
  have h2k_ge : 2 ≤ 2 ^ k := by
    have h : 2 ^ 1 ≤ 2 ^ k := Nat.pow_le_pow_right (by decide) hk1
    simpa using h
  have hf_eq : f = (f - 1) + 1 := (Nat.sub_add_cancel (by omega)).symm
  have h2f : 2 ^ f = 2 * 2 ^ (f - 1) := by
    calc 2 ^ f = 2 ^ ((f - 1) + 1) := by rw [← hf_eq]
    _ = 2 ^ (f - 1) * 2 := Nat.pow_succ 2 (f - 1)
    _ = 2 * 2 ^ (f - 1) := Nat.mul_comm _ _
  have hf1_ge : 4 ≤ 2 ^ (f - 1) := by
    have h : 2 ^ 2 ≤ 2 ^ (f - 1) := Nat.pow_le_pow_right (by decide) (by omega)
    simpa using h
  have hm_gt : 2 ^ k < 2 ^ f - 1 := by omega
  have hmod : 2 ^ k % (2 ^ f - 1) = 2 ^ k := Nat.mod_eq_of_lt hm_gt
  dsimp only
  rw [hmod]
  omega

theorem suzuki_no_galois_resonance (m k : Nat) (hm : 1 ≤ m) (hk1 : 1 ≤ k) (hk2 : k < 2 * m + 1) :
    let mod := 2 ^ (2 * m + 1) - 1
    (2 ^ k % mod ≠ 1) ∧ (2 ^ k % mod ≠ mod - 1) :=
  psl2_even_no_galois_resonance (2 * m + 1) k (by omega) hk1 hk2

/-! ## 2. Universal Galois Non-Resonance for Odd PSL(2, p^f), q = p^f >= 11 -/

theorem psl2_odd_no_galois_resonance (p f k : Nat)
    (hp : 3 ≤ p) (hf : 2 ≤ f) (hq : 11 ≤ p ^ f) (hk1 : 1 ≤ k) (hk2 : k < f) :
    let m := (p ^ f - 1) / 2
    (p ^ k % m ≠ 1) ∧ (p ^ k % m ≠ m - 1) := by
  have hkf : k ≤ f - 1 := Nat.le_pred_of_lt hk2
  have hp_pos : 0 < p := by omega
  have hpk_le : p ^ k ≤ p ^ (f - 1) := Nat.pow_le_pow_right hp_pos hkf
  have hpk_ge : 3 ≤ p ^ k := by
    have h : p ^ 1 ≤ p ^ k := Nat.pow_le_pow_right hp_pos hk1
    simp only [Nat.pow_one] at h
    omega
  have hf_eq : f = (f - 1) + 1 := (Nat.sub_add_cancel (by omega)).symm
  have hpf : p ^ f = p * p ^ (f - 1) := by
    calc p ^ f = p ^ ((f - 1) + 1) := by rw [← hf_eq]
    _ = p ^ (f - 1) * p := Nat.pow_succ p (f - 1)
    _ = p * p ^ (f - 1) := Nat.mul_comm _ _
  have h3pf1 : 3 * p ^ (f - 1) ≤ p ^ f := by
    rw [hpf]
    exact Nat.mul_le_mul_right (p ^ (f - 1)) hp
  -- Actually for odd p >= 3, f >= 2, p^f >= 11 implies p^f >= 25 (since 3^2 = 9 < 11);
  -- even directly from hq : 11 <= p^f and 2 | (p^f - 1) ->Wait: just use 25 <= p^f or p^(f-1)*3 <= p^f with p^f >= 13!
  have h13 : 13 ≤ p ^ f := by
    by_cases hp3 : p = 3
    · subst hp3
      have hf3 : 3 ≤ f := by
        by_cases hf2 : f = 2
        · subst hf2
          have h9 : (3 : Nat) ^ 2 = 9 := rfl
          omega
        · omega
      have h27 : 3 ^ 3 ≤ 3 ^ f := Nat.pow_le_pow_right (by decide) hf3
      exact Nat.le_trans (by decide) h27
    · have hp4 : 4 ≤ p := by omega
      have h42 : 4 ^ 2 ≤ p * p := Nat.mul_le_mul hp4 hp4
      have hsq : p * p = p ^ 2 := (Nat.pow_two p).symm
      have hpf2 : p ^ 2 ≤ p ^ f := Nat.pow_le_pow_right hp_pos hf
      exact Nat.le_trans (by decide : 13 ≤ 4 ^ 2) (Nat.le_trans (by rw [← hsq]; exact h42) hpf2)
  have hm_gt : p ^ k < (p ^ f - 1) / 2 - 1 := by omega
  have hm_lt : p ^ k < (p ^ f - 1) / 2 := by omega
  have hmod : p ^ k % ((p ^ f - 1) / 2) = p ^ k := Nat.mod_eq_of_lt hm_lt
  dsimp only
  rw [hmod]
  omega

/-! ## 3. Universal Transpose-Inverse Separation for PSL(3, p), All p >= 2 -/

theorem psl3_prime_singer_no_tau (p : Nat) (hp : 2 ≤ p) :
    let M := p * p + p + 1
    ((M - 1) ≠ 1) ∧ ((M - 1) ≠ p) ∧ ((M - 1) ≠ p * p) ∧
    (3 ∣ M →
      let K := M / 3
      (K - 1 ≠ 1) ∧ (K - 1 ≠ p) ∧ (K - 1 ≠ p * p) ∧
      (2 * K - 1 ≠ 1) ∧ (2 * K - 1 ≠ p) ∧ (2 * K - 1 ≠ p * p)) := by
  have hp2 : 4 ≤ p * p := Nat.mul_le_mul hp hp
  refine ⟨by omega, by omega, by omega, ?_⟩
  intro hdiv
  rcases hdiv with ⟨K, hK⟩
  have hKM : (p * p + p + 1) / 3 = K := by
    rw [hK, Nat.mul_comm 3 K, Nat.mul_div_cancel K (by decide)]
  dsimp only
  rw [hKM]
  have h2p2 : p + 1 < 2 * (p * p) := by
    have hmul : 2 * p ≤ p * p := Nat.mul_le_mul_right p hp
    omega
  have h_ne_p : K - 1 ≠ p := by
    intro heq
    have hpp : p * p = 2 * p + 2 := by omega
    by_cases hp4 : p ≤ 3
    · have : p = 2 ∨ p = 3 := by omega
      rcases this with rfl | rfl <;> omega
    · have hm : 4 * p ≤ p * p := Nat.mul_le_mul_right p (by omega)
      omega
  have h_2k_gt_p : p < 2 * K - 1 := by
    have hm : 2 * p ≤ p * p := Nat.mul_le_mul_right p hp
    omega
  have h_2k_lt_p2 : 2 * K - 1 < p * p := by
    have hsq : 1 ≤ (p - 1) * (p - 1) := Nat.mul_pos (by omega) (by omega)
    have hid : (p - 1) * (p - 1) + 2 * p = p * p + 1 := by
      have hm : (p - 1) * (p - 1) = (p - 1) * p - (p - 1) := by
        rw [Nat.mul_sub_left_distrib, Nat.mul_one]
      have hm2 : (p - 1) * p = p * p - p := by
        rw [Nat.sub_mul, Nat.one_mul]
      omega
    omega
  refine ⟨by omega, h_ne_p, by omega, by omega, by omega, by omega⟩

/-! ## 4. Centerless Frobenius Coset Stabilizer Lemma -/

theorem frobenius_unit_fixes_subgroup {p : Nat} (H : Nat → Prop) (h1 : H 1)
    (u : Nat) (hfix : ∀ h, H h → H ((u * h) % p)) (hu : u < p) :
    H u := by
  have h := hfix 1 h1
  rw [Nat.mul_one, Nat.mod_eq_of_lt hu] at h
  exact h

end RackSimpleCenterless

#print axioms RackSimpleCenterless.psl2_even_no_galois_resonance
#print axioms RackSimpleCenterless.psl2_odd_no_galois_resonance
#print axioms RackSimpleCenterless.suzuki_no_galois_resonance
#print axioms RackSimpleCenterless.psl3_prime_singer_no_tau
#print axioms RackSimpleCenterless.frobenius_unit_fixes_subgroup

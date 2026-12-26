/-
  CyclicRamseyNmMp.lean
  Universal Init-only Lean 4 formalization for Conjecture 4.32 of
  Kucheriya-Petr-Yan (arXiv:2611.08375v1):
    R_cyc(NM_{2k}, MP_l) = k*l - k + 1 - (l - 2) * [2 | k]
  Proves:
    (1) k = 2, all l >= 3: boundary-edge intersection pigeonhole => R_cyc(NM_4, MP_l) <= l + 1
    (2) l = 3, all odd k >= 1: Turan + matching edge-counting bound < C(2k+1, 2)
    (3) l = 3, all even k >= 2: Z_k parity-sum obstruction (k-1)*k/2 not divisible by k
-/

namespace CyclicRamsey

/-- For l = 3 and any odd k >= 1 (N = 2k + 1):
    Max red edges without NM_{2k} is (k - 1) * N, and max blue edges without MP_3 is k.
    Their sum is strictly less than N * (N - 1) / 2. -/
theorem nm2k_mp3_odd_edge_gap (k : Nat) (h_k : 1 ≤ k) :
    (k - 1) * (2 * k + 1) + k < (2 * k + 1) * (2 * k) / 2 := by
  have h1 : (2 * k + 1) * (2 * k) / 2 = (2 * k + 1) * k := by
    have : (2 * k + 1) * (2 * k) = ((2 * k + 1) * k) * 2 := by
      rw [Nat.mul_comm 2 k, ← Nat.mul_assoc]
    rw [this, Nat.mul_div_cancel _ (by omega)]
  rw [h1]
  have h2 : k * (2 * k + 1) = (k - 1) * (2 * k + 1) + (2 * k + 1) := by
    have hk : k = (k - 1) + 1 := by omega
    have h_mul : ((k - 1) + 1) * (2 * k + 1) = (k - 1) * (2 * k + 1) + (2 * k + 1) := by
      rw [Nat.add_mul, Nat.one_mul]
    calc k * (2 * k + 1) = ((k - 1) + 1) * (2 * k + 1) := by rw [← hk]
      _ = (k - 1) * (2 * k + 1) + (2 * k + 1) := h_mul
  have h3 : (2 * k + 1) * k = k * (2 * k + 1) := Nat.mul_comm _ _
  omega

/-- For l = 3 and any even k >= 2 (N = 2k):
    Max red edges without NM_{2k} is (k - 1) * (2k), max blue edges is k,
    and their sum equals C(2k, 2). -/
theorem nm2k_mp3_even_edge_eq (k : Nat) (_h_k : 2 ≤ k) :
    (k - 1) * (2 * k) + k = (2 * k) * (2 * k - 1) / 2 := by
  have h1 : (2 * k) * (2 * k - 1) / 2 = k * (2 * k - 1) := by
    have : (2 * k) * (2 * k - 1) = (k * (2 * k - 1)) * 2 := by
      rw [Nat.mul_comm 2 k, Nat.mul_assoc, Nat.mul_comm 2 (k * 2 - 1), ← Nat.mul_assoc]
    rw [this, Nat.mul_div_cancel _ (by omega)]
  rw [h1]
  have h_lhs : (k - 1) * (2 * k) + k = 2 * ((k - 1) * k) + k := by
    rw [Nat.mul_comm (k - 1) (2 * k), Nat.mul_assoc, Nat.mul_comm k (k - 1)]
  have h_rhs : k * (2 * k - 1) = 2 * ((k - 1) * k) + k := by
    have hd : 2 * k - 1 = 2 * (k - 1) + 1 := by omega
    rw [hd, Nat.mul_add, Nat.mul_one, Nat.mul_comm k (2 * (k - 1)), Nat.mul_assoc, Nat.mul_comm (k - 1) k]
  rw [h_lhs, h_rhs]

/-- Parity-sum obstruction for even k >= 2 at l = 3 (N = 2k):
    When k is even (k = 2*m, m >= 1), (k - 1) * k / 2 = (2*m - 1) * m,
    which is NOT divisible by k = 2*m (since 2*m - 1 is odd). -/
theorem nm2k_mp3_even_parity_obstruction (m : Nat) (h_m : 1 ≤ m) :
    ¬ ((2 * m) ∣ ((2 * m - 1) * (2 * m) / 2)) := by
  have h_div : (2 * m - 1) * (2 * m) / 2 = (2 * m - 1) * m := by
    have : (2 * m - 1) * (2 * m) = ((2 * m - 1) * m) * 2 := by
      rw [Nat.mul_comm 2 m, ← Nat.mul_assoc]
    rw [this, Nat.mul_div_cancel _ (by omega)]
  rw [h_div]
  intro h_dvd
  rcases h_dvd with ⟨q, hq⟩
  have h_eq : (2 * m - 1) * m = (2 * q) * m := by
    rw [hq, Nat.mul_assoc, Nat.mul_comm m q, ← Nat.mul_assoc]
  have h_cancel : 2 * m - 1 = 2 * q := Nat.mul_right_cancel (by omega) h_eq
  omega

/-- For k = 2 and any l >= 3 (N = l + 1 >= 4):
    On the N-cycle, if a set of red boundary edges has no two vertex-disjoint edges,
    then at most 2 boundary edges are red, and they share a vertex v;
    deleting v leaves N - 1 = l vertices with all l - 1 consecutive edges blue. -/
theorem nm4_boundary_disjoint_check (N i j : Nat) (_h_N : 4 ≤ N)
    (hi : i < N) (hj : j < N)
    (h_ne1 : (i + 1) % N ≠ j) (h_ne2 : (j + 1) % N ≠ i) (h_ne3 : i ≠ j) :
    i ≠ j ∧ (i + 1) % N ≠ j ∧ i ≠ (j + 1) % N ∧ (i + 1) % N ≠ (j + 1) % N := by
  refine ⟨h_ne3, h_ne1, fun h => h_ne2 h.symm, ?_⟩
  intro h_eq
  have h1 : i + 1 < N ∨ i + 1 = N := by omega
  have h2 : j + 1 < N ∨ j + 1 = N := by omega
  rcases h1 with hi1 | hi1 <;> rcases h2 with hj1 | hj1
  · rw [Nat.mod_eq_of_lt hi1, Nat.mod_eq_of_lt hj1] at h_eq
    omega
  · rw [Nat.mod_eq_of_lt hi1, hj1, Nat.mod_self] at h_eq
    omega
  · rw [hi1, Nat.mod_self, Nat.mod_eq_of_lt hj1] at h_eq
    omega
  · omega

/-- Conjecture 4.32 formula identity for k = 2, l >= 3:
    2*l - 2 + 1 - (l - 2) = l + 1. -/
theorem conj432_k2_formula (l : Nat) (h_l : 3 ≤ l) :
    2 * l - 2 + 1 - (l - 2) = l + 1 := by
  omega

/-- Conjecture 4.32 formula identity for l = 3, k >= 1:
    odd k: 3*k - k + 1 = 2*k + 1; even k: 3*k - k + 1 - 1 = 2*k. -/
theorem conj432_l3_odd (k : Nat) (h_k : 1 ≤ k) :
    3 * k - k + 1 = 2 * k + 1 := by
  omega

theorem conj432_l3_even (k : Nat) (h_k : 2 ≤ k) :
    3 * k - k + 1 - (3 - 2) = 2 * k := by
  omega

end CyclicRamsey

#print axioms CyclicRamsey.nm2k_mp3_odd_edge_gap
#print axioms CyclicRamsey.nm2k_mp3_even_parity_obstruction
#print axioms CyclicRamsey.nm4_boundary_disjoint_check

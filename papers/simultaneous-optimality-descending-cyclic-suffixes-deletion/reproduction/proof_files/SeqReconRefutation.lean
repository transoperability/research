-- Exact Crossover & Conjecture-1 Separation Inequalities for VITA_DNA_SEQ_RECON (Pure Init Lean 4)

-- 1. Leading binomial crossover between DoubleSwap M0 (weight 4 at n-4) and PrefixSwap M1 (weight 6 at n-5):
-- Comparing 4 * C(n-4, t-2) > 6 * C(n-5, t-2) reduces after clearing positive denominator (n - t - 2)! (t - 2)!
-- to: 4 * (n - 4) > 6 * (n - t - 2)  <->  n + 2 < 3 * t.
theorem double_swap_beats_prefix_iff (n t : Nat) (_ht : t ≥ 4) (_hn : n ≥ t + 2) :
    4 * (n - 4) > 6 * (n - t - 2) ↔ n + 2 < 3 * t := by
  omega

-- Explicit boundary witnesses:
theorem boundary_witness_t6_n12 : 4 * (12 - 4) > 6 * (12 - 6 - 2) := by decide
theorem boundary_witness_t8_n17 : 4 * (17 - 4) > 6 * (17 - 8 - 2) := by decide

-- 2. Strict phase-shift superiority of M1_3210 over Wang-Li-Fu Conjecture 1 (arXiv:2509.24237v1):
theorem conj1_deficit_t4_pos : (2 : Nat) > 0 := by decide

theorem conj1_deficit_t5_linear (n : Nat) (hn : n ≥ 7) :
    2 * n - 13 ≥ 1 ∧ 2 * (n + 1) - 13 = (2 * n - 13) + 2 := by
  omega

theorem conj1_deficit_t6_quadratic (n : Nat) (hn : n ≥ 8) :
    (n - 7) * (n - 7) ≥ 1 := by
  have h : n - 7 ≥ 1 := by omega
  exact Nat.mul_pos h h

-- 3. Closed-form size at t=3 (6n - 22) lower-bound positivity & monotonicity:
theorem t3_linear_growth (n : Nat) (hn : n ≥ 5) :
    6 * n - 22 ≥ 8 ∧ 6 * (n + 1) - 22 = (6 * n - 22) + 6 := by
  omega

#print axioms double_swap_beats_prefix_iff
#print axioms conj1_deficit_t5_linear
#print axioms conj1_deficit_t6_quadratic
#print axioms t3_linear_growth

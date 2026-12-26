-- CoarseGroupQueries.lean
-- Arithmetic steps used in the proofs; the group theory itself is not formalised here.
-- The general square-root bound rho_2(G) <= 3/4 (equality iff G = Q8 x C2^k) is known:
-- S. B. Hart, D. McVeagh, Int. J. Group Theory 9 (2020) 261-276, Cor. 3.8 and Thm. 3.11.
-- Target: Balister, Illingworth, Scott, Tamitegama, arXiv:2612.23357v1, Section 6, Problem 25 (PDF p. 23)
-- Lean 4 core only, no sorry

namespace BalisterScott261223357

-- Theorem 1: Square-root ceiling for index-2 centralizer [H : C_H(x)] = 2
-- If |C| = n/2 (i.e. 2*c = n) and |S cap C| <= |C|/2 (i.e. 2*sc <= c),
-- and |S| <= |S cap C| + (n - c), then 4*|S| <= 3*n.
theorem thm01_sqrt_ceiling_index2
    (n c s sc : Int)
    (hc : 2 * c = n)
    (hsc : 2 * sc <= c)
    (hs : s <= sc + (n - c)) :
    4 * s <= 3 * n := by
  omega

-- Theorem 2: Square-root ceiling for index >= 3 centralizer [H : C_H(x)] >= 3
-- If 3*c <= n and n - s >= s - c, then 3*s <= 2*n and 4*s <= 3*n.
theorem thm02_sqrt_ceiling_index3
    (n c s : Int)
    (hn : 0 <= n)
    (hc : 3 * c <= n)
    (hcoset : n - s >= s - c) :
    3 * s <= 2 * n /\ 4 * s <= 3 * n := by
  omega

-- Theorem 3: Greedy linear Berge forest embedding budget (multi-component case; the connected case 16m+8<n, |U|<=2m+1 is analogous and not stated)
-- Multi-component: 24*m + 8 < n, |U| <= 3*m + 1, 4*sq <= 3*n => 2*|U| + sq < n.
-- Connected: 16*m + 8 < n, |U| <= 2*m + 1, 4*sq <= 3*n => 2*|U| + sq < n.
theorem thm03_greedy_forest_embedding_budget
    (n m u sq : Int)
    (hm : 24 * m + 8 < n)
    (hu : u <= 3 * m + 1)
    (hsq : 4 * sq <= 3 * n) :
    2 * u + sq < n := by
  omega

-- Theorem 4: Exact Berge cycle constant unification (ell = 2 and all ell >= 3)
-- 9 * 24 = 6^3 = 216, and 4 * 9 = 6^2 = 36.
theorem thm04_berge_cycle_constant_identity :
    9 * 24 = 6 * 6 * 6 /\ 4 * 9 = 6 * 6 := by
  omega

-- Theorem 5: Exact geometric tail cleared-denominator identity for Berge cycles (6*m < n)
-- (1/4) * ((6m/n)^2 / (1 - 6m/n)) = 9*m^2 / (n*(n - 6m))
theorem thm05_berge_forest_tail_bound (n m : Int) :
    4 * (9 * m * m) * (n - 6 * m) = (6 * m) * (6 * m) * (n - 6 * m) /\
    n * (n - 6 * m) + 6 * m * n = n * n := by
  have h1 : 4 * (9 * m * m) = (6 * m) * (6 * m) := by
    have ha : 4 * (9 * m * m) = 36 * (m * m) := by
      calc
        4 * (9 * m * m) = 4 * (9 * (m * m)) := by rw [Int.mul_assoc 9 m m]
        _ = (4 * 9) * (m * m) := by rw [← Int.mul_assoc 4 9 (m * m)]
        _ = 36 * (m * m) := by rfl
    have hb : (6 * m) * (6 * m) = 36 * (m * m) := by
      calc
        (6 * m) * (6 * m) = 6 * (m * (6 * m)) := Int.mul_assoc 6 m (6 * m)
        _ = 6 * ((6 * m) * m) := by rw [Int.mul_comm m (6 * m)]
        _ = 6 * (6 * (m * m)) := by rw [Int.mul_assoc 6 m m]
        _ = (6 * 6) * (m * m) := by rw [← Int.mul_assoc 6 6 (m * m)]
        _ = 36 * (m * m) := by rfl
    rw [ha, hb]
  constructor
  · rw [h1]
  · calc
      n * (n - 6 * m) + 6 * m * n = n * n - n * (6 * m) + 6 * m * n := by rw [Int.mul_sub]
      _ = n * n - (6 * m) * n + (6 * m) * n := by rw [Int.mul_comm n (6 * m)]
      _ = n * n := by omega

-- Theorem 6: Gustafson 5/8 commuting bound => >= 3/16 unordered non-commuting pairs
theorem thm06_gustafson_noncommuting_pairs
    (n2 c : Int)
    (hg : 8 * c <= 5 * n2) :
    8 * (n2 - c) >= 3 * n2 := by
  omega

-- Theorem 7: Bootstrap doubling amplification (C_0 = 3 => 8*C_0 = 24; 1 - e^{-6} > 997/1000)
-- (3/4) * 24 * (997 / 6000) = 2991 / 1000 > 2
theorem thm07_bootstrap_step_factor :
    3 * 24 * 997 > 4 * 6000 * 2 /\ 24 * 997 * 3 = 71784 := by
  omega

-- Theorem 8: Ivanyos-Le Gall-Yoshida 2/9 distance minus 3/100 tail > 19/100
theorem thm08_ily_core_disagreement :
    (2 * 100 - 3 * 9) = 173 /\ 173 * 100 > 19 * 900 := by
  omega

-- Theorem 9: Pure rational lower bound ln(100/81) > 21/100 and Phase-2 entropy domination
-- ln(1/(1-x)) > x + x^2/2 + x^3/3 at x = 19/100 gives 631009 / 3000000 > 21 / 100;
-- and 80 * (21/100) = 1680/100 > 16.
theorem thm09_phase2_entropy_domination :
    (19 * 30000 + 19 * 19 * 150 + 19 * 19 * 19 = 631009) /\
    (631009 * 100 > 21 * 3000000) /\
    (80 * 21 > 16 * 100) := by
  decide

-- Theorem 10: Pure integer proof that e^6 > 400 (hence e^{-6} < 1/400) via 13! * sum_{k=0}^{13} 6^k/k!
-- Exact value: 13! * sum_{k=0}^{13} 6^k/k! = 2503044135936 > 400 * 6227020800 = 2490808320000
-- Reduced fraction: 10059173 / 25025 > 400.
theorem thm10_exp6_gt_400 :
    (6227020800 + 37362124800 + 112086374400 + 224172748800 + 336259123200 +
     403510947840 + 403510947840 + 345866526720 + 259399895040 + 172933263360 +
     103759958016 + 56596340736 + 28298170368 + 13060694016 = 2503044135936) /\
    (2503044135936 > 400 * 6227020800) := by
  decide

-- Theorem 11: Exact agreement 48/64 = 3/4 between C_4 x C_2 and D_8 vs ILY 7/9 ceiling
theorem thm11_agreement_c4c2_d8 :
    48 * 4 = 3 * 64 /\ 16 * 9 > 2 * 64 /\ 3 * 9 < 7 * 4 := by
  omega

-- Theorem 12: Phase 1 + Phase 2 total query constant 3 + 80 = 83 & seed-domination margin
theorem thm12_sublog_total_queries :
    3 + 80 = 83 /\ 80 * 21 - 16 * 100 = 80 := by
  omega

end BalisterScott261223357

#print axioms BalisterScott261223357.thm01_sqrt_ceiling_index2
#print axioms BalisterScott261223357.thm02_sqrt_ceiling_index3
#print axioms BalisterScott261223357.thm03_greedy_forest_embedding_budget
#print axioms BalisterScott261223357.thm04_berge_cycle_constant_identity
#print axioms BalisterScott261223357.thm05_berge_forest_tail_bound
#print axioms BalisterScott261223357.thm06_gustafson_noncommuting_pairs
#print axioms BalisterScott261223357.thm07_bootstrap_step_factor
#print axioms BalisterScott261223357.thm08_ily_core_disagreement
#print axioms BalisterScott261223357.thm09_phase2_entropy_domination
#print axioms BalisterScott261223357.thm10_exp6_gt_400
#print axioms BalisterScott261223357.thm11_agreement_c4c2_d8
#print axioms BalisterScott261223357.thm12_sublog_total_queries

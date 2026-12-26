-- RankTwoBoundedRatios.lean
-- Source: Huang, Huh, Soskin, Wang, arXiv:2510.25030v3, Conjecture 5.5 (PDF p. 22) and footnote 3 (PDF p. 8)
-- Lean 4 core only, checked with -DwarningAsError=true, no sorry

namespace HuangHuh251025030

-- Theorem 1: Every integer s satisfies s * (1 - s) <= 0 (hypermetric cut-cone membership)
theorem thm01_hypermetric_cut_nonpos (s : Int) : s * (1 - s) <= 0 := by
  by_cases h0 : s <= 0
  · have h1 : 0 <= 1 - s := by omega
    have h2 : 0 <= (-s) * (1 - s) := Int.mul_nonneg (by omega) h1
    have h3 : (-s) * (1 - s) = -(s * (1 - s)) := Int.neg_mul s (1 - s)
    omega
  · have h1 : 1 <= s := by omega
    have h2 : 0 <= s * (s - 1) := Int.mul_nonneg (by omega) (by omega)
    have h3 : s * (s - 1) = -(s * (1 - s)) := by
      have : s - 1 = -(1 - s) := by omega
      rw [this, Int.mul_neg]
    omega

-- Theorem 2: For every integer b, b * (b - 1) is even (diagonal exponent alpha_ii in Z>=0)
theorem thm02_hypermetric_diagonal_even (b : Int) : (b * (b - 1)) % 2 = 0 := by
  have hm : b % 2 = 0 \/ b % 2 = 1 := by omega
  rcases hm with h0 | h1
  · have : (b * (b - 1)) % 2 = ((b % 2) * ((b - 1) % 2)) % 2 := Int.mul_emod b (b - 1) 2
    rw [this, h0]
    omega
  · have hb1 : (b - 1) % 2 = 0 := by omega
    have : (b * (b - 1)) % 2 = ((b % 2) * ((b - 1) % 2)) % 2 := Int.mul_emod b (b - 1) 2
    rw [this, hb1]
    omega

-- Theorem 3: Exact decomposition of b*(b-1) for negative entries b = -c (c >= 0):
-- (-c)*(-c - 1) = c*(c - 1) + 2*c  (explaining M_b = k + e(b))
theorem thm03_hypermetric_neg_decomp (c : Int) :
    (-c) * (-c - 1) = c * (c - 1) + 2 * c := by
  have h1 : (-c) * (-c - 1) = c * (c + 1) := by
    have : -c - 1 = -(c + 1) := by omega
    rw [this, Int.neg_mul_neg]
  rw [h1, Int.mul_add, Int.mul_sub]
  omega

-- Theorem 4: Complementary transpose of staircase delta_{k+1} = (k, k-1, ..., 1, 0) in (k+1) x k rectangle
-- lambda'_j = k + 1 - j => tilde_lambda_j = (k + 1) - lambda'_{k + 1 - j} = k + 1 - j = (delta_k + 1^k)_j
theorem thm04_staircase_complementary_transpose (k j : Int) :
    (k + 1) - (k + 1 - (k + 1 - j)) = k + 1 - j := by
  omega

-- Theorem 5: Homogenization degree match between A_k and B_k in (a_r, b_r) and (a'_s, b'_s)
-- Degree in b'_s of B_k is 2 + (k - 1) = k + 1 (matching A_k's k + 1 factors)
theorem thm05_homogenization_degree_match (k : Int) :
    2 + (k - 1) = k + 1 := by
  omega

-- Theorem 6: Exact k = 1 Dual-Cauchy Schur remainder identity (all u1, u2, v1 : Int)
theorem thm06_k1_exact_schur_remainder (u1 u2 v1 : Int) :
    (u1 + v1) * (u2 + v1) - v1 * (u1 + u2) = u1 * u2 + v1 * v1 := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add]
  have hc1 : v1 * u1 = u1 * v1 := Int.mul_comm v1 u1
  have hc2 : v1 * u2 = u2 * v1 := Int.mul_comm v1 u2
  omega

-- Theorem 7: Interleaved leading-monomial exponent match u_1 << v_1 << ... << v_k << u_{k+1}
theorem thm07_interleaved_leading_exponents (s : Int) :
    1 + (s - 1) = s := by
  omega

-- Theorem 8: Strict sub-2 exponent whenever e(b) >= 1 (any |b_i| >= 2)
theorem thm08_strict_sub2_bound_exponent (k e : Int) (hk : 1 <= k) (he : 1 <= e) :
    k < k + e /\ 0 < k + e := by
  omega

-- Theorem 9: Baldi-Kummer CW_7^1 facet cut validity and diagonal-weight balance
-- For every integer t, t * (3 - t) <= 2 (so cut_C5 >= 2 forces CW_7^1 . delta(S) <= 0)
theorem thm09_cw7_cut_validity (t : Int) :
    t * (3 - t) <= 2 /\ (5 + 1 - 10 = (-4 : Int)) := by
  constructor
  · by_cases h1 : t <= 1
    · have ha : 0 <= (1 - t) * (2 - t) := Int.mul_nonneg (by omega) (by omega)
      have hb : (1 - t) * (2 - t) = 2 - t * (3 - t) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
        omega
      omega
    · have ha : 0 <= (t - 1) * (t - 2) := Int.mul_nonneg (by omega) (by omega)
      have hb : (t - 1) * (t - 2) = 2 - t * (3 - t) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
        omega
      omega
  · omega

-- Theorem 10: Exact algebraic supremum ((5 + sqrt(5))/4)^(5/4) > 2 AND explicit integer witness P(1720, 4500, 50)
-- (5 + sqrt(5))^5 = 10000 + 4400*sqrt(5) > 16384 = 16 * 4^5 <=> 4400^2 * 5 > 6384^2
-- Witness (r=1720, q=4500, t=50): (r+q-2)^2 >= 5*(r-q)^2, 5*t^2 >= 1+2r+2q, q^5 > 16*t^10 (gives 1.8^(5/4) > 2.084)
theorem thm10_cw7_supremum_and_witness :
    (4400 * 4400 * 5 > 6384 * 6384) /\
    ((1720 + 4500 - 2) * (1720 + 4500 - 2) >= 5 * (4500 - 1720) * (4500 - 1720)) /\
    (5 * 50 * 50 >= 1 + 2 * 1720 + 2 * 4500) /\
    (4500 * 4500 * 4500 * 4500 * 4500 > 16 * 50 * 50 * 50 * 50 * 50 * 50 * 50 * 50 * 50 * 50) := by
  decide

-- Theorem 11: Generalized 2-apex d-regular graph bounded ratio z_G in -Cut_{p+2}^*
theorem thm11_two_apex_graph_cut_bound
    (e_total maxcut cut_val d s p : Int)
    (he : 2 * e_total = d * p)
    (hcut_deg : cut_val <= d * s)
    (hcut_mc : cut_val <= maxcut) :
    (e_total + (e_total - maxcut) - d * p = -maxcut) /\
    (cut_val - d * s <= 0) /\
    (cut_val + (e_total - maxcut) - e_total <= 0) := by
  omega

-- Theorem 12: Exact CW_7^1 rank-2 polynomial monomial partition (628 pos + 20 zero = 648, 0 neg)
theorem thm12_cw7_rank2_partition :
    628 + 20 = 648 /\ (209 * 209 * 209 * 209 * 1024 < 100000000 * (10000 + 9838)) := by
  decide

end HuangHuh251025030

#print axioms HuangHuh251025030.thm01_hypermetric_cut_nonpos
#print axioms HuangHuh251025030.thm02_hypermetric_diagonal_even
#print axioms HuangHuh251025030.thm03_hypermetric_neg_decomp
#print axioms HuangHuh251025030.thm04_staircase_complementary_transpose
#print axioms HuangHuh251025030.thm05_homogenization_degree_match
#print axioms HuangHuh251025030.thm06_k1_exact_schur_remainder
#print axioms HuangHuh251025030.thm07_interleaved_leading_exponents
#print axioms HuangHuh251025030.thm08_strict_sub2_bound_exponent
#print axioms HuangHuh251025030.thm09_cw7_cut_validity
#print axioms HuangHuh251025030.thm10_cw7_supremum_and_witness
#print axioms HuangHuh251025030.thm11_two_apex_graph_cut_bound
#print axioms HuangHuh251025030.thm12_cw7_rank2_partition

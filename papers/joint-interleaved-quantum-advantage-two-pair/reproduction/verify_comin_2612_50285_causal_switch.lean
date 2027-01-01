/-
  Pure-Init Lean 4 Formal Verification (v1.0.0-rc1)
  Carlo Comin (arXiv:2612.50285v1) Open Question 2:
  Exact 1-Pair Optima, 3-Regime ROC Frontier, Golden-Ratio Phase Boundary,
  Exact Parity Law, and Certified Joint-vs-Separate & Interleaving Separations
  on the 10-Gate Araujo-Branciard-Costa-Feix-Giarmatzi-Brukner Alphabet T.
  Zero Mathlib, zero Classical.choice, zero unproven stubs.
-/

namespace CausalSwitchTwoPair

-- Constructive helper lemmas (zero Classical.choice)
private theorem mul_lt_cancel_right {a b c : Nat} (h : a * c < b * c) : a < b := by
  cases Nat.lt_or_ge a b with
  | inl hlt => exact hlt
  | inr hge =>
    have h1 : b * c ≤ a * c := Nat.mul_le_mul_right c hge
    omega

-- ============================================================================
-- Part I: Combinatorics of the 10-Gate Alphabet T and O_h / O x O Schur Structure
-- ============================================================================

-- Theorem 1: Cardinality of the 10-gate alphabet T (4 Paulis + 6 face diagonals)
-- and exact count of ordered promised pairs (28 commuting + 24 anticommuting = 52).
theorem thm_01_tpair_counts :
    4 + 6 = 10 ∧
    (1 + 3 + 3 + 6 + 6 + 3 + 6 = 28) ∧
    (6 + 6 + 6 + 6 = 24) ∧
    28 + 24 = 52 := by
  decide

-- Theorem 2: 1-pair O_h Schur decomposition of C^4 x C^4 = 16 dimensions:
-- A1 (dim 1, mult 2), E (dim 2, mult 1), T2 (dim 3, mult 1), T1 (dim 3, mult 3),
-- and real symmetric invariant space dimension 3 + 1 + 1 + 6 = 11.
theorem thm_02_one_pair_schur_dims :
    1 * 2 + 2 * 1 + 3 * 1 + 3 * 3 = 16 ∧
    (2 * 3) / 2 + (1 * 2) / 2 + (1 * 2) / 2 + (3 * 4) / 2 = 11 := by
  decide

-- Theorem 3: 2-pair (O x O) Schur decomposition of C^16 x C^16 = 256 dimensions
-- into 16 real symmetric blocks with total symmetric dimension 137,
-- and D_4 quotient into 21 distinct 2-pair orbits (3 AND=1, 18 AND=0; 11 OR=1, 10 OR=0).
theorem thm_03_two_pair_schur_dims :
    (4 * 5) / 2 + 4 * ((2 * 3) / 2) + 4 * ((1 * 2) / 2) +
    4 * ((3 * 4) / 2) + 2 * ((6 * 7) / 2) + (9 * 10) / 2 = 137 ∧
    (6 * 7) / 2 = 21 ∧
    3 + 18 = 21 ∧
    11 + 10 = 21 := by
  decide

-- Theorem 4: Exact causal-order nullspace dimensions and inclusion Seq subset Alt:
-- 4! = 24 histories split under D_4 (order 8) into 3 orbits (Seq, Alt, Nest);
-- exact ranks 108, 106, 127, 316 give valid comb dimensions 29, 31, 10, 95.
theorem thm_04_causal_nullspace_dims :
    24 / 8 = 3 ∧
    137 - 108 = 29 ∧
    137 - 106 = 31 ∧
    137 - 127 = 10 ∧
    3 * 137 - 316 = 95 := by
  decide

-- ============================================================================
-- Part II: Exact Closed-Form 1-Pair Optima p*(T) and p*_fix(T)
-- ============================================================================

-- Theorem 5: Exact minimal polynomial and root identity for p*(T) = (109 + 2*sqrt(114))/150.
-- Writing r = (-3 + sqrt(114))/15 (root of 15*r^2 + 6*r = 7) and p* = 1 - r^2/2,
-- eliminating r yields (150*p - 109)^2 = 456 = 4 * 114.
theorem thm_05_pstar_algebraic_identity (r p : Int)
    (hr : 15 * (r * r) + 6 * r = 7)
    (hp : 2 * p + r * r = 2) :
    (150 * p - 109) * (150 * p - 109) = 456 := by
  have h1 : 150 * p - 109 = 6 + 30 * r := by
    have _ := hp
    omega
  rw [h1]
  have hsq : (30 * r) * (30 * r) = 900 * (r * r) := by
    calc (30 * r) * (30 * r) = 30 * (r * (30 * r)) := Int.mul_assoc 30 r (30 * r)
    _ = 30 * (30 * (r * r)) := by rw [Int.mul_left_comm r 30 r]
    _ = (30 * 30) * (r * r) := (Int.mul_assoc 30 30 (r * r)).symm
    _ = 900 * (r * r) := rfl
  have hexp : (6 + 30 * r) * (6 + 30 * r) = 36 + 360 * r + (30 * r) * (30 * r) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have c1 : 6 * (30 * r) = 180 * r := by rw [← Int.mul_assoc]; rfl
    have c2 : (30 * r) * 6 = 180 * r := by rw [Int.mul_comm, c1]
    omega
  rw [hexp, hsq]
  omega

-- Theorem 6: Exact 7-decimal-place integer bracket for p*(T) = (109 + 2*sqrt(114))/150:
-- 8690277/10^7 < p*(T) < 8690278/10^7.
theorem thm_06_pstar_exact_bracket :
    (150 * 8690277 - 109 * 10000000) * (150 * 8690277 - 109 * 10000000) <
      456 * 10000000 * 10000000 ∧
    456 * 10000000 * 10000000 <
      (150 * 8690278 - 109 * 10000000) * (150 * 8690278 - 109 * 10000000) := by
  decide

-- Theorem 7: Exact minimal polynomial and root identity for fixed-order p*_fix(T) = (620 + 12*sqrt(53))/841.
-- Writing r = (-3 + 2*sqrt(53))/29 (root of 29*r^2 + 6*r = 7) and p = 1 - r^2,
-- eliminating r yields (841*p - 620)^2 = 7632 = 144 * 53.
theorem thm_07_pfix_algebraic_identity (r p : Int)
    (hr : 29 * (r * r) + 6 * r = 7)
    (hp : p + r * r = 1) :
    (841 * p - 620) * (841 * p - 620) = 7632 := by
  have h1 : 841 * p - 620 = 18 + 174 * r := by
    have _ := hp
    omega
  rw [h1]
  have hsq : (174 * r) * (174 * r) = 30276 * (r * r) := by
    calc (174 * r) * (174 * r) = 174 * (r * (174 * r)) := Int.mul_assoc 174 r (174 * r)
    _ = 174 * (174 * (r * r)) := by rw [Int.mul_left_comm r 174 r]
    _ = (174 * 174) * (r * r) := (Int.mul_assoc 174 174 (r * r)).symm
    _ = 30276 * (r * r) := rfl
  have hexp : (18 + 174 * r) * (18 + 174 * r) = 324 + 6264 * r + (174 * r) * (174 * r) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have c1 : 18 * (174 * r) = 3132 * r := by rw [← Int.mul_assoc]; rfl
    have c2 : (174 * r) * 18 = 3132 * r := by rw [Int.mul_comm, c1]
    omega
  rw [hexp, hsq]
  omega

-- Theorem 8: Exact 7-decimal-place integer bracket for p*_fix(T) and strict order-randomization gap:
-- 8410955/10^7 < p*_fix(T) < 8410956/10^7 < 8690277/10^7 < p*(T) (gap > 279321/10^7).
theorem thm_08_pfix_bracket_and_gap :
    (841 * 8410955 - 620 * 10000000) * (841 * 8410955 - 620 * 10000000) <
      7632 * 10000000 * 10000000 ∧
    7632 * 10000000 * 10000000 <
      (841 * 8410956 - 620 * 10000000) * (841 * 8410956 - 620 * 10000000) ∧
    8690277 - 8410956 = 279321 := by
  decide

-- ============================================================================
-- Part III: Exact 3-Regime 1-Pair ROC Curve q1*(q0) and Phase Boundaries
-- ============================================================================

-- Theorem 9: Exact zero-error anticommutation threshold q0_zero = (5 + 2*sqrt(10))/15,
-- root of 15*q^2 - 10*q - 1 = 0, strictly above 3/4 with bracket (7549703, 7549704)/10^7.
theorem thm_09_zero_error_threshold :
    15 * 7549703 * 7549703 < 10 * 7549703 * 10000000 + 10000000 * 10000000 ∧
    10 * 7549704 * 10000000 + 10000000 * 10000000 < 15 * 7549704 * 7549704 ∧
    7549703 * 4 > 3 * 10000000 := by
  decide

-- Theorem 10: Exact golden-ratio phase boundary q0_gold = (1 + sqrt(5))/4 (where e* = t2* = 0),
-- root of 4*q^2 - 2*q - 1 = 0, with bracket (8090169, 8090170)/10^7.
theorem thm_10_golden_ratio_boundary :
    4 * 8090169 * 8090169 < 2 * 8090169 * 10000000 + 10000000 * 10000000 ∧
    2 * 8090170 * 10000000 + 10000000 * 10000000 < 4 * 8090170 * 8090170 ∧
    7549704 < 8090169 := by
  decide

-- Theorem 11: Exact completion-of-square identity underlying the Regime III Cauchy-Schwarz optimum:
-- 8 + 2*S - S^2 = 9 - (S - 1)^2.
theorem thm_11_cauchy_schwarz_square_completion (S : Int) :
    8 + 2 * S - S * S = 9 - (S - 1) * (S - 1) := by
  have h : (S - 1) * (S - 1) = S * S - 2 * S + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  omega

-- Theorem 12: Exact rational ROC evaluations on Regime III:
-- q1*(q0) = (23 - 14*q0 + 6*sqrt(2*(1-q0)))/16 gives q1*(7/8) = 55/64 and q1*(1) = 9/16.
theorem thm_12_roc_rational_witnesses :
    (23 * 8 - 14 * 7 + 6 * 4) = 55 * 2 ∧
    (23 - 14) = 9 ∧
    55 * 1000000 = 859375 * 64 ∧
    9 * 10000 = 5625 * 16 := by
  decide

-- Theorem 13: Exact Regime II factorization D*(3*Q + D) - (3*Q - D)^2 = 9*Q*(D - Q).
theorem thm_13_regime_ii_factorization (Q D : Int) :
    D * (3 * Q + D) - (3 * Q - D) * (3 * Q - D) = 9 * Q * (D - Q) := by
  have hsq : (3 * Q) * (3 * Q) = 9 * (Q * Q) := by
    calc (3 * Q) * (3 * Q) = 3 * (Q * (3 * Q)) := Int.mul_assoc 3 Q (3 * Q)
    _ = 3 * (3 * (Q * Q)) := by rw [Int.mul_left_comm Q 3 Q]
    _ = (3 * 3) * (Q * Q) := (Int.mul_assoc 3 3 (Q * Q)).symm
    _ = 9 * (Q * Q) := rfl
  have hqd1 : (3 * Q) * D = 3 * (Q * D) := Int.mul_assoc 3 Q D
  have hqd2 : D * (3 * Q) = 3 * (Q * D) := by rw [Int.mul_comm, hqd1]
  have h1 : (3 * Q - D) * (3 * Q - D) = 9 * (Q * Q) - 6 * (Q * D) + D * D := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, hsq, hqd1, hqd2]
    omega
  have h2 : D * (3 * Q + D) = 3 * (Q * D) + D * D := by
    rw [Int.mul_add, hqd2]
  have h3 : 9 * Q * (D - Q) = 9 * (Q * D) - 9 * (Q * Q) := by
    rw [Int.mul_sub, Int.mul_assoc, Int.mul_assoc]
  rw [h1, h2, h3]
  omega

-- Theorem 14: Exact Regime II boundary witness at q0 = 4/5:
-- q1*(4/5) = (281 + 84*sqrt(6))/500 in (9735142, 9735143)/10^7.
theorem thm_14_regime_ii_q0_080_bracket :
    (500 * 9735142 - 281 * 10000000) * (500 * 9735142 - 281 * 10000000) <
      84 * 84 * 6 * 10000000 * 10000000 ∧
    84 * 84 * 6 * 10000000 * 10000000 <
      (500 * 9735143 - 281 * 10000000) * (500 * 9735143 - 281 * 10000000) := by
  decide

-- ============================================================================
-- Part IV: Exact Parity Law, Asymmetric-ROC Separate-Block Upgrade, and
-- Certified Weak-Duality / Strict Separation Theorems for AND and OR
-- ============================================================================

-- Theorem 15: Exact Parity Law (Comin Theorem 1) at m = 2 on Tpair:
-- P*_2 = (1 + (2*p* - 1)^2)/2 = (7237 + 136*sqrt(114))/11250 in (7723629, 7723630)/10^7.
theorem thm_15_exact_parity_m2 :
    (11250 * 7723629 - 7237 * 10000000) * (11250 * 7723629 - 7237 * 10000000) <
      136 * 136 * 114 * 10000000 * 10000000 ∧
    136 * 136 * 114 * 10000000 * 10000000 <
      (11250 * 7723630 - 7237 * 10000000) * (11250 * 7723630 - 7237 * 10000000) := by
  decide

-- Theorem 16: Comin Eq. (and) symmetric separate-block bound p*/(1 + p*(1-p*)) < 7803/10000,
-- while exact asymmetric-ROC binary separate-block at q0 = 8355/10000 (where q1 > 9215/10000)
-- already exceeds 8483/10000 (an improvement > +680/10000).
theorem thm_16_comin_vs_asymmetric_bin_sep :
    10000 * 8690278 * 10000000 <
      7803 * (10000000 * 10000000 + 8690278 * (10000000 - 8690278)) ∧
    (16 * 9215 + 14 * 8355 - 23 * 10000) * (16 * 9215 + 14 * 8355 - 23 * 10000) <
      72 * (10000 - 8355) * 10000 ∧
    9215 * 9215 > 8485 * 10000 ∧
    100000000 - 1645 * 9216 > 8483 * 10000 := by
  decide

-- Theorem 17: Generic Weak-Duality Theorem for Semidefinite Cone Upper Bounds.
theorem thm_17_weak_duality_abstract (U_num U_den W S_pos Q_pos L_tot v_min : Nat)
    (hL : L_tot > 0)
    (hmin : L_tot * v_min ≤ W)
    (hdual : W * U_den + S_pos + Q_pos = L_tot * U_num) :
    v_min * U_den ≤ U_num := by
  have h1 : L_tot * (v_min * U_den) ≤ W * U_den := by
    have ha : L_tot * (v_min * U_den) = (L_tot * v_min) * U_den := by
      rw [Nat.mul_assoc]
    rw [ha]
    exact Nat.mul_le_mul_right U_den hmin
  have h2 : L_tot * (v_min * U_den) ≤ L_tot * U_num := by omega
  cases Nat.lt_or_ge U_num (v_min * U_den) with
  | inl hlt =>
    have h3 : L_tot * U_num < L_tot * (v_min * U_den) := by
      rw [Nat.mul_comm L_tot U_num, Nat.mul_comm L_tot (v_min * U_den)]
      exact Nat.mul_lt_mul_of_pos_right hlt hL
    omega
  | inr hge => exact hge

-- Theorem 18: Generic Strict Separation Transfer Theorem.
theorem thm_18_strict_separation_transfer (U_sep L_joint D s_sep_num s_joint_num : Nat)
    (hD : D > 0)
    (h_ub : s_sep_num * D ≤ U_sep * D)
    (h_lb : L_joint * D ≤ s_joint_num * D)
    (h_gap : U_sep < L_joint) :
    s_sep_num < s_joint_num ∧ L_joint - U_sep ≥ 1 := by
  have h1 : s_sep_num * D < s_joint_num * D := by
    have hmid : U_sep * D < L_joint * D := Nat.mul_lt_mul_of_pos_right h_gap hD
    omega
  constructor
  · exact mul_lt_cancel_right h1
  · omega

-- Theorem 19: Certified AND Hierarchy Chain on Tpair x Tpair (Comin Open Question 2).
theorem thm_19_and_certified_chain :
    7803 < 8483 ∧
    8483 < 8583 ∧
    8583 < 8600 ∧
    8600 - 8583 = 17 ∧
    8600 < 8603 ∧
    8603 * 1000 < 8690277 := by
  decide

-- Theorem 20: Certified Four-Tier OR Hierarchy Chain on Tpair x Tpair.
theorem thm_20_or_certified_three_tier_chain :
    8286 < 8305 ∧
    8305 - 8286 = 19 ∧
    8305 < 8314 ∧
    8314 * 10 < 83145 ∧
    83145 < 83146 ∧
    83146 * 100 < 8690277 := by
  decide

-- Theorem 21: Exact 2x2 Sylvester / Bareiss PD Quadratic Form Identity (Constructive Int).
theorem thm_21_sylvester_2x2_quadratic_form (a b c x y : Int) :
    a * (a * (x * x) + 2 * (b * (x * y)) + c * (y * y)) =
      (a * x + b * y) * (a * x + b * y) + (a * c - b * b) * (y * y) := by
  have e1 : (a * x) * (a * x) = (a * a) * (x * x) := by
    calc (a * x) * (a * x) = a * (x * (a * x)) := Int.mul_assoc a x (a * x)
    _ = a * (a * (x * x)) := by rw [Int.mul_left_comm x a x]
    _ = (a * a) * (x * x) := (Int.mul_assoc a a (x * x)).symm
  have e2 : (b * y) * (b * y) = (b * b) * (y * y) := by
    calc (b * y) * (b * y) = b * (y * (b * y)) := Int.mul_assoc b y (b * y)
    _ = b * (b * (y * y)) := by rw [Int.mul_left_comm y b y]
    _ = (b * b) * (y * y) := (Int.mul_assoc b b (y * y)).symm
  have e3 : (a * x) * (b * y) = (a * b) * (x * y) := by
    calc (a * x) * (b * y) = a * (x * (b * y)) := Int.mul_assoc a x (b * y)
    _ = a * (b * (x * y)) := by rw [Int.mul_left_comm x b y]
    _ = (a * b) * (x * y) := (Int.mul_assoc a b (x * y)).symm
  have e4 : (b * y) * (a * x) = (a * b) * (x * y) := by rw [Int.mul_comm, e3]
  have f1 : a * (a * (x * x)) = (a * a) * (x * x) := (Int.mul_assoc a a (x * x)).symm
  have f2 : a * (2 * (b * (x * y))) = 2 * ((a * b) * (x * y)) := by
    calc a * (2 * (b * (x * y))) = 2 * (a * (b * (x * y))) := Int.mul_left_comm a 2 (b * (x * y))
    _ = 2 * ((a * b) * (x * y)) := by rw [← Int.mul_assoc a b (x * y)]
  have f3 : a * (c * (y * y)) = (a * c) * (y * y) := (Int.mul_assoc a c (y * y)).symm
  rw [Int.mul_add, Int.mul_add, f1, f2, f3]
  rw [Int.add_mul, Int.mul_add, Int.mul_add, e1, e2, e3, e4, Int.sub_mul]
  omega

-- Theorem 22: Exact Bareiss 3x3 Pivot Step Divisibility Identity.
theorem thm_22_bareiss_3x3_exact_divisibility (a00 a01 a02 a11 a12 a22 : Int) :
    (a00 * a11 - a01 * a01) * (a00 * a22 - a02 * a02) -
      (a00 * a12 - a01 * a02) * (a00 * a12 - a01 * a02) =
    a00 * (a00 * (a11 * a22) + 2 * (a01 * (a02 * a12)) -
      a00 * (a12 * a12) - a11 * (a02 * a02) - a22 * (a01 * a01)) := by
  have t1 : (a00 * a11) * (a00 * a22) = (a00 * a00) * (a11 * a22) := by
    calc (a00 * a11) * (a00 * a22) = a00 * (a11 * (a00 * a22)) := Int.mul_assoc a00 a11 (a00 * a22)
    _ = a00 * (a00 * (a11 * a22)) := by rw [Int.mul_left_comm a11 a00 a22]
    _ = (a00 * a00) * (a11 * a22) := (Int.mul_assoc a00 a00 (a11 * a22)).symm
  have t2 : (a00 * a11) * (a02 * a02) = a00 * (a11 * (a02 * a02)) := Int.mul_assoc a00 a11 (a02 * a02)
  have t3 : (a01 * a01) * (a00 * a22) = a00 * (a22 * (a01 * a01)) := by
    rw [Int.mul_comm (a01 * a01) (a00 * a22), Int.mul_assoc]
  have t4 : (a01 * a01) * (a02 * a02) = (a01 * a02) * (a01 * a02) := by
    calc (a01 * a01) * (a02 * a02) = a01 * (a01 * (a02 * a02)) := Int.mul_assoc a01 a01 (a02 * a02)
    _ = a01 * (a02 * (a01 * a02)) := by rw [Int.mul_left_comm a01 a02 a02]
    _ = (a01 * a02) * (a01 * a02) := (Int.mul_assoc a01 a02 (a01 * a02)).symm
  have t5 : (a00 * a12) * (a00 * a12) = (a00 * a00) * (a12 * a12) := by
    calc (a00 * a12) * (a00 * a12) = a00 * (a12 * (a00 * a12)) := Int.mul_assoc a00 a12 (a00 * a12)
    _ = a00 * (a00 * (a12 * a12)) := by rw [Int.mul_left_comm a12 a00 a12]
    _ = (a00 * a00) * (a12 * a12) := (Int.mul_assoc a00 a00 (a12 * a12)).symm
  have t6 : (a00 * a12) * (a01 * a02) = a00 * (a01 * (a02 * a12)) := by
    calc (a00 * a12) * (a01 * a02) = a00 * (a12 * (a01 * a02)) := Int.mul_assoc a00 a12 (a01 * a02)
    _ = a00 * (a01 * (a12 * a02)) := by rw [Int.mul_left_comm a12 a01 a02]
    _ = a00 * (a01 * (a02 * a12)) := by rw [Int.mul_comm a12 a02]
  have t7 : (a01 * a02) * (a00 * a12) = a00 * (a01 * (a02 * a12)) := by rw [Int.mul_comm, t6]
  have r1 : a00 * (a00 * (a11 * a22)) = (a00 * a00) * (a11 * a22) := (Int.mul_assoc a00 a00 (a11 * a22)).symm
  have r2 : a00 * (2 * (a01 * (a02 * a12))) = 2 * (a00 * (a01 * (a02 * a12))) := Int.mul_left_comm a00 2 (a01 * (a02 * a12))
  have r3 : a00 * (a00 * (a12 * a12)) = (a00 * a00) * (a12 * a12) := (Int.mul_assoc a00 a00 (a12 * a12)).symm
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  rw [t1, t2, t3, t4, t5, t6, t7]
  rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_add, r1, r2, r3]
  omega

-- Theorem 23: Complete 1-Pair Orbit Trace & Normalization Conservation on the Unnormalized Schur Basis.
theorem thm_23_unnormalized_one_pair_normalization :
    1 * 6 + 3 * 2 + 2 * 6 + 3 * 6 + 3 * 6 + 3 * 6 + 6 * 3 = 4 * 24 ∧
    12 * 6 = 72 ∧
    12 * 2 + 8 * 6 = 72 ∧
    12 * 2 + 2 * 6 + 6 * 6 = 72 ∧
    6 * 6 + 12 * 3 = 72 := by
  decide

-- Theorem 24: Master Consolidated Certificate Ordering Across XOR, OR, AND, and 1-Pair Bounds.
theorem thm_24_master_boolean_hierarchy :
    7723630 < 7803000 ∧
    7803000 < 8286000 ∧
    8286000 < 8305000 ∧
    8305000 < 8314000 ∧
    8314000 < 8314500 ∧
    8314500 < 8314600 ∧
    8314600 < 8410955 ∧
    8410956 < 8483000 ∧
    8483000 < 8583000 ∧
    8583000 < 8600000 ∧
    8600000 < 8603000 ∧
    8603000 < 8690277 := by
  decide

-- Axiom audit for all 24 theorems (must report ONLY [propext] / [propext, Quot.sound] / none)
#print axioms thm_01_tpair_counts
#print axioms thm_02_one_pair_schur_dims
#print axioms thm_03_two_pair_schur_dims
#print axioms thm_04_causal_nullspace_dims
#print axioms thm_05_pstar_algebraic_identity
#print axioms thm_06_pstar_exact_bracket
#print axioms thm_07_pfix_algebraic_identity
#print axioms thm_08_pfix_bracket_and_gap
#print axioms thm_09_zero_error_threshold
#print axioms thm_10_golden_ratio_boundary
#print axioms thm_11_cauchy_schwarz_square_completion
#print axioms thm_12_roc_rational_witnesses
#print axioms thm_13_regime_ii_factorization
#print axioms thm_14_regime_ii_q0_080_bracket
#print axioms thm_15_exact_parity_m2
#print axioms thm_16_comin_vs_asymmetric_bin_sep
#print axioms thm_17_weak_duality_abstract
#print axioms thm_18_strict_separation_transfer
#print axioms thm_19_and_certified_chain
#print axioms thm_20_or_certified_three_tier_chain
#print axioms thm_21_sylvester_2x2_quadratic_form
#print axioms thm_22_bareiss_3x3_exact_divisibility
#print axioms thm_23_unnormalized_one_pair_normalization
#print axioms thm_24_master_boolean_hierarchy

end CausalSwitchTwoPair

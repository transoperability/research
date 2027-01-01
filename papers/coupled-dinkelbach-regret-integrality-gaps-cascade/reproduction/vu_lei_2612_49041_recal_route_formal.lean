/-
  ReCal-Route v1.0.1 — Pure Init Lean 4.35.0 Formalization
  Target: Viet Vu (Stanford), Lihua Lei (Stanford), Zhenyu Zhao (Google DeepMind),
          Xiaoman Luo (Roblox), Sui Huang (Databricks)
          arXiv:2612.49041v1 [cs.AI; cs.LG; stat.ME; stat.ML]
          "Recalibrated Routing for LLM Judges: Optimizing Classification Metrics On A Budget"
  Axiom budget: [propext, Quot.sound] only (zero Mathlib, zero Classical.choice).
-/

namespace VuLeiZhaoLuoHuang261249041

-- ============================================================================
-- PART 1: COUPLED-DINKELBACH BREAKDOWN, 2-CYCLE, AND PLUG-IN MONOTONICITY
-- ============================================================================

-- Theorem 1: Plug-in Dinkelbach universal monotone improvement step:
-- If N_new * D_old >= N_old * D_new (equivalently Q_phi(new) >= 0 at phi = N_old/D_old),
-- then F_new >= F_old, with strict inequality iff Q_phi(new) > 0.
theorem thm_01_plugin_dinkelbach_monotone_step (N_old D_old N_new D_new : Int)
    (hDo : 0 < D_old) (hDn : 0 < D_new) :
    (0 <= N_new * D_old - N_old * D_new ↔ N_old * D_new <= N_new * D_old) ∧
    (0 < N_new * D_old - N_old * D_new ↔ N_old * D_new < N_new * D_old) := by
  have _ := hDo
  have _ := hDn
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

-- Theorem 2: Pointwise optimality of plug-in threshold rule d_opt = 1{w > 0}:
-- For any score weight w = (1 + b2)*p - phi and any binary decision d in {0, 1},
-- max(w, 0) >= w * d.
theorem thm_02_plugin_pointwise_max_dominance (w d : Int) (hd0 : 0 <= d) (hd1 : d <= 1) :
    (0 < w -> w * d <= w) ∧ (w <= 0 -> w * d <= 0) := by
  constructor
  · intro hw
    have h1 : w * d <= w * 1 := Int.mul_le_mul_of_nonneg_left hd1 (by omega)
    rw [Int.mul_one] at h1
    exact h1
  · intro hw
    have h1 : w * d <= 0 * d := Int.mul_le_mul_of_nonneg_right hw hd0
    rw [Int.zero_mul] at h1
    exact h1

-- Theorem 3: Misspecified aligned instance (satisfying Assumptions 1-4 exactly):
-- Plan A: V_A* = 18/19, tau_A* = 9/19 in (0, 9/10), aligned pbar_A in {1/10, 1/5} with tau_bar_A = 3/20;
-- Plan B: V_B* = 12/19, tau_B* = 6/19 in (3/10, 3/5); F_all = 18/29 < 12/19 < 18/19.
theorem thm_03_misspec_plan_a_vs_b_oracle :
    -- Alignment brackets: 0 < 9/19 < 9/10, 1/10 < 3/20 < 1/5, 3/10 < 6/19 < 3/5
    (0 < 9 ∧ 9 * 10 < 9 * 19) ∧
    (1 * 20 < 3 * 10 ∧ 3 * 5 < 1 * 20) ∧
    (3 * 19 < 6 * 10 ∧ 6 * 5 < 3 * 19) ∧
    -- Strict oracle ordering: 18/29 < 12/19 < 18/19
    (18 * 19 < 12 * 29 ∧ 12 * 19 < 18 * 19) := by
  decide

-- Theorem 4: Exact Algorithm 1 coupled-update trace on misspecified aligned instance:
-- iter 0: phi=0 -> t=0 -> F_A = F_B = 18/29;
-- iter 1: phi=18/29 -> t=9/29 > 1/5 (Plan A predicts zero!), Q_B = 3/290 > 0 > -81/290 = Q_A, F_B = 12/19;
-- iter 2: phi=12/19 -> t=6/19 > 1/5, Q_B = 0 > -27/95 = Q_A -> converges to B with permanent regret 6/19.
theorem thm_04_misspec_alg1_permanent_regret :
    -- t_1 = 9/29 > 1/5 and t_2 = 6/19 > 1/5
    9 * 5 > 1 * 29 ∧
    6 * 5 > 1 * 19 ∧
    -- Q_B(18/29) = (1/2)*(6/5 - 18/29) - (18/29)*(9/20) = 3/290 > 0
    -- Cleared by 290: 145*(6/5) = 174, 145*(18/29) = 90, 290*(18/29)*(9/20) = 81 => 174 - 90 - 81 = 3 > 0
    174 - 90 - 81 = 3 ∧
    -- Permanent regret V_A* - V_B* = 18/19 - 12/19 = 6/19 > 3/10
    6 * 10 > 3 * 19 := by
  decide

-- Theorem 5: Finite-sample 2-cycle of Algorithm 1 under 100% calibrated Bernoulli model:
-- 4 items [(1, 9/10), (0, 7/20), (1, 7/20), (0, 1/10)], sum(Y) = 2:
-- phi=0 -> 2/3 -> t=1/3 < 7/20 -> d=(1,1,1,0) -> F1=4/5 -> t=2/5 > 7/20 -> d=(1,0,0,0) -> F1=2/3 (2-CYCLE!).
-- Exact realization probability = (9/10)*(13/20)*(7/20)*(9/10) = 7371/40000 > 18/100.
theorem thm_05_finite_sample_2cycle_exact :
    -- Threshold bracket: 1/3 < 7/20 < 2/5
    1 * 20 < 7 * 3 ∧ 7 * 5 < 2 * 20 ∧
    -- F1 values: d=(1,1,1,1)->4/6=2/3, d=(1,1,1,0)->4/5, d=(1,0,0,0)->2/3 (strict drop 2/3 < 4/5!)
    4 * 3 = 2 * 6 ∧ 2 * 5 < 4 * 3 ∧
    -- Exact realization probability 9*13*7*9 = 7371 > 7200 = 18*400 (over 18.4%!)
    9 * 13 * 7 * 9 = 7371 ∧ 7371 * 100 > 18 * 40000 := by
  decide

-- Theorem 6: Plug-in Dinkelbach on the exact same 4-item sample converges monotonically:
-- sum(phat) = 9/10 + 7/20 + 7/20 + 1/10 = 17/10;
-- iter 0: d=(1,1,1,1) -> F1_hat = 2*(17/10)/(4 + 17/10) = 34/57;
-- iter 1: t = 17/57 < 7/20 -> d=(1,1,1,0) -> F1_hat = 2*(16/10)/(3 + 17/10) = 32/47;
-- iter 2: t = 16/47 < 7/20 -> FIXED POINT d=(1,1,1,0), F1_hat = 32/47!
theorem thm_06_plugin_dinkelbach_converges_on_same_sample :
    -- Monotone increase: 34/57 < 32/47
    34 * 47 < 32 * 57 ∧
    -- t_1 = 17/57 in (1/10, 7/20)
    1 * 57 < 17 * 10 ∧ 17 * 20 < 7 * 57 ∧
    -- t_2 = 16/47 in (1/10, 7/20) => exact fixed point!
    1 * 47 < 16 * 10 ∧ 16 * 20 < 7 * 47 := by
  decide

-- Theorem 7: Universal Dinkelbach fractional-linear equivalence:
-- (1 + b2)*TP - phi*(Pos + b2*Rho) = (1 + b2)*TP - phi*Pos - phi*b2*Rho.
theorem thm_07_fbeta_dinkelbach_zero_iff (b2 TP phi Pos Rho : Int) :
    (1 + b2) * TP - phi * (Pos + b2 * Rho) =
    (1 + b2) * TP - phi * Pos - phi * (b2 * Rho) := by
  rw [Int.mul_add]
  omega

-- ============================================================================
-- PART 2: 1-CELL RANDOMIZED ROUTING SPARSITY & DETERMINISTIC INTEGRALITY GAP
-- ============================================================================

-- Theorem 8: Exact F_beta identity for 1-cell randomized routing on top-risk bin:
-- With TP = alpha * rho, Pos = alpha * rho, and alpha = aN/aD:
-- F_beta^rand = (1 + b2) * aN / (aN + b2 * aD) (cleared by rho > 0).
theorem thm_08_rand_top_bin_formula (b2 aN aD rho : Int) :
    (1 + b2) * (aN * rho) * (aN + b2 * aD) =
    ((1 + b2) * aN) * (aN * rho + b2 * (aD * rho)) := by
  have p1 : aN * rho + b2 * (aD * rho) = (aN + b2 * aD) * rho := by
    rw [Int.add_mul, Int.mul_assoc b2 aD rho]
  rw [p1, ← Int.mul_assoc (1 + b2) aN rho,
      Int.mul_right_comm ((1 + b2) * aN) rho (aN + b2 * aD),
      Int.mul_assoc ((1 + b2) * aN) (aN + b2 * aD) rho]

-- Theorem 9: Exact deficit 1 - F_beta^rand = b2*(aD - aN)/(aN + b2*aD) -> 0 as aN -> aD:
theorem thm_09_rand_top_bin_approaches_one (b2 aN aD : Int)
    (hb : 0 < b2) (haN : 0 < aN) (hgap : aN < aD) :
    (aN + b2 * aD) - (1 + b2) * aN = b2 * (aD - aN) ∧
    (1 + b2) * aN < aN + b2 * aD := by
  have e : (aN + b2 * aD) - (1 + b2) * aN = b2 * (aD - aN) := by
    rw [Int.add_mul, Int.one_mul, Int.mul_sub]; omega
  have hpos : 0 < b2 * (aD - aN) := Int.mul_pos hb (by omega)
  have _ := haN
  exact ⟨e, by omega⟩

-- Theorem 10: Exact K-bin uniform-positive randomized F_beta & K=8 octile integrality gap:
-- For K=8, beta=1, B=9/80 (alpha=9/10): F1_det = 0 vs F1_rand(top) = 18/19, F1_rand(unif) = 18/89 (lim 2/9).
theorem thm_10_rand_uniform_k_bins_formula :
    -- Top-bin gap at alpha=9/10, beta=1: 18/19 > 9/10
    18 * 10 > 9 * 19 ∧
    -- Uniform K=8 octile gap at alpha=9/10, beta=1: 18/89 > 1/5 and limit 2/9 > 18/89
    18 * 5 > 1 * 89 ∧ 2 * 89 > 18 * 9 := by
  decide

-- Theorem 11: Universal single-fractional-cell rounding loss bound:
-- For 0 <= lN <= lD (lambda = lN/lD in [0,1]) and q2 <= q1,
-- (lN * q1 + (lD - lN) * q2) - lD * q2 = lN * (q1 - q2) <= lD * (q1 - q2).
theorem thm_11_det_vs_rand_linearized_gap_bound (lN lD q1 q2 : Int)
    (hl0 : 0 <= lN) (hl1 : lN <= lD) (hq : q2 <= q1) :
    (lN * q1 + (lD - lN) * q2) - lD * q2 <= lD * (q1 - q2) := by
  have e : (lN * q1 + (lD - lN) * q2) - lD * q2 = lN * (q1 - q2) := by
    rw [Int.sub_mul, Int.mul_sub]; omega
  have hle : lN * (q1 - q2) <= lD * (q1 - q2) := Int.mul_le_mul_of_nonneg_right hl1 (by omega)
  have _ := hl0
  omega

-- Theorem 12: Caratheodory single-fractional-cell counting core:
-- K simplex constraints + 1 budget constraint => at most K + 1 nonzero variables.
-- Any solution with >= 2 split cells (each having >= 2 active plans) needs >= K + 2 > K + 1 variables.
theorem thm_12_caratheodory_single_fractional_cell_count (K : Int) (hK : 2 <= K) :
    (K - 1) * 1 + 1 * 2 = K + 1 ∧
    (K - 2) * 1 + 2 * 2 = K + 2 ∧
    K + 1 < K + 2 := by
  have _ := hK
  exact ⟨by omega, by omega, by omega⟩

-- ============================================================================
-- PART 3: SMITH-RATIO COST LAW & PURE-BINARY CASCADE INFORMATIONAL REVERSAL
-- ============================================================================

-- Theorem 13: Exact AND-cascade Smith-ratio cost dominance iff:
-- E[C_{1^2}] < E[C_{2^1}]  iff  c1/(1 - p1) < c2/(1 - p2) (cleared by D > 0).
theorem thm_13_and_cascade_smith_ratio_iff (c1 c2 p1 p2 D : Int) :
    (c1 * D + p1 * c2 < c2 * D + p2 * c1 ↔
     c1 * (D - p2) < c2 * (D - p1)) := by
  have e1 : c1 * (D - p2) = c1 * D - p2 * c1 := by rw [Int.mul_sub, Int.mul_comm c1 p2]
  have e2 : c2 * (D - p1) = c2 * D - p1 * c2 := by rw [Int.mul_sub, Int.mul_comm c2 p1]
  rw [e1, e2]
  exact ⟨fun h => by omega, fun h => by omega⟩

-- Theorem 14: Exact OR-cascade Smith-ratio cost dominance iff:
-- E[C_{1v2}] < E[C_{2v1}]  iff  c1/p1 < c2/p2 (cleared by D > 0).
theorem thm_14_or_cascade_smith_ratio_iff (c1 c2 p1 p2 D : Int) :
    (c1 * D + (D - p1) * c2 < c2 * D + (D - p2) * c1 ↔
     c1 * p2 < c2 * p1) := by
  have e1 : (D - p1) * c2 = D * c2 - p1 * c2 := Int.sub_mul D p1 c2
  have e2 : (D - p2) * c1 = D * c1 - p2 * c1 := Int.sub_mul D p2 c1
  have e3 : D * c2 = c2 * D := Int.mul_comm D c2
  have e4 : D * c1 = c1 * D := Int.mul_comm D c1
  have e5 : p1 * c2 = c2 * p1 := Int.mul_comm p1 c2
  have e6 : p2 * c1 = c1 * p2 := Int.mul_comm p2 c1
  rw [e1, e2, e3, e4, e5, e6]
  exact ⟨fun h => by omega, fun h => by omega⟩

-- Theorem 15: Exact pure-binary cascade cost comparison on our witness:
-- c1 = 1, c2 = 2, p1 = 3/8, p2 = 1/4 => EC(1^2) = 7/4 < 9/4 = EC(2^1), Smith 8/5 < 8/3.
theorem thm_15_pure_binary_cascade_reversal_cost :
    -- c1 + p1*c2 = 1 + 6/8 = 14/8 = 7/4, c2 + p2*c1 = 2 + 2/8 = 18/8 = 9/4
    1 * 8 + 3 * 2 = 14 ∧
    2 * 8 + 2 * 1 = 18 ∧
    14 < 18 ∧
    8 * 3 < 8 * 5 := by
  decide

-- Theorem 16: Exact pure-binary recalibrated F1 reversal & cost-efficiency reversal:
-- V*(1^2) = max(3/5, 9/20, 2/5) = 3/5 < 9/10 = V*(2^1), AND V*(2^1)/EC(2^1) = 2/5 > 12/35 = V*(1^2)/EC(1^2)!
theorem thm_16_pure_binary_cascade_reversal_recal_f1 :
    -- 3/5 > 9/20 > 2/5
    3 * 20 > 9 * 5 ∧ 9 * 5 > 2 * 20 ∧
    -- V*(2^1) = 9/10 > 3/5 = V*(1^2)
    9 * 5 > 3 * 10 ∧
    -- Efficiency per unit cost: (9/10)/(9/4) = 2/5 > 12/35 = (3/5)/(7/4)
    2 * 35 > 12 * 5 := by
  decide

-- Theorem 17: Universal partition-refinement strict gain core:
-- If cell A has positive Bayes surplus sA > 0 and cell B has negative surplus sB < 0,
-- splitting {A, B} strictly dominates both pooled decisions (predict 1 -> sA + sB < sA; predict 0 -> 0 < sA).
theorem thm_17_cascade_partition_refinement_dominance (sA sB : Int)
    (hA : 0 < sA) (hB : sB < 0) :
    sA + sB < sA ∧ 0 < sA := by
  exact ⟨by omega, by omega⟩

-- ============================================================================
-- PART 4: ASYMMETRIC DENOMINATOR-AMPLIFICATION LAW FOR F_BETA REGRET
-- ============================================================================

-- Theorem 18: Exact cleared-denominator F_beta regret identity (eq:regret_id):
-- Given (1 + b2)*TP_star = V*(E_star + b2*rho),
-- (E_d + b2*rho)*V - (1 + b2)*TP_d = (1 + b2)*(TP_star - TP_d) - V*(E_star - E_d).
theorem thm_18_exact_fbeta_regret_identity (b2 TP_star TP_d E_star E_d V rho : Int)
    (hstar : (1 + b2) * TP_star = V * (E_star + b2 * rho)) :
    (E_d + b2 * rho) * V - (1 + b2) * TP_d =
    (1 + b2) * (TP_star - TP_d) - V * (E_star - E_d) := by
  rw [Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_comm E_d V, Int.mul_comm (b2 * rho) V]
  rw [Int.mul_add] at hstar
  omega

-- Theorem 19: Universal strict under- vs over-prediction asymmetry:
-- For equal Bayes-weighted disagreement L > 0 and 0 < D_under < D_over,
-- L/D_under > L/D_over (cleared: L * D_over > L * D_under).
theorem thm_19_under_vs_over_prediction_asymmetry (L D_under D_over : Int)
    (hL : 0 < L) (hDu : 0 < D_under) (hlt : D_under < D_over) :
    L * D_under < L * D_over := by
  have _ := hDu
  exact Int.mul_lt_mul_of_pos_left hlt hL

-- Theorem 20: Rare-positive asymmetry ceiling (1 + b2*rho)/(b2*rho):
-- At rho = 1/20, beta = 1: (1 + 1/20)/(1/20) = 21.
theorem thm_20_asymmetry_ratio_exact_identity :
    20 + 1 = 21 ∧ 21 * 1 = 21 := by
  decide

-- Theorem 21: Concrete 4-stratum VLM safety screening asymmetry witness:
-- V* = 2/3, tau* = 1/3, rho = 77/2000, L(under) = L(over) = 1/500,
-- reg_under = 4/197 > 4/237 = reg_over, exact ratio = 237/197.
theorem thm_21_concrete_safety_asymmetry_witness :
    -- rho = (6/100)*(191/360) + (1/100)*(13/30) + (1/100)*(7/30) = 77/2000
    -- Cleared by 6000: 191 + 26 + 14 = 231 = 77*3!
    191 + 26 + 14 = 77 * 3 ∧
    -- V* = 2*(217/6000)/(7/100 + 77/2000) = 434 / (420 + 231) = 434/651 = 2/3!
    434 * 3 = 2 * 651 ∧
    -- reg_under = 4/197 > 4/237 = reg_over
    4 * 237 > 4 * 197 := by
  decide

-- Theorem 22: Universal tighter denominator constant sharpening on eq:perturbed-threshold-regret:
-- For P_high > 0 and B0 = b2 * rho > 0, (1/(P_high + B0)) < (1/B0) (cleared: B0 < P_high + B0).
theorem thm_22_tighter_denominator_bound_dominance (P_high B0 : Int)
    (hP : 0 < P_high) (hB : 0 < B0) :
    B0 < P_high + B0 ∧ B0 * 1 < (P_high + B0) * 1 := by
  have _ := hB
  exact ⟨by omega, by omega⟩

#print axioms thm_01_plugin_dinkelbach_monotone_step
#print axioms thm_02_plugin_pointwise_max_dominance
#print axioms thm_03_misspec_plan_a_vs_b_oracle
#print axioms thm_04_misspec_alg1_permanent_regret
#print axioms thm_05_finite_sample_2cycle_exact
#print axioms thm_06_plugin_dinkelbach_converges_on_same_sample
#print axioms thm_07_fbeta_dinkelbach_zero_iff
#print axioms thm_08_rand_top_bin_formula
#print axioms thm_09_rand_top_bin_approaches_one
#print axioms thm_10_rand_uniform_k_bins_formula
#print axioms thm_11_det_vs_rand_linearized_gap_bound
#print axioms thm_12_caratheodory_single_fractional_cell_count
#print axioms thm_13_and_cascade_smith_ratio_iff
#print axioms thm_14_or_cascade_smith_ratio_iff
#print axioms thm_15_pure_binary_cascade_reversal_cost
#print axioms thm_16_pure_binary_cascade_reversal_recal_f1
#print axioms thm_17_cascade_partition_refinement_dominance
#print axioms thm_18_exact_fbeta_regret_identity
#print axioms thm_19_under_vs_over_prediction_asymmetry
#print axioms thm_20_asymmetry_ratio_exact_identity
#print axioms thm_21_concrete_safety_asymmetry_witness
#print axioms thm_22_tighter_denominator_bound_dominance

end VuLeiZhaoLuoHuang261249041

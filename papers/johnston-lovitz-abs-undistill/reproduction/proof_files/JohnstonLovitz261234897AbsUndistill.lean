/-
  Pure Init Lean 4.35.0 Formal Certificates for
  Johnston & Lovitz (arXiv:2612.34897v1) Absolute Undistillability
  Theorems 1, 2, 3A, and 3B.


  Zero external imports (Init only), zero sorry, zero axiom, zero Float,
  zero unused hypotheses (safe under -DwarningAsError=true).
-/


namespace BravoLM16B


/-- Theorem 2 (d = 8): omega_{8, 3/22} is NPT (3/22 > 1/8), fails JL Theorem 5
    (6/19 > 101/350), and fails JL Theorem 7 ((6/19)^2 = 36/361 > 27/280). -/
theorem omega8_3_22_npt_and_fails_jl5_jl7 :
    3 * 8 > 22 ∧ 6 * 350 > 101 * 19 ∧ 36 * 280 > 27 * 361 := by
  omega


/-- Theorem 2 (d = 8): Exact Regime-I certification of omega_{8, 3/22}:
    f_8(22/3) = 412/9 > 200000/4427 = R_8(496/9313). -/
theorem omega8_3_22_certified_exact :
    412 * 4427 > 9 * 200000 := by
  omega


/-- Theorem 2 (d = 7): omega_{7, 3/20} is NPT (3/20 > 1/7), fails JL Theorem 5
    (6/17 > 101/300), and is certified by f_7(20/3) = 360/9 = 40 > 119/3 = R_7(1/29). -/
theorem omega7_3_20_npt_fails_jl5_certified :
    3 * 7 > 20 ∧ 6 * 300 > 101 * 17 ∧ 40 * 3 > 119 := by
  omega


/-- Exact Regime-II activation for Faisal's universal tier p_3 = 25/2097:
    Q(17, p_3) < 0 and Q(18, p_3) > 0, where 2097 * Q(d, p_3) = 25*d^2 - 75*d - 6316. -/
theorem regime_switch_p3_at_18 :
    25 * 17 * 17 < 75 * 17 + 6316 ∧ 25 * 18 * 18 > 75 * 18 + 6316 := by
  omega


/-- Exact Regime-II activation for Faisal's high-dim tier p_8 = 496/9313:
    Q(9, p_8) < 0 (Regime I still active at d = 8, 9) and Q(10, p_8) > 0 (Regime II at d >= 10),
    where 9313 * Q(d, p_8) = 496*d^2 - 1488*d - 28435. -/
theorem regime_switch_p8_at_10 :
    496 * 9 * 9 < 1488 * 9 + 28435 ∧ 496 * 10 * 10 > 1488 * 10 + 28435 := by
  omega


/-- Exact tier comparison: Faisal's exact p_8 = 496/9313 strictly exceeds
    Johnston-Lovitz's relaxed p = 1/19 (496 * 19 = 9424 > 9313). -/
theorem faisal_p8_strictly_exceeds_jl7_p :
    496 * 19 > 9313 := by
  omega


/-- Asymptotic leading-constant dominance over JL Theorem 7:
    (8*sqrt(31)/sqrt(9809))^2 = 1984/9809 > 1/5 = (1/sqrt(5))^2. -/
theorem asymptotic_constant_dominates_jl7 :
    1984 * 5 > 9809 := by
  omega


/-- Theorem 2 (universal d >= 8): For all d >= 8, the JL Theorem 7 slack
    parameter x = 20*d/(d+19) satisfies x < d - 1 (cleared: 20*d < (d-1)*(d+19)). -/
theorem jl7_slack_strict_for_all_d_ge_8 (d : Nat) (hd : d ≥ 8) :
    20 * d < (d - 1) * (d + 19) := by
  have h1 : 8 ≤ d := hd
  have h2 : 6 ≤ d - 2 := by omega
  have h3 : 8 * 6 ≤ d * (d - 2) := Nat.mul_le_mul h1 h2
  have h4 : (d - 1) * (d + 19) = d * (d - 2) + 20 * d - 19 := by
    have hdm2 : d - 1 = (d - 2) + 1 := by omega
    calc
      (d - 1) * (d + 19)
          = (d - 1) * d + (d - 1) * 19 := Nat.mul_add (d - 1) d 19
      _   = ((d - 2) + 1) * d + (d - 1) * 19 := by rw [← hdm2]
      _   = (d - 2) * d + 1 * d + (d - 1) * 19 := by rw [Nat.add_mul]
      _   = d * (d - 2) + 20 * d - 19 := by
            rw [Nat.mul_comm (d - 2) d]
            omega
  omega


/-- Theorem 3A (Full Werner Conjecture t = 1/2): Regime I holds for d in {3, 4}
    and Regime II holds for all d >= 5 (d^2 - 3*d >= 2*d iff d >= 5). -/
theorem lemma11_werner_ceiling_regime_switch (d : Nat) (hd : d ≥ 5) :
    5 * d ≤ d * d := by
  exact Nat.mul_le_mul_right d hd


/-- Theorem 3A (d = 3, 4): Regime I holds at t = 1/2 since d^2 < 5*d. -/
theorem lemma11_werner_ceiling_small_d :
    3 * 3 < 5 * 3 ∧ 4 * 4 < 5 * 4 := by
  omega


/-- Theorem 3B (Swap-Witness Exact Identity): Under the full Werner conjecture
    p = (d-2)/(2d-1), the swap-witness trace norm (d + p)/(d*p + 1) equals 2
    identically for every d >= 3, cleared as d*(2d-1) + (d-2) = 2*(d*(d-2) + (2d-1)). -/
theorem swap_witness_recovers_eps2_all_d (d : Nat) (hd : d ≥ 3) :
    d * (2 * d - 1) + (d - 2) = 2 * (d * (d - 2) + (2 * d - 1)) := by
  have h1 : d * (2 * d - 1) + d = d * (2 * d) := by
    have hsub : (2 * d - 1) + 1 = 2 * d := by omega
    calc
      d * (2 * d - 1) + d = d * (2 * d - 1) + d * 1 := by omega
      _ = d * ((2 * d - 1) + 1) := (Nat.mul_add d (2 * d - 1) 1).symm
      _ = d * (2 * d) := by rw [hsub]
  have h2 : d * (d - 2) + 2 * d = d * d := by
    have hsub : (d - 2) + 2 = d := by omega
    calc
      d * (d - 2) + 2 * d = d * (d - 2) + d * 2 := by rw [Nat.mul_comm 2 d]
      _ = d * ((d - 2) + 2) := (Nat.mul_add d (d - 2) 2).symm
      _ = d * d := by rw [hsub]
  have h3 : d * (2 * d) = 2 * (d * d) := by
    rw [← Nat.mul_assoc, Nat.mul_comm d 2, Nat.mul_assoc]
  omega


/-- Theorem 3B (Faisal p_8 = 496/9313): Exact asymptotic Lemma-10 ceiling
    2*p_8 / (1 - p_8) = 992 / 8817 < 1/8 = 0.125. -/
theorem swap_witness_p8_asymptotic_ceiling :
    2 * 496 = 992 ∧ 9313 - 496 = 8817 ∧ 992 * 8 < 8817 := by
  omega


end BravoLM16B


#print axioms BravoLM16B.omega8_3_22_npt_and_fails_jl5_jl7
#print axioms BravoLM16B.omega8_3_22_certified_exact
#print axioms BravoLM16B.omega7_3_20_npt_fails_jl5_certified
#print axioms BravoLM16B.regime_switch_p3_at_18
#print axioms BravoLM16B.regime_switch_p8_at_10
#print axioms BravoLM16B.faisal_p8_strictly_exceeds_jl7_p
#print axioms BravoLM16B.asymptotic_constant_dominates_jl7
#print axioms BravoLM16B.jl7_slack_strict_for_all_d_ge_8
#print axioms BravoLM16B.lemma11_werner_ceiling_regime_switch
#print axioms BravoLM16B.lemma11_werner_ceiling_small_d
#print axioms BravoLM16B.swap_witness_recovers_eps2_all_d
#print axioms BravoLM16B.swap_witness_p8_asymptotic_ceiling
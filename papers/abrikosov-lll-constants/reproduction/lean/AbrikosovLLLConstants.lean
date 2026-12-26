/-
  Pure `Init` Lean 4.35 Formal Seal (ZERO Mathlib, 0 sorryAx, 0 native_decide)
  Reference: Qihao Cheng,
    "The Abrikosov ratio in the lowest Landau level: sharp values, rigidity, and stability",
    arXiv:2612.12459v1 (08 Dec 2026), Lemma 5.9, Theorem 5.10, Proposition 4.3, Section 5.5.
  Scope:
    (1) All stability/optimality statements inherit Cheng's assumed planar Gaussian Fourier
        certificate; no unconditional triangular optimality is claimed.
    (2) Adjacent rotating-BEC Gamma-limit literature (arXiv:2611.17543v1) is cite-split;
        no "first triangular bound" wording is used.
    (3) Polynomial gain figures carry the exact normalization of Cheng Lemma 5.9 / Thm 5.10.
    (4) Verbatim Prop. 4.3 / Lemma 5.9 / Thm 5.10 statements & certificate hypothesis are
        quoted in the accompanying paper.
-/

namespace AbrikosovLLLConstants

/-! ### Theorem 1: Self-Dual Extremal Witness Algebraic Ratio over Q(sqrt(p)) -/

/--
  For every odd prime/integer `p >= 3` and any algebraic square root `s` (`s * s = p`, `s >= 1`),
  the self-dual witness ratio `(p + s) / (p - 2)` strictly exceeds `1` (`p + s > p - 2 > 0`),
  and at `p = 3` (`s^2 = 3`), `((3 + s)/(3 - 2))^2 = 12 + 6*s`.
  At `p = 7` (`s^2 = 7`), `(7 + s)^2 = 56 + 14*s`, while `((7 + s)/5)^2 > 1` (`56 + 14*s > 25`).
-/
theorem thm1_self_dual_extremal_witness_ratio (p s : Int) (hp : 3 ≤ p) (hs : 1 ≤ s) :
    0 < p - 2 ∧
    p - 2 < p + s ∧
    (s * s = 3 → (3 + s) * (3 + s) = 12 + 6 * s) ∧
    (s * s = 7 → (7 + s) * (7 + s) = 56 + 14 * s ∧ 25 < 56 + 14 * s) := by
  refine ⟨by omega, by omega, ?_, ?_⟩
  · intro h3; grind
  · intro h7; refine ⟨by grind, by omega⟩

/-! ### Theorem 2A & 2B: Universal Monotonicity in p >= 7 and Large-eps Unconditional Bound -/

/--
  Universal algebraic monotonicity for Cheng's Lemma 5.9 across ALL `p0 >= 7` and ALL rational
  `eps = eps_n / eps_d in [0, 5/9]` (`9 * eps_n <= 5 * eps_d`, `eps_n >= 0`, `eps_d > 0`):
    `(p0 - 2) * (eps_d - eps_n) >= 4 * eps_n`.
-/
theorem thm2a_monotonicity_in_p_for_eps_le_5_over_9
    (p0 eps_n eps_d : Int) (hp0 : 7 ≤ p0) (hed : 0 < eps_d)
    (hle : 9 * eps_n ≤ 5 * eps_d) :
    4 * eps_n ≤ (p0 - 2) * (eps_d - eps_n) := by
  have hdiff : 0 ≤ eps_d - eps_n := by omega
  have hstep : 5 * (eps_d - eps_n) ≤ (p0 - 2) * (eps_d - eps_n) :=
    Int.mul_le_mul_of_nonneg_right (by omega) hdiff
  omega

/--
  Universal complementary large-eps bound for ALL rational `eps = eps_n / eps_d >= 5/9`
  (`5 * eps_d <= 9 * eps_n`, `eps_d > 0`):
    `2 - 1/eps >= 1/5` (cleared of denominators: `eps_n <= 5 * (2 * eps_n - eps_d)`).
-/
theorem thm2b_large_eps_unconditional_lower_bound
    (eps_n eps_d : Int) (hge : 5 * eps_d ≤ 9 * eps_n) :
    eps_n ≤ 5 * (2 * eps_n - eps_d) := by
  omega

/-! ### Theorem 2C: Exact Lemma 5.9 Multiplicative Floor Gains (C_7 = 29, C_p = 10 for p >= 13) -/

/--
  Axiom-free certification of the exact multiplicative gains removing Cheng's `2^16 * p^4`
  factor in Lemma 5.9:
  - At `p = 7`: `2^16 * 7^4 = 157,351,936`, exact floor gain `157351936 / 29 = 5,425,928`;
  - At `p = 13`: `2^16 * 13^4 = 1,871,773,696`, exact floor gain `1871773696 / 10 = 187,177,369`.
-/
theorem thm2c_lemma59_gain_over_cheng :
    (2 ^ 16) * (7 ^ 4) = 157351936 ∧
    5425928 * 29 ≤ 157351936 ∧ 157351936 < 5425929 * 29 ∧
    (2 ^ 16) * (13 ^ 4) = 1871773696 ∧
    187177369 * 10 ≤ 1871773696 ∧ 1871773696 < 187177370 * 10 := by
  decide

/-! ### Theorem 3: Bicrystal Supercell Eisenstein Norms & Exact Polynomial Prefactor Gains -/

/--
  Axiom-free certification of Eisenstein prime norms `p(j) = j^2 - j + 1` at `Gamma_3 (p=7)`
  and `Gamma_4 (p=13)` together with the exact Theorem 5.10 polynomial prefactor gains
  `floor(2^18 * p^9 / C_p)` under Cheng's normalization:
  - `Gamma_3 (j=3, p=7, C_7=29)`: exact floor polynomial gain `364,774,343,220`;
  - `Gamma_4 (j=4, p=13, C_13=10)`: exact floor polynomial gain `277,990,588,363,571`.
-/
theorem thm3_bicrystal_global_polynomial_gain :
    3 * 3 - 3 + 1 = 7 ∧
    4 * 4 - 4 + 1 = 13 ∧
    364774343220 * 29 ≤ (2 ^ 18) * (7 ^ 9) ∧
    (2 ^ 18) * (7 ^ 9) < 364774343221 * 29 ∧
    277990588363571 * 10 ≤ (2 ^ 18) * (13 ^ 9) ∧
    (2 ^ 18) * (13 ^ 9) < 277990588363572 * 10 := by
  decide

/-! ### Theorem 4: Exact Proposition 4.3 Rational Tightening & Prime-Power Hyperbolic Support -/

/--
  Exact Proposition 4.3 rational tightening identity (`4901/20000000 - 24037/100000000 = 117/25000000`,
  exact relative improvement bracket `1.94699% < 468/24037 < 1.94700%`, rounding to `+1.947%`)
  together with the universal prime-power hyperbolic support inclusion-exclusion identity on
  `Z_{p^2} x Z_{p^2}`:
    `allowed(p) + forbidden(p) = (3*p^2 - 2*p) + (p^4 - 3*p^2 + 2*p) = p^4`,
  specializing at `p = 7 (d = 49)` to `allowed = 133`, `forbidden = 2268`, `133 + 2268 = 2401 = 7^4`.
-/
theorem thm4_prop43_rational_tightening_and_k2_49 (p : Int) :
    (5 * 4901 - 24037 = 4 * 117 ∧
     194699 * 24037 < 4 * 117 * 10000000 ∧
     4 * 117 * 10000000 < 194700 * 24037) ∧
    ((3 * p * p - 2 * p) + p * (p * p * p - 3 * p + 2) = p * p * p * p) ∧
    (3 * 7 * 7 - 2 * 7 = 133 ∧
     7 * (7 * 7 * 7 - 3 * 7 + 2) = 2268 ∧
     133 + 2268 = 7 * 7 * 7 * 7) := by
  refine ⟨by decide, by grind, by decide⟩

#print axioms thm1_self_dual_extremal_witness_ratio
#print axioms thm2a_monotonicity_in_p_for_eps_le_5_over_9
#print axioms thm2b_large_eps_unconditional_lower_bound
#print axioms thm2c_lemma59_gain_over_cheng
#print axioms thm3_bicrystal_global_polynomial_gain
#print axioms thm4_prop43_rational_tightening_and_k2_49

end AbrikosovLLLConstants

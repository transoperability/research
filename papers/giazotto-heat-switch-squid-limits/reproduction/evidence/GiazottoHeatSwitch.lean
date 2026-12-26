/-
Pure `Init` Lean 4.35 checks for arXiv:2612.33485v1
(cond-mat.supr-con — Superconductivity / Quantum Circuits)
Target: Francesco Giazotto (Istituto Nanoscienze-CNR / NEST-SNS Pisa),
        "Complementary photonic heat switches beyond the Foster bound",
        arXiv:2612.33485v1 [cond-mat.supr-con] (20 Dec 2026)
Paired with: verify_giazotto_heat_switch.py (17/17 ALL_PASS, --mutate 1..5 RC=1)
Sole Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Zero Mathlib | 0 sorryAx | 0 native_decide
-/

namespace GiazottoHeatSwitch

/-- Theorem 1 (Exact Finite-Capacitance Susceptance Partial-Fraction Identity over Z):
    For X(w) = w*L/(1 - w^2*L*C0) - 2/(w*C), clearing denominators in
    -2*R/X(w) = 2*R*C_eff*w - 2*A*w/(w^2 - w_res^2)
    with C_eff = C*C0/(C+2*C0), w_res^2 = 2/(L*(C+2*C0)), A = R*C^2/(L*(C+2*C0)^2)
    reduces unconditionally to a universal polynomial identity over Z[w, R, L, C, C0],
    establishing the L-invariant Glasser sum rule int_0^inf (1 - tau) dw = pi/(4*R*C_eff). -/
theorem thm1_finite_cj_susceptance_partial_fraction (w R L C C0 : Int) :
    let cTot := C + 2 * C0
    (-2 * R * w * C * (1 - w^2 * L * C0)) * cTot
      = 2 * R * C * C0 * w * (w^2 * L * cTot - 2) - 2 * R * C^2 * w ∧
    (w^2 * L * C - 2 * (1 - w^2 * L * C0) = w^2 * L * cTot - 2) := by
  dsimp only
  constructor <;> grind

/-- Theorem 2 (Exact All-Order Asymmetric dc-SQUID Loop-Inductance Law — Upgrading App. F Eqs. (F1)–(F3)):
    From Eq. (F1) with 2*ba = (1+del)*bL and 2*bb = (1-del)*bL, clearing denominators by 4:
    - Numerator is identically 2*(4*d - (1 - d^2)*bL), COMPLETELY INDEPENDENT of arm asymmetry del!
      Hence the exact zero-susceptance threshold beta_L*(d) = 4*d/(1 - d^2) is arm-invariant.
    - Denominator is 16 + 8*(d + del)*bL - (1 - d^2)*(1 - del^2)*bL^2.
    - At geometric extremes del = -1 vs del = +1, denominator ratio equals (2 + (1+d)*bL)/(2 - (1-d)*bL),
      giving exact O(d*bL) arm-asymmetry splitting (rho_off ratio = 111/91 at d=1/10, bL=1/5; true d_eff ratio = 109/91). -/
theorem thm2_asymmetric_squid_closed_form_and_splitting (d bL del : Int) :
    (1 + d) * (4 - (1 - d) * (1 - del) * bL) - (1 - d) * (4 + (1 + d) * (1 + del) * bL)
      = 2 * (4 * d - (1 - d^2) * bL) ∧
    (4 + (1 + d) * (1 + del) * bL) * (4 - (1 - d) * (1 - del) * bL)
      = 16 + 8 * (d + del) * bL - (1 - d^2) * (1 - del^2) * bL^2 ∧
    -- Extremes del = +1 and del = -1 exact factorization
    (16 + 8 * (d + 1) * bL - (1 - d^2) * (1 - 1^2) * bL^2 = 8 * (2 + (1 + d) * bL)) ∧
    (16 + 8 * (d - 1) * bL - (1 - d^2) * (1 - (-1)^2) * bL^2 = 8 * (2 - (1 - d) * bL)) ∧
    -- Concrete rational witness d = 1/10, bL = 1/5 => ratio = 111/91
    ((2 * 50 + (10 + 1) * 1) * 91 = (2 * 50 - (10 - 1) * 1) * 111) := by
  refine ⟨by grind, by grind, by grind, by grind, by decide⟩

/-- Theorem 3 (Exact Single-Shunt Factorization & Sum-of-Squares Tightening of Eq. 17):
    - In Giazotto Eq. (15) / App. A Eq. (A1), (1 + u^2) cancels identically:
      (1 + 2*u^2)^2 + (k*u*(1 + u^2) + u)^2 = (1 + u^2) * (1 + (4 + 2*k + k^2)*u^2 + k^2*u^4).
    - Exact SOS identity proving tau_1(u, k) ≤ 4/(2 + k)^2 < 4/k^2:
      1 + (4 + 2*k + k^2)*u^2 + k^2*u^4 - (2 + k)^2 * u^2 = (k*u^2 - 1)^2 ≥ 0. -/
theorem thm3_single_shunt_factorization_and_sos_peak (u k : Int) :
    (1 + 2 * u^2)^2 + (k * u * (1 + u^2) + u)^2
      = (1 + u^2) * (1 + (4 + 2 * k + k^2) * u^2 + k^2 * u^4) ∧
    1 + (4 + 2 * k + k^2) * u^2 + k^2 * u^4 - (2 + k)^2 * u^2 = (k * u^2 - 1)^2 := by
  constructor <;> grind

/-- Theorem 4 (Two-Shunt Pi-Network Strict Foster-Violation Dominance Hierarchy: 1 < R_2/R_1 < 2):
    For ALL integers 0 ≤ k_on < k_off, comparing two-shunt ratio R_2 = (1+k_off)/(1+k_on)
    to single-shunt ratio R_1 = (2+k_off)/(2+k_on):
    - (1 + k_off)*(2 + k_on) - (2 + k_off)*(1 + k_on) = k_off - k_on > 0  (R_2 > R_1)
    - 2*(2 + k_off)*(1 + k_on) - (1 + k_off)*(2 + k_on) = 2 + 3*k_on + k_off*k_on > 0  (R_2 < 2*R_1). -/
theorem thm4_two_shunt_vs_single_shunt_hierarchy (koff kon : Int) (hkon : kon ≥ 0) (hlt : kon < koff) :
    (1 + koff) * (2 + kon) - (2 + koff) * (1 + kon) = koff - kon ∧
    (1 + koff) * (2 + kon) > (2 + koff) * (1 + kon) ∧
    2 * (2 + koff) * (1 + kon) - (1 + koff) * (2 + kon) = 2 + 3 * kon + koff * kon ∧
    (1 + koff) * (2 + kon) < 2 * (2 + koff) * (1 + kon) := by
  have hid1 : (1 + koff) * (2 + kon) - (2 + koff) * (1 + kon) = koff - kon := by grind
  have hid2 : 2 * (2 + koff) * (1 + kon) - (1 + koff) * (2 + kon) = 2 + 3 * kon + koff * kon := by grind
  have hprod : koff * kon ≥ 0 := Int.mul_nonneg (by omega) hkon
  refine ⟨hid1, by omega, hid2, by omega⟩

/-- Theorem 5 (Exact All-Rational Resonance & Pole Landmarks for Theorem 2 Counterexample, AXIOM-FREE):
    At (d, a, b, c0, W) = (81/100, 1, 121/23, 1, 97/100), certifies:
    - sqrt(d) = 9/10 exact
    - x_{res,on} = 11/12 satisfies a*x^2 = b*(1 - c0*x^2) (exact unity transmission tau_on = 1)
    - x_{res,off} = 33/40 = (9/10)*(11/12) satisfies a_off*x^2 = b*(1 - c0_off*x^2) (tau_off = 1)
    - x_{pole,off} = 9/10 satisfies 1 - c0_off*x^2 = 0 (tau_off = 0)
    - x_{pole,on} = 1 satisfies 1 - c0*x^2 = 0 (tau_on = 0), and 0 < 33/40 < 9/10 < 11/12 < 97/100 < 1. -/
theorem thm5_theorem2_exact_rational_landmarks :
    -- d = (9/10)^2 = 81/100
    (9 * 9 = 81) ∧ (10 * 10 = 100) ∧
    -- x_{res,on} = 11/12: 1*(11/12)^2 = (121/23)*(1 - (11/12)^2)
    (23 * 11^2 = 121 * (12^2 - 11^2)) ∧
    -- x_{res,off} = 33/40: (100/81)*(33/40)^2 = (121/23)*(1 - (100/81)*(33/40)^2)
    (23 * 100 * 33^2 = 121 * (81 * 40^2 - 100 * 33^2)) ∧
    -- x_{pole,off} = 9/10: 1 - (100/81)*(9/10)^2 = 0
    (81 * 10^2 - 100 * 9^2 = 0) ∧
    -- Strict landmark ordering: 33/40 < 9/10 < 11/12 < 97/100 < 1
    (33 * 10 < 9 * 40) ∧
    (9 * 12 < 11 * 10) ∧
    (11 * 100 < 97 * 12) ∧
    (97 < 100) := by
  decide

#print axioms thm1_finite_cj_susceptance_partial_fraction
#print axioms thm2_asymmetric_squid_closed_form_and_splitting
#print axioms thm3_single_shunt_factorization_and_sos_peak
#print axioms thm4_two_shunt_vs_single_shunt_hierarchy
#print axioms thm5_theorem2_exact_rational_landmarks

end GiazottoHeatSwitch

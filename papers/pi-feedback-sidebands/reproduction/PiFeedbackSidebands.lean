/-
  Sideband identities for a main cavity under I/Q PI feedback (Lean 4, core only).

  Source model: W. Liang, T. He, Q. Luo, W. Li, Z. Bai, G. Feng, "Mode-zero instability driven by
  the main cavity with PI feedback in double-rf systems", arXiv:2612.34019v1
  (physics.acc-ph, 21 Dec 2026; v2 22 Dec 2026, same equation numbers).
  Scope: the reduced baseband form of the paper's closed-loop main-cavity
  impedance, Eqs. (7), (10), (12), (13), with averaging and loop delay dropped,
  and the HALF parameters of Table I. Not a statement about machine data.
  All identities are stated over Int (cleared denominators).
-/

namespace PiFeedbackSidebands

/- ============================================================================
   SECTION 1: Theorem 1 — Resistive sideband difference identity
              & reduced-model critical integral gain K_{i,crit}
   ============================================================================ -/

/-- Theorem 1a (polynomial identity over Int):
    With cleared imaginary sidebands im_p_c = dr*ws*Ts + (ws^2*Ts - Ki*sc) and
    im_m_c = dr*ws*Ts - (ws^2*Ts - Ki*sc), the Robinson impedance asymmetry numerator
    im_m_c^2 - im_p_c^2 equals 4 * dr * ws * Ts * (Ki*sc - ws^2*Ts) identically. -/
theorem thm1a_sideband_difference_identity (dr ws Ts Ki sc : Int) :
    let om_c := ws * ws * Ts - Ki * sc
    let im_p := dr * ws * Ts + om_c
    let im_m := dr * ws * Ts - om_c
    im_m * im_m - im_p * im_p = 4 * dr * ws * Ts * (Ki * sc - ws * ws * Ts) := by
  grind

/-- Theorem 1b (reduced model: zero difference at K_{i,crit} for every Kp, RL):
    Whenever Ki * sc = ws^2 * Ts, the Robinson asymmetry vanishes identically
    for ALL cavity parameters RL, G, dr. -/
theorem thm1b_reduced_critical_gain_zero (RL G dr ws Ts Ki sc : Int)
    (hcrit : Ki * sc = ws * ws * Ts) :
    RL * G * (4 * dr * ws * Ts * (Ki * sc - ws * ws * Ts)) = 0 := by
  grind

/- ============================================================================
   SECTION 2: Theorem 2 — Resonant Integral Gain K_{i,res} & Quartic
              Destabilization Polynomial P_destab(G, a, b)
   ============================================================================ -/

/-- Theorem 2a (polynomial identity over Int):
    At K_{i,res} * sc = ws * (ws + dr) * Ts, the positive-sideband imaginary part
    dr*ws*Ts + (ws^2*Ts - K_{i,res}*sc) vanishes identically. -/
theorem thm2a_resonant_gain_zeroes_sideband (dr ws Ts Ki sc : Int)
    (hres : Ki * sc = ws * (ws + dr) * Ts) :
    dr * ws * Ts + (ws * ws * Ts - Ki * sc) = 0 := by
  grind

/-- Exact quartic destabilization polynomial P_destab(G, a, b). -/
def pDestab (G a b : Int) : Int :=
  a * a * (b * b) - (a * a + b * b) * (G * G) - 3 * (G * G) * (G * G)

/-- Theorem 2b (polynomial identity over Int):
    The exact derivative numerator of F(G) = G / ((G^2 + a^2)*(G^2 + b^2)) equals
    P_destab(G, a, b) = a^2*b^2 - (a^2 + b^2)*G^2 - 3*G^4 identically. -/
theorem thm2b_quartic_destab_derivative_identity (G a b : Int) :
    (G * G + a * a) * (G * G + b * b)
    - G * (2 * G * (G * G + b * b) + 2 * G * (G * G + a * a))
    = pDestab G a b := by
  unfold pDestab
  grind

/- ============================================================================
   SECTION 3: Theorem 3 — HALF Table I Constants, SC/NC Scaling Ratio,
              delay-limited Delay-Limited Kp Ceilings, & Destab/Stab Witnesses
   ============================================================================ -/

/-- Theorem 3 (no axioms): Exact HALF Table I constants, cos(phi_s) bracket,
    SC/NC scaling ratio 1100/67, zero-phase-margin delay-limited K_p estimates (8375/2499 < 4 for NC,
    137500/2499 > 42 for SC), and exact P_destab sign witnesses. -/
theorem thm3_half_table1_sc_nc_and_delay_estimates :
    -- cos^2(phi_s) = 1 - (380000/1200000)^2 = 1 - (19/60)^2 = 3239/3600:
    (3600 - 19 * 19 = 3239) ∧
    -- Strict rational bracket (5691/6000)^2 < 3239/3600 < (5692/6000)^2:
    (5691 * 5691 < 3239 * 10000) ∧
    (3239 * 10000 < 5692 * 5692) ∧
    -- Exact dimensionless detunings dr/sc = 2*Q_L*df / f_rf:
    (2 * 110000 * 7000 * 357 = 1100 * 499800000) ∧
    (2 * 6700 * 76900 * 24990 = 51523 * 499800000) ∧
    -- Exact SC/NC scaling ratio Q_L(SC)/Q_L(NC) = 1100/67:
    (110000 * 67 = 1100 * 6700) ∧
    -- zero-phase-margin delay-limited K_p estimates Q_L / (2*f_rf*tau), tau = 2e-6 (text p. 5);
    -- with the pi/4 phase margin of Damerau, arXiv:2612.14663 Eq. (9), the estimate halves:
    -- 2 * 499800000 * 2 / 1000000 = 1999200000 / 1000000 = 9996/5:
    (6700 * 5 * 2499 = 8375 * 9996) ∧
    (8375 < 4 * 2499) ∧
    (110000 * 5 * 2499 = 137500 * 9996) ∧
    (137500 > 42 * 2499) ∧
    -- P_destab witnesses: high-Ki destabilizing (a=14,b=20,G=1 => 77801>0) vs
    -- low-Ki resonant stabilizing (a=1/10,b=6,G=1 -> scaled x10: a=1,b=60,G=10 => -386500<0):
    (pDestab 1 14 20 = 77801) ∧
    (pDestab 1 14 20 > 0) ∧
    (pDestab 10 1 60 = -386500) ∧
    (pDestab 10 1 60 < 0) := by
  decide

/- ============================================================================
   SECTION 4: Theorem 4 — Residual Loop-Phase Offset Identity & Pure-P Flip
   ============================================================================ -/

/-- Theorem 4a (polynomial identity over Int):
    At Ki = 0 with residual loop phase e^{-i*phi} = c - i*s, cleared sidebands
    im_p_c = -(dr + ws) - s*Kp*sc and im_m_c = -(dr - ws) - s*Kp*sc satisfy
    im_m_c^2 - im_p_c^2 = -4 * ws * (dr + s * Kp * sc) identically. -/
theorem thm4a_residual_phase_offset_identity (ws dr s Kp sc : Int) :
    let im_p := -(dr + ws) - s * Kp * sc
    let im_m := -(dr - ws) - s * Kp * sc
    im_m * im_m - im_p * im_p = -4 * ws * (dr + s * Kp * sc) := by
  grind

/-- Theorem 4b (no axioms): Exact Pythagorean unit-circle witnesses bracketing
    HALF SC pure-P phase-flip threshold s_crit(Kp=10) = -110/357:
    -5/13 < -110/357 < -20/101 with 12^2 + (-5)^2 = 13^2 and 99^2 + (-20)^2 = 101^2. -/
theorem thm4b_pythagorean_phase_flip_bracket :
    (12 * 12 + (-5) * (-5) = 13 * 13) ∧
    (99 * 99 + (-20) * (-20) = 101 * 101) ∧
    ((-5 : Int) * 357 < (-110) * 13) ∧
    ((-110 : Int) * 101 < (-20) * 357) := by
  decide

#print axioms thm1a_sideband_difference_identity
#print axioms thm1b_reduced_critical_gain_zero
#print axioms thm2a_resonant_gain_zeroes_sideband
#print axioms thm2b_quartic_destab_derivative_identity
#print axioms thm3_half_table1_sc_nc_and_delay_estimates
#print axioms thm4a_residual_phase_offset_identity
#print axioms thm4b_pythagorean_phase_flip_bracket

end PiFeedbackSidebands

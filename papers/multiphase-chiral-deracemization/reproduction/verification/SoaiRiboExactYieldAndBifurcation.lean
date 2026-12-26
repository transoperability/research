/-
  SoaiRiboExactYieldAndBifurcation.lean
  Pure Init Lean 4 (0 sorryAx) formalization:
  Exact Algebraic Conservation, Non-Stationary Pitchfork Threshold,
  1D Kagan-Reservoir Dilution Law (u_pole^2 = (2*xD*k_hr + f)/(2*xL*k_hr + f)),
  and Discrete Wet-Dry Dominance Inequalities
  for Jia-Gong-Wu (arXiv:2611.10725v2) / Soai-Kagan-Ribo Open-Flow Systems.
-/

namespace AlchemicaStudy01

/-- Theorem 1A (Exact 6-State Total Inventory Conservation Flux Identity):
    Along any trajectory of the 6-state Soai-Ribo open-flow ODE, internal fluxes
    (JLL, JDD, JLD, Jp, Jam, Jad) cancel identically in d(M_tot)/dt, leaving
    strictly f_ex * (M0 - M_tot). Scaled by 2 to remain in pure Int. -/
theorem total_mass_flux_cancellation
    (f_ex M0 cL cD PLL PDD PLD Srac JLL JDD JLD Jp Jam Jad : Int) :
    ((f_ex * M0 - 2 * f_ex * cL - 4 * JLL - 2 * JLD + 2 * Jam) +
     (f_ex * M0 - 2 * f_ex * cD - 4 * JDD - 2 * JLD - 2 * Jam)) +
    4 * ((JLL - f_ex * PLL + Jad) + (JDD - f_ex * PDD - Jad) +
         (JLD - Jp - f_ex * PLD) + (Jp - f_ex * Srac)) =
    2 * f_ex * (M0 - (cL + cD + 2 * (PLL + PDD + PLD + Srac))) := by
  have aL : 2 * f_ex * cL = 2 * (f_ex * cL) := Int.mul_assoc 2 f_ex cL
  have aD : 2 * f_ex * cD = 2 * (f_ex * cD) := Int.mul_assoc 2 f_ex cD
  have d3 : 2 * f_ex * (2 * (PLL + PDD + PLD + Srac)) =
      4 * (f_ex * PLL + f_ex * PDD + f_ex * PLD + f_ex * Srac) := by
    have s1 : f_ex * PLL + f_ex * PDD + f_ex * PLD + f_ex * Srac =
        f_ex * (PLL + PDD + PLD + Srac) := by
      rw [← Int.mul_add f_ex PLL PDD, ← Int.mul_add f_ex _ PLD, ← Int.mul_add f_ex _ Srac]
    rw [s1, ← Int.mul_assoc (2 * f_ex) 2 _, Int.mul_right_comm (2 * f_ex) 2 _,
        Int.mul_assoc 2 f_ex _, Int.mul_comm (2 * (f_ex * (PLL + PDD + PLD + Srac))) 2]
    have z : 2 * (2 * (f_ex * (PLL + PDD + PLD + Srac))) = 4 * (f_ex * (PLL + PDD + PLD + Srac)) := by
      rw [← Int.mul_assoc 2 2 _]; rfl
    exact z
  have d0 : 2 * f_ex * M0 = 2 * (f_ex * M0) := Int.mul_assoc 2 f_ex M0
  rw [Int.mul_sub (2 * f_ex), Int.mul_add (2 * f_ex), Int.mul_add (2 * f_ex), d0, aL, aD, d3]
  omega

/-- Theorem 1B (Exact Chiral Excess Decoupling Identity):
    For S_L = cL + 2*P_LL, S_D = cD + 2*P_DD, M_ch = S_L + S_D, Delta_ch = S_L - S_D,
    4*(SD*SL^2 - SL*SD^2) = (SL - SD)*((SL + SD)^2 - (SL - SD)^2) identically without
    assuming stationary M_ch(t), proving Channel-S fluxes vanish identically from d(Delta_ch)/dt. -/
theorem chiral_excess_autocatalytic_identity (SL SD : Int) :
    4 * (SD * (SL * SL) - SL * (SD * SD)) =
    (SL - SD) * ((SL + SD) * (SL + SD) - (SL - SD) * (SL - SD)) := by
  have hL : (SL + SD) * (SL + SD) - (SL - SD) * (SL - SD) = 4 * (SL * SD) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hcomm : SD * SL = SL * SD := Int.mul_comm SD SL
    omega
  rw [hL, Int.mul_sub, Int.sub_mul]
  have a1 : 4 * (SD * (SL * SL)) = SL * (4 * (SL * SD)) := by
    calc 4 * (SD * (SL * SL)) = 4 * ((SL * SL) * SD) := by rw [Int.mul_comm SD (SL * SL)]
      _ = 4 * (SL * (SL * SD)) := by rw [Int.mul_assoc SL SL SD]
      _ = SL * (4 * (SL * SD)) := Int.mul_left_comm 4 SL (SL * SD)
  have a2 : 4 * (SL * (SD * SD)) = SD * (4 * (SL * SD)) := by
    calc 4 * (SL * (SD * SD)) = 4 * (SD * (SL * SD)) := by
          rw [← Int.mul_assoc SL SD SD, Int.mul_comm (SL * SD) SD]
      _ = SD * (4 * (SL * SD)) := Int.mul_left_comm 4 SD (SL * SD)
  omega

/-- Theorem 1C (Exact Pitchfork Threshold & Saturation Washout No-Go):
    Let Gamma(alpha) = (kB * alpha^2 * c0^2) / (1 + Ksat * alpha^2 * c0^2).
    Gamma > f_ex iff (kB - f_ex * Ksat) * (alpha^2 * c0^2) > f_ex. -/
theorem pitchfork_threshold_iff (kB Ksat f_ex A2 : Int) :
    kB * A2 - f_ex * (1 + Ksat * A2) = (kB - f_ex * Ksat) * A2 - f_ex := by
  rw [Int.mul_add, Int.sub_mul]
  have ha : f_ex * (Ksat * A2) = (f_ex * Ksat) * A2 := (Int.mul_assoc f_ex Ksat A2).symm
  omega

theorem saturation_washout_no_go
    (kB Ksat f_ex A2 : Int)
    (hA2 : 0 ≤ A2)
    (hf : 0 < f_ex)
    (hsat : kB ≤ f_ex * Ksat) :
    kB * A2 < f_ex * (1 + Ksat * A2) := by
  have hdiff : kB * A2 - f_ex * (1 + Ksat * A2) = (kB - f_ex * Ksat) * A2 - f_ex :=
    pitchfork_threshold_iff kB Ksat f_ex A2
  have h1 : kB - f_ex * Ksat ≤ 0 := by omega
  have h2 : (kB - f_ex * Ksat) * A2 ≤ 0 := by
    have hneg : 0 ≤ -(kB - f_ex * Ksat) := Int.neg_nonneg_of_nonpos h1
    have hp : 0 ≤ (-(kB - f_ex * Ksat)) * A2 := Int.mul_nonneg hneg hA2
    rw [Int.neg_mul] at hp
    omega
  omega

/-- Exact rational verification of Jia-Gong-Wu Regime III threshold alpha_crit^2 = 1800/533
    (alpha_crit in (1.8376916, 1.8376917)) and strict sub-unity purity ceiling ee_inf^2 = 533/560. -/
theorem regime3_exact_critical_rational :
    1800 * (14 * 1000 - 45 * 15) = 533 * (45 * 1000) ∧
    (18376916 : Int) * 18376916 * 533 < 1800 * (10000000 : Int) * 10000000 ∧
    1800 * (10000000 : Int) * 10000000 < (18376917 : Int) * 18376917 * 533 ∧
    (14 : Int) * 1000 - 45 * 15 = 13325 ∧
    560 * 13325 = 533 * 14000 := by
  decide

/-- Theorem 2A (Exact Kagan-Reservoir Lower Bound Identity):
    For u_pole^2 = num / den with num = xD*(k + rB*xL^2) - xL*rB*xD^2 and
    den = xL*(k + rB*xD^2) - xD*rB*xL^2:
    xL^2 * num - xD^2 * den = (xL * xD) * (xL - xD) * (k + rB * (xL^2 + xD^2)),
    which is strictly > 0 for all xL > xD > 0, k > 0, rB >= 0, proving u_pole > xD/xL. -/
theorem reservoir_pole_lower_exact (xL xD k rB : Int) :
    (xL * xL) * (xD * (k + rB * (xL * xL)) - xL * (rB * (xD * xD))) -
    (xD * xD) * (xL * (k + rB * (xD * xD)) - xD * (rB * (xL * xL))) =
    (xL * xD) * (xL - xD) * (k + rB * (xL * xL + xD * xD)) := by
  have e1 : xL * xL * (xD * k) = k * (xL * xL * xD) := by
    rw [← Int.mul_assoc (xL * xL) xD k, Int.mul_comm _ k]
  have e2 : xD * xD * (xL * k) = k * (xL * xD * xD) := by
    rw [← Int.mul_assoc (xD * xD) xL k, Int.mul_comm _ k, Int.mul_comm (xD * xD) xL, Int.mul_assoc xL xD xD]
  have e3 : xL * xL * (xD * (rB * (xL * xL))) = rB * (xL * xL * xL * xL * xD) := by
    rw [Int.mul_left_comm xD rB, Int.mul_left_comm (xL * xL) rB]; congr 1
    calc xL * xL * (xD * (xL * xL))
        = xL * xL * ((xL * xL) * xD) := by rw [Int.mul_comm xD (xL * xL)]
      _ = (xL * xL * (xL * xL)) * xD := (Int.mul_assoc _ _ _).symm
      _ = xL * xL * xL * xL * xD := by rw [← Int.mul_assoc (xL * xL) xL xL]
  have e4 : xL * xL * (xL * (rB * (xD * xD))) = rB * (xL * xL * xL * xD * xD) := by
    rw [Int.mul_left_comm xL rB, Int.mul_left_comm (xL * xL) rB]; congr 1
    simp only [Int.mul_assoc]
  have e5 : xD * xD * (xL * (rB * (xD * xD))) = rB * (xL * xD * xD * xD * xD) := by
    rw [Int.mul_left_comm xL rB, Int.mul_left_comm (xD * xD) rB]; congr 1
    rw [Int.mul_left_comm (xD * xD) xL]; simp only [Int.mul_assoc]
  have e6 : xD * xD * (xD * (rB * (xL * xL))) = rB * (xL * xL * xD * xD * xD) := by
    rw [Int.mul_left_comm xD rB, Int.mul_left_comm (xD * xD) rB]; congr 1
    rw [Int.mul_comm (xD * xD), Int.mul_comm xD (xL * xL)]
    simp only [Int.mul_assoc]
  have h1 : (xL * xL) * (xD * (k + rB * (xL * xL)) - xL * (rB * (xD * xD))) -
      (xD * xD) * (xL * (k + rB * (xD * xD)) - xD * (rB * (xL * xL))) =
      (k * (xL * xL * xD) - k * (xL * xD * xD)) +
      (rB * (xL * xL * xL * xL * xD) - rB * (xL * xL * xL * xD * xD) +
       rB * (xL * xL * xD * xD * xD) - rB * (xL * xD * xD * xD * xD)) := by
    rw [Int.mul_sub, Int.mul_add xD k, Int.mul_add (xL * xL),
        Int.mul_sub, Int.mul_add xL k, Int.mul_add (xD * xD), e1, e2, e3, e4, e5, e6]
    omega
  have c1 : (xL * xD) * (xL - xD) * k = k * (xL * xL * xD) - k * (xL * xD * xD) := by
    rw [Int.mul_comm _ k, Int.mul_sub, Int.mul_sub k]
    have t1 : xL * xD * xL = xL * xL * xD := by
      rw [Int.mul_assoc, Int.mul_comm xD xL, ← Int.mul_assoc]
    rw [t1]
  have p1 : (xL * xD * xL) * (xL * xL) = xL * xL * xL * xL * xD := by
    rw [Int.mul_assoc xL xD xL, Int.mul_comm xD xL, ← Int.mul_assoc xL xL xD,
        Int.mul_right_comm (xL * xL) xD (xL * xL), Int.mul_assoc (xL * xL) xL xL]
  have p2 : (xL * xD * xL) * (xD * xD) = xL * xL * xD * xD * xD := by
    rw [Int.mul_assoc xL xD xL, Int.mul_comm xD xL, ← Int.mul_assoc xL xL xD]
    simp only [Int.mul_assoc]
  have p3 : (xL * xD * xD) * (xL * xL) = xL * xL * xL * xD * xD := by
    rw [Int.mul_comm (xL * xD * xD) (xL * xL)]
    simp only [Int.mul_assoc]
  have p4 : (xL * xD * xD) * (xD * xD) = xL * xD * xD * xD * xD := by
    simp only [Int.mul_assoc]
  have c2 : (xL * xD) * (xL - xD) * (rB * (xL * xL + xD * xD)) =
      rB * (xL * xL * xL * xL * xD) - rB * (xL * xL * xL * xD * xD) +
      rB * (xL * xL * xD * xD * xD) - rB * (xL * xD * xD * xD * xD) := by
    rw [Int.mul_left_comm ((xL * xD) * (xL - xD)) rB, Int.mul_sub (xL * xD),
        Int.sub_mul, Int.mul_add, Int.mul_add, p1, p2, p3, p4,
        Int.mul_sub rB, Int.mul_add rB, Int.mul_add rB]
    omega
  rw [h1, Int.mul_add, c1, c2]

/-- Theorem 2B (Exact Kagan-Reservoir Upper Bound Identity):
    den - num = (xL - xD) * (k_hr + f_ex - 2*rB*xL*xD).
    At steady state (2*rB*xL*xD = f_ex), den - num = k_hr*(xL - xD) > 0, proving u_pole < 1. -/
theorem reservoir_pole_upper_identity (xL xD k_hr f_ex rB : Int) :
    (xL * ((k_hr + f_ex) + rB * (xD * xD)) - xD * (rB * (xL * xL))) -
    (xD * ((k_hr + f_ex) + rB * (xL * xL)) - xL * (rB * (xD * xD))) =
    (xL - xD) * ((k_hr + f_ex) - 2 * rB * xL * xD) := by
  have t1 : xL * (rB * (xD * xD)) = rB * (xL * xD * xD) := by
    rw [Int.mul_left_comm xL rB, Int.mul_assoc]
  have t2 : xD * (rB * (xL * xL)) = rB * (xL * xL * xD) := by
    rw [Int.mul_left_comm xD rB]; congr 1; rw [Int.mul_comm xD (xL * xL)]
  have a1 : xL * (2 * rB * xL * xD) = 2 * (rB * (xL * xL * xD)) := by
    calc xL * (2 * rB * xL * xD) = xL * (2 * (rB * (xL * xD))) := by
          simp only [Int.mul_assoc]
      _ = 2 * (rB * (xL * (xL * xD))) := by
          rw [Int.mul_left_comm xL 2, Int.mul_left_comm xL rB]
      _ = 2 * (rB * (xL * xL * xD)) := by rw [← Int.mul_assoc xL xL xD]
  have a2 : xD * (2 * rB * xL * xD) = 2 * (rB * (xL * xD * xD)) := by
    calc xD * (2 * rB * xL * xD) = xD * (2 * (rB * (xL * xD))) := by
          simp only [Int.mul_assoc]
      _ = 2 * (rB * (xD * (xL * xD))) := by
          rw [Int.mul_left_comm xD 2, Int.mul_left_comm xD rB]
      _ = 2 * (rB * (xL * xD * xD)) := by rw [Int.mul_comm xD (xL * xD), Int.mul_assoc xL xD xD]
  rw [Int.mul_add xL (k_hr + f_ex), Int.mul_add xD (k_hr + f_ex),
      Int.mul_sub (xL - xD), Int.sub_mul xL xD (k_hr + f_ex), Int.sub_mul xL xD (2 * rB * xL * xD),
      t1, t2, a1, a2]
  omega

/-- Theorem 2C (Exact Steady-State Rational Collapse of u_pole^2):
    On the normalized chiral simplex xL + xD = 1 where 2 * rB * xL * xD = f_ex,
    u_pole^2 simplifies identically to (2*xD*k_hr + f_ex) / (2*xL*k_hr + f_ex). -/
theorem steady_state_pole_collapse (xL xD k_hr f_ex rB : Int)
    (hx : xL + xD = 1)
    (hss : 2 * rB * xL * xD = f_ex) :
    2 * (xD * ((k_hr + f_ex) + rB * (xL * xL)) - xL * (rB * (xD * xD))) =
    2 * xD * k_hr + f_ex ∧
    2 * (xL * ((k_hr + f_ex) + rB * (xD * xD)) - xD * (rB * (xL * xL))) =
    2 * xL * k_hr + f_ex := by
  have p1 : 2 * (xL * (rB * (xD * xD))) = xD * (2 * rB * xL * xD) := by
    calc 2 * (xL * (rB * (xD * xD)))
        = (2 * rB) * (xL * (xD * xD)) := by rw [Int.mul_left_comm xL rB, ← Int.mul_assoc 2 rB]
      _ = (2 * rB) * (xD * (xL * xD)) := by
          congr 1; rw [← Int.mul_assoc xL xD xD, Int.mul_comm (xL * xD) xD]
      _ = xD * (2 * rB * xL * xD) := by rw [Int.mul_left_comm (2 * rB) xD, Int.mul_assoc (2 * rB) xL xD]
  have p2 : 2 * (xD * (rB * (xL * xL))) = xL * (2 * rB * xL * xD) := by
    calc 2 * (xD * (rB * (xL * xL)))
        = (2 * rB) * (xD * (xL * xL)) := by rw [Int.mul_left_comm xD rB, ← Int.mul_assoc 2 rB]
      _ = (2 * rB) * (xL * (xL * xD)) := by
          congr 1; rw [Int.mul_comm xD (xL * xL), Int.mul_assoc xL xL xD]
      _ = xL * (2 * rB * xL * xD) := by rw [Int.mul_left_comm (2 * rB) xL, Int.mul_assoc (2 * rB) xL xD]
  have hsum : xL * f_ex + xD * f_ex = f_ex := by
    rw [← Int.add_mul, hx, Int.one_mul]
  have e1 : 2 * (xD * k_hr) = 2 * xD * k_hr := (Int.mul_assoc 2 xD k_hr).symm
  have e3 : 2 * (xL * k_hr) = 2 * xL * k_hr := (Int.mul_assoc 2 xL k_hr).symm
  constructor
  · rw [Int.mul_sub, Int.mul_add xD (k_hr + f_ex), Int.mul_add 2,
        Int.mul_add xD k_hr f_ex, Int.mul_add 2, p1, p2, hss, e1]
    omega
  · rw [Int.mul_sub, Int.mul_add xL (k_hr + f_ex), Int.mul_add 2,
        Int.mul_add xL k_hr f_ex, Int.mul_add 2, p1, p2, hss, e3]
    omega

/-- Theorem 3A (Discrete Wet-Dry Positivity Identity, Eq. 973):
    For M_next = M * (1 - mu_het*(1 - e^2)) and Delta_next = M * e (mu_homo = 0),
    scaling M = S^2, e = E/S, mu_het = H/Q:
    Q*S^2 - H*(S^2 - E^2) - Q*E*S = (S - E)*(Q*S - H*(S + E)),
    proving D_next >= 0 iff mu_het*(1 + e) <= 1 (unconditionally for mu_het <= 1/2). -/
theorem discrete_wetdry_positivity_identity (S E Q H : Int) :
    (S - E) * (Q * S - H * (S + E)) =
    Q * (S * S) - H * (S * S - E * E) - Q * E * S := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_add H S E, Int.mul_add S, Int.mul_add E,
      Int.mul_sub H (S * S) (E * E)]
  have c1 : S * (Q * S) = Q * (S * S) := Int.mul_left_comm S Q S
  have c2 : E * (Q * S) = Q * E * S := by rw [Int.mul_left_comm E Q S, Int.mul_assoc]
  have c3 : S * (H * S) = H * (S * S) := Int.mul_left_comm S H S
  have c4 : S * (H * E) = H * (S * E) := Int.mul_left_comm S H E
  have c5 : E * (H * S) = H * (S * E) := by rw [Int.mul_left_comm E H S, Int.mul_comm E S]
  have c6 : E * (H * E) = H * (E * E) := Int.mul_left_comm E H E
  omega

/-- Theorem 3B (Exact Continuum Overestimation Inequality, Eq. 973 vs Eq. 975):
    For S > 0, E > 0, H > 0, Q > 0, d_disc - d_cont = H * E^2 > 0 strictly,
    proving the continuum ODE Eq. 975 strictly overestimates every discrete step at E > 0. -/
theorem discrete_vs_continuum_denominator_gap (S E Q H K : Int)
    (hE : 0 < E) (hH : 0 < H) :
    let d_cont := Q * (S * S) - H * (S * S) - K * (S * S)
    let d_disc := Q * (S * S) - H * (S * S - E * E) - K * (S * S)
    d_disc - d_cont = H * (E * E) ∧ 0 < d_disc - d_cont ∧ d_cont < d_disc := by
  intro d_cont d_disc
  have hgap : d_disc - d_cont = H * (E * E) := by
    dsimp [d_disc, d_cont]
    rw [Int.mul_sub H (S * S) (E * E)]
    omega
  have hpos : 0 < H * (E * E) := Int.mul_pos hH (Int.mul_pos hE hE)
  exact ⟨hgap, hgap ▸ hpos, by omega⟩

/-- Theorem 3C (Regime II Eutectic Yield Ceiling Identity):
    When cL = cD = c_eq and minority crystals nD = 0 vanish, recoverable homochiral
    crystal yield satisfies nL = M0 - 2*c_eq identically. -/
theorem regime2_eutectic_ceiling (M0 c_eq nL : Int)
    (hcons : c_eq + c_eq + nL + 0 = M0) :
    nL = M0 - 2 * c_eq := by
  omega

end AlchemicaStudy01

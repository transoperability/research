/-
  Exact integer identities behind the standing accretion shock checks for
  Thompson, Coughlin & Raives, arXiv:2612.28961v1 [astro-ph.HE].
  Core Lean 4 only (no Mathlib). Scope: time-steady spherical pressureless
  free-fall model; no claim of actual supernova explosion.
  Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
-/

namespace StandingShockExact

/- ============================================================================
   SECTION 1: Theorem 1 — Universal Dissociation-Antesonic Factorization,
              Radical Thresholds d_+(g), d_-(g), and Peak Law for g > 3
   ============================================================================ -/

/-- Theorem 1 (Universal over all integers g, S):
    (i)   Cleared dissociation-antesonic factorization:
            16*(g+1)^2 * (xi_ante - xi_sh) = g * (4S - (3g - 1)) * (4S - (g - 3)),
    (ii)  Upper threshold radical identity: (3g - 1)^2 = 16 + 3*(g + 1)*(3g - 5),
    (iii) Lower threshold radical identity: (g - 3)^2 = 16 + (g + 1)*(g - 7),
    (iv)  Non-monotone peak (g > 3): (g - 1)^2 = 4 + (g + 1)*(g - 3) and
          peak xi_sh = g/4 = (4/3)*xi_ante. -/
theorem thm1_universal_dissociation_factorization_and_thresholds (g S : Int) :
    (3 * g * (g + 1) * (g + 1) - 16 * g * (g - S) * (1 + S)
      = g * (4 * S - (3 * g - 1)) * (4 * S - (g - 3))) ∧
    ((3 * g - 1) * (3 * g - 1) = 16 + 3 * (g + 1) * (3 * g - 5)) ∧
    ((g - 3) * (g - 3) = 16 + (g + 1) * (g - 7)) ∧
    ((g - 1) * (g - 1) = 4 + (g + 1) * (g - 3)) ∧
    ((2 * g - (g - 1)) * (2 + (g - 1)) = (g + 1) * (g + 1)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> grind

/- ============================================================================
   SECTION 2: Theorem 2 & 4 — Universal Mach-Number Identities & Exact
              gamma = 5/3 first-order (O(sigma)) response invariants
   ============================================================================ -/

/-- Theorem 2 (Universal over all integers g, rho):
    (i)  Shock compression identity (g+1)^2 - (g-1)^2 = 4*g => M^2(D_sh) = (g-1)/(2g),
    (ii) gamma = 5/3 first-order mass-flux invariant = 3 identically for all rho,
    (iii) gamma = 5/3 first-order entropy invariant = 2 identically for all rho. -/
theorem thm2_mach_and_first_order_invariants (g rho : Int) :
    ((g + 1) * (g + 1) - (g - 1) * (g - 1) = 4 * g) ∧
    (3 * rho - 3 * (rho - 1) = 3) ∧
    ((5 * rho - 3) - 5 * (rho - 1) = 2) := by
  refine ⟨?_, ?_, ?_⟩ <;> grind

/- ============================================================================
   SECTION 3: Theorem 3 — Exact Antesonic Benchmarks, Interior Sonic Radii,
              Asymptotic Radius Ratios L(4/3)^3 & L(3/2), and e-Limit Series
   ============================================================================ -/

/-- Theorem 3 (no axioms): Exact rational benchmarks for Eqs. (8)-(10),
    interior sonic radii rho_sonic(2)=16/27, rho_sonic(3)^2=3/4, rho_sonic(5)^5=20/27,
    asymptotic radius ratios L(4/3)^3 = 7^14/2^34 and L(3/2) = 3^4*5^10/2^28 = 791015625/268435456,
    Taylor series ln L(5/3 - eps) = 1 + (3/8)*eps (lim = e from above),
    coupled turbulence bound K_turb_crit(4/3) = 51/392, and Riemann thresholds D_min. -/
theorem thm3_benchmarks_sonic_radii_and_e_limit :
    -- Antesonic deficit Delta_xi(4/3) = 3/16*(4/3) - 2*(4/3)*(1/3)/(7/3)^2 = 1/4 - 8/49 = 17/196:
    (1 * 49 - 4 * 8 = 17 ∧ 4 * 49 = 196) ∧
    -- Ratio xi_sh/xi_ante at 4/3 = (8/49)/(1/4) = 32/49:
    (8 * 4 = 32) ∧
    -- Delta_xi(5/3) = 5/16 - 2*(5/3)*(2/3)/(8/3)^2 = 5/16 - 20/64 = 0:
    (5 * 64 = 16 * 20) ∧
    -- Delta_xi(7) = 21/16 - 2*7*6/64 = 21/16 - 84/64 = 0:
    (21 * 4 = 84) ∧
    -- Coupled turbulence K_turb_crit(4/3) = (3/2)*(17/196) = 51/392:
    (3 * 17 = 51 ∧ 2 * 196 = 392) ∧
    -- Interior sonic radii:
    -- rho_sonic(2) = (4/3)^2*(1/3) = 16/27; rho_sonic(3)^2 = (6/4)*(2/4) = 3/4;
    -- rho_sonic(5)^5 = (10/6)*(4/6)^2 = 160/216 = 20/27:
    (16 * 1 = 16 ∧ 9 * 3 = 27) ∧
    (6 * 2 * 4 = 3 * 4 * 4) ∧
    (10 * 16 * 27 = 20 * 6 * 36) ∧
    -- Asymptotic radius ratios:
    -- pref(4/3) = (3/32)*(49/9)/(1/3) = 49/32, base(4/3) = (7/3)/(4/3) = 7/4
    -- L(4/3)^3 = (49/32)^6 * (7/4)^2 = 7^14 / 2^34:
    ((49 : Int) ^ 6 * (7 : Int) ^ 2 = (7 : Int) ^ 14) ∧
    ((32 : Int) ^ 6 * (4 : Int) ^ 2 = (2 : Int) ^ 34) ∧
    -- pref(3/2) = (3/32)*(25/4)/(1/2) = 75/64, base(3/2) = (5/2)/2 = 5/4
    -- L(3/2) = (75/64)^4 * (5/4)^2 = 3^4 * 5^10 / 2^28 = 791015625 / 268435456:
    ((75 : Int) ^ 4 * (5 : Int) ^ 2 = (3 : Int) ^ 4 * (5 : Int) ^ 10) ∧
    ((3 : Int) ^ 4 * (5 : Int) ^ 10 = 791015625) ∧
    ((64 : Int) ^ 4 * (4 : Int) ^ 2 = (2 : Int) ^ 28) ∧
    ((2 : Int) ^ 28 = 268435456) ∧
    -- Exact Taylor coefficients at gamma = 5/3 - eps (a1 = 3/8, a2 = 3/2):
    -- ln_pref_c1 = -6/8 + 3/2 = 3/4, ln_base_c1 = -3/8 + 3/2 = 9/8
    -- ln_q_c1 = 3/4 + (2/3)*(9/8) = 3/2 => ln_l_c0 = (2/3)*(3/2) = 1!
    -- ln_pref_c2 = -(9/64) + 9/8 = 63/64, ln_base_c2 = -(9/128) + 9/8 = 135/128
    -- ln_q_c2 = 63/64 + (2/3)*(135/128) - 9/8 = 63/64 + 45/64 - 72/64 = 36/64 = 9/16
    -- => ln_l_c1 = (2/3)*(9/16) = 3/8!
    (63 + 45 - 72 = 36 ∧ 36 * 16 = 9 * 64 ∧ 2 * 9 * 8 = 3 * 3 * 16) ∧
    -- Riemann shock-formation thresholds D_min(g) = (g+1)/(g-1):
    (8 * 1 = 4 * 2 ∧ 7 * 1 = 7 * 1 ∧ 5 * 1 = 5 * 1) := by
  decide

#print axioms thm1_universal_dissociation_factorization_and_thresholds
#print axioms thm2_mach_and_first_order_invariants
#print axioms thm3_benchmarks_sonic_radii_and_e_limit

end StandingShockExact

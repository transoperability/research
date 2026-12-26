/-
  Integer identities and rational instances for the model of
  Krishnan, Parthasarathy, Seshaiyer, arXiv:2612.12998v1.
  Lean 4 core only, no sorry, no native_decide.
  Scope: polynomial identities, and sign or arithmetic checks at Table 3 values.
  The equilibrium branch, the Jacobian and the crossing itself are not formalised here.
-/

namespace BioaugmentationHopf

/-! ### Part 1. Universal Euler Elasticity Conservation Laws & Uptake-Gap Identity (Theorem 1) -/

/-- Cleared-denominator Euler elasticity laws (L1a, L1b, L2, L3, L4) over `Int`.
    With `R0 = RP + RC`, `A = gamma + mu + delta`, `G1 = eta * S0 + dP`, and
    cleared weight scaling `(wP, wC) -> (RP, RC)` and `theta -> eta * S0 / G1`:
    - L1a/L1b: `RP + RC = R0`
    - L2 (cleared by `G1 * R0`): `-(eta*S0)*RP - dP*RP - G1*RC = -G1*R0`
    - L3 (cleared by `A * R0`): `-gamma*R0 + (A*RC - mu*R0) - delta*R0 = -A*RP`
    - L4 (host-sink duality, cleared by `G1 * R0`): `(dP*RP + G1*RC) - (-(eta*S0)*RP) = G1*R0`
    - Uptake-gap identity (cleared by `G1 * dP`): `G1*N - dP*N = (eta*S0)*N`. -/
theorem thm1_universal_euler_elasticity_conservation
    (RP RC gamma mu delta eta S0 dP N : Int) :
    let R0 := RP + RC
    let A := gamma + mu + delta
    let G1 := eta * S0 + dP
    (-(eta * S0) * RP + (-(dP * RP)) + (-(G1 * RC)) = -(G1 * R0)) ∧
    (-(gamma * R0) + (A * RC - mu * R0) + (-(delta * R0)) = -(A * RP)) ∧
    ((dP * RP + G1 * RC) - (-(eta * S0) * RP) = G1 * R0) ∧
    (G1 * N - dP * N = (eta * S0) * N) := by
  grind

/-! ### Part 2. Universal 3x3 DFE Positive Hurwitz Decomposition & 5D Hopf Identity (Theorem 4) -/

/-- Exact 3x3 DFE infection-block Hurwitz decomposition (Theorem 4a):
      c1 = A + G1 + dC,
      c2 = A*G1*(1 - RP) + A*dC*(1 - RC) + G1*dC,
      c3 = A*G1*dC*(1 - RP - RC)
    satisfies `c1*c2 - c3 = A*G1*(A+G1)*(1-RP) + A*dC*(A+dC)*(1-RC) + G1*dC*(G1+dC) + 2*A*G1*dC`
    identically over `Int`, proving `H2 > 0` whenever `A, G1, dC > 0` and `RP <= 1, RC <= 1`. -/
theorem thm2a_3x3_dfe_positive_hurwitz_decomposition
    (A G1 dC RP RC : Int) :
    let c1 := A + G1 + dC
    let c2 := A * G1 * (1 - RP) + A * dC * (1 - RC) + G1 * dC
    let c3 := A * G1 * dC * (1 - RP - RC)
    c1 * c2 - c3 =
      A * G1 * (A + G1) * (1 - RP) +
      A * dC * (A + dC) * (1 - RC) +
      G1 * dC * (G1 + dC) +
      2 * A * G1 * dC := by
  grind

/-- Exact 4x4 Hurwitz determinant for a degree-5 monic polynomial
      `xi^5 + a1*xi^4 + a2*xi^3 + a3*xi^2 + a4*xi + a5`:
    - `H4_det = det([[a1,a3,a5,0],[1,a2,a4,0],[0,a1,a3,a5],[0,1,a2,a4]])`
      equals `(a1*a2 - a3)*(a3*a4 - a2*a5) - (a1*a4 - a5)^2` identically.
    - Pure-imaginary Hopf frequency identity (cleared by `H2^2`, with `H2 = a1*a2 - a3`
      and `w^2 = (a1*a4 - a5)/H2`):
      `(a1*a4 - a5)^2 - a2*H2*(a1*a4 - a5) + a4*H2^2 + H4 = 0` identically over `Int`. -/
def det3 (b00 b01 b02 b10 b11 b12 b20 b21 b22 : Int) : Int :=
  b00 * (b11 * b22 - b12 * b21) -
  b01 * (b10 * b22 - b12 * b20) +
  b02 * (b10 * b21 - b11 * b20)

def hurwitz4Det (a1 a2 a3 a4 a5 : Int) : Int :=
  a4 * det3 a1 a3 a5 1 a2 a4 0 a1 a3 -
  a5 * det3 a1 a3 a5 1 a2 a4 0 1 a2

theorem thm2b_5d_hurwitz4_and_hopf_frequency_identity
    (a1 a2 a3 a4 a5 : Int) :
    let H2 := a1 * a2 - a3
    let H4 := H2 * (a3 * a4 - a2 * a5) - (a1 * a4 - a5) * (a1 * a4 - a5)
    hurwitz4Det a1 a2 a3 a4 a5 = H4 ∧
    ((a1 * a4 - a5) * (a1 * a4 - a5) -
      a2 * H2 * (a1 * a4 - a5) +
      a4 * H2 * H2 + H4 = 0) := by
  unfold hurwitz4Det det3
  grind

/-! ### Part 3. Exact Table-3 Critical Dosing Quadratic & 10^-10 Bracket (Theorem 2) -/

/-- Cleared critical dosing quadratic at Table 3 baseline:
      `Qu(u) = 31200 * u^2 - 47100 * u + 16367`
    Evaluated at rational `p / q` cleared by `q^2`: `31200*p^2 - 47100*p*q + 16367*q^2`. -/
def QuCleared (p q : Int) : Int :=
  31200 * p * p - 47100 * p * q + 16367 * q * q

theorem thm3_critical_dosing_quadratic_and_10m10_bracket :
    (47100 * 47100 - 4 * 31200 * 16367 : Int) = 175808400 ∧
    (400 * 439521 : Int) = 175808400 ∧
    QuCleared 0 1 = 16367 ∧
    QuCleared 0 1 > 0 ∧
    QuCleared 19 20 < 0 ∧
    QuCleared 5423192948 10000000000 > 0 ∧
    QuCleared 5423192949 10000000000 < 0 := by
  decide

/-! ### Part 4. Zero-Axiom Table-3 & Table-6 Exact Rational Benchmarks -/

theorem thm4_zero_axiom_table3_table6_benchmarks :
    -- RP = 475/638, RC = 285/11 => R0 = 17005/638
    (475 + 285 * 58 : Int) = 17005 ∧
    (11 * 58 : Int) = 638 ∧
    -- R0_tilde = RP0 + RC = 475/11 + 285/11 = 760/11
    (475 + 285 : Int) = 760 ∧
    -- Uptake-gap: R0_tilde - R0 = 760/11 - 17005/638 = 27075/638 = (57/58)*(475/11)
    (760 * 58 - 17005 : Int) = 27075 ∧
    (57 * 475 : Int) = 27075 ∧
    -- Pollutant saturation ceiling bP/(A*eb) = (1/2)/((11/20)*(6/5)) = 25/33 < 1
    (25 < 33) ∧
    -- kappa = 3/100 => R0 = (3/100)*(17005/638) = 10203/12760 < 1
    (3 * 17005 : Int) = 51015 ∧
    (5 * 10203 : Int) = 51015 ∧
    (5 * 12760 : Int) = 63800 ∧
    (100 * 638 : Int) = 63800 ∧
    (10203 < 12760) := by
  decide

#print axioms thm1_universal_euler_elasticity_conservation
#print axioms thm2a_3x3_dfe_positive_hurwitz_decomposition
#print axioms thm2b_5d_hurwitz4_and_hopf_frequency_identity
#print axioms thm3_critical_dosing_quadratic_and_10m10_bracket
#print axioms thm4_zero_axiom_table3_table6_benchmarks

end BioaugmentationHopf

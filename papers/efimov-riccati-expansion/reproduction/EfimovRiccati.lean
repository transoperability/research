/-
  Leading-logarithm polynomials of the Efimov threshold expansion,
  arXiv:2612.35019v1 (Z. Wang), Eqs. (S37)-(S38).
  Core Lean 4 only (no Mathlib).
  Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
-/

namespace EfimovRiccati

/- ============================================================================
   SECTION 1: Cleared Integer Riccati Polynomials g_1..g_7 & Universal Recurrence
   ============================================================================ -/

def g1 (_ : Int) : Int := 1
def g2 (_ : Int) : Int := 1
def g3s (v : Int) : Int := 2 + 6 * v                         -- 3 * g_3(v)
def g4s (v : Int) : Int := 1 + 12 * v                        -- 3 * g_4(v)
def g5s (v : Int) : Int := 2 + 66 * v + 72 * v * v           -- 15 * g_5(v)
def g6s (v : Int) : Int := 2 + 156 * v + 612 * v * v         -- 45 * g_6(v)
def g7s (v : Int) : Int := 4 + 684 * v + 6480 * v * v + 3672 * v * v * v -- 315 * g_7(v)

/-- Theorem 1 (Universal over all integers v):
    Cleared Riccati ODE recurrence (n+1)*g_{n+1} = 2*g_n + 6*v * sum_{k=1}^{n-1} g_k*g_{n-k}
    holds identically for n = 1..6 across ALL v : Int. -/
theorem thm1_universal_riccati_recurrence_g1_to_g7 (v : Int) :
    -- n=1: 2*g2 = 2*g1
    (2 * g2 v = 2 * g1 v) ∧
    -- n=2: 3*g3 = 2*g2 + 6*v*(g1*g1)
    (g3s v = 2 * g2 v + 6 * v * (g1 v * g1 v)) ∧
    -- n=3: 4*(3*g4) = 2*(3*g3) + 6*v*3*(g1*g2 + g2*g1)
    (4 * g4s v = 2 * g3s v + 18 * v * (g1 v * g2 v + g2 v * g1 v)) ∧
    -- n=4: 5*(15*g5) = 5*(2*(3*g4)) + 6*v*5*(g1*(3*g3) + 3*g2*g2 + (3*g3)*g1)
    (5 * g5s v = 10 * g4s v + 30 * v * (g1 v * g3s v + 3 * g2 v * g2 v + g3s v * g1 v)) ∧
    -- n=5: 6*(45*g6) = 3*(2*(15*g5)) + 6*v*15*(g1*(3*g4) + g2*(3*g3) + (3*g3)*g2 + (3*g4)*g1)
    (6 * g6s v = 6 * g5s v + 90 * v * (g1 v * g4s v + g2 v * g3s v + g3s v * g2 v + g4s v * g1 v)) ∧
    -- n=6: 7*(315*g7) = 7*(2*(45*g6)) + 6*v*(21*g1*(15*g5) + 105*g2*(3*g4) + 35*(3*g3)*(3*g3) + 105*(3*g4)*g2 + 21*(15*g5)*g1)
    (7 * g7s v = 14 * g6s v + 6 * v * (
      21 * g1 v * g5s v + 105 * g2 v * g4s v + 35 * g3s v * g3s v
      + 105 * g4s v * g2 v + 21 * g5s v * g1 v)) := by
  unfold g1 g2 g3s g4s g5s g6s g7s
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind

/- ============================================================================
   SECTION 2: Theorem 2 — Universal Parameter-Free Algebraic Syzygies
              Eliminating v Across g_4, g_5, g_6, g_7 in Terms of g_3
   ============================================================================ -/

/-- Theorem 2 (Universal over all integers v):
    Four exact algebraic syzygies eliminating v identically:
      - g_4 = 2*g_3 - 1,
      - 5*g_5 = 6*g_3^2 + 3*g_3 - 4,
      - 5*g_6 = 17*g_3^2 - 14*g_3 + 2,
      - 35*g_7 = 51*g_3^3 + 78*g_3^2 - 134*g_3 + 40. -/
theorem thm2_universal_syzygies_g4_to_g7 (v : Int) :
    let u := g3s v -- u = 3 * g_3(v)
    (g4s v = 2 * u - 3) ∧
    (3 * g5s v = 6 * u * u + 9 * u - 36) ∧
    (g6s v = 17 * u * u - 42 * u + 18) ∧
    (3 * g7s v = 51 * u * u * u + 234 * u * u - 1206 * u + 1080) := by
  unfold g3s g4s g5s g6s g7s
  refine ⟨?_, ?_, ?_, ?_⟩ <;> grind

/- ============================================================================
   SECTION 3: Theorem 3 & 4 — Boundary Regimes, Tangent-Number Leading
              Coefficients, Contact-Width Ratio Law, & Exact Constant Brackets
   ============================================================================ -/

/-- Theorem 3a (arithmetic step for Eqs. (65)-(66)):
    8 * n * (n - 1) = (4 * n) * (2 * (n - 1)) for all n: the arithmetic step behind
    the ratio 4n(-1)^(n+1) of Eqs. (65)-(66) of the source paper. -/
theorem thm3a_universal_contact_width_ratio (n : Int) :
    8 * n * (n - 1) = (4 * n) * (2 * (n - 1)) := by
  grind

/-- Theorem 3b (no axioms): Cleared-denominator checks for the parabolic
    boundary g_n(1/6) = 1 (n = 3..7), v = 1/3 checkpoints g_3, g_4, g_5
    (4/3, 5/3, 32/15), tangent-number leading coefficients
    LC_v(g_n) = 6^floor((n-1)/2) * T_{floor(n/2)+1} / n! (n = 3..8),
    and the sqrt(3) rational bracket. -/
theorem thm3b_boundaries_tangent_lc_and_brackets :
    -- Parabolic boundary v = 1/6 (scaled by 6^deg):
    (2 * 6 + 6 * 1 = 3 * 6) ∧
    (1 * 6 + 12 * 1 = 3 * 6) ∧
    (2 * 36 + 66 * 6 + 72 * 1 = 15 * 36) ∧
    (2 * 36 + 156 * 6 + 612 * 1 = 45 * 36) ∧
    (4 * 216 + 684 * 36 + 6480 * 6 + 3672 * 1 = 315 * 216) ∧
    -- v = 1/3 checkpoints: g_3(1/3)=4/3, g_4(1/3)=5/3, g_5(1/3)=32/15:
    (2 * 3 + 6 * 1 = 3 * 4) ∧
    (1 * 3 + 12 * 1 = 3 * 5) ∧
    (2 * 9 + 66 * 3 + 72 * 1 = 9 * 32) ∧
    -- Tangent-number leading coefficients LC_v(g_n) = 6^floor((n-1)/2)*T_{floor(n/2)+1}/n!:
    -- n=3: 2 = 6^1 * 2 / 6; n=4: 4 = 6^1 * 16 / 24; n=5: 24/5 = 6^2 * 16 / 120;
    -- n=6: 68/5 = 6^2 * 272 / 720; n=7: 408/35 = 6^3 * 272 / 5040; n=8: 1488/35 = 6^3 * 7936 / 40320:
    (2 * 6 = 6 * 2) ∧
    (4 * 24 = 6 * 16) ∧
    (24 * 120 = 5 * 36 * 16) ∧
    (68 * 720 = 5 * 36 * 272) ∧
    (408 * 5040 = 35 * 216 * 272) ∧
    (1488 * 40320 = 35 * 216 * 7936) ∧
    -- Exact sqrt(3) rational bracket (1732050807/10^9)^2 < 3 < (1732050808/10^9)^2:
    ((1732050807 : Int) * 1732050807 < 3 * (1000000000 : Int) * 1000000000) ∧
    (3 * (1000000000 : Int) * 1000000000 < (1732050808 : Int) * 1732050808) := by
  decide

#print axioms thm1_universal_riccati_recurrence_g1_to_g7
#print axioms thm2_universal_syzygies_g4_to_g7
#print axioms thm3a_universal_contact_width_ratio
#print axioms thm3b_boundaries_tangent_lc_and_brackets

end EfimovRiccati

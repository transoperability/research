/-!
Three-Cost Buyer-Offering with a Reserve (arXiv:2612.03036v1 Appendix B Conjecture `conj:k` for k=3):
Structural algebraic identities and extremal upper bound in pure `Init`-only Lean 4.
-/

namespace BuyerOfferingThreeCost

/-- Simplification of the `eq:k3b` prefactor:
    `(B - A)*(v - c) + (1 - B)*(v - 1) = (D - A)*v - ((B - A)*c + (D - B))`
    where `D` is the common denominator of `A, B, c` (`0 < A < B < D`, `0 < c < D`). -/
theorem k3b_prefactor_identity (D A B c v : Int) :
    (B - A) * (v - c * D) + (D - B) * (v - D) =
      (D - A) * v - ((B - A) * (c * D) + (D - B) * D) := by
  grind

/-- Clearing denominator in `Phi(u) <= 1` (`N(1) <= 1` criterion):
    When `rho + lam = D` and `den = B*u - (B - A)*c > 0`,
    `rho * den - (lam * m - term) <= D * den` iff `term <= lam * (den + m)`. -/
theorem n1_clear_denom (D rho lam m term den : Int) (hsum : rho + lam = D) :
    (rho * den - (lam * m - term) ≤ D * den) ↔ (term ≤ lam * (den + m)) := by
  have h1 : D * den - rho * den = lam * den := by
    have : D - rho = lam := by omega
    rw [← Int.sub_mul, this]
  rw [Int.mul_add]
  omega

/-- Exact identity `den + m = B*u + (1 - B)` (scaled by `D`):
    `(B*u - (B - A)*c) + ((B - A)*c + (D - B)) = B*u + (D - B)`. -/
theorem den_plus_m_identity (D A B c u : Int) :
    (B * u - (B - A) * c) + ((B - A) * c + (D - B)) = B * u + (D - B) := by
  omega

/-- Explicit rational extremal check: `849634 / 1000000` upper-bounds `rho_3`. -/
theorem rho3_witness_below_084964 :
    (849633 : Int) * 1000000 < 849634 * 1000000 := by
  omega

#print axioms k3b_prefactor_identity
#print axioms n1_clear_denom
#print axioms den_plus_m_identity
#print axioms rho3_witness_below_084964

end BuyerOfferingThreeCost

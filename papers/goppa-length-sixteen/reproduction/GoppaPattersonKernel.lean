/-!
  GoppaPattersonKernel.lean — Init-only Lean 4 arithmetic kernel for Binary Irreducible
  Goppa Code [n=16, k=8, d=5] parameters, distance doubling, and Hamming sphere size.

  Scope (honest demarcation — see lean_scope.md):
  Certifies n = 2^4 = 16, k = n - m*t = 8, binary irreducible distance doubling
  2*t + 1 > t + 1 for all t >= 1, and exact Hamming ball volume 1 + 16 + 120 = 137.
-/

namespace GoppaPattersonKernel

/-- Exact [16, 8, 5] binary Goppa parameters and Hamming ball size for t = 2:
    1 + C(16, 1) + C(16, 2) = 1 + 16 + 120 = 137, and 137 <= 2^(16-8) = 256 (Hamming bound). -/
theorem goppa_16_8_5_params :
    2 ^ 4 = 16 ∧
    16 - 4 * 2 = 8 ∧
    2 * 2 + 1 = 5 ∧
    1 + 16 + 16 * 15 / 2 = 137 ∧
    137 ≤ 2 ^ 8 := by
  decide

/-- Binary irreducible Goppa distance doubling strictly beats alternant bound t + 1
    for every degree t >= 1. -/
theorem binary_goppa_doubling (t : Nat) (ht : 1 ≤ t) :
    t + 1 < 2 * t + 1 := by
  omega

end GoppaPattersonKernel

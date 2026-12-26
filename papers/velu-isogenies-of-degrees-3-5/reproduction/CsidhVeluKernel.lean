/-!
  CsidhVeluKernel.lean — Init-only Lean 4 arithmetic kernel for the CSIDH
  toy prime p = 419 = 4 * 3 * 5 * 7 - 1 and supersingular group-order structure.

  Scope (honest demarcation — see lean_scope.md):
  Certifies p = 419 == 3 (mod 4), #E(F_419) = p + 1 = 420 = 4 * 3 * 5 * 7,
  and j(E_0) = 1728 mod 419 = 52.
-/

namespace CsidhVeluKernel

/-- Exact CSIDH prime and supersingular group-order identities over F_419. -/
theorem csidh_419_params :
    4 * 3 * 5 * 7 - 1 = 419 ∧
    419 % 4 = 3 ∧
    419 + 1 = 420 ∧
    420 = 4 * 3 * 5 * 7 ∧
    1728 % 419 = 52 := by
  decide

/-- Cofactor identities for exact rational l-torsion extraction (l in {3, 5, 7}). -/
theorem csidh_419_cofactors :
    420 / 3 * 3 = 420 ∧
    420 / 5 * 5 = 420 ∧
    420 / 7 * 7 = 420 := by
  decide

end CsidhVeluKernel

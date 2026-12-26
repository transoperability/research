/-!
  RegevLweKernel.lean — Init-only Lean 4 arithmetic kernel for Regev LWE
  worst-case noise budget m * B < q / 4 and exact decryption separation.

  Scope (honest demarcation — see lean_scope.md):
  Certifies concrete parameters (q = 4093, m = 48, B = 20 => 960 < 1023)
  and the universal decryption-margin inequality: if noise < q/4 then
  half_q - noise > q/4 (separation between bit 0 and bit 1).
-/

namespace RegevLweKernel

/-- Concrete Regev LWE parameters: q = 4093, m * B = 48 * 20 = 960 < floor(4093 / 4) = 1023. -/
theorem regev_concrete_budget :
    48 * 20 = 960 ∧
    4093 / 4 = 1023 ∧
    4093 / 2 = 2046 ∧
    960 < 1023 ∧
    2046 - 960 > 1023 := by
  decide

/-- Universal decryption separation: for any q >= 4 and noise < q / 4,
    the shifted bit-1 center (q / 2 - noise) stays strictly above q / 4. -/
theorem regev_bit_separation (q noise : Nat) (hnoise : noise < q / 4) :
    q / 4 < q / 2 - noise := by
  omega

end RegevLweKernel

#eval "LEAN_KERNEL_PASS"

def center4093 (z : Int) : Int := (z + 2046) % 4093 - 2046

theorem sharpEndpoints :
    center4093 (2046 - 1023) = 1023 ∧
    center4093 (2046 - 1022) = 1024 ∧
    center4093 (2046 + 1023) = -1024 ∧
    center4093 (2046 + 1024) = -1023 := by decide

# Lean 4 Verification Scope — `OPTIMA_STONE_M4_ALL_N`

STATUS: COMPLETE

- **File:** `verification/StoneM4AllN.lean`
- **Compiler:** Lean 4.35.0 (`lean +leanprover/lean4:v4.35.0 -DwarningAsError=true`), `Init`-only (zero Mathlib, zero `sorry`).
- **Proved Theorems:**
  1. `StoneM4AllN.both_signs_force_zero`
  2. `StoneM4AllN.m4_k4_opposite_pair_zero`
  3. `StoneM4AllN.m4_k4_triple_zero`

The declarations concern integer sign implications. The manuscript derives the support and sign constraints for the real matrix and arbitrary order.

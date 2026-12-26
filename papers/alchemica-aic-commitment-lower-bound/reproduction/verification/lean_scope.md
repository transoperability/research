# Lean 4 Verification Scope — `ALCHEMICA_AIC_COMMITMENT_LOWER_BOUND`

The four declarations below were replayed.

- **File:** `verification/AicCommitmentLowerBound.lean`
- **Compiler:** Lean 4 (`lean -DwarningAsError=true`), `Init`-only (zero Mathlib, zero `sorry`).
- **Proved Theorems:**
  1. `AicCommitmentLowerBound.annihilation_nonpos` (axioms: `[propext, Quot.sound]`)
  2. `AicCommitmentLowerBound.aic_linear_drift_bound` (axioms: `[propext, Quot.sound]`)
  3. `AicCommitmentLowerBound.mark_counting_cascade_bound` (axioms: `[propext]`)
  4. `AicCommitmentLowerBound.geometric_excursion_lower_bound` (axioms: none)

The continuous-time mark and excursion arguments, including the bound obtained by splitting departure rates, are proved in the paper. The Lean file checks only the stated natural-number inequalities and implications.

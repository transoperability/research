# Lean 4 Formalization Scope (`lean_scope.md`)

STATUS: COMPLETE

- **File:** `verification/ShiftTransferTheorem.lean` (Init-only, zero Mathlib, zero `sorry`, `sha256: 56ee2dca933cb477…`).
- **What IS formally proved in Lean 4 (Arithmetic & Transfer Inequalities):**
  1. `seventeen_ninths_gt_seven_fourths` (`17/9 > 7/4`) and `seventeen_ninths_lt_two` (`17/9 < 2`) (no axioms).
  2. `line_3_n_beats_seven_fourths_all_ge_266` ($\forall n \ge 266, \frac{68(n-7)}{36n+487} > \frac{7}{4}$) and sharp boundary `line_3_265_le_seven_fourths`.
  3. `transfer_fraction_identity` and `abstract_window_transfer_gt` (general denominator-cleared window-transfer implication).
  4. `circle_window_misses_W` ($\forall n \ge W + 1, W < n$, certifying no wrap-around on $\{0, \dots, W-1\} \subset \mathbb{Z}_n$).
- **What is verified by pure Python (`verification/verify_shift_transfer_exact.py`, NOT in Lean 4):**
  - First-principles Shannon inequality validation, dual feasibility $A^\top y \le e_0$, exact rational sums (`17/9`, `7/4`, `739/36`, `45/2`), sliding-window telescoping argument, and `3/3` callable negative controls.

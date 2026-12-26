# Lean 4 Formalization Scope (`lean_scope.md`)

STATUS: VERIFIED_RC0

- **File:** `verification/Optimal4BitPareto.lean` (Init-only, zero Mathlib, zero `sorry`).
- **Lean Replay Results:**
 - `independent replay` (`2026-12-06`): `lean -DwarningAsError=true` -> **`rc=0`**, `0` warnings, `0` `sorryAx`.
 - (independent review, `2026-12-06`): independent local replay **`rc=0`**, `0.77s`, `0` `sorryAx`.
- **What IS formally proved in Lean 4 (and scope notes per audit):**
 - `optimal_4bit_tier_partition`: exact `2 + 2 + 4 + 4 + 4 = 16` class partition (`8` Tier-3 vs `8` Tier-1/2).
 - `deg3_forces_mc_five`: `dimQ3 = 4 -> 1 + dimQ3 = 5` (`[propext, Quot.sound]`).
 - `pareto_non_dominance_three_tiers`: verifies the exact 3-tier numeric tuple relations `(6 < 10 ∧ 4 < 8 ∧ 4 < 5) ∧ (10 < 16 ∧ 3 < 4)` (recording that Tier-2 has `MC_LB = 4 < 5` while Tier-3 has strictly better `BU = 6 < 10` and `DLU = 4 < 8`).
 - `boomerang_and_dlct_gap`: proves `16 / 6 > 7 / 3` (`16 * 3 > 6 * 7`) as a clean rational lower bound on the `2.66x` (`16/6`) boomerang gap.
- **What is verified by pure Python (`verification/verify_sbox_16classes_pareto.py`), NOT in Lean:**
 - Exact `DU, LU, BU, DLU, min_deg, max_deg, dim_Q3, MC_LB` across all 16 classes, pairwise affine inequivalence (`|GL(4,2)| = 20,160`), real cipher mappings (`PRESENT/RECTANGLE/MIDORI-Sb0 -> G1`, `SKINNY-4 -> G8`, `PRINCE -> G13`), and `3/3` callable `NEGCTRL`s (`PASS`, independently replayed by in `22.2s`, `160/160` metrics matched).

# Lean 4.35.0 Scope — `MATHEMATICA_HADAMARD_MAXDET_3MOD4_0579`

- **File:** `certificates/HadamardMaxDet3Mod4_0579.lean`
- **SHA-256:** `42208a27c358fb08331729378ec2c703d95f09ec3883459aeeda2aabc7021613`
- **Independent Compilation (independent replay):**
 `"$HOME/.elan/bin/lean" -DwarningAsError=true certificates/HadamardMaxDet3Mod4_0579.lean` → `rc=0`, `2.4s`, `0 sorry`, no `native_decide`.
- **Verified Declarations & Axioms:**
 1. `.HadamardMaxDet0579.omega_1step_amp_const_gt_05795` — **0 axioms** (`decide`)
 2. `.HadamardMaxDet0579.omega_1step_beats_0544_by_6_5_pct` — **0 axioms** (`decide`)
 3. `.HadamardMaxDet0579.omega_1step_beats_browne_by_20_2_pct` — **0 axioms** (`decide`)
 4. `.HadamardMaxDet0579.n27_witness_beats_prior` — **0 axioms** (`decide`)
 5. `.HadamardMaxDet0579.ew_row_col_norm_cleared` — `[propext, Quot.sound]` (`omega`)
- **Outside Lean (Verified in Python / Analytic Prose):**
 - Exact integer Bareiss determinants and rational Schur complements for `n = 7..43` are verified by `verification/verify_hadamard_1step_amp_0579_20261206.py`.
 - The folded-normal asymptotic convergence of 1-step alternating-sign amplification ($\alpha_1 \approx 0.850076$) is established analytically in `paper/main.tex` (Section 3) and empirically confirmed on `H_32..H_128` (`0.85002` at `H_128`).
- **STATUS:** `COMPLETE`

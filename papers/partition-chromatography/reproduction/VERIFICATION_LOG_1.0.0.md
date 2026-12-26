# Verification Log — Partition Chromatography Bounds (1.0.0)

- **Verifier Script**: `verify_bounds.py` (pure Python 3.9+ standard library `fractions.Fraction`, zero floats, zero `assert`, zero `/`, zero `eval`/`exec`)
- **Mode 1 (`python3 -I -B verify_bounds.py`)**:
```text
PASS: G1_vandeemter_equal_H
PASS: G1_reciprocal_product
PASS: G1_exact_excess
PASS: G2_penalty_duality
PASS: G2_linear_asymmetry
PASS: G3_purnell_values
PASS: G3_purnell_deficit
PASS: G4_phi_cubic_identity_and_k_star_2
PASS: G5_martin_synge_binomial_narrowing
PASS: G6_golay_11x_ceiling_and_floor
PASS: G7_golay_strict_monotonicity
PASS: G8_positivity_audit
PASS: G9_c1_discrete_winner_n2
PASS: G10_integral_9C_over_4_recovery
PASS: G11_500C_sweep_candidates_88456
PASS: G12_ast_hygiene
ALL 12 GATES PASSED (exact rational arithmetic; C_count=500, candidates=88456)
```
- **Mode 2 (`python3 -I -B -O verify_bounds.py`)**:
```text
PASS: G1_vandeemter_equal_H
PASS: G1_reciprocal_product
PASS: G1_exact_excess
PASS: G2_penalty_duality
PASS: G2_linear_asymmetry
PASS: G3_purnell_values
PASS: G3_purnell_deficit
PASS: G4_phi_cubic_identity_and_k_star_2
PASS: G5_martin_synge_binomial_narrowing
PASS: G6_golay_11x_ceiling_and_floor
PASS: G7_golay_strict_monotonicity
PASS: G8_positivity_audit
PASS: G9_c1_discrete_winner_n2
PASS: G10_integral_9C_over_4_recovery
PASS: G11_500C_sweep_candidates_88456
PASS: G12_ast_hygiene
ALL 12 GATES PASSED (exact rational arithmetic; C_count=500, candidates=88456)
```

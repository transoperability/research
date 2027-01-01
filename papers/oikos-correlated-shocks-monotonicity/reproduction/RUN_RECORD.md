# Verification for 1.0.2 · 15 December 2026

Lean 4.35.0 checked the auxiliary results with warnings treated as errors. Python gave identical output with and without optimization. SHA256SUMS covers every file except itself.

### verify_correlated_shocks_20261203.py

    VERIFIED_OIKOS_CORRELATED_SHOCKS checks=20 fails=0 rho_sq=89/100 b1=9049/900 b2=331/25 z1_drop=19/10->9/5

### verify_stieltjes_and_sensitivity.py

    VERIFIED_STIELTJES_AND_SENSITIVITY (-O IMMUNE): checks=24/24 path_dz1_b1_pos=True path_dz1_b2_neg=True stieltjes_full_monotone=True stieltjes_pinned_monotone=True

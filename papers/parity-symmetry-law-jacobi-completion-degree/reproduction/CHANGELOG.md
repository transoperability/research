# Changelog

## Version 1.0.3 (2026-12-23)

Revisions addressing a post-release review of version 1.0.2 (`doi:10.5281/zenodo.25487115`):

- **Theorem 2(2), proof (two-chain cases)**: Replaced the incomplete cross-chain vanishing claim with the complete analytical derivation showing that after subtracting a multiple of `phi_e` so `phi(e) = 0`, the `[v_i, c_{j,1}] = 0` identities determine `phi(v_1), phi(v_2)` in terms of `alpha_1, alpha_2`, and `[c_{1,1}, c_{2,1}] = 0` forces `alpha_1 = alpha_2 = 0` for all `a >= 3` (both `P_sigma` and `P_diag`), giving `dim g_1 = 1`; at `a = 2, sigma = -1`, `dim g_1 <= 3` and the exact nullspace yields `3`.
- **Theorem 1(3), proof**: Added the necessity remark for even `a` (the obstruction triples `(v_1, e, c_{1,a-1})` and `(e, c_{1,j}, c_{1,a-j-1})` involve only chain-1 brackets).
- **Verifier (`verification/verify_jacobi_completion.py`)**: Added `a = 7` to the diagonal loop so `(7, P_diag)` runs directly inside the script (`two_diag=5`, `phi_e=12`, `23` family members plus `2` negative controls).
- **Formatting**: Added the four-part Open Questions section and standardized the page 1 author block, Acknowledgments, and Use of AI tools sections.

## Version 1.0.2 (2026-12-21)

Prior release (`doi:10.5281/zenodo.25487115`).

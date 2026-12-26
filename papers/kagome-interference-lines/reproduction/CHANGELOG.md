# Changelog

## Version 1.0.1 — 2026-12-24
- **Previous version:** `10.5281/zenodo.25579683` (v1.0.0) | **Concept DOI:** `10.5281/zenodo.25579682`
- Corrected general-`k` saturation-line formula in Section 4 to `mu^(k) = (k/2)J_perp - Gamma^2/(2k J_perp)`, `E_0^(k) = -N Gamma^2/(6k J_perp)`.
- Added explicit definitions of `H_1 = Gamma A + B`, `G`, normalized `Phi_PD`, and the no-adjacent-down saturation manifold in Section 1.
- Added the `A-B` exchange cancellation-impossibility argument across all `Gamma` in Section 2.
- Clarified `a_i = x_i + y_i`, `b_i = x_i - y_i`, that `2h_t` (not `h_t`) has spectrum `{-1,-1,+1,+1,+1,+5}`, and the `24` environments count on `2x2`.
- Replaced classical product-state wording with the explicit weighted product eigenstate `Psi_D`, scoped Theorem 3 to `L_x, L_y >= 2`, and added the one-line honeycomb dimer bijection proof.
- Updated `proof_files/KagomeInterferenceLines.lean` header comments (`no-adjacent-down manifold` / `9 maximum independent sets`).
- Added `--negative` rejection (exit 1) to `verification/check_independent_kagome_interference_lines.py`.

## Version 1.0.0 — 2026-12-24
- Initial release (`10.5281/zenodo.25579683`).
